"""JSON API endpoints for health checks, mock tests, cached AI doubt solver, and OpenAPI docs."""

from typing import Dict

from fastapi import APIRouter, Depends, HTTPException, Query, Request
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models.course import Course
from app.models.user import User
from app.quiz_service import get_mock_test_questions, get_or_create_mcq_explanation

router = APIRouter(prefix="/api", tags=["API"])


class ExplainMcqRequest(BaseModel):
    question: str = Field(..., min_length=3, max_length=1500)
    options: Dict[str, str]
    correct_option: str = Field(..., min_length=1, max_length=2)
    selected_option: str = Field(..., min_length=1, max_length=2)
    known_explanation: str = Field(default="", max_length=2500)


@router.get("/mock-test/questions")
def fetch_mock_test_questions(
    mode: str = Query(default="mixed", pattern="^(mixed|aptitude|interview)$"),
    count: int = Query(default=15, ge=5, le=25),
):
    """Return random placement questions across Aptitude lessons and Interview Q&A bank."""
    return get_mock_test_questions(mode=mode, count=count)


@router.post("/explain-mcq")
def explain_wrong_mcq_option(
    payload: ExplainMcqRequest,
    request: Request,
    db: Session = Depends(get_db),
):
    """Return a PostgreSQL-cached Gemini explanation for a wrong MCQ option, calling Gemini at most once."""
    sel = payload.selected_option.strip().upper()
    cor = payload.correct_option.strip().upper()
    if sel not in {"A", "B", "C", "D"} or cor not in {"A", "B", "C", "D"}:
        raise HTTPException(status_code=400, detail="Options must be one of A, B, C, or D.")

    client_ip = request.headers.get("x-forwarded-for", "").split(",")[0].strip() or (
        request.client.host if request.client else "unknown"
    )
    return get_or_create_mcq_explanation(
        db=db,
        question=payload.question,
        options=payload.options,
        correct_option=cor,
        selected_option=sel,
        known_explanation=payload.known_explanation,
        client_ip=client_ip,
    )


@router.get("/health")
def health_check():
    """Service health check for Render and uptime monitors."""
    return {"status": "ok", "service": "vitoniya-edu"}


@router.get("/me")
def read_current_user(current_user: User = Depends(get_current_user)):
    """Return authenticated user profile and RBAC role."""
    return {
        "id": current_user.id,
        "full_name": current_user.full_name,
        "email": current_user.email,
        "role": current_user.role,
        "is_active": current_user.is_active,
    }


@router.get("/courses")
def list_published_courses(db: Session = Depends(get_db)):
    """Return published courses as JSON."""
    courses = db.query(Course).filter(Course.is_published.is_(True)).order_by(Course.id.asc()).all()
    return [
        {
            "id": c.id,
            "title": c.title,
            "slug": c.slug,
            "subtitle": c.subtitle,
            "category": c.category,
            "level": c.level,
        }
        for c in courses
    ]
