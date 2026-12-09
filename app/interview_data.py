"""Interview Question banks organized batch-wise (100 Q&As each for Java, Python, SQL, PostgreSQL + AI/System Design)."""

from app.interview_bank import ALL_BATCH_GUIDES

EXTRA_TRENDING_GUIDES = [
    {
        "slug": "genai-rag-ai-agents-interview-questions",
        "title": "GenAI, RAG & AI Agents Interview Questions (2026–2027 Edition)",
        "category": "AI & Agents",
        "level": "Trending",
        "summary": "Modern interview questions on LLM APIs, Embeddings, Vector Databases (pgvector), RAG pipelines, and Tool-Calling AI Agents.",
        "qa": [
            {
                "q": "1. What is RAG (Retrieval-Augmented Generation) and why use it instead of fine-tuning?",
                "a": (
                    "**RAG** retrieves relevant up-to-date documents from your own database at query time and injects them into the LLM prompt so the model answers grounded in real facts. "
                    "Compared to fine-tuning, RAG is much cheaper, updates instantly when your database changes, and dramatically reduces hallucinations."
                ),
            },
            {
                "q": "2. What are Embeddings and Vector Databases (like PostgreSQL `pgvector`)?",
                "a": (
                    "An **embedding** converts text into a fixed-length array of floating-point numbers capturing semantic meaning. "
                    "A **vector database** stores these embeddings and finds the most similar passages using cosine similarity or Euclidean distance—allowing search by *meaning* rather than exact keyword match."
                ),
            },
            {
                "q": "3. What is an AI Agent vs. a simple LLM chat wrapper?",
                "a": (
                    "A chat wrapper takes one prompt and returns text. An **AI Agent** operates in a reasoning loop: it decides *which tool to call* (SQL query, web search, API request), inspects the tool output, handles errors, and iterates until the goal is complete."
                ),
            },
            {
                "q": "4. How do you prevent LLM hallucinations and invalid JSON outputs in production?",
                "a": (
                    "1. Use **Structured Outputs / JSON Schema** enforcement (supported by Gemini and OpenAI APIs) validated with **Pydantic**.\n"
                    "2. Instruct the model via system prompts to say *'I don't know'* when retrieved RAG context lacks the answer.\n"
                    "3. Keep `temperature` low (`0.0–0.2`) for factual/classification tasks."
                ),
            },
            {
                "q": "5. How do you manage latency and API costs when calling LLMs from FastAPI?",
                "a": (
                    "Use smaller fast models (like Gemini Flash or Groq-hosted models) for routing/classification, cache repeated semantic queries in Redis/PostgreSQL, stream tokens with Server-Sent Events (SSE), and enforce max-token limits and rate limiting per user."
                ),
            },
        ],
    },
    {
        "slug": "system-design-interview-questions",
        "title": "System Design (HLD & LLD) Interview Questions",
        "category": "System Design",
        "level": "Intermediate",
        "summary": "Core scalability concepts tested in backend interviews: Load Balancing, Caching, Rate Limiting, SQL vs NoSQL, and Database Sharding.",
        "qa": [
            {
                "q": "1. How would you scale a read-heavy web platform from 100 to 100,000 users?",
                "a": (
                    "1. **Stateless App Tier behind a Load Balancer** (Nginx / Cloud LB) so you can add multiple backend instances horizontally.\n"
                    "2. **Cache Hot Reads** (like published course catalogs) in **Redis** using Cache-Aside.\n"
                    "3. **Database Read Replicas + Proper Indexing** so read traffic doesn't choke primary writes.\n"
                    "4. **CDN** for static CSS/JS/images."
                ),
            },
            {
                "q": "2. When should you choose PostgreSQL (SQL) vs. a NoSQL database?",
                "a": (
                    "Choose **PostgreSQL** when data is structured, relational, or requires ACID transactions (users, enrollments, payments, inventory). "
                    "Consider **NoSQL** (document/wide-column) when handling massive unstructured event streams or schemas that vary wildly per record."
                ),
            },
            {
                "q": "3. What is Rate Limiting and which algorithms implement it?",
                "a": (
                    "Rate limiting protects APIs and expensive LLM endpoints from abuse by capping requests per IP/user per time window. "
                    "Common algorithms include **Token Bucket** (allows controlled bursts), **Sliding Window Log**, and **Fixed Window Counter** (often backed by Redis `INCR` + `EXPIRE`)."
                ),
            },
            {
                "q": "4. Horizontal Scaling vs. Vertical Scaling?",
                "a": (
                    "**Vertical scaling** upgrades CPU/RAM on a single machine (simple, but hits hardware limits and creates a single point of failure). "
                    "**Horizontal scaling** adds more machines behind a load balancer (higher availability and virtually unlimited scale, requiring stateless services)."
                ),
            },
        ],
    },
]

INTERVIEW_GUIDES = ALL_BATCH_GUIDES + EXTRA_TRENDING_GUIDES
