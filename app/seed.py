"""Idempotent, concurrency-safe database seeding and deduplication."""

import re

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.config import get_settings
from app.curriculum_data import CURRICULUM_DATA
from app.models.course import Course, Lesson, Module
from app.models.progress import LessonProgress
from app.models.user import User
from app.security import hash_password

settings = get_settings()

REMOVED_COURSE_SLUGS = [
    "system-design-foundations",
    "ai-agents-rag-engineering",
    "web-programming-javascript",
    "sql-dbms-placement-queries",
    "btech-jntuh-exam-lab-guide",
    "fastapi-postgresql-backend",
    "java-dsa-foundations",
]


def slugify_text(text_val: str) -> str:
    """Convert any title into a clean URL-friendly slug."""
    slug = re.sub(r"[^a-z0-9]+", "-", text_val.strip().lower()).strip("-")
    return slug or "lesson"


def _deduplicate_modules_and_lessons(db: Session) -> None:
    """Remove any duplicate modules or lessons created by concurrent worker startups."""
    # 1. Deduplicate modules by (course_id, title)
    modules = db.query(Module).order_by(Module.id.asc()).all()
    seen_mods: dict[tuple[int, str], Module] = {}
    for mod in modules:
        key = (mod.course_id, mod.title)
        if key not in seen_mods:
            seen_mods[key] = mod
        else:
            keeper = seen_mods[key]
            for child in list(mod.lessons):
                child.module_id = keeper.id
            db.flush()
            db.delete(mod)
    db.commit()

    # 2. Deduplicate lessons by (module_id, normalized slug)
    lessons = db.query(Lesson).order_by(Lesson.id.asc()).all()
    seen_lessons: dict[tuple[int, str], Lesson] = {}
    removed_any = False
    for lesson in lessons:
        norm_slug = lesson.slug or slugify_text(lesson.title)
        key = (lesson.module_id, norm_slug)
        if key not in seen_lessons:
            seen_lessons[key] = lesson
        else:
            keeper = seen_lessons[key]
            # Migrate any student progress onto the kept lesson before deleting duplicate
            for prog in db.query(LessonProgress).filter(LessonProgress.lesson_id == lesson.id).all():
                exists_on_keeper = (
                    db.query(LessonProgress)
                    .filter(
                        LessonProgress.user_id == prog.user_id,
                        LessonProgress.lesson_id == keeper.id,
                    )
                    .first()
                )
                if not exists_on_keeper:
                    prog.lesson_id = keeper.id
                else:
                    db.delete(prog)
            db.flush()
            db.delete(lesson)
            removed_any = True
    if removed_any:
        db.commit()


def _sync_course(db: Session, data: dict) -> None:
    course = db.query(Course).filter(Course.slug == data["slug"]).first()
    if not course:
        course = Course(
            title=data["title"],
            slug=data["slug"],
            subtitle=data["subtitle"],
            description=data["description"],
            category=data["category"],
            level=data["level"],
            is_published=True,
        )
        db.add(course)
        db.flush()

    for m_idx, mod_data in enumerate(data["modules"], start=1):
        mod = (
            db.query(Module)
            .filter(Module.course_id == course.id, Module.title == mod_data["title"])
            .first()
        )
        if not mod:
            mod = Module(course_id=course.id, title=mod_data["title"], order_index=m_idx)
            db.add(mod)
            db.flush()

        for l_idx, lesson_data in enumerate(mod_data["lessons"], start=1):
            l_slug = slugify_text(lesson_data["title"])
            existing_lesson = (
                db.query(Lesson)
                .filter(
                    Lesson.module_id == mod.id,
                    (Lesson.slug == l_slug) | (Lesson.title == lesson_data["title"]),
                )
                .first()
            )
            if not existing_lesson:
                db.add(
                    Lesson(
                        module_id=mod.id,
                        title=lesson_data["title"],
                        slug=l_slug,
                        duration_mins=lesson_data["duration_mins"],
                        order_index=l_idx,
                        content_md=lesson_data["content_md"],
                    )
                )
            else:
                if not existing_lesson.slug:
                    existing_lesson.slug = l_slug
                if existing_lesson.content_md and "/static/img/daily/day01.png" in existing_lesson.content_md:
                    existing_lesson.content_md = existing_lesson.content_md.replace(
                        "/static/img/daily/day01.png",
                        "/static/img/daily/day01.webp",
                    )
                if len(existing_lesson.content_md or "") < 900 and len(lesson_data["content_md"]) > len(existing_lesson.content_md or ""):
                    existing_lesson.content_md = lesson_data["content_md"]
                    existing_lesson.duration_mins = lesson_data["duration_mins"]


def _backfill_lesson_slugs(db: Session) -> None:
    """Ensure every existing lesson has a slug."""
    lessons_without_slug = db.query(Lesson).filter(Lesson.slug.is_(None)).all()
    if not lessons_without_slug:
        return
    for lesson in lessons_without_slug:
        lesson.slug = slugify_text(lesson.title)
    db.commit()


def _run_seed_steps(db: Session) -> None:
    admin = db.query(User).filter(User.email == settings.ADMIN_EMAIL).first()
    if not admin:
        admin = User(
            full_name=settings.ADMIN_NAME,
            email=settings.ADMIN_EMAIL,
            password_hash=hash_password(settings.ADMIN_PASSWORD),
            role="admin",
            is_active=True,
        )
        db.add(admin)
        db.commit()

    _backfill_lesson_slugs(db)
    _deduplicate_modules_and_lessons(db)

    deprecated = db.query(Course).filter(Course.slug.in_(REMOVED_COURSE_SLUGS)).all()
    if deprecated:
        for old_course in deprecated:
            db.delete(old_course)
        db.commit()

    for c_data in CURRICULUM_DATA:
        _sync_course(db, c_data)
    db.commit()

    # Enforce uniqueness at the database index level so concurrent duplicates cannot recur
    db.execute(
        text("CREATE UNIQUE INDEX IF NOT EXISTS uq_module_lesson_slug ON lessons (module_id, slug)")
    )
    db.commit()


def seed_initial_data(db: Session) -> None:
    """Acquire advisory lock on PostgreSQL so multi-worker startup never creates duplicates."""
    is_pg = db.bind is not None and db.bind.dialect.name == "postgresql"
    if is_pg:
        db.execute(text("SELECT pg_advisory_lock(884210)"))
    try:
        _run_seed_steps(db)
    finally:
        if is_pg:
            db.execute(text("SELECT pg_advisory_unlock(884210)"))
            db.commit()
