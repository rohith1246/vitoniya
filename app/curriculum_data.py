"""Structured long-form curriculum data for VitoniyaEdu."""

CURRICULUM_DATA = [
    {
        "title": "Java & Data Structures Foundations",
        "slug": "java-dsa-foundations",
        "subtitle": "Master complexity analysis, arrays, hashing, binary search, and interview patterns in Java.",
        "description": (
            "A practical, step-by-step track for engineering students and backend developers. "
            "Learn how to reason about time and space complexity, write clean Java code, and solve "
            "core LeetCode placement patterns methodically."
        ),
        "category": "DSA & Java",
        "level": "Beginner",
        "modules": [
            {
                "title": "Module 1: Java & Complexity Basics",
                "lessons": [
                    {
                        "title": "Time & Space Complexity (Big-O Intuition)",
                        "duration_mins": 20,
                        "content_md": (
                            "## Why Big-O Matters in Real Interviews\n\n"
                            "Two solutions can produce the exact same output on a 10-element test case while behaving completely differently in production or online assessments. "
                            "Big-O notation measures how the number of operations (time) and extra memory (space) grow as the input size `n` increases.\n\n"
                            "### Core Complexity Classes\n\n"
                            "- **O(1) — Constant Time:** Accessing `arr[i]`, pushing onto a stack, or looking up a key in a `HashMap`.\n"
                            "- **O(log n) — Logarithmic Time:** Cutting the remaining search space in half each step, such as Binary Search on a sorted array.\n"
                            "- **O(n) — Linear Time:** A single pass over an array, linked list, or string.\n"
                            "- **O(n log n) — Linearithmic Time:** Efficient divide-and-conquer sorting like Merge Sort or `Arrays.sort()`.\n"
                            "- **O(n^2) — Quadratic Time:** Nested loops comparing all pairs `(i, j)`. Usually causes Time Limit Exceeded (TLE) when `n > 10^4`.\n\n"
                            "### Constraint Cheat Sheet for Coding Tests\n\n"
                            "Before writing code, inspect the input constraint `n`:\n"
                            "1. If `n <= 10^3`, an **O(n^2)** solution passes safely.\n"
                            "2. If `n <= 10^5`, you need **O(n log n)** or **O(n)**.\n"
                            "3. If `n >= 10^9`, you likely need **O(log n)** or **O(1)** math.\n\n"
                            "### Example: Optimizing O(n^2) to O(n)\n\n"
                            "```java\n"
                            "// O(n) duplicate check using extra O(n) space\n"
                            "Set<Integer> seen = new HashSet<>();\n"
                            "for (int num : nums) {\n"
                            "    if (!seen.add(num)) {\n"
                            "        return true;\n"
                            "    }\n"
                            "}\n"
                            "return false;\n"
                            "```\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Write a Java program that benchmarks a nested loop vs. a single-pass `HashSet` lookup on 50,000 integers.\n"
                            "- Solve **LeetCode #217 (Contains Duplicate)** and analyze both its time and auxiliary space complexity."
                        ),
                    },
                    {
                        "title": "Arrays, Loops & In-Place Swaps",
                        "duration_mins": 22,
                        "content_md": (
                            "## How Arrays Work in Memory\n\n"
                            "An array stores elements in contiguous memory locations. Because every element has the same byte width, Java calculates the memory address of `arr[i]` in **O(1)** time. "
                            "However, inserting or deleting in the middle requires shifting elements, which costs **O(n)**.\n\n"
                            "### The Two-Pointer In-Place Pattern\n\n"
                            "Whenever a problem asks you to reverse, partition, or deduplicate an array with **O(1) extra space**, use two indices moving toward each other or tracking the write boundary.\n\n"
                            "```java\n"
                            "public static void reverse(int[] arr, int left, int right) {\n"
                            "    while (left < right) {\n"
                            "        int temp = arr[left];\n"
                            "        arr[left] = arr[right];\n"
                            "        arr[right] = temp;\n"
                            "        left++;\n"
                            "        right--;\n"
                            "    }\n"
                            "}\n"
                            "```\n\n"
                            "### Common Edge Cases to Check\n\n"
                            "- Empty array (`arr.length == 0`) or single element (`arr.length == 1`).\n"
                            "- Off-by-one boundary errors (`right = arr.length - 1`, never `arr.length`).\n"
                            "- Integer overflow when summing large array elements (use `long` for running sums).\n\n"
                            "### Actionable Practice Task\n\n"
                            "1. Implement `rotateRight(int[] nums, int k)` using three calls to `reverse()` (remember `k = k % nums.length`).\n"
                            "2. Solve **LeetCode #26 (Remove Duplicates from Sorted Array)** and **LeetCode #283 (Move Zeroes)** without allocating a second array."
                        ),
                    },
                    {
                        "title": "Binary Search & Search Space Reduction",
                        "duration_mins": 25,
                        "content_md": (
                            "## Beyond Searching a Sorted Array\n\n"
                            "Binary Search finds an element in a sorted collection of 1,000,000 items in at most **20 comparisons** (`log2(10^6) ≈ 20`). "
                            "More importantly, the same template solves optimization problems like finding minimum shipping capacity or peak elements.\n\n"
                            "### Bug-Free Binary Search Template\n\n"
                            "Always compute `mid` safely to avoid 32-bit signed integer overflow:\n\n"
                            "```java\n"
                            "public int binarySearch(int[] nums, int target) {\n"
                            "    int low = 0, high = nums.length - 1;\n"
                            "    while (low <= high) {\n"
                            "        int mid = low + (high - low) / 2;\n"
                            "        if (nums[mid] == target) return mid;\n"
                            "        if (nums[mid] < target) low = mid + 1;\n"
                            "        else high = mid - 1;\n"
                            "    }\n"
                            "    return -1;\n"
                            "}\n"
                            "```\n\n"
                            "### Finding First or Last Occurrence (Lower/Upper Bound)\n\n"
                            "When duplicates exist, do not stop immediately at `nums[mid] == target`. Record `ans = mid` and continue shrinking either `high = mid - 1` (for first index) or `low = mid + 1` (for last index).\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Trace `low`, `mid`, and `high` by hand on `[1, 3, 5, 7, 9, 11]` searching for `7` and `6`.\n"
                            "- Solve **LeetCode #704 (Binary Search)** and **LeetCode #34 (Find First and Last Position)**."
                        ),
                    },
                ],
            },
            {
                "title": "Module 2: Arrays, Hashing & Two Pointers",
                "lessons": [
                    {
                        "title": "HashMap Frequency Counting & Two Sum",
                        "duration_mins": 25,
                        "content_md": (
                            "## Trading Memory for Speed with HashMap\n\n"
                            "A `HashMap<K, V>` maps keys to values with average **O(1)** `put`, `get`, and `containsKey` operations. "
                            "In interviews, whenever you find yourself checking if a previously seen value satisfies a condition, reach for a `HashMap`.\n\n"
                            "### Pattern 1: Complement Lookup (Two Sum)\n\n"
                            "```java\n"
                            "public int[] twoSum(int[] nums, int target) {\n"
                            "    Map<Integer, Integer> seen = new HashMap<>();\n"
                            "    for (int i = 0; i < nums.length; i++) {\n"
                            "        int complement = target - nums[i];\n"
                            "        if (seen.containsKey(complement)) {\n"
                            "            return new int[]{seen.get(complement), i};\n"
                            "        }\n"
                            "        seen.put(nums[i], i);\n"
                            "    }\n"
                            "    return new int[]{};\n"
                            "}\n"
                            "```\n\n"
                            "### Pattern 2: Frequency Counting\n\n"
                            "Use `map.getOrDefault(key, 0) + 1` to count character or element occurrences without writing verbose `if/else` null checks.\n\n"
                            "### Actionable Practice Task\n\n"
                            "1. Dry-run `twoSum` on `nums = [3, 2, 4]`, `target = 6` and verify why inserting *after* checking prevents using the same index twice.\n"
                            "2. Solve **LeetCode #1 (Two Sum)**, **#242 (Valid Anagram)**, and **#169 (Majority Element)**."
                        ),
                    },
                    {
                        "title": "Sliding Window for Subarray Problems",
                        "duration_mins": 24,
                        "content_md": (
                            "## When to Use Sliding Window\n\n"
                            "Use Sliding Window when a problem asks for the longest, shortest, or count of **contiguous subarrays or substrings** that satisfy a constraint.\n\n"
                            "### Fixed vs. Variable Window\n\n"
                            "- **Fixed Window (`size k`):** Add the incoming element at `right` and subtract the outgoing element at `right - k`.\n"
                            "- **Variable Window:** Expand `right` each iteration, then run a `while` loop moving `left` forward whenever the window becomes invalid.\n\n"
                            "```java\n"
                            "int left = 0, maxLen = 0;\n"
                            "Set<Character> window = new HashSet<>();\n"
                            "for (int right = 0; right < s.length(); right++) {\n"
                            "    char ch = s.charAt(right);\n"
                            "    while (window.contains(ch)) {\n"
                            "        window.remove(s.charAt(left++));\n"
                            "    }\n"
                            "    window.add(ch);\n"
                            "    maxLen = Math.max(maxLen, right - left + 1);\n"
                            "}\n"
                            "```\n\n"
                            "### Why It Runs in O(n)\n\n"
                            "Even though there is a `while` loop inside a `for` loop, both `left` and `right` only move forward at most `n` times total. Each character is added once and removed at most once (**2n operations = O(n)**).\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Solve **LeetCode #3 (Longest Substring Without Repeating Characters)** and **LeetCode #121 (Best Time to Buy and Sell Stock)**."
                        ),
                    },
                    {
                        "title": "Recursion & Call Stack Foundations",
                        "duration_mins": 24,
                        "content_md": (
                            "## Thinking Recursively Without Confusion\n\n"
                            "Recursion solves a large problem by delegating smaller subproblems of the same shape to the function itself. "
                            "Every recursive method has two mandatory parts:\n\n"
                            "1. **Base Case:** The smallest input whose answer is known directly (prevents `StackOverflowError`).\n"
                            "2. **Recursive Step:** Moves closer to the base case on every call.\n\n"
                            "### Visualizing the Call Stack\n\n"
                            "Each recursive call allocates a new **stack frame** holding its local variables and return address. "
                            "Therefore, recursion of depth `d` uses **O(d) stack memory** even if you create zero arrays.\n\n"
                            "```java\n"
                            "// Generate all subsets (Backtracking template)\n"
                            "void backtrack(int idx, int[] nums, List<Integer> path, List<List<Integer>> res) {\n"
                            "    if (idx == nums.length) {\n"
                            "        res.add(new ArrayList<>(path));\n"
                            "        return;\n"
                            "    }\n"
                            "    path.add(nums[idx]);                  // Choose\n"
                            "    backtrack(idx + 1, nums, path, res);  // Explore\n"
                            "    path.remove(path.size() - 1);         // Undo (Backtrack)\n"
                            "    backtrack(idx + 1, nums, path, res);  // Skip\n"
                            "}\n"
                            "```\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Draw the recursion tree for `nums = [1, 2]` showing every `choose` and `skip` branch.\n"
                            "- Solve **LeetCode #78 (Subsets)** and **LeetCode #509 (Fibonacci Number)**."
                        ),
                    },
                ],
            },
        ],
    },
    {
        "title": "FastAPI & PostgreSQL Backend Engineering",
        "slug": "fastapi-postgresql-backend",
        "subtitle": "Build production APIs with SQLAlchemy, JWT auth, Pydantic validation, and Render deployment.",
        "description": (
            "Go beyond toy tutorials. Learn how to structure a maintainable FastAPI service, model relational "
            "schemas in PostgreSQL, enforce Role-Based Access Control with HttpOnly cookies, and deploy cleanly."
        ),
        "category": "Backend & AI",
        "level": "Intermediate",
        "modules": [
            {
                "title": "Module 1: FastAPI Architecture & Database",
                "lessons": [
                    {
                        "title": "Project Layout, Routers & Dependency Injection",
                        "duration_mins": 22,
                        "content_md": (
                            "## Why Modular Structure Matters\n\n"
                            "Putting all routes, SQL queries, and configuration into a single `main.py` works for 50 lines, then becomes impossible to maintain. "
                            "Production FastAPI services separate concerns into `config.py`, `database.py`, `models/`, `routers/`, and `dependencies.py`.\n\n"
                            "### Clean Database Session Injection\n\n"
                            "Using `Depends(get_db)` ensures each incoming HTTP request gets a fresh SQLAlchemy session and closes it deterministically in a `finally` block—even if an exception occurs.\n\n"
                            "```python\n"
                            "def get_db():\n"
                            "    db = SessionLocal()\n"
                            "    try:\n"
                            "        yield db\n"
                            "    finally:\n"
                            "        db.close()\n"
                            "```\n\n"
                            "### APIRouter Organization\n\n"
                            "Group related endpoints (`auth`, `admin`, `api`) into separate `APIRouter` modules and mount them inside `app/main.py` with `app.include_router(...)`. "
                            "FastAPI automatically organizes them by tags inside Swagger UI at `/docs`.\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Inspect `/docs` on a running FastAPI server and verify how `tags=['API']` groups endpoints cleanly."
                        ),
                    },
                    {
                        "title": "Relational Modeling with SQLAlchemy 2.0 & PostgreSQL",
                        "duration_mins": 26,
                        "content_md": (
                            "## Enforcing Data Integrity at the Database Layer\n\n"
                            "Never rely solely on frontend checks or Python `if` statements to protect data consistency. "
                            "Use PostgreSQL foreign keys, `NOT NULL` constraints, and `UniqueConstraint` rules so invalid rows are impossible.\n\n"
                            "```python\n"
                            "class Enrollment(Base):\n"
                            "    __tablename__ = 'enrollments'\n"
                            "    __table_args__ = (UniqueConstraint('user_id', 'course_id', name='uq_user_course'),)\n\n"
                            "    id: Mapped[int] = mapped_column(Integer, primary_key=True)\n"
                            "    user_id: Mapped[int] = mapped_column(ForeignKey('users.id', ondelete='CASCADE'))\n"
                            "    course_id: Mapped[int] = mapped_column(ForeignKey('courses.id', ondelete='CASCADE'))\n"
                            "```\n\n"
                            "### Avoiding the N+1 Query Problem\n\n"
                            "When rendering a course along with all its modules and lessons, lazy loading triggers extra SQL queries inside loops. "
                            "Use `selectinload(Course.modules).selectinload(Module.lessons)` so SQLAlchemy fetches the full hierarchy in minimal queries.\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Design a schema with `users`, `courses`, and `enrollments` and add `ondelete='CASCADE'` to child foreign keys."
                        ),
                    },
                    {
                        "title": "Pydantic Validation & Clean Error Responses",
                        "duration_mins": 20,
                        "content_md": (
                            "## Automatic Request Validation\n\n"
                            "One of FastAPI's biggest advantages over Flask is built-in validation via Pydantic type annotations. "
                            "Invalid field types or missing parameters are automatically rejected with **HTTP 422 Unprocessable Entity** and clear field-level details.\n\n"
                            "### Custom Exception Handlers for HTML vs. API\n\n"
                            "When an application serves both browser pages and JSON `/api/*` endpoints, return clean HTML error pages (`404`, `403`) for browsers while returning structured JSON errors for API clients.\n\n"
                            "```python\n"
                            "@app.exception_handler(HTTPException)\n"
                            "async def custom_http_handler(request: Request, exc: HTTPException):\n"
                            "    if request.url.path.startswith('/api/'):\n"
                            "        return JSONResponse(status_code=exc.status_code, content={'detail': exc.detail})\n"
                            "    return templates.TemplateResponse(request, 'errors/404.html', status_code=exc.status_code)\n"
                            "```\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Test hitting a missing URL and verify your app returns a styled 404 page instead of raw JSON."
                        ),
                    },
                ],
            },
            {
                "title": "Module 2: Authentication & Production Deployment",
                "lessons": [
                    {
                        "title": "Implementing HttpOnly JWT Cookies & Role Guards",
                        "duration_mins": 28,
                        "content_md": (
                            "## Secure Browser Sessions Without localStorage\n\n"
                            "Storing JWT tokens in `localStorage` exposes them to any malicious JavaScript (XSS). "
                            "Storing signed JWTs inside `HttpOnly`, `SameSite=Lax` cookies prevents client-side scripts from reading the token while automatically sending it on page requests.\n\n"
                            "### Reusable RBAC Dependency\n\n"
                            "```python\n"
                            "def require_roles(*allowed_roles: str):\n"
                            "    def _guard(current_user: User = Depends(get_current_user)) -> User:\n"
                            "        if current_user.role not in allowed_roles:\n"
                            "            raise HTTPException(status_code=403, detail='Permission denied')\n"
                            "        return current_user\n"
                            "    return _guard\n"
                            "```\n\n"
                            "### Password Hashing Best Practices\n\n"
                            "Always hash passwords with a per-user salt using `bcrypt` before saving to PostgreSQL, and verify using `bcrypt.checkpw()`.\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Sign up as a `student` user and verify that requesting `/admin` returns HTTP `403 Forbidden`."
                        ),
                    },
                    {
                        "title": "Deploying FastAPI + PostgreSQL on Render",
                        "duration_mins": 22,
                        "content_md": (
                            "## ASGI vs. WSGI in Production\n\n"
                            "Flask uses WSGI (sync workers), whereas FastAPI is an ASGI framework. When deploying with Gunicorn on Render, you must specify `UvicornWorker`:\n\n"
                            "```bash\n"
                            "gunicorn -w 2 -k uvicorn.workers.UvicornWorker app.main:app --bind 0.0.0.0:$PORT\n"
                            "```\n\n"
                            "### Production Checklist\n\n"
                            "1. Pin Python version via `.python-version` (for example `3.11.8`) so cloud hosts match your tested local runtime.\n"
                            "2. Normalize `postgres://` URLs to `postgresql://` for SQLAlchemy 2.0 compatibility.\n"
                            "3. Store secrets (`JWT_SECRET`, `DATABASE_URL`, `ADMIN_PASSWORD`) in Environment Variables—never commit `.env` to GitHub.\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Verify `/api/health` returns `{\"status\": \"ok\"}` after every deployment."
                        ),
                    },
                ],
            },
        ],
    },
    {
        "title": "B.Tech CSE Exam & Lab Survival Guide (OS, DBMS, Java)",
        "slug": "btech-jntuh-exam-lab-guide",
        "subtitle": "Unit-wise solved core concepts, lab programs, and viva answers for engineering students.",
        "description": (
            "Written specifically for B.Tech Computer Science students preparing for university semester exams, "
            "practical lab vivas, and technical interviews. Covers high-weightage Operating Systems, DBMS, and Java OOP topics."
        ),
        "category": "B.Tech & Exams",
        "level": "Beginner",
        "modules": [
            {
                "title": "Module 1: Operating Systems High-Weightage Topics",
                "lessons": [
                    {
                        "title": "CPU Scheduling Algorithms Compared (FCFS, SJF, Round Robin)",
                        "duration_mins": 25,
                        "content_md": (
                            "## What Examiners Expect in CPU Scheduling Questions\n\n"
                            "CPU scheduling determines which process in the Ready Queue gets CPU execution next. "
                            "In B.Tech Operating Systems exams, you are almost always asked to draw a Gantt chart and compute Average Turnaround Time and Average Waiting Time.\n\n"
                            "### Core Algorithms Side by Side\n\n"
                            "- **FCFS (First-Come, First-Served):** Non-preemptive FIFO queue. Easy to implement, but causes the **Convoy Effect** when short processes get stuck behind one long CPU-bound job.\n"
                            "- **SJF (Shortest Job First):** Provably gives minimum average waiting time among non-preemptive algorithms, but requires knowing burst lengths in advance and can starve long jobs.\n"
                            "- **SRTF (Shortest Remaining Time First):** Preemptive version of SJF.\n"
                            "- **Round Robin (RR):** Preemptive with a fixed **Time Quantum (`q`)**. Fair response time for interactive systems, though too small a `q` increases context-switch overhead.\n\n"
                            "### Must-Memorize Formulas\n\n"
                            "1. **Turnaround Time (TAT)** = `Completion Time (CT) - Arrival Time (AT)`\n"
                            "2. **Waiting Time (WT)** = `Turnaround Time (TAT) - Burst Time (BT)`\n"
                            "3. **Response Time (RT)** = `First CPU Time - Arrival Time (AT)`\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Draw the Gantt chart for processes `P1(BT=5), P2(BT=3), P3(BT=8), P4(BT=6)` all arriving at `AT=0` using Round Robin with `q = 2`.\n"
                            "- Compute Average TAT and Average WT step by step."
                        ),
                    },
                    {
                        "title": "Deadlocks: 4 Coffman Conditions & Banker's Algorithm",
                        "duration_mins": 24,
                        "content_md": (
                            "## Understanding Deadlocks Clearly\n\n"
                            "A deadlock occurs when a set of processes are permanently blocked because each process holds a resource and waits for another resource held by another process in the same set.\n\n"
                            "### The 4 Coffman Necessary Conditions\n\n"
                            "Deadlock can only happen if **all four** conditions hold simultaneously:\n"
                            "1. **Mutual Exclusion:** At least one resource must be held in a non-shareable mode.\n"
                            "2. **Hold and Wait:** A process holds at least one resource while waiting to acquire additional resources.\n"
                            "3. **No Preemption:** Resources cannot be forcibly taken away; they must be released voluntarily.\n"
                            "4. **Circular Wait:** A closed cycle `P0 -> P1 -> ... -> Pn -> P0` exists where each process waits on the next.\n\n"
                            "### Deadlock Avoidance with Banker's Algorithm\n\n"
                            "Banker's Algorithm checks whether granting a resource request leaves the system in a **Safe State** (there exists at least one execution sequence where every process finishes):\n\n"
                            "- Compute `Need[i][j] = Max[i][j] - Allocation[i][j]`.\n"
                            "- Repeatedly pick a process `i` whose `Need[i] <= Available`, simulate it finishing, and add `Allocation[i]` back to `Available`.\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Write down one practical method to break each of the 4 Coffman conditions (e.g., total ordering of resources breaks Circular Wait)."
                        ),
                    },
                    {
                        "title": "Paging, Virtual Memory & Page Replacement (LRU vs FIFO)",
                        "duration_mins": 24,
                        "content_md": (
                            "## Why Operating Systems Use Paging\n\n"
                            "Contiguous memory allocation suffers from external fragmentation (wasted holes between processes). "
                            "Paging solves this by splitting physical RAM into fixed-size **Frames** and a process's logical memory into equal-sized **Pages**.\n\n"
                            "### Address Translation & TLB\n\n"
                            "A logical address splits into `(Page Number p, Offset d)`. The CPU uses the **Page Table** (accelerated by a hardware **TLB cache**) to translate `p` into physical Frame Number `f`, keeping offset `d` unchanged.\n\n"
                            "### Page Replacement Policies\n\n"
                            "When a **Page Fault** occurs and all RAM frames are full, the OS must pick a victim page:\n"
                            "- **FIFO:** Evicts the oldest loaded page. Simple queue, but suffers from **Belady's Anomaly** (allocating more frames can counter-intuitively cause *more* page faults).\n"
                            "- **Optimal:** Evicts the page not used for the longest time in the future (benchmark only).\n"
                            "- **LRU (Least Recently Used):** Evicts the page unused for the longest time in the past. Good practical approximation of Optimal and immune to Belady's Anomaly.\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Simulate `7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2` with **3 frames** under both FIFO and LRU and compare the total Page Fault counts."
                        ),
                    },
                ],
            },
            {
                "title": "Module 2: DBMS Normalization & Transactions",
                "lessons": [
                    {
                        "title": "Database Normalization (1NF, 2NF, 3NF, BCNF with Examples)",
                        "duration_mins": 28,
                        "content_md": (
                            "## Why Normalize Relational Tables?\n\n"
                            "Storing repeated data in one giant table causes **Insertion, Update, and Deletion Anomalies**. "
                            "Normalization splits tables cleanly using functional dependencies so each fact lives in one authoritative place.\n\n"
                            "### Step-by-Step Normal Forms\n\n"
                            "1. **First Normal Form (1NF):** Every column holds atomic (indivisible) values — no comma-separated lists or nested arrays.\n"
                            "2. **Second Normal Form (2NF):** Must be in 1NF and have **no Partial Dependency** (every non-prime attribute must depend on the *entire* composite primary key, not just part of it).\n"
                            "3. **Third Normal Form (3NF):** Must be in 2NF and have **no Transitive Dependency** (`Key -> A` and `A -> B` where `A` and `B` are non-key attributes).\n"
                            "4. **Boyce-Codd Normal Form (BCNF):** For every non-trivial functional dependency `X -> Y`, `X` must be a **Super Key**.\n\n"
                            "### Concrete Example\n\n"
                            "Consider `Enrollment(StudentID, CourseID, StudentName, CourseTitle)` with composite key `(StudentID, CourseID)`:\n"
                            "- `StudentID -> StudentName` is a **partial dependency** (violates 2NF).\n"
                            "- Solution: Split into `Students(StudentID, StudentName)`, `Courses(CourseID, CourseTitle)`, and `Enrollments(StudentID, CourseID)`.\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Decompose `Employee(EmpID, DeptID, DeptName, DeptLocation)` into 3NF tables and identify each primary and foreign key."
                        ),
                    },
                    {
                        "title": "ACID Properties & Transaction States in DBMS",
                        "duration_mins": 20,
                        "content_md": (
                            "## What Is a Database Transaction?\n\n"
                            "A transaction is a single logical unit of work consisting of one or more SQL operations (such as debiting ₹5,000 from Account A and crediting ₹5,000 to Account B). Either the whole unit succeeds, or none of it takes effect.\n\n"
                            "### The 4 ACID Guarantees\n\n"
                            "- **Atomicity (All or Nothing):** Ensured by the Transaction Recovery Manager via Undo/Redo logs.\n"
                            "- **Consistency:** A valid database state transitions strictly to another valid state honoring all constraints and triggers.\n"
                            "- **Isolation:** Concurrent transactions execute without exposing dirty/uncommitted intermediate writes (enforced via locks or MVCC).\n"
                            "- **Durability:** Once `COMMIT` succeeds, changes persist in non-volatile storage even across power loss.\n\n"
                            "### Transaction Lifecycle States\n\n"
                            "`Active` &rarr; `Partially Committed` &rarr; `Committed` (success path), or `Active / Partially Committed` &rarr; `Failed` &rarr; `Aborted` (rollback path).\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Write a PostgreSQL `BEGIN; ... COMMIT;` block transferring balance between two accounts, and explain what `ROLLBACK;` restores if the second `UPDATE` fails."
                        ),
                    },
                ],
            },
            {
                "title": "Module 3: Java OOP Exam & Viva Essentials",
                "lessons": [
                    {
                        "title": "Abstract Class vs Interface & Exception Handling in Java",
                        "duration_mins": 22,
                        "content_md": (
                            "## Abstract Class vs. Interface (Most Asked Viva Question)\n\n"
                            "Both let you define abstract contracts in Java, but they serve different design purposes:\n\n"
                            "- **Abstract Class:** Models an **is-a** base concept. Can hold instance fields, constructors, and concrete helper methods. A subclass can `extends` only **one** abstract class.\n"
                            "- **Interface:** Models a **can-do** capability (`Comparable`, `Payable`). A class can `implements` **multiple** interfaces, enabling clean polymorphism.\n\n"
                            "```java\n"
                            "interface Payable {\n"
                            "    void processPayment(double amount);\n"
                            "}\n\n"
                            "class UpiPayment implements Payable {\n"
                            "    public void processPayment(double amount) {\n"
                            "        System.out.println(\"Paid via UPI: \" + amount);\n"
                            "    }\n"
                            "}\n"
                            "```\n\n"
                            "### Checked vs. Unchecked Exceptions\n\n"
                            "- **Checked (`IOException`, `SQLException`):** Verified at compile time; must be caught or declared with `throws`.\n"
                            "- **Unchecked (`NullPointerException`, `ArithmeticException`):** Subclasses of `RuntimeException`; indicate programming bugs or invalid inputs.\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Write a Java class using `try-catch-finally` (and `try-with-resources`) to safely divide two user-supplied integers."
                        ),
                    },
                    {
                        "title": "Java Collections Framework (List, Set, Map Cheat Sheet)",
                        "duration_mins": 24,
                        "content_md": (
                            "## Choosing the Right Java Collection\n\n"
                            "Knowing `java.util` collections saves hundreds of lines in both lab exams and DSA coding rounds.\n\n"
                            "- **`ArrayList<T>`:** Resizable array. **O(1)** random `get(i)`, **O(1)** amortized `add()`, **O(n)** middle insert/remove.\n"
                            "- **`LinkedList<T>` / `ArrayDeque<T>`:** Use `ArrayDeque` for fast Stacks (`push`/`pop`) and Queues (`offer`/`poll`) in BFS/DFS.\n"
                            "- **`HashSet<T>`:** Stores unique elements in **O(1)** average time (no guaranteed order). Use `TreeSet` if sorted order is needed (**O(log n)**).\n"
                            "- **`HashMap<K, V>`:** Key-value store with **O(1)** lookup. Use `TreeMap` for sorted keys.\n\n"
                            "```java\n"
                            "Map<String, Integer> freq = new HashMap<>();\n"
                            "for (String word : words) {\n"
                            "    freq.put(word, freq.getOrDefault(word, 0) + 1);\n"
                            "}\n"
                            "```\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Write a Java program reading a sentence and printing each unique word sorted alphabetically along with its frequency."
                        ),
                    },
                ],
            },
        ],
    },
    {
        "title": "SQL & DBMS Queries for Campus Placements",
        "slug": "sql-dbms-placement-queries",
        "subtitle": "Write real PostgreSQL queries tested in coding rounds and backend interviews.",
        "description": (
            "Stop memorizing SQL syntax passively. Practice the exact SELECT, JOIN, GROUP BY, subquery, "
            "CTE, and window-function queries companies ask freshers in first-round screening."
        ),
        "category": "SQL & Databases",
        "level": "Beginner",
        "modules": [
            {
                "title": "Module 1: Joins, Grouping & Subqueries",
                "lessons": [
                    {
                        "title": "INNER JOIN vs LEFT JOIN & Finding Unmatched Rows",
                        "duration_mins": 22,
                        "content_md": (
                            "## Why Joins Decide Most SQL Screening Rounds\n\n"
                            "Relational databases split data across normalized tables. Mastering joins lets you recombine entities cleanly without missing edge cases.\n\n"
                            "### INNER JOIN vs. LEFT JOIN\n\n"
                            "- **`INNER JOIN`:** Keeps only rows where the join key matches in **both** tables.\n"
                            "- **`LEFT JOIN`:** Keeps **every** row from the left table and fills `NULL` for columns on the right when no match exists.\n\n"
                            "### Finding Missing Relationships (`IS NULL` Anti-Join)\n\n"
                            "A classic placement question: *Find all registered students who have never enrolled in any course.*\n\n"
                            "```sql\n"
                            "SELECT u.id, u.full_name, u.email\n"
                            "FROM users u\n"
                            "LEFT JOIN enrollments e ON u.id = e.user_id\n"
                            "WHERE e.id IS NULL;\n"
                            "```\n\n"
                            "### Common Trap with `COUNT(*)` vs `COUNT(col)`\n\n"
                            "In a `LEFT JOIN`, `COUNT(*)` counts the unmatched `NULL` row as `1`, whereas `COUNT(e.id)` correctly ignores `NULL` and returns `0`.\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Write a query listing every course title alongside its total enrollment count (`0` for courses with no students yet)."
                        ),
                    },
                    {
                        "title": "GROUP BY, HAVING & Finding the 2nd Highest Salary",
                        "duration_mins": 24,
                        "content_md": (
                            "## WHERE vs. HAVING (Order of SQL Execution)\n\n"
                            "SQL logically executes clauses in this order: `FROM` &rarr; `WHERE` &rarr; `GROUP BY` &rarr; `HAVING` &rarr; `SELECT` &rarr; `ORDER BY`.\n\n"
                            "- Use **`WHERE`** to filter individual rows *before* grouping.\n"
                            "- Use **`HAVING`** to filter aggregated groups (like `HAVING COUNT(*) > 5`) *after* `GROUP BY`.\n\n"
                            "### Classic Question: 2nd Highest Distinct Salary\n\n"
                            "```sql\n"
                            "SELECT MAX(salary) AS second_highest_salary\n"
                            "FROM employees\n"
                            "WHERE salary < (SELECT MAX(salary) FROM employees);\n"
                            "```\n\n"
                            "Why this works even on empty tables or duplicate top salaries: `MAX()` safely returns `NULL` if no second-highest salary exists, and `< (SELECT MAX...)` skips ties at the top.\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Write a query returning departments (`dept_id`) that have at least 3 employees earning strictly above `45000`."
                        ),
                    },
                ],
            },
            {
                "title": "Module 2: Window Functions, CTEs & Indexing",
                "lessons": [
                    {
                        "title": "Window Functions (ROW_NUMBER, RANK, DENSE_RANK) & B-Tree Indexes",
                        "duration_mins": 26,
                        "content_md": (
                            "## Ranking Rows Without Collapsing Groups\n\n"
                            "Unlike `GROUP BY` which collapses rows into one summary row per group, window functions (`OVER (...)`) keep every original row while computing group-aware rankings or running totals.\n\n"
                            "```sql\n"
                            "SELECT name, department, salary,\n"
                            "       DENSE_RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS dept_rank\n"
                            "FROM employees;\n"
                            "```\n\n"
                            "### Comparing Ranking Functions on Ties (`100, 100, 90`)\n\n"
                            "- `ROW_NUMBER()`: `1, 2, 3` (strictly unique)\n"
                            "- `RANK()`: `1, 1, 3` (leaves gaps after ties)\n"
                            "- `DENSE_RANK()`: `1, 1, 2` (no gaps — best for Top-N salaries per department)\n\n"
                            "### How B-Tree Indexes Speed Up Queries\n\n"
                            "Without an index, PostgreSQL performs a **Sequential Scan** (`O(n)`). Adding a B-Tree index (`CREATE INDEX idx_users_email ON users(email);`) reduces lookups to **O(log n)**, at the cost of slightly slower writes.\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Wrap the `DENSE_RANK()` query in a CTE and return only the **top 2 earners per department** (`WHERE dept_rank <= 2`)."
                        ),
                    },
                    {
                        "title": "Common Table Expressions (CTEs) & Self Joins",
                        "duration_mins": 22,
                        "content_md": (
                            "## Writing Readable Multi-Step Queries with `WITH`\n\n"
                            "Deeply nested subqueries are hard to debug in interviews. A **CTE (`WITH ... AS`)** gives each intermediate result a clear name so your SQL reads top-to-bottom.\n\n"
                            "```sql\n"
                            "WITH dept_avg AS (\n"
                            "    SELECT dept_id, AVG(salary) AS avg_sal\n"
                            "    FROM employees\n"
                            "    GROUP BY dept_id\n"
                            ")\n"
                            "SELECT e.name, e.salary, d.avg_sal\n"
                            "FROM employees e\n"
                            "JOIN dept_avg d ON e.dept_id = d.dept_id\n"
                            "WHERE e.salary > d.avg_sal;\n"
                            "```\n\n"
                            "### Self Joins for Hierarchies\n\n"
                            "When employees and their managers live in the same `employees(id, name, manager_id)` table, join the table to itself using distinct aliases (`e` and `m`):\n\n"
                            "```sql\n"
                            "SELECT e.name AS employee, m.name AS manager\n"
                            "FROM employees e\n"
                            "LEFT JOIN employees m ON e.manager_id = m.id;\n"
                            "```\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Write a Self Join query finding all employees who earn **more** than their direct manager."
                        ),
                    },
                ],
            },
        ],
    },
    {
        "title": "Web Programming & JavaScript Essentials",
        "slug": "web-programming-javascript",
        "subtitle": "Master semantic HTML, responsive CSS Grid/Flexbox, async JavaScript, and Fetch API.",
        "description": (
            "Designed for both B.Tech Web Programming exams and frontend/full-stack interviews. "
            "Learn how browsers render pages, build mobile-first layouts, and write clean asynchronous JavaScript."
        ),
        "category": "Web & Frontend",
        "level": "Beginner",
        "modules": [
            {
                "title": "Module 1: Semantic HTML & Responsive CSS",
                "lessons": [
                    {
                        "title": "Semantic HTML5, Forms & Accessibility Basics",
                        "duration_mins": 20,
                        "content_md": (
                            "## Why Semantic Tags Beat Generic Divs\n\n"
                            "Using `<header>`, `<nav>`, `<main>`, `<article>`, `<aside>`, and `<footer>` gives screen readers and search engines like Google an accurate map of your page structure.\n\n"
                            "### Essential Form & Accessibility Rules\n\n"
                            "- Every `<input>` must have a matching `<label for='...'>`.\n"
                            "- Use native `<button type='submit'>` instead of clickable `<div>` elements so keyboard `Enter` and `Tab` navigation work automatically.\n"
                            "- Include one clear `<h1>` per page and maintain ordered heading levels (`h1` &rarr; `h2` &rarr; `h3`).\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Audit one HTML form and verify you can navigate and submit it using only your keyboard (`Tab` and `Enter`)."
                        ),
                    },
                    {
                        "title": "Responsive Flexbox, CSS Grid & Media Queries",
                        "duration_mins": 24,
                        "content_md": (
                            "## Choosing Between Flexbox and CSS Grid\n\n"
                            "- **Flexbox (`display: flex`):** Best for **1-dimensional** rows or columns (navbars, button groups, card footers).\n"
                            "- **CSS Grid (`display: grid`):** Best for **2-dimensional** page layouts and responsive card grids.\n\n"
                            "```css\n"
                            ".card-grid {\n"
                            "    display: grid;\n"
                            "    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));\n"
                            "    gap: 1.5rem;\n"
                            "}\n"
                            "```\n\n"
                            "That single rule automatically adapts from 3 columns on desktop to 1 column on mobile phones without writing fragile width percentages.\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Build a 2-column sidebar + content layout with CSS Grid that collapses cleanly into 1 column below `900px`."
                        ),
                    },
                ],
            },
            {
                "title": "Module 2: Modern JavaScript & Browser APIs",
                "lessons": [
                    {
                        "title": "DOM Manipulation, Events & Fetch API (Async/Await)",
                        "duration_mins": 24,
                        "content_md": (
                            "## Interacting with the Browser Without Frameworks\n\n"
                            "Every frontend framework compiles down to DOM manipulation. Mastering `querySelector`, `addEventListener`, and `fetch` makes you effective in any stack.\n\n"
                            "```javascript\n"
                            "async function loadCourses() {\n"
                            "    const res = await fetch('/api/courses');\n"
                            "    if (!res.ok) throw new Error('Failed to fetch courses');\n"
                            "    const courses = await res.json();\n"
                            "    console.log(courses);\n"
                            "}\n"
                            "```\n\n"
                            "### Always Check `res.ok`\n\n"
                            "Unlike Axios, native `fetch()` only rejects on network failures—not HTTP `404` or `500` responses. Always check `if (!res.ok)` before calling `res.json()`.\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Fetch `/api/courses` from the browser console and render each course title into a `<ul>` element."
                        ),
                    },
                    {
                        "title": "JavaScript Closures, Promises & Event Loop Explained",
                        "duration_mins": 25,
                        "content_md": (
                            "## The Most Tested JavaScript Interview Trio\n\n"
                            "1. **Closure:** A function remembers variables from its outer lexical scope even after the outer function has finished returning.\n"
                            "2. **Promise:** Represents an eventual completion (`fulfilled`) or failure (`rejected`) of an asynchronous operation.\n"
                            "3. **Event Loop:** JavaScript executes synchronous code on a single Call Stack, then drains **Microtasks** (`.then`, `await`) before picking the next **Macrotask** (`setTimeout`).\n\n"
                            "```javascript\n"
                            "console.log('1');\n"
                            "setTimeout(() => console.log('2'), 0);\n"
                            "Promise.resolve().then(() => console.log('3'));\n"
                            "console.log('4');\n"
                            "// Output order: 1, 4, 3, 2\n"
                            "```\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Trace the output order above and explain why `'3'` prints before `'2'`."
                        ),
                    },
                ],
            },
        ],
    },
    {
        "title": "AI Agents, RAG & LLM Engineering with Python",
        "slug": "ai-agents-rag-engineering",
        "subtitle": "Build production RAG pipelines, vector search, and tool-calling AI agents with Gemini & FastAPI.",
        "description": (
            "Go past basic prompt wrappers. Learn how modern AI engineering teams build grounded "
            "Retrieval-Augmented Generation systems, index embeddings in PostgreSQL, and orchestrate reliable tool-calling agents."
        ),
        "category": "AI & Agents",
        "level": "Intermediate",
        "modules": [
            {
                "title": "Module 1: Embeddings, RAG & Agent Workflows",
                "lessons": [
                    {
                        "title": "Embeddings, Vector Search & PostgreSQL pgvector",
                        "duration_mins": 24,
                        "content_md": (
                            "## Why Keyword Search Falls Short for AI Apps\n\n"
                            "Traditional `LIKE '%query%'` SQL search only matches exact words. If a user asks about *'database speed'*, keyword search misses a note titled *'B-Tree Indexing Guide'*. "
                            "**Embeddings** solve this by mapping sentences into dense numeric vectors where semantically similar ideas sit close together.\n\n"
                            "### How Vector Similarity Works\n\n"
                            "- **Chunking:** Split long documents into 300–500 token chunks with small overlap so context isn't cut in half.\n"
                            "- **Embedding Generation:** Pass each chunk through an embedding model (such as `text-embedding-004`).\n"
                            "- **Cosine Similarity Search:** Compare the user's question vector against stored chunk vectors in PostgreSQL (`pgvector`) using the `<=>` cosine distance operator.\n\n"
                            "```sql\n"
                            "SELECT title, content\n"
                            "FROM document_chunks\n"
                            "ORDER BY embedding <=> :query_vector\n"
                            "LIMIT 5;\n"
                            "```\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Take a 1,500-word study guide and write a Python helper that splits it into overlapping 400-character chunks cleanly on paragraph boundaries."
                        ),
                    },
                    {
                        "title": "Building a Retrieval-Augmented Generation (RAG) Pipeline",
                        "duration_mins": 26,
                        "content_md": (
                            "## Architecture of a Reliable RAG System\n\n"
                            "RAG grounds an LLM in your own private or up-to-date data without paying to fine-tune model weights:\n\n"
                            "1. **Retrieve:** Convert the user's question to a vector and fetch the top-k matching chunks from your database.\n"
                            "2. **Augment:** Inject those verified chunks into a strict system prompt.\n"
                            "3. **Generate:** Ask the LLM to answer *only* using the supplied context and cite sources.\n\n"
                            "### Grounding Prompt Pattern\n\n"
                            "```python\n"
                            "prompt = f'''Answer using ONLY the verified context below.\n"
                            "If the answer is not in the context, reply: \"Not covered in provided notes.\"\n\n"
                            "Context:\n{retrieved_chunks}\n\nQuestion: {user_question}'''\n"
                            "```\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Build a FastAPI `/api/ask` endpoint accepting a question, injecting 3 hard-coded study snippets, and enforcing `temperature=0.1`."
                        ),
                    },
                    {
                        "title": "Tool-Calling AI Agents & Structured Outputs",
                        "duration_mins": 28,
                        "content_md": (
                            "## Moving From Chatbots to Autonomous AI Agents\n\n"
                            "An **AI Agent** does more than generate text—it chooses external Python functions (tools), inspects real results, and validates outputs against strict schemas.\n\n"
                            "### 3 Guardrails for Production Agents\n\n"
                            "- **Structured JSON Schemas (Pydantic):** Force the model to return typed JSON so your backend never crashes on markdown prose.\n"
                            "- **Bounded Iteration Loops:** Cap agent tool loops (for example `max_steps = 5`) to prevent infinite API billing loops.\n"
                            "- **Human Approval for Side Effects:** Never let an autonomous agent delete rows or send external emails without explicit confirmation.\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Define a Pydantic model `StudySummary(topic: str, key_points: list[str], difficulty: str)` and validate an LLM JSON response against it."
                        ),
                    },
                ],
            },
        ],
    },
    {
        "title": "System Design (HLD & LLD) Foundations",
        "slug": "system-design-foundations",
        "subtitle": "Learn caching, rate limiting, load balancing, database scaling, and clean LLD patterns.",
        "description": (
            "Essential High-Level and Low-Level Design concepts tested by product companies and backend teams. "
            "Understand how real web systems handle traffic spikes, protect APIs, and stay maintainable."
        ),
        "category": "System Design",
        "level": "Intermediate",
        "modules": [
            {
                "title": "Module 1: Scalability & Clean Architecture",
                "lessons": [
                    {
                        "title": "Caching Strategies (Redis), CDNs & Rate Limiting",
                        "duration_mins": 25,
                        "content_md": (
                            "## Why Caching Is Your Highest-ROI Optimization\n\n"
                            "Reading a course catalog from PostgreSQL takes milliseconds; reading from in-memory **Redis** takes sub-millisecond time and removes repeated load from your primary database.\n\n"
                            "### Cache-Aside Pattern (Most Common)\n\n"
                            "1. Check Redis for `course:{slug}`.\n"
                            "2. On **Cache Hit**, return immediately.\n"
                            "3. On **Cache Miss**, query PostgreSQL, store in Redis with a TTL (e.g., `EX 300`), and return.\n"
                            "4. Invalidate or update the key whenever an admin edits the course.\n\n"
                            "### Protecting APIs with Rate Limiting\n\n"
                            "Use a **Token Bucket** or **Sliding Window** counter per IP/user ID so scrapers or brute-force login attempts receive HTTP `429 Too Many Requests`.\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Design a Redis key structure and TTL strategy for rate-limiting `/login` to 5 attempts per minute per IP."
                        ),
                    },
                    {
                        "title": "Load Balancing, Database Indexing & Read Replicas",
                        "duration_mins": 25,
                        "content_md": (
                            "## Scaling Both Compute and Data Tiers\n\n"
                            "Adding a second FastAPI server behind a **Load Balancer** (Round Robin or Least Connections) works smoothly only if your app tier is **stateless**—meaning session state lives in signed JWT cookies or Redis rather than server RAM.\n\n"
                            "### Read Replicas for Read-Heavy Platforms\n\n"
                            "Educational platforms often see 95% reads (students reading lessons) and 5% writes (progress updates, enrollments). "
                            "Direct writes to the **Primary PostgreSQL** node and distribute read queries across **Read Replicas**, accepting tiny replication lag for catalog pages.\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Draw an architecture diagram showing Browser &rarr; CDN &rarr; Load Balancer &rarr; 2 FastAPI Workers &rarr; Primary + Read Replica PostgreSQL."
                        ),
                    },
                    {
                        "title": "Low-Level Design (LLD) & Clean Design Patterns",
                        "duration_mins": 24,
                        "content_md": (
                            "## What Interviewers Look for in LLD Rounds\n\n"
                            "LLD tests whether you can turn messy requirements (like designing a Parking Lot, URL Shortener, or Learning Portal) into clean, extensible classes.\n\n"
                            "### Patterns You Will Actually Use\n\n"
                            "- **Strategy Pattern:** Swap payment or notification providers (`RazorpayStrategy`, `StripeStrategy`) behind one clean interface without giant `if/elif` chains.\n"
                            "- **Factory Pattern:** Instantiate the right database or AI connector based on environment configuration.\n"
                            "- **Repository / Dependency Separation:** Keep HTTP routing separate from business rules and ORM models.\n\n"
                            "### Actionable Practice Task\n\n"
                            "- Design classes and interfaces in Java or Python for a `NotificationService` supporting Email and In-App alerts cleanly."
                        ),
                    },
                ],
            },
        ],
    },
    {
        "title": "100 Days of Placement Quant, Reasoning, Verbal & DI",
        "slug": "100-days-aptitude-quant-reasoning-verbal",
        "subtitle": "One visual, super-simple lesson every day covering Quant, Logical Reasoning, Verbal Ability, and Data Interpretation.",
        "description": (
            "Designed so clearly that even a complete beginner or a 10-year-old child can understand every shortcut. "
            "Follow Days 01 to 100 step by step with visual memory charts, zero-jargon explanations, and 10 daily practice questions."
        ),
        "category": "Aptitude & Placements",
        "level": "Beginner",
        "modules": [
            {
                "title": "Pillar 1: Quantitative Aptitude (Percentages & Speed Hacks)",
                "lessons": [
                    {
                        "title": "Day 01: Percentages — Fraction-to-% Mental Table (1/2 to 1/20)",
                        "duration_mins": 15,
                        "content_md": (
                            "![Day 01 — Percentages: Fraction-to-% Mental Table (1/2 to 1/20)](/static/img/daily/day01.webp)\n\n"
                            "## What Is a Percentage? (Explain Like I'm 10 Years Old)\n\n"
                            "Imagine you have **1 giant chocolate bar** made of **100 tiny equal squares**.\n\n"
                            "- **\"Per-cent\"** literally means **\"out of 100\"** (`cent` = 100, like 100 paise in 1 rupee or 100 years in a century).\n"
                            "- If you eat **50 squares out of 100**, you ate **50%** — which is just **half (`1/2`)** of the chocolate!\n"
                            "- If you share that same 100-square chocolate equally among **4 friends**, each friend gets `100 ÷ 4 = 25` squares — so **`1/4 = 25%`**!\n\n"
                            "### The Secret Shortcut: Stop Multiplying Ugly Decimals!\n\n"
                            "When an exam asks: **\"What is 12.5% of 640?\"**\n\n"
                            "- **The Slow Way (Hard & Error-Prone):** Multiply `0.125 × 640` on paper. You waste 45 seconds and might make a decimal mistake.\n"
                            "- **The Mental Way (1 Second!):** Remember **`12.5% = 1/8`**. Instead of multiplying, simply **divide by 8**: `640 ÷ 8 = 80`! Done in 1 second.\n\n"
                            "## The 4 Golden Memory Tricks\n\n"
                            "1. **The Core Rule:** For any fraction `1/n`, its percentage is simply **`(100 ÷ n)%`**.\n"
                            "2. **The Halving Chain (Learn 1, Get 4 Free!):** Start with `1/2 = 50%`. Cut in half repeatedly: `1/4 = 25%` -> `1/8 = 12.5%` -> `1/16 = 6.25%`.\n"
                            "3. **The 9 & 11 Mirror Trick:** Notice how `9` and `11` swap places! `1/9 ≈ 11.11%` and `1/11 ≈ 9.09%`.\n"
                            "4. **The 5 & 20 Mirror Trick:** `1/5 = 20%` and `1/20 = 5%`.\n\n"
                            "## Complete Fraction-to-% Table (1/2 to 1/20)\n\n"
                            "| Fraction | Exact % | Quick Decimal | Simple Story |\n"
                            "|---|---|---|---|\n"
                            "| `1/2` | `50%` | `50%` | Split 100 into 2 equal parts |\n"
                            "| `1/3` | `33 1/3%` | `33.33%` | Split 100 among 3 friends |\n"
                            "| `1/4` | `25%` | `25%` | Quarter of a pizza (4 slices) |\n"
                            "| `1/5` | `20%` | `20%` | 5 equal pieces of 100 |\n"
                            "| `1/6` | `16 2/3%` | `16.67%` | Half of `1/3` (`33.33 ÷ 2`) |\n"
                            "| `1/7` | `14 2/7%` | `14.29%` | Divide by 7 (`7 × 14 = 98`, 2 left) |\n"
                            "| `1/8` | `12.5%` | `12.5%` | Half of `1/4` (`25 ÷ 2`) |\n"
                            "| `1/9` | `11 1/9%` | `11.11%` | Mirror of 11! |\n"
                            "| `1/10` | `10%` | `10%` | Easy: drop one zero! |\n"
                            "| `1/11` | `9 1/11%` | `9.09%` | Mirror of 9! |\n"
                            "| `1/12` | `8 1/3%` | `8.33%` | Half of `1/6` |\n"
                            "| `1/13` | `7 9/13%` | `7.69%` | `13 × 7 = 91`, 9 left over |\n"
                            "| `1/14` | `7 1/7%` | `7.14%` | Half of `1/7` |\n"
                            "| `1/15` | `6 2/3%` | `6.67%` | `100 ÷ 15 = 6` remainder `10/15 = 2/3` |\n"
                            "| `1/16` | `6.25%` | `6.25%` | Half of `1/8` (`12.5 ÷ 2`) |\n"
                            "| `1/17` | `5 15/17%` | `5.88%` | `17 × 5 = 85`, 15 left |\n"
                            "| `1/18` | `5 5/9%` | `5.56%` | Half of `1/9` |\n"
                            "| `1/19` | `5 5/19%` | `5.26%` | `19 × 5 = 95`, 5 left |\n"
                            "| `1/20` | `5%` | `5%` | Mirror of `1/5 = 20%` |\n\n"
                            "### Common Mistake Warning\n\n"
                            "Never round `16 2/3%` down to `16%`! For example, in `16 2/3% of 240`, rounding to `0.16 × 240` gives **38.4 (wrong)**. Using the exact fraction **`1/6`** gives `240 ÷ 6 = 40` (**exact & faster!**).\n\n"
                            "### Answer to Today's Instagram Visual Question\n\n"
                            "**Question from the chart:** *What is `14 2/7%` of `350`?*\n\n"
                            ":::details Click to check the 1-second solution\n"
                            "**Answer: `50`**\n\n"
                            "Step 1: From our table, `14 2/7%` is just **`1/7`**.\n\n"
                            "Step 2: Divide `350` into 7 equal parts: `350 ÷ 7 = 50`!\n"
                            ":::\n\n"
                            "## 10 Practice Questions (Beginner to Placement Level)\n\n"
                            "Try solving each one mentally first without a calculator, then click to reveal the simple step-by-step explanation!\n\n"
                            "### Question 1 (Warmup — Chocolate Bar)\n"
                            "You have **80 chocolates** and give away **50%** of them. How many chocolates did you give away?\n\n"
                            "A) 20   B) 30   C) 40   D) 50\n\n"
                            ":::details Show Answer & Simple Explanation (Q1)\n"
                            "**Correct Answer: C) 40**\n\n"
                            "- `50%` means half (`1/2`).\n"
                            "- Cut 80 into 2 equal halves: `80 ÷ 2 = 40` chocolates.\n"
                            ":::\n\n"
                            "### Question 2 (Warmup — Sharing Coins)\n"
                            "Find **25% of 120** gold coins.\n\n"
                            "A) 25   B) 30   C) 35   D) 40\n\n"
                            ":::details Show Answer & Simple Explanation (Q2)\n"
                            "**Correct Answer: B) 30**\n\n"
                            "- `25%` is one quarter (`1/4`).\n"
                            "- Divide `120` equally into 4 parts: `120 ÷ 4 = 30` coins.\n"
                            ":::\n\n"
                            "### Question 3 (Halving Chain)\n"
                            "Find **12.5% of 160**.\n\n"
                            "A) 16   B) 20   C) 24   D) 32\n\n"
                            ":::details Show Answer & Simple Explanation (Q3)\n"
                            "**Correct Answer: B) 20**\n\n"
                            "- Remember the Halving Chain: `1/2 (50%)` -> `1/4 (25%)` -> **`1/8 (12.5%)`**.\n"
                            "- So `12.5%` means divide by `8`: `160 ÷ 8 = 20`.\n"
                            ":::\n\n"
                            "### Question 4 (The 9 & 11 Mirror)\n"
                            "What is **11 1/9% of 180** marbles?\n\n"
                            "A) 18   B) 20   C) 22   D) 25\n\n"
                            ":::details Show Answer & Simple Explanation (Q4)\n"
                            "**Correct Answer: B) 20**\n\n"
                            "- Notice the number `11`? By the 9 & 11 Mirror rule, `11 1/9% = 1/9`.\n"
                            "- Divide `180 ÷ 9 = 20` marbles.\n"
                            ":::\n\n"
                            "### Question 5 (Mirror Reverse)\n"
                            "A school has **330 students**, and **9 1/11%** of them won art prizes. How many students won prizes?\n\n"
                            "A) 27   B) 30   C) 33   D) 36\n\n"
                            ":::details Show Answer & Simple Explanation (Q5)\n"
                            "**Correct Answer: B) 30**\n\n"
                            "- Notice the number `9`? By the 9 & 11 Mirror rule, `9 1/11% = 1/11`.\n"
                            "- Divide `330 ÷ 11 = 30` students.\n"
                            ":::\n\n"
                            "### Question 6 (Avoid the Rounding Trap!)\n"
                            "Find the exact value of **16 2/3% of 300** apples.\n\n"
                            "A) 48   B) 50   C) 52   D) 60\n\n"
                            ":::details Show Answer & Simple Explanation (Q6)\n"
                            "**Correct Answer: B) 50**\n\n"
                            "- Do NOT round `16 2/3%` to `16%` (that gives 48, which is wrong!).\n"
                            "- Exact fraction: `16 2/3% = 1/6`. Divide `300 ÷ 6 = 50` apples.\n"
                            ":::\n\n"
                            "### Question 7 (Bookstore Discount)\n"
                            "A storybook costs **₹450**. A shop offers **33 1/3% off**. How much money do you save?\n\n"
                            "A) ₹100   B) ₹133   C) ₹150   D) ₹200\n\n"
                            ":::details Show Answer & Simple Explanation (Q7)\n"
                            "**Correct Answer: C) ₹150**\n\n"
                            "- `33 1/3%` is **`1/3`** (split into 3 equal parts).\n"
                            "- `450 ÷ 3 = ₹150` saved!\n"
                            ":::\n\n"
                            "### Question 8 (End of the Halving Chain)\n"
                            "Find **6.25% of 320**.\n\n"
                            "A) 16   B) 20   C) 24   D) 32\n\n"
                            ":::details Show Answer & Simple Explanation (Q8)\n"
                            "**Correct Answer: B) 20**\n\n"
                            "- `6.25%` is half of `12.5%`, so `1/8 ÷ 2 = 1/16`.\n"
                            "- Divide `320 ÷ 16 = 20`.\n"
                            ":::\n\n"
                            "### Question 9 (Placement Combo Speed Test)\n"
                            "Calculate: **(8 1/3% of 480) + (20% of 300)**.\n\n"
                            "A) 85   B) 90   C) 100   D) 110\n\n"
                            ":::details Show Answer & Simple Explanation (Q9)\n"
                            "**Correct Answer: C) 100**\n\n"
                            "- Part 1: `8 1/3% = 1/12`, so `480 ÷ 12 = 40`.\n"
                            "- Part 2: `20% = 1/5`, so `300 ÷ 5 = 60`.\n"
                            "- Add both parts: `40 + 60 = 100`.\n"
                            ":::\n\n"
                            "### Question 10 (Smart Multiple — Placement Level)\n"
                            "Find **37.5% of 240** in your head without multiplying decimals!\n\n"
                            "A) 75   B) 80   C) 90   D) 105\n\n"
                            ":::details Show Answer & Simple Explanation (Q10)\n"
                            "**Correct Answer: C) 90**\n\n"
                            "- Look closely: `37.5% = 3 × 12.5%`! Since `12.5% = 1/8`, **`37.5% = 3/8`**.\n"
                            "- Step 1 (find 1 part out of 8): `240 ÷ 8 = 30`.\n"
                            "- Step 2 (take 3 such parts): `3 × 30 = 90`!\n"
                            ":::\n\n"
                            "## Your 5-Minute Daily Drill\n\n"
                            "- Close this page and write `1/2` through `1/20` on blank paper in under 90 seconds.\n"
                            "- Tomorrow in **Day 02**, we will use this exact table to solve Percentage Increase, Decrease, and Successive Discount traps in 3 seconds."
                        ),
                    },
                ],
            },
        ],
    },
]
