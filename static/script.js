const form = document.getElementById("repo-form");
const input = document.getElementById("repo-url");
const btn = document.getElementById("submit-btn");
const result = document.getElementById("result");
const error = document.getElementById("error");
const repoName = document.getElementById("repo-name");
const repoLink = document.getElementById("repo-link");
const explanation = document.getElementById("explanation");
const repoMeta = document.getElementById("repo-meta");

form.addEventListener("submit", async (e) => {
    e.preventDefault();

    // Reset UI
    result.classList.add("hidden");
    error.classList.add("hidden");
    error.textContent = "";
    btn.disabled = true;
    btn.textContent = "Fetching...";

    try {
        const res = await fetch("/explain", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ repo_url: input.value.trim() }),
        });

        const data = await res.json();

        if (!res.ok) {
            error.textContent = data.error || "Something went wrong.";
            error.classList.remove("hidden");
            return;
        }

        repoName.textContent = data.repo.full_name;
        repoLink.href = data.repo.html_url;
        explanation.textContent = data.explanation;

        const meta = [
            { label: "Stars", value: data.repo.stars, emoji: "⭐" },
            { label: "Forks", value: data.repo.forks, emoji: "🍴" },
            { label: "Language", value: data.repo.language, emoji: "💬" },
            { label: "License", value: data.repo.license, emoji: "📄" },
            { label: "Open Issues", value: data.repo.open_issues, emoji: "🐛" },
        ];

        repoMeta.innerHTML = meta
            .map(m => `<span>${m.emoji} ${m.label}: ${m.value}</span>`)
            .join("");

        result.classList.remove("hidden");
    } catch (err) {
        error.textContent = "Network error. Please try again.";
        error.classList.remove("hidden");
    } finally {
        btn.disabled = false;
        btn.textContent = "Explain Repository";
    }
});

// Allow pressing Enter in the input to submit
input.addEventListener("keypress", (e) => {
    if (e.key === "Enter") {
        e.preventDefault();
        form.requestSubmit();
    }
});