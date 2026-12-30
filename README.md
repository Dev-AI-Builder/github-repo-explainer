# GitHub Repo Explainer

**Live site:** https://dev-ai-builder.github.io/github-repo-explainer/

A simple web tool that explains any public GitHub repository — what it does, how it works, and key details — just by pasting its link.

---

## What it does

Paste a public GitHub repository URL (for example `https://github.com/owner/repo`), and the app generates a plain-English summary covering:

- **What the repo is** — name, description, and primary programming language
- **Key stats** — stars, forks, open issues, license, and topics
- **README summary** — the first heading and first paragraph from the repository's README
- **Direct link** — a button to open the original repository on GitHub

---

## How it works

The site runs entirely in your browser (client-side). No backend server or API key is needed.

1. **You enter a repo URL** — supports `github.com/owner/repo`, `https://github.com/owner/repo`, or `owner/repo`
2. **The app parses the URL** to extract the `owner` and `repo` name
3. **It calls the GitHub REST API directly from the browser:**
   - `GET /repos/{owner}/{repo}` — repository metadata (description, language, stars, forks, license, topics, etc.)
   - `GET /repos/{owner}/{repo}/readme` — the repository's README file
4. **It generates an explanation** combining the metadata with the first heading and first meaningful paragraph from the README
5. **The result is displayed** on the page with stats badges and a link to the original repo

---

## How to use

1. Open the live site: **https://dev-ai-builder.github.io/github-repo-explainer/**
2. Paste a public GitHub repository URL into the input box
3. Click **Explain Repository**
4. Read the generated summary and click **View on GitHub →** to visit the original repo

---

## Features

- ✅ Works with any public GitHub repository
- ✅ No signup, API key, or backend required
- ✅ Runs entirely in the browser via the GitHub REST API
- ✅ Dark theme, mobile-friendly UI
- ✅ Displays stars, forks, language, license, topics, and open issues
- ✅ Includes README excerpt for context

---

## Tech stack

- **HTML5** — structure
- **CSS3** — styling (dark theme, responsive)
- **Vanilla JavaScript** — URL parsing, GitHub API calls, explanation generation
- **GitHub Pages** — free static hosting

---

## Repository structure

```
github-repo-explainer/
├── index.html        # Single-file static site (HTML + CSS + JS)
├── README.md         # This file
├── app.py            # Optional Flask backend version (reference)
├── requirements.txt  # Python dependencies for the Flask version
├── .gitignore        # Git ignore rules
├── static/
│   ├── style.css     # (from Flask version)
│   └── script.js     # (from Flask version)
└── templates/
    └── index.html    # (from Flask version)
```

The live GitHub Pages site uses only the root `index.html`. The `app.py`, `static/`, and `templates/` folders are kept as a reference if you want to run a Python/Flask backend version locally.

---

## Run locally (Flask version)

If you prefer to run the Python/Flask backend version instead of the static site:

```bash
git clone https://github.com/Dev-AI-Builder/github-repo-explainer.git
cd github-repo-explainer
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open `http://localhost:5000`.

---

## License

MIT