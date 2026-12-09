document.addEventListener("DOMContentLoaded", () => {
    // Theme toggle (Light paper / Dark botanical comfort)
    const themeBtn = document.getElementById("theme-toggle");
    const savedTheme = localStorage.getItem("vitoniya_theme");
    if (savedTheme === "dark") {
        document.documentElement.setAttribute("data-theme", "dark");
    }
    if (themeBtn) {
        themeBtn.addEventListener("click", () => {
            const isDark = document.documentElement.getAttribute("data-theme") === "dark";
            if (isDark) {
                document.documentElement.removeAttribute("data-theme");
                localStorage.setItem("vitoniya_theme", "light");
            } else {
                document.documentElement.setAttribute("data-theme", "dark");
                localStorage.setItem("vitoniya_theme", "dark");
            }
        });
    }

    // Mobile navbar toggle
    const toggleBtn = document.getElementById("mobile-menu-toggle");
    const navLinks = document.getElementById("primary-nav");
    if (toggleBtn && navLinks) {
        toggleBtn.addEventListener("click", () => {
            const isOpen = navLinks.classList.toggle("open");
            toggleBtn.setAttribute("aria-expanded", String(isOpen));
        });
    }

    // Mobile lesson syllabus toggle
    const syllabusBtn = document.getElementById("mobile-syllabus-toggle");
    const syllabusAside = document.getElementById("lesson-sidebar");
    if (syllabusBtn && syllabusAside) {
        syllabusBtn.addEventListener("click", () => {
            const isOpen = syllabusAside.classList.toggle("open");
            syllabusBtn.textContent = isOpen ? "Hide syllabus" : "Show course syllabus";
        });
    }

    // Password visibility toggles
    document.querySelectorAll("[data-password-toggle]").forEach((btn) => {
        btn.addEventListener("click", () => {
            const inputId = btn.getAttribute("data-password-toggle");
            const input = document.getElementById(inputId);
            if (!input) return;
            const showing = input.type === "text";
            input.type = showing ? "password" : "text";
            btn.textContent = showing ? "Show" : "Hide";
        });
    });

    // Submit loading state
    document.querySelectorAll("form[data-loading-text]").forEach((form) => {
        form.addEventListener("submit", () => {
            const submitBtn = form.querySelector("button[type='submit']");
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.textContent = form.getAttribute("data-loading-text");
            }
        });
    });

    // Confirmation prompt for sensitive admin actions
    document.querySelectorAll("[data-confirm]").forEach((el) => {
        el.addEventListener("submit", (e) => {
            const msg = el.getAttribute("data-confirm");
            if (msg && !window.confirm(msg)) {
                e.preventDefault();
            }
        });
    });

    // Reading scroll progress bar on lesson pages
    const readBar = document.getElementById("read-progress-bar");
    if (readBar) {
        window.addEventListener("scroll", () => {
            const scrollTop = window.scrollY;
            const docHeight = document.documentElement.scrollHeight - window.innerHeight;
            const pct = docHeight > 0 ? Math.min(100, Math.round((scrollTop / docHeight) * 100)) : 0;
            readBar.style.width = `${pct}%`;
        }, { passive: true });
    }

    // Interactive MCQ widgets + live score tracker
    const widgets = document.querySelectorAll("[data-mcq]");
    const scoreBanner = document.getElementById("quiz-score-bar");
    const scorePill = document.getElementById("quiz-score-pill");
    if (widgets.length > 0 && scoreBanner && scorePill) {
        scoreBanner.style.display = "flex";
        scorePill.textContent = `0 / ${widgets.length} Correct`;

        const updateScore = () => {
            const solved = document.querySelectorAll("[data-mcq][data-solved='true']").length;
            scorePill.textContent = `${solved} / ${widgets.length} Correct`;
        };

        widgets.forEach((widget) => {
            const optionsBox = widget.querySelector(".mcq-options");
            const feedback = widget.querySelector(".mcq-feedback");
            const details = widget.querySelector("details");
            const correct = optionsBox ? optionsBox.getAttribute("data-correct") : "";

            widget.querySelectorAll(".mcq-btn").forEach((btn) => {
                btn.addEventListener("click", () => {
                    const choice = btn.getAttribute("data-choice");
                    widget.querySelectorAll(".mcq-btn").forEach((b) => {
                        b.classList.remove("is-wrong");
                    });

                    if (choice === correct) {
                        btn.classList.add("is-correct");
                        widget.setAttribute("data-solved", "true");
                        if (feedback) {
                            feedback.className = "mcq-feedback ok";
                            feedback.textContent = "Spot on! Check the quick steps below.";
                        }
                        if (details) details.open = true;
                        widget.querySelectorAll(".mcq-btn").forEach((b) => {
                            b.disabled = true;
                        });
                    } else {
                        btn.classList.add("is-wrong");
                        if (feedback) {
                            feedback.className = "mcq-feedback bad";
                            feedback.textContent = "Not quite — try another option or open the explanation.";
                        }
                    }
                    updateScore();
                });
            });
        });
    }

    // Full-screen zoom lightbox for lesson visual sheets
    const zoomImages = document.querySelectorAll("[data-zoomable]");
    if (zoomImages.length > 0) {
        const lightbox = document.createElement("div");
        lightbox.className = "img-lightbox";
        lightbox.setAttribute("role", "dialog");
        lightbox.setAttribute("aria-label", "Zoomed lesson visual");
        const modalImg = document.createElement("img");
        lightbox.appendChild(modalImg);
        document.body.appendChild(lightbox);

        zoomImages.forEach((img) => {
            img.addEventListener("click", () => {
                modalImg.src = img.src;
                modalImg.alt = img.alt;
                lightbox.classList.add("open");
            });
        });

        lightbox.addEventListener("click", () => lightbox.classList.remove("open"));
        document.addEventListener("keydown", (e) => {
            if (e.key === "Escape") lightbox.classList.remove("open");
        });
    }
});
