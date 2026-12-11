"""Placement mock test generator and PostgreSQL-cached Gemini MCQ doubt solver."""

from collections import defaultdict
from functools import lru_cache
import hashlib
import json
import random
import time
from typing import Optional
import urllib.error
import urllib.request

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.config import get_settings
from app.curriculum_data import CURRICULUM_DATA
from app.mcq_parser import extract_all_lesson_mcqs
from app.models.doubt_cache import McqExplanationCache
from app.seed import slugify_text

# Lightweight in-memory rate limiter for fresh Gemini API calls (cache hits remain unlimited)
_GEMINI_RATE_BUCKETS: dict[str, list[float]] = defaultdict(list)
MAX_GEMINI_MISSES_PER_HOUR = 25


INTERVIEW_MCQS: list[dict] = [
    {
        "pool": "interview",
        "topic": "Python",
        "source_title": "Python Batch 1",
        "source_url": "/interview-questions/python-interview-questions-part-1-core-memory",
        "question": "Which built-in Python collection is immutable and can be used as a dictionary key if its elements are immutable?",
        "options": {"A": "list", "B": "tuple", "C": "set", "D": "dict"},
        "correct": "B",
        "explanation": "Correct Answer: B) tuple — list, set, and dict are mutable (unhashable), whereas tuple is immutable and hashable when all nested items are immutable.",
    },
    {
        "pool": "interview",
        "topic": "Python",
        "source_title": "Python Batch 1",
        "source_url": "/interview-questions/python-interview-questions-part-1-core-memory",
        "question": "What does Python's `is` operator compare, unlike `==`?",
        "options": {
            "A": "Memory object identity",
            "B": "String length",
            "C": "Sorted item order",
            "D": "Implicit type casting",
        },
        "correct": "A",
        "explanation": "Correct Answer: A) Memory object identity — `==` compares equality of values, whereas `is` checks whether two references point to the exact same object in memory (`id(a) == id(b)`).",
    },
    {
        "pool": "interview",
        "topic": "Python",
        "source_title": "Python Batch 1",
        "source_url": "/interview-questions/python-interview-questions-part-1-core-memory",
        "question": "Why does `def append_x(x, items=[]):` cause shared-state bugs across multiple function calls in Python?",
        "options": {
            "A": "Python lists are immutable inside functions",
            "B": "Default arguments are evaluated once when `def` executes",
            "C": "Python garbage collection clears parameters only at exit",
            "D": "Lists inside defaults become global variables",
        },
        "correct": "B",
        "explanation": "Correct Answer: B) Default arguments are evaluated once when `def` executes — every call shares the exact same list object unless you default to `items=None`.",
    },
    {
        "pool": "interview",
        "topic": "Python",
        "source_title": "Python Batch 1",
        "source_url": "/interview-questions/python-interview-questions-part-1-core-memory",
        "question": "How can CPU-bound Python code truly utilize multiple CPU cores despite the CPython GIL?",
        "options": {
            "A": "Using standard Python `threading.Thread`",
            "B": "Adding more `async`/`await` coroutines in one thread",
            "C": "Using `multiprocessing` or `ProcessPoolExecutor`",
            "D": "Declaring functions with `@staticmethod`",
        },
        "correct": "C",
        "explanation": "Correct Answer: C) Using `multiprocessing` or `ProcessPoolExecutor` — each spawned process runs its own Python interpreter with its own independent GIL.",
    },
    {
        "pool": "interview",
        "topic": "Python",
        "source_title": "Python Batch 1",
        "source_url": "/interview-questions/python-interview-questions-part-1-core-memory",
        "question": "What is the exact output of `-7 % 3` in Python?",
        "options": {"A": "-1", "B": "1", "C": "2", "D": "-2"},
        "correct": "C",
        "explanation": "Correct Answer: C) 2 — In Python, modulo keeps the sign of the divisor: `-7 = (-3 * 3) + 2`, so `-7 % 3 == 2`.",
    },
    {
        "pool": "interview",
        "topic": "Python",
        "source_title": "Python Batch 1",
        "source_url": "/interview-questions/python-interview-questions-part-1-core-memory",
        "question": "What does Python's LEGB variable scope lookup order stand for?",
        "options": {
            "A": "Local -> Enclosing -> Global -> Built-in",
            "B": "Loop -> Environment -> Global -> Base",
            "C": "Lexical -> Execution -> Garbage -> Block",
            "D": "Global -> Local -> Enclosing -> Built-in",
        },
        "correct": "A",
        "explanation": "Correct Answer: A) Local -> Enclosing -> Global -> Built-in — Python checks inner local scope first and falls back outward to built-ins.",
    },
    {
        "pool": "interview",
        "topic": "Python",
        "source_title": "Python Batch 1",
        "source_url": "/interview-questions/python-interview-questions-part-1-core-memory",
        "question": "When does the `else:` block attached to a Python `for` loop execute?",
        "options": {
            "A": "Only when the loop body throws an exception",
            "B": "Only when the loop completes normally without hitting `break`",
            "C": "On every even-numbered iteration",
            "D": "Only when the iterable has 1 element",
        },
        "correct": "B",
        "explanation": "Correct Answer: B) Only when the loop completes normally without hitting `break` — hitting `break` skips the `for ... else` clause completely.",
    },
    {
        "pool": "interview",
        "topic": "Python",
        "source_title": "Python Batch 1",
        "source_url": "/interview-questions/python-interview-questions-part-1-core-memory",
        "question": "What is the main benefit of defining `__slots__ = ('x', 'y')` inside a Python class?",
        "options": {
            "A": "Allows automatic SQL serialization",
            "B": "Prevents per-instance `__dict__` allocation to save RAM",
            "C": "Enables multiple inheritance automatically",
            "D": "Converts class methods into C macros",
        },
        "correct": "B",
        "explanation": "Correct Answer: B) Prevents per-instance `__dict__` allocation to save RAM — useful when instantiating millions of lightweight objects.",
    },
    {
        "pool": "interview",
        "topic": "Java",
        "source_title": "Java Batch 1",
        "source_url": "/interview-questions/java-interview-questions-part-1-core-oop",
        "question": "Which Java component contains `javac`, the debugger (`jdb`), and the JRE needed to build Java applications?",
        "options": {"A": "JVM only", "B": "JRE only", "C": "JDK", "D": "JIT Cache"},
        "correct": "C",
        "explanation": "Correct Answer: C) JDK — JVM executes bytecode, JRE runs programs (JVM + libraries), and JDK includes JRE plus developer tools like `javac`.",
    },
    {
        "pool": "interview",
        "topic": "Java",
        "source_title": "Java Batch 1",
        "source_url": "/interview-questions/java-interview-questions-part-1-core-oop",
        "question": "Why is compiled Java bytecode described as platform-independent?",
        "options": {
            "A": "Java skips compilation and runs raw text everywhere",
            "B": "`.class` bytecode runs on any OS that has a compatible JVM",
            "C": "Java translates `.java` directly into Windows `.exe` files",
            "D": "Java restricts variables to 32-bit integers",
        },
        "correct": "B",
        "explanation": "Correct Answer: B) `.class` bytecode runs on any OS that has a compatible JVM — enabling Write Once, Run Anywhere.",
    },
    {
        "pool": "interview",
        "topic": "Java",
        "source_title": "Java Batch 1",
        "source_url": "/interview-questions/java-interview-questions-part-1-core-oop",
        "question": "How are arguments passed into methods in Java?",
        "options": {
            "A": "Strictly pass-by-value (object references are copied by value)",
            "B": "Pass-by-reference for primitives, pass-by-value for objects",
            "C": "Pointers using `&` and `*` operators",
            "D": "Zero-copy shared registers",
        },
        "correct": "A",
        "explanation": "Correct Answer: A) Strictly pass-by-value — Java passes copies of primitive values or copies of object references, never variables themselves.",
    },
    {
        "pool": "interview",
        "topic": "Java",
        "source_title": "Java Batch 1",
        "source_url": "/interview-questions/java-interview-questions-part-1-core-oop",
        "question": "Which keyword prevents a Java class from being subclassed (inherited)?",
        "options": {"A": "static", "B": "final", "C": "transient", "D": "volatile"},
        "correct": "B",
        "explanation": "Correct Answer: B) final — marking a class `final` (like `String`) blocks inheritance; marking a method `final` blocks overriding.",
    },
    {
        "pool": "interview",
        "topic": "Java",
        "source_title": "Java Batch 1",
        "source_url": "/interview-questions/java-interview-questions-part-1-core-oop",
        "question": "Which `String` helper in Java is mutable AND thread-safe because its methods are `synchronized`?",
        "options": {"A": "String", "B": "StringBuilder", "C": "StringBuffer", "D": "CharSequence"},
        "correct": "C",
        "explanation": "Correct Answer: C) StringBuffer — String is immutable, StringBuilder is faster for single threads, and StringBuffer is synchronized for thread safety.",
    },
    {
        "pool": "interview",
        "topic": "Java",
        "source_title": "Java Batch 1",
        "source_url": "/interview-questions/java-interview-questions-part-1-core-oop",
        "question": "What happens in a `HashMap` if two unequal keys produce the exact same `hashCode()`?",
        "options": {
            "A": "Runtime `DuplicateHashException` crashes the JVM",
            "B": "A collision occurs and entries are chained/treeified in the same bucket using `equals()`",
            "C": "The older key is silently overwritten immediately",
            "D": "HashMap converts automatically into a `LinkedList`",
        },
        "correct": "B",
        "explanation": "Correct Answer: B) A collision occurs and entries are placed in the same bucket (as a linked list, or balanced red-black tree in Java 8+ when >= 8 nodes), resolved via `equals()`.",
    },
    {
        "pool": "interview",
        "topic": "SQL",
        "source_title": "SQL Batch 1",
        "source_url": "/interview-questions/sql-interview-questions-part-1-fundamentals",
        "question": "Which SQL command is a DDL operation that rapidly removes ALL rows by deallocating data pages without row-by-row logging?",
        "options": {"A": "DELETE", "B": "TRUNCATE", "C": "DROP", "D": "ROLLBACK"},
        "correct": "B",
        "explanation": "Correct Answer: B) TRUNCATE — DELETE is DML (row-by-row, supports WHERE), DROP deletes the table schema too, while TRUNCATE clears all rows keeping structure.",
    },
    {
        "pool": "interview",
        "topic": "SQL",
        "source_title": "SQL Batch 1",
        "source_url": "/interview-questions/sql-interview-questions-part-1-fundamentals",
        "question": "In SQL logical query execution order, which clause executes BEFORE `SELECT`?",
        "options": {"A": "ORDER BY", "B": "LIMIT", "C": "WHERE", "D": "OFFSET"},
        "correct": "C",
        "explanation": "Correct Answer: C) WHERE — SQL logically evaluates `FROM/JOIN -> WHERE -> GROUP BY -> HAVING -> SELECT -> DISTINCT -> ORDER BY -> LIMIT`.",
    },
    {
        "pool": "interview",
        "topic": "SQL",
        "source_title": "SQL Batch 1",
        "source_url": "/interview-questions/sql-interview-questions-part-1-fundamentals",
        "question": "How should you properly filter rows where a `phone` column has a `NULL` value in SQL?",
        "options": {
            "A": "WHERE phone = NULL",
            "B": "WHERE phone == NULL",
            "C": "WHERE phone IS NULL",
            "D": "WHERE NULL(phone)",
        },
        "correct": "C",
        "explanation": "Correct Answer: C) WHERE phone IS NULL — `NULL` represents unknown, so `phone = NULL` evaluates to UNKNOWN (falsey), never matching rows.",
    },
    {
        "pool": "interview",
        "topic": "SQL",
        "source_title": "SQL Batch 1",
        "source_url": "/interview-questions/sql-interview-questions-part-1-fundamentals",
        "question": "Which clause filters aggregated groups AFTER `GROUP BY`?",
        "options": {"A": "WHERE", "B": "HAVING", "C": "ORDER BY", "D": "UNION"},
        "correct": "B",
        "explanation": "Correct Answer: B) HAVING — `WHERE` filters individual rows before grouping; `HAVING` filters groups created by `GROUP BY` (e.g., `HAVING COUNT(*) > 5`).",
    },
    {
        "pool": "interview",
        "topic": "SQL",
        "source_title": "SQL Batch 1",
        "source_url": "/interview-questions/sql-interview-questions-part-1-fundamentals",
        "question": "Which SQL set operator combines results from two queries WITHOUT removing duplicate rows, making it faster than `UNION`?",
        "options": {"A": "UNION DISTINCT", "B": "INTERSECT", "C": "UNION ALL", "D": "EXCEPT"},
        "correct": "C",
        "explanation": "Correct Answer: C) UNION ALL — `UNION` sorts/hashes to remove duplicates, whereas `UNION ALL` appends all rows directly.",
    },
    {
        "pool": "interview",
        "topic": "SQL",
        "source_title": "SQL Batch 1",
        "source_url": "/interview-questions/sql-interview-questions-part-1-fundamentals",
        "question": "In window functions with tie values `(100, 100, 90)`, what ranks does `DENSE_RANK()` assign vs `RANK()`?",
        "options": {
            "A": "DENSE_RANK gives (1, 1, 2); RANK gives (1, 1, 3)",
            "B": "DENSE_RANK gives (1, 2, 3); RANK gives (1, 1, 2)",
            "C": "Both give (1, 1, 3)",
            "D": "DENSE_RANK gives (1, 1, 3); RANK gives (1, 1, 2)",
        },
        "correct": "A",
        "explanation": "Correct Answer: A) DENSE_RANK gives (1, 1, 2); RANK gives (1, 1, 3) — `RANK()` leaves gaps after ties while `DENSE_RANK()` never skips rank numbers.",
    },
    {
        "pool": "interview",
        "topic": "PostgreSQL",
        "source_title": "PostgreSQL Batch 1",
        "source_url": "/interview-questions/postgresql-interview-questions-part-1-architecture-types",
        "question": "Why do high-concurrency PostgreSQL deployments often place **PgBouncer** in front of the database?",
        "options": {
            "A": "PostgreSQL does not support SQL joins natively",
            "B": "PostgreSQL forks a process per connection, consuming several MB of RAM each",
            "C": "PgBouncer replaces B-Tree indexes with JSON files",
            "D": "PgBouncer automatically converts SQL into Python",
        },
        "correct": "B",
        "explanation": "Correct Answer: B) PostgreSQL uses a process-per-connection architecture (`postmaster` forks a backend per client), so connection pooling prevents RAM exhaustion.",
    },
    {
        "pool": "interview",
        "topic": "PostgreSQL",
        "source_title": "PostgreSQL Batch 1",
        "source_url": "/interview-questions/postgresql-interview-questions-part-1-architecture-types",
        "question": "What is the key advantage of PostgreSQL `JSONB` over plain `JSON` for APIs and querying?",
        "options": {
            "A": "JSONB preserves extra whitespace for formatting",
            "B": "JSONB stores parsed binary JSON and supports fast GIN indexing",
            "C": "JSONB can only store integers",
            "D": "JSONB skips transaction logging",
        },
        "correct": "B",
        "explanation": "Correct Answer: B) JSONB stores decomposed binary JSON, supports GIN indexes (`@>`), and queries far faster without reparsing text on every read.",
    },
    {
        "pool": "interview",
        "topic": "PostgreSQL",
        "source_title": "PostgreSQL Batch 1",
        "source_url": "/interview-questions/postgresql-interview-questions-part-1-architecture-types",
        "question": "What does PostgreSQL's **MVCC** (Multi-Version Concurrency Control) achieve during concurrent reads and writes?",
        "options": {
            "A": "Locks the entire database file on every `SELECT`",
            "B": "Readers never block writers, and writers never block readers",
            "C": "Deletes old tables automatically every midnight",
            "D": "Stores only 1 row per disk block",
        },
        "correct": "B",
        "explanation": "Correct Answer: B) Readers never block writers, and writers never block readers — transactions see consistent snapshots via tuple versions (`xmin`/`xmax`).",
    },
    {
        "pool": "interview",
        "topic": "PostgreSQL",
        "source_title": "PostgreSQL Batch 1",
        "source_url": "/interview-questions/postgresql-interview-questions-part-1-architecture-types",
        "question": "Which command inspects a PostgreSQL query's ACTUAL runtime execution plan and real timing (warning: executes DML if wrapped around writes)?",
        "options": {"A": "DESCRIBE TABLE", "B": "EXPLAIN ANALYZE", "C": "SHOW STATUS", "D": "VACUUM FULL"},
        "correct": "B",
        "explanation": "Correct Answer: B) EXPLAIN ANALYZE — plain `EXPLAIN` shows estimated planner costs, whereas `EXPLAIN ANALYZE` runs the statement and prints real timing and row counts.",
    },
    {
        "pool": "interview",
        "topic": "AI & Agents",
        "source_title": "GenAI & RAG Guide",
        "source_url": "/interview-questions/genai-rag-ai-agents-interview-questions",
        "question": "Why do engineering teams often choose **RAG** (Retrieval-Augmented Generation) instead of fine-tuning an LLM for changing company docs?",
        "options": {
            "A": "Fine-tuning cannot read JSON responses",
            "B": "RAG is cheaper, updates instantly when docs change, and grounds answers in real facts",
            "C": "RAG runs without any database or vector store",
            "D": "Fine-tuning only works for image classification",
        },
        "correct": "B",
        "explanation": "Correct Answer: B) RAG injects fresh retrieved documents at query time, updating instantaneously as your database changes while reducing hallucinations.",
    },
    {
        "pool": "interview",
        "topic": "AI & Agents",
        "source_title": "GenAI & RAG Guide",
        "source_url": "/interview-questions/genai-rag-ai-agents-interview-questions",
        "question": "What differentiates an **AI Agent** from a simple one-shot LLM chat wrapper?",
        "options": {
            "A": "An agent runs a reasoning loop that chooses tools, inspects outputs, and iterates",
            "B": "An agent always uses temperature = 2.0",
            "C": "An agent stores weights inside browser localStorage",
            "D": "An agent cannot call REST APIs",
        },
        "correct": "A",
        "explanation": "Correct Answer: A) An AI Agent operates in a loop: deciding which tool to invoke (SQL, API, search), reading tool outputs, and handling errors until complete.",
    },
    {
        "pool": "interview",
        "topic": "AI & Agents",
        "source_title": "GenAI & RAG Guide",
        "source_url": "/interview-questions/genai-rag-ai-agents-interview-questions",
        "question": "Which `temperature` setting is best for deterministic JSON classification or factual RAG extraction?",
        "options": {"A": "1.8", "B": "0.0 to 0.2", "C": "1.0", "D": "2.0"},
        "correct": "B",
        "explanation": "Correct Answer: B) 0.0 to 0.2 — lower temperature makes token sampling focused and repeatable, reducing hallucinations and schema breaks.",
    },
    {
        "pool": "interview",
        "topic": "System Design",
        "source_title": "System Design Guide",
        "source_url": "/interview-questions/system-design-interview-questions",
        "question": "Which caching pattern checks Redis first on reads, loads from PostgreSQL on cache miss, and populates the cache before returning?",
        "options": {"A": "Write-Around", "B": "Cache-Aside (Lazy Loading)", "C": "Two-Phase Commit", "D": "Sharding"},
        "correct": "B",
        "explanation": "Correct Answer: B) Cache-Aside (Lazy Loading) — keeps only requested items in cache and handles misses gracefully by reading DB and warming cache.",
    },
    {
        "pool": "interview",
        "topic": "System Design",
        "source_title": "System Design Guide",
        "source_url": "/interview-questions/system-design-interview-questions",
        "question": "Which Rate Limiting algorithm uses a bucket refilling at a steady rate while still permitting short bursts of traffic?",
        "options": {"A": "Round Robin", "B": "Token Bucket", "C": "Consistent Hashing", "D": "B-Tree Split"},
        "correct": "B",
        "explanation": "Correct Answer: B) Token Bucket — tokens accumulate up to bucket capacity, letting bursty legitimate traffic pass while capping sustained request rate.",
    },
    {
        "pool": "interview",
        "topic": "System Design",
        "source_title": "System Design Guide",
        "source_url": "/interview-questions/system-design-interview-questions",
        "question": "When is **PostgreSQL (SQL)** clearly preferred over NoSQL?",
        "options": {
            "A": "When data requires strict ACID transactions, joins, and relational integrity (e.g., orders/users)",
            "B": "When dropping relational foreign keys completely",
            "C": "When serving static `.webp` CSS assets",
            "D": "When bypassing authentication headers",
        },
        "correct": "A",
        "explanation": "Correct Answer: A) Strict ACID transactions, complex joins, and structured schemas (users, enrollments, financial ledgers) are PostgreSQL's core strengths.",
    },
]


@lru_cache(maxsize=1)
def get_question_pool() -> dict:
    """Return all parsed lesson aptitude MCQs and tech interview MCQs."""
    aptitude_mcqs = extract_all_lesson_mcqs(CURRICULUM_DATA, slugify_text)
    return {
        "aptitude": aptitude_mcqs,
        "interview": INTERVIEW_MCQS,
        "aptitude_count": len(aptitude_mcqs),
        "interview_count": len(INTERVIEW_MCQS),
        "total_count": len(aptitude_mcqs) + len(INTERVIEW_MCQS),
    }


def get_mock_test_questions(mode: str = "mixed", count: int = 15) -> dict:
    """Pick random questions for /mock-test from Aptitude + Tech Interview banks."""
    pool_data = get_question_pool()
    aptitude = list(pool_data["aptitude"])
    interview = list(pool_data["interview"])
    safe_count = max(5, min(count, 25))

    if mode == "aptitude":
        chosen = random.sample(aptitude, min(safe_count, len(aptitude)))
    elif mode == "interview":
        chosen = random.sample(interview, min(safe_count, len(interview)))
    else:
        # Balanced ~2/3 Quant & Aptitude + ~1/3 Tech Interview mix
        n_int = min(len(interview), max(1, safe_count // 3))
        n_apt = min(len(aptitude), safe_count - n_int)
        chosen = random.sample(aptitude, n_apt) + random.sample(interview, n_int)
        random.shuffle(chosen)

    return {
        "mode": mode,
        "questions": chosen,
        "pool_stats": {
            "aptitude_count": pool_data["aptitude_count"],
            "interview_count": pool_data["interview_count"],
            "total_count": pool_data["total_count"],
        },
    }


def _compute_question_hash(question: str, options: dict[str, str], correct_option: str) -> str:
    """Stable SHA-256 fingerprint for deduplicating cache lookups across lessons and mock tests."""
    canonical = json.dumps(
        {
            "q": " ".join(question.split()).lower(),
            "opts": {k: " ".join(str(options.get(k, "")).split()).lower() for k in ("A", "B", "C", "D")},
            "ans": correct_option.upper(),
        },
        sort_keys=True,
        ensure_ascii=False,
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _allow_gemini_call(client_ip: str) -> bool:
    """Enforce hourly per-IP cap for uncached Gemini misses."""
    now = time.time()
    cutoff = now - 3600.0
    timestamps = [ts for ts in _GEMINI_RATE_BUCKETS[client_ip] if ts > cutoff]
    _GEMINI_RATE_BUCKETS[client_ip] = timestamps
    if len(timestamps) >= MAX_GEMINI_MISSES_PER_HOUR:
        return False
    _GEMINI_RATE_BUCKETS[client_ip].append(now)
    return True


def _call_gemini_for_doubt(
    question: str,
    options: dict[str, str],
    correct_option: str,
    selected_option: str,
    known_explanation: str,
) -> Optional[str]:
    """Call Gemini REST API once using stdlib urllib (zero extra pip dependencies)."""
    settings = get_settings()
    if not settings.GEMINI_API_KEY:
        return None

    wrong_text = options.get(selected_option, "")
    right_text = options.get(correct_option, "")
    opts_formatted = "\n".join(f"{k}) {options.get(k, '')}" for k in ("A", "B", "C", "D"))
    prompt = (
        "You are a friendly placement tutor explaining to an absolute beginner / 10-year-old student.\n"
        f"Question: {question}\n"
        f"Options:\n{opts_formatted}\n"
        f"The student picked Option {selected_option} ({wrong_text}), which is WRONG.\n"
        f"The correct answer is Option {correct_option} ({right_text}).\n"
        + (f"Reference hint: {known_explanation}\n" if known_explanation else "")
        + f"\nIn 2 to 3 crisp, plain-English sentences (under 75 words, NO markdown headers, NO LaTeX $ symbols), explain:\n"
        f"1. Why Option {selected_option} ({wrong_text}) is a common trap or wrong.\n"
        f"2. Why Option {correct_option} ({right_text}) is right."
    )

    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"{settings.GEMINI_MODEL}:generateContent?key={settings.GEMINI_API_KEY}"
    )
    body = json.dumps(
        {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {
                "temperature": 0.2,
                "maxOutputTokens": 650,
                "thinkingConfig": {"thinkingBudget": 0},
            },
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        url,
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        candidates = payload.get("candidates") or []
        if not candidates or candidates[0].get("finishReason") not in ("STOP", None):
            return None
        parts = (candidates[0].get("content") or {}).get("parts") or []
        text = " ".join(
            p.get("text", "").strip()
            for p in parts
            if not p.get("thought") and p.get("text")
        ).strip()
        return text or None
    except (urllib.error.URLError, TimeoutError, KeyError, IndexError, ValueError):
        return None


def _build_local_hint(
    options: dict[str, str],
    correct_option: str,
    selected_option: str,
    known_explanation: str,
) -> str:
    """Clean fallback explanation built from the verified solution when Gemini key is absent."""
    wrong_val = options.get(selected_option, "")
    right_val = options.get(correct_option, "")
    cleaned_note = known_explanation.strip()
    if cleaned_note:
        return (
            f"Option {selected_option} ({wrong_val}) misses a step here — "
            f"the verified answer is Option {correct_option} ({right_val}). {cleaned_note}"
        )
    return (
        f"Option {selected_option} ({wrong_val}) is incorrect. "
        f"Review the calculation or rule to see why Option {correct_option} ({right_val}) holds."
    )


def get_or_create_mcq_explanation(
    db: Session,
    question: str,
    options: dict[str, str],
    correct_option: str,
    selected_option: str,
    known_explanation: str = "",
    client_ip: str = "unknown",
) -> dict:
    """Serve cached explanation from PostgreSQL, or fetch from Gemini once and persist."""
    sel = selected_option.strip().upper()
    cor = correct_option.strip().upper()
    if sel == cor:
        return {
            "explanation": f"Option {cor} ({options.get(cor, '')}) is actually the correct answer! {known_explanation}".strip(),
            "cached": True,
            "source": "correct_option",
            "hits": 0,
        }

    q_hash = _compute_question_hash(question, options, cor)
    existing = (
        db.query(McqExplanationCache)
        .filter(
            McqExplanationCache.question_hash == q_hash,
            McqExplanationCache.selected_option == sel,
        )
        .first()
    )
    if existing:
        existing.hit_count += 1
        db.commit()
        return {
            "explanation": existing.explanation_text,
            "cached": True,
            "source": "postgres_cache",
            "hits": existing.hit_count,
        }

    # Cache miss: call Gemini only if key is configured and within rate limit
    ai_text = None
    if _allow_gemini_call(client_ip):
        ai_text = _call_gemini_for_doubt(question, options, cor, sel, known_explanation)

    if ai_text:
        row = McqExplanationCache(
            question_hash=q_hash,
            selected_option=sel,
            correct_option=cor,
            question_text=question[:1000],
            explanation_text=ai_text,
            source="gemini",
            hit_count=1,
        )
        db.add(row)
        try:
            db.commit()
            return {
                "explanation": ai_text,
                "cached": False,
                "source": "gemini_saved",
                "hits": 1,
            }
        except IntegrityError:
            db.rollback()
            concurrent = (
                db.query(McqExplanationCache)
                .filter(
                    McqExplanationCache.question_hash == q_hash,
                    McqExplanationCache.selected_option == sel,
                )
                .first()
            )
            if concurrent:
                return {
                    "explanation": concurrent.explanation_text,
                    "cached": True,
                    "source": "postgres_cache",
                    "hits": concurrent.hit_count,
                }

    # Fallback without poisoning DB cache so Gemini responses get cached cleanly once enabled
    return {
        "explanation": _build_local_hint(options, cor, sel, known_explanation),
        "cached": False,
        "source": "verified_guide",
        "hits": 0,
    }
