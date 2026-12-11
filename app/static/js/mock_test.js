document.addEventListener("DOMContentLoaded", () => {
    const setupEl = document.getElementById("mt-setup");
    const runningEl = document.getElementById("mt-running");
    const resultsEl = document.getElementById("mt-results");
    if (!setupEl || !runningEl || !resultsEl) return;

    const startBtn = document.getElementById("mt-start-btn");
    const submitBtn = document.getElementById("mt-submit-btn");
    const prevBtn = document.getElementById("mt-prev-btn");
    const clearBtn = document.getElementById("mt-clear-btn");
    const nextBtn = document.getElementById("mt-next-btn");
    const retryBtn = document.getElementById("mt-retry-btn");
    const shareBtn = document.getElementById("mt-share-btn");

    const timerEl = document.getElementById("mt-timer");
    const counterEl = document.getElementById("mt-q-counter");
    const answeredEl = document.getElementById("mt-answered-count");
    const paletteEl = document.getElementById("mt-palette");
    const badgeEl = document.getElementById("mt-q-badge");
    const qTextEl = document.getElementById("mt-q-text");
    const qTopicEl = document.getElementById("mt-q-topic");
    const optionsEl = document.getElementById("mt-options");

    let questions = [];
    let answers = [];
    let currentIdx = 0;
    let totalSeconds = 600;
    let remainingSeconds = 600;
    let timerId = null;
    let lastShareSummary = "";

    // Highlight active mode radio card
    document.querySelectorAll("input[name='mt-mode']").forEach((radio) => {
        radio.addEventListener("change", () => {
            document.querySelectorAll(".mt-mode-card").forEach((c) => c.classList.remove("active"));
            if (radio.closest(".mt-mode-card")) {
                radio.closest(".mt-mode-card").classList.add("active");
            }
        });
    });

    const formatClock = (secs) => {
        const m = Math.floor(secs / 60);
        const s = secs % 60;
        return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
    };

    const updateTimerUI = () => {
        timerEl.textContent = formatClock(remainingSeconds);
        timerEl.classList.remove("is-warn", "is-danger");
        if (remainingSeconds <= 30) {
            timerEl.classList.add("is-danger");
        } else if (remainingSeconds <= 120) {
            timerEl.classList.add("is-warn");
        }
    };

    const renderPalette = () => {
        paletteEl.replaceChildren();
        let answeredCount = 0;
        questions.forEach((_, idx) => {
            if (answers[idx]) answeredCount += 1;
            const dot = document.createElement("button");
            dot.type = "button";
            dot.className = "mt-dot";
            if (idx === currentIdx) dot.classList.add("is-current");
            if (answers[idx]) dot.classList.add("is-answered");
            dot.textContent = String(idx + 1);
            dot.addEventListener("click", () => {
                currentIdx = idx;
                renderQuestion();
            });
            paletteEl.appendChild(dot);
        });
        answeredEl.textContent = `${answeredCount} / ${questions.length} answered`;
    };

    const renderQuestion = () => {
        const q = questions[currentIdx];
        if (!q) return;

        counterEl.textContent = `Question ${currentIdx + 1} of ${questions.length}`;
        badgeEl.textContent = `Q${currentIdx + 1}`;
        qTextEl.textContent = q.question;
        qTopicEl.textContent = `${q.topic} · ${q.source_title}`;

        optionsEl.replaceChildren();
        ["A", "B", "C", "D"].forEach((letter) => {
            const btn = document.createElement("button");
            btn.type = "button";
            btn.className = "mcq-btn";
            if (answers[currentIdx] === letter) {
                btn.classList.add("is-selected");
            }

            const letterSpan = document.createElement("span");
            letterSpan.className = "mcq-letter";
            letterSpan.textContent = letter;

            const labelSpan = document.createElement("span");
            labelSpan.textContent = q.options[letter] || "";

            btn.appendChild(letterSpan);
            btn.appendChild(labelSpan);
            btn.addEventListener("click", () => {
                answers[currentIdx] = letter;
                renderQuestion();
            });
            optionsEl.appendChild(btn);
        });

        prevBtn.disabled = currentIdx === 0;
        nextBtn.textContent = currentIdx === questions.length - 1 ? "Review & Finish →" : "Next Question →";
        renderPalette();
    };

    const finishTest = () => {
        if (timerId) {
            clearInterval(timerId);
            timerId = null;
        }

        const timeUsed = Math.max(1, totalSeconds - remainingSeconds);
        const mins = Math.floor(timeUsed / 60);
        const secs = timeUsed % 60;
        const timeStr = `${mins}m ${String(secs).padStart(2, "0")}s`;

        let correctCount = 0;
        const topicMap = {};
        questions.forEach((q, idx) => {
            const t = q.topic || "General";
            if (!topicMap[t]) topicMap[t] = { total: 0, right: 0 };
            topicMap[t].total += 1;
            if (answers[idx] === q.correct) {
                correctCount += 1;
                topicMap[t].right += 1;
            }
        });

        const total = questions.length;
        const pct = total > 0 ? Math.round((correctCount / total) * 100) : 0;

        let verdict = "Keep Practicing";
        let verdictSub = "Review the missed questions below and try another random set.";
        if (pct >= 80) {
            verdict = "Placement Ready!";
            verdictSub = "Sharp speed and accuracy across topics. Challenge your friends below.";
        } else if (pct >= 60) {
            verdict = "Solid Foundation";
            verdictSub = "Good pace! Check the explanations on wrong options to push past 80%.";
        }

        document.getElementById("mt-verdict-title").textContent = verdict;
        document.getElementById("mt-verdict-sub").textContent = verdictSub;
        document.getElementById("mt-score-badge").textContent = `${correctCount} / ${total}`;
        document.getElementById("mt-res-score").textContent = `${correctCount}/${total}`;
        document.getElementById("mt-res-acc").textContent = `${pct}%`;
        document.getElementById("mt-res-time").textContent = timeStr;

        const breakdownEl = document.getElementById("mt-topic-breakdown");
        breakdownEl.replaceChildren();
        Object.entries(topicMap).forEach(([topicName, stat]) => {
            const pill = document.createElement("span");
            pill.className = stat.right === stat.total ? "tag tag-green" : "tag";
            pill.textContent = `${topicName}: ${stat.right}/${stat.total}`;
            breakdownEl.appendChild(pill);
        });

        lastShareSummary = `I scored ${correctCount}/${total} (${pct}%) in ${timeStr} on the VitoniyaEdu 10-Min Placement Speed Test! Beat my score: https://vitoniya.com/mock-test`;

        const reviewList = document.getElementById("mt-review-list");
        reviewList.replaceChildren();
        questions.forEach((q, idx) => {
            const picked = answers[idx];
            const isCorrect = picked === q.correct;

            const card = document.createElement("div");
            card.className = "mcq-widget";

            const head = document.createElement("div");
            head.className = "mcq-card-head";
            const badge = document.createElement("span");
            badge.className = "q-badge";
            badge.style.background = isCorrect ? "var(--forest)" : "var(--danger)";
            badge.textContent = `Q${idx + 1}`;
            const prompt = document.createElement("div");
            prompt.className = "mcq-question-text";
            prompt.textContent = q.question;
            const topicPill = document.createElement("span");
            topicPill.className = "q-topic-pill";
            topicPill.textContent = q.topic;
            head.append(badge, prompt, topicPill);
            card.appendChild(head);

            const statusLine = document.createElement("div");
            statusLine.className = `mcq-feedback ${isCorrect ? "ok" : "bad"}`;
            if (isCorrect) {
                statusLine.textContent = `Correct (${q.correct}: ${q.options[q.correct]})`;
            } else if (picked) {
                statusLine.textContent = `You picked ${picked} (${q.options[picked]}) · Correct: ${q.correct} (${q.options[q.correct]})`;
            } else {
                statusLine.textContent = `Skipped · Correct Answer: ${q.correct} (${q.options[q.correct]})`;
            }
            card.appendChild(statusLine);

            if (picked && !isCorrect && window.VitoniyaQuiz) {
                const aiBox = document.createElement("div");
                aiBox.className = "mcq-ai-box";
                window.VitoniyaQuiz.renderExplainTrigger(aiBox, q, picked);
                card.appendChild(aiBox);
            }

            const expNote = document.createElement("div");
            expNote.style.marginTop = "0.75rem";
            expNote.style.fontSize = "0.88rem";
            expNote.className = "muted";
            expNote.textContent = q.explanation;

            const sourceLink = document.createElement("a");
            sourceLink.href = q.source_url;
            sourceLink.className = "link-reveal";
            sourceLink.style.display = "inline-block";
            sourceLink.style.marginTop = "0.5rem";
            sourceLink.style.fontSize = "0.84rem";
            sourceLink.style.color = "var(--forest)";
            sourceLink.textContent = `Study ${q.source_title} →`;

            card.appendChild(expNote);
            card.appendChild(sourceLink);
            reviewList.appendChild(card);
        });

        runningEl.style.display = "none";
        resultsEl.style.display = "block";
        window.scrollTo({ top: 0, behavior: "smooth" });
    };

    const startTest = async () => {
        const selectedMode = (document.querySelector("input[name='mt-mode']:checked") || {}).value || "mixed";
        startBtn.disabled = true;
        startBtn.textContent = "Loading 15 questions...";
        try {
            const res = await fetch(`/api/mock-test/questions?mode=${encodeURIComponent(selectedMode)}&count=15`);
            if (!res.ok) throw new Error("Failed to load test");
            const data = await res.json();
            questions = data.questions || [];
            if (questions.length === 0) throw new Error("Empty question pool");

            answers = new Array(questions.length).fill(null);
            currentIdx = 0;
            remainingSeconds = totalSeconds;
            updateTimerUI();

            setupEl.style.display = "none";
            resultsEl.style.display = "none";
            runningEl.style.display = "block";
            renderQuestion();

            if (timerId) clearInterval(timerId);
            timerId = setInterval(() => {
                remainingSeconds -= 1;
                updateTimerUI();
                if (remainingSeconds <= 0) {
                    finishTest();
                }
            }, 1000);
        } catch {
            startBtn.textContent = "Retry Loading Speed Test →";
        } finally {
            startBtn.disabled = false;
            if (runningEl.style.display === "none") {
                startBtn.textContent = "Start 10-Minute Speed Test →";
            }
        }
    };

    startBtn.addEventListener("click", startTest);
    prevBtn.addEventListener("click", () => {
        if (currentIdx > 0) {
            currentIdx -= 1;
            renderQuestion();
        }
    });
    clearBtn.addEventListener("click", () => {
        answers[currentIdx] = null;
        renderQuestion();
    });
    nextBtn.addEventListener("click", () => {
        if (currentIdx < questions.length - 1) {
            currentIdx += 1;
            renderQuestion();
        } else {
            finishTest();
        }
    });
    submitBtn.addEventListener("click", finishTest);
    retryBtn.addEventListener("click", () => {
        resultsEl.style.display = "none";
        setupEl.style.display = "block";
        startBtn.textContent = "Start 10-Minute Speed Test →";
    });
    shareBtn.addEventListener("click", async () => {
        try {
            await navigator.clipboard.writeText(lastShareSummary);
            shareBtn.textContent = "Copied Challenge Link!";
            setTimeout(() => {
                shareBtn.textContent = "Copy Challenge Score";
            }, 2200);
        } catch {
            window.prompt("Copy and share your challenge score:", lastShareSummary);
        }
    });
});
