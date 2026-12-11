"""Shared parser to extract structured MCQs from VitoniyaEdu lesson markdown."""

import re
from typing import Optional


DETAILS_BLOCK_RE = re.compile(r":::details\s+([^\n]+)\n([\s\S]*?):::")


def clean_markdown_text(raw: str) -> str:
    """Strip basic inline markdown formatting into readable plain text."""
    text = re.sub(r"`([^`]+)`", r"\1", raw)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = text.replace("&rarr;", "->")
    return re.sub(r"\s+", " ", text).strip()


def parse_mcq_block(chunk: str, answer_body: str) -> Optional[dict]:
    """Parse a markdown chunk + details answer block into structured MCQ fields.

    Returns None when the block is an ordinary collapsible box (not a 4-option MCQ).
    """
    correct_match = re.search(r"Correct Answer:\s*([A-D])\)", answer_body)
    if not correct_match:
        return None

    correct_letter = correct_match.group(1)
    lines = chunk.rstrip().splitlines()
    if not lines:
        return None

    last_line = lines[-1].strip()
    opt_matches = re.findall(r"([A-D])\)\s*(.+?)(?=\s+[A-D]\)|$)", last_line)
    if len(opt_matches) != 4:
        return None

    before_opts = "\n".join(lines[:-1]).rstrip()
    paragraphs = re.split(r"\n\s*\n", before_opts)
    q_block = paragraphs[-1].strip() if paragraphs else ""
    remaining_chunk = "\n\n".join(paragraphs[:-1])

    q_num = "Q"
    q_tag = ""
    q_lines = [line.strip() for line in q_block.splitlines() if line.strip()]
    if q_lines and q_lines[0].startswith("### "):
        header_text = q_lines[0][4:].strip()
        m_q = re.match(r"Question\s+(\d+)\s*(?:\(([^)]+)\))?", header_text, re.IGNORECASE)
        if m_q:
            q_num = f"Q{m_q.group(1)}"
            q_tag = (m_q.group(2) or "").strip()
            q_lines = q_lines[1:]
    elif q_lines and paragraphs[:-1]:
        prev_last = paragraphs[-2].strip()
        if prev_last.startswith("### "):
            m_q = re.match(r"Question\s+(\d+)\s*(?:\(([^)]+)\))?", prev_last[4:].strip(), re.IGNORECASE)
            if m_q:
                q_num = f"Q{m_q.group(1)}"
                q_tag = (m_q.group(2) or "").strip()
                remaining_chunk = "\n\n".join(paragraphs[:-2])

    raw_prompt = " ".join(q_lines)
    options_dict = {letter: label_text.strip() for letter, label_text in opt_matches}
    return {
        "q_num": q_num,
        "q_tag": q_tag,
        "raw_prompt": raw_prompt,
        "plain_prompt": clean_markdown_text(raw_prompt),
        "options_list": opt_matches,
        "options": {k: clean_markdown_text(v) for k, v in options_dict.items()},
        "correct": correct_letter,
        "plain_explanation": clean_markdown_text(answer_body),
        "remaining_chunk": remaining_chunk,
    }


def extract_all_lesson_mcqs(curriculum_data: list[dict], slugify_fn) -> list[dict]:
    """Collect every 4-option MCQ from all lessons across CURRICULUM_DATA."""
    collected = []
    for course in curriculum_data:
        course_slug = course["slug"]
        for mod in course.get("modules", []):
            for lesson in mod.get("lessons", []):
                lesson_title = lesson["title"]
                lesson_slug = slugify_fn(lesson_title)
                lesson_url = f"/courses/{course_slug}/{lesson_slug}"
                day_prefix = lesson_title.split(":")[0].strip()
                segments = DETAILS_BLOCK_RE.split(lesson.get("content_md", ""))
                idx = 0
                while idx + 2 < len(segments):
                    parsed = parse_mcq_block(segments[idx], segments[idx + 2])
                    if parsed and parsed["plain_prompt"]:
                        topic_label = parsed["q_tag"] or course.get("category", "Quant & Aptitude")
                        collected.append(
                            {
                                "pool": "aptitude",
                                "topic": topic_label,
                                "source_title": day_prefix,
                                "source_url": lesson_url,
                                "question": parsed["plain_prompt"],
                                "options": parsed["options"],
                                "correct": parsed["correct"],
                                "explanation": parsed["plain_explanation"],
                            }
                        )
                    idx += 3
    return collected
