"""Shared Jinja2 template engine configuration and interactive lesson formatting."""

import html
import re
from pathlib import Path

from fastapi.templating import Jinja2Templates
from markupsafe import Markup

from app.config import get_settings

BASE_APP_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_APP_DIR / "templates"))
templates.env.globals["settings"] = get_settings()


def format_lesson_content(raw_text: str) -> Markup:
    """Safely convert lesson markdown (fences, images, tables, unified MCQ cards, headings) to HTML."""
    if not raw_text:
        return Markup("<p class='muted'>Lesson notes are being prepared.</p>")

    parts = re.split(r"```([a-zA-Z0-9_-]*)\n([\s\S]*?)```", raw_text)
    html_out = []

    i = 0
    while i < len(parts):
        text_chunk = parts[i]
        if text_chunk.strip():
            html_out.append(_format_collapsible_sections(text_chunk))
        if i + 2 < len(parts):
            lang = html.escape(parts[i + 1].strip() or "code")
            code_body = html.escape(parts[i + 2].rstrip())
            html_out.append(
                f'<div class="code-block"><div class="code-block-head">{lang}</div>'
                f"<pre><code>{code_body}</code></pre></div>"
            )
            i += 3
        else:
            i += 1

    return Markup("\n".join(html_out))


def _format_collapsible_sections(text: str) -> str:
    """Render :::details blocks and unify preceding question + A/B/C/D options into .mcq-card."""
    segments = re.split(r":::details\s+([^\n]+)\n([\s\S]*?):::", text)
    out = []
    idx = 0
    while idx < len(segments):
        normal_chunk = segments[idx]
        mcq_card_prefix = ""
        if idx + 2 < len(segments):
            normal_chunk, mcq_card_prefix = _extract_unified_mcq(normal_chunk, segments[idx + 2])

        if normal_chunk.strip():
            out.append(_format_text_blocks(normal_chunk))

        if idx + 2 < len(segments):
            title = _format_inline(segments[idx + 1].strip())
            body = _format_text_blocks(segments[idx + 2])
            eye_icon = (
                '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
                'stroke-width="2" aria-hidden="true"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/>'
                '<circle cx="12" cy="12" r="3"/></svg>'
            )
            details_block = (
                f'<details class="faq-item quiz-reveal">'
                f'<summary><span class="reveal-label">{eye_icon}<span>{title}</span></span></summary>'
                f'<div class="faq-answer">{body}</div></details>'
            )
            if mcq_card_prefix:
                out.append(f'<div class="mcq-widget mcq-card" data-mcq>{mcq_card_prefix}{details_block}</div>')
            else:
                out.append(details_block)
            idx += 3
        else:
            idx += 1
    return "\n".join(out)


def _extract_unified_mcq(chunk: str, answer_body: str) -> tuple[str, str]:
    """Extract question heading, prompt, and 4 A/B/C/D buttons into a unified MCQ card."""
    correct_match = re.search(r"Correct Answer:\s*([A-D])\)", answer_body)
    if not correct_match:
        return chunk, ""

    correct_letter = correct_match.group(1)
    lines = chunk.rstrip().splitlines()
    if not lines:
        return chunk, ""

    last_line = lines[-1].strip()
    opt_matches = re.findall(r"([A-D])\)\s*(.+?)(?=\s+[A-D]\)|$)", last_line)
    if len(opt_matches) != 4:
        return chunk, ""

    # Look backwards to grab the question text and optional ### Question N (Tag) header
    before_opts = "\n".join(lines[:-1]).rstrip()
    paragraphs = re.split(r"\n\s*\n", before_opts)
    q_block = paragraphs[-1].strip() if paragraphs else ""
    remaining_chunk = "\n\n".join(paragraphs[:-1])

    q_num = "Q"
    q_tag = ""
    q_lines = [l.strip() for l in q_block.splitlines() if l.strip()]
    if q_lines and q_lines[0].startswith("### "):
        header_text = q_lines[0][4:].strip()
        m_q = re.match(r"Question\s+(\d+)\s*(?:\(([^)]+)\))?", header_text, re.IGNORECASE)
        if m_q:
            q_num = f"Q{m_q.group(1)}"
            q_tag = (m_q.group(2) or "").strip()
            q_lines = q_lines[1:]
    elif q_lines:
        # Check if previous paragraph was a standalone ### Question N header
        if paragraphs[:-1]:
            prev_last = paragraphs[-2].strip()
            if prev_last.startswith("### "):
                m_q = re.match(r"Question\s+(\d+)\s*(?:\(([^)]+)\))?", prev_last[4:].strip(), re.IGNORECASE)
                if m_q:
                    q_num = f"Q{m_q.group(1)}"
                    q_tag = (m_q.group(2) or "").strip()
                    remaining_chunk = "\n\n".join(paragraphs[:-2])

    q_prompt_html = _format_inline(" ".join(q_lines)) if q_lines else ""
    tag_html = f'<span class="q-topic-pill">{html.escape(q_tag)}</span>' if q_tag else ""

    head_html = (
        '<div class="mcq-card-head">'
        f'<span class="q-badge">{q_num}</span>'
        f'<div class="mcq-question-text">{q_prompt_html}</div>'
        f"{tag_html}"
        "</div>"
    )

    buttons = []
    for letter, label_text in opt_matches:
        safe_label = _format_inline(label_text.strip())
        buttons.append(
            f'<button type="button" class="mcq-btn" data-choice="{letter}">'
            f'<span class="mcq-letter">{letter}</span><span>{safe_label}</span></button>'
        )

    options_html = (
        f"{head_html}"
        f'<div class="mcq-options" data-correct="{correct_letter}">'
        f'{"".join(buttons)}</div>'
        '<div class="mcq-feedback" aria-live="polite"></div>'
    )
    return remaining_chunk, options_html


def _format_text_blocks(text: str) -> str:
    blocks = [b.strip() for b in re.split(r"\n\s*\n", text.strip()) if b.strip()]
    rendered = []
    for block in blocks:
        lines = [line.rstrip() for line in block.splitlines() if line.strip()]
        # Split leading heading line (## or ###) even if followed immediately by body text
        if lines and lines[0].lstrip().startswith(("### ", "## ")):
            first = lines[0].lstrip()
            if first.startswith("### "):
                rendered.append(f"<h3>{_format_inline(first[4:])}</h3>")
            else:
                rendered.append(f"<h2>{_format_inline(first[3:])}</h2>")
            lines = lines[1:]
            if not lines:
                continue

        if len(lines) == 1 and re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", lines[0].strip()):
            m = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", lines[0].strip())
            alt = html.escape(m.group(1))
            src = html.escape(m.group(2))
            rendered.append(
                f'<figure class="lesson-visual">'
                f'<img src="{src}" alt="{alt}" loading="lazy" data-zoomable>'
                f'<figcaption class="visual-caption">Tap image to view full screen</figcaption>'
                f"</figure>"
            )
        elif len(lines) >= 2 and lines[0].lstrip().startswith("|") and re.match(r"^\|[\s\-:|]+\|$", lines[1].strip()):
            rendered.append(_format_table(lines))
        elif all(line.lstrip().startswith("- ") for line in lines):
            items = "".join(
                f"<li>{_format_inline(line.lstrip()[2:])}</li>" for line in lines
            )
            rendered.append(f"<ul>{items}</ul>")
        elif all(re.match(r"^\d+\.\s+", line.lstrip()) for line in lines):
            ol_items = []
            for line in lines:
                cleaned = re.sub(r"^\d+\.\s+", "", line.lstrip())
                ol_items.append(f"<li>{_format_inline(cleaned)}</li>")
            rendered.append(f"<ol>{''.join(ol_items)}</ol>")
        else:
            joined = " ".join(_format_inline(line.strip()) for line in lines)
            rendered.append(f"<p>{joined}</p>")
    return "\n".join(rendered)


def _format_table(lines: list[str]) -> str:
    def parse_row(row: str) -> list[str]:
        return [cell.strip() for cell in row.strip().strip("|").split("|")]

    headers = parse_row(lines[0])
    thead = "".join(f"<th>{_format_inline(h)}</th>" for h in headers)
    body_rows = []
    for line in lines[2:]:
        if not line.lstrip().startswith("|"):
            continue
        cells = parse_row(line)
        tds = "".join(f"<td>{_format_inline(c)}</td>" for c in cells)
        body_rows.append(f"<tr>{tds}</tr>")
    return f'<div class="table-wrap" style="margin:1.25rem 0;"><table><thead><tr>{thead}</tr></thead><tbody>{"".join(body_rows)}</tbody></table></div>'


def _format_inline(line: str) -> str:
    escaped = html.escape(line)
    escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    return escaped


templates.env.filters["lesson_html"] = format_lesson_content
