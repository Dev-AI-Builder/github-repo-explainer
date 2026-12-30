# GitHub Repo Explainer

**Live site:** https://dev-ai-builder.github.io/github-repo-explainer/  
**Source:** https://github.com/Dev-AI-Builder/github-repo-explainer

---

## 📌 What is this repository?

**GitHub Repo Explainer** is a free, open-source web tool that explains **any public GitHub repository** in plain English. You paste a GitHub repository link, and the tool tells you:

- What the repository does
- What programming language it uses
- Who owns it and how popular it is (stars, forks, issues)
- What license it is under
- What topics/tags it belongs to
- A summary from its README file

It is designed for developers, students, recruiters, and anyone who wants to quickly understand a GitHub project without digging through files and documentation manually.

---

## 🎯 What does this repo do?

This repository contains the code for a web application that:

1. **Accepts a GitHub repository URL** from the user (for example `https://github.com/public-apis/public-apis`)
2. **Calls the GitHub REST API** directly from the browser to fetch:
   - Repository name, description, and homepage
   - Primary programming language
   - Star count, fork count, open issue count
   - License information
   - Topics/tags
   - README content
3. **Generates a human-readable explanation** combining the metadata with the README's first heading and first paragraph
4. **Displays the result** on the page with stats badges and a direct link to the original repository

In short: **paste a repo link → get an instant plain-English summary of what that repo is and what it does.**

---

## 🔧 How it works (step by step)

### Step 1: User enters a URL
The user types a GitHub repository URL into the input box. Supported formats include:
- `https://github.com/owner/repo`
- `github.com/owner/repo`
- `owner/repo`

### Step 2: The app parses the URL
JavaScript extracts the `owner` and `repo` name from the URL using pattern matching.

### Step 3: Calls the GitHub REST API
The browser makes two direct requests to GitHub's public REST API (no API key required):

| Endpoint | Purpose |
|----------|---------|
| `GET /repos/{owner}/{repo}` | Repository metadata: description, language, stars, forks, license, topics, created/updated dates |
| `GET /repos/{owner}/{repo}/readme` | The repository's README file (base64-encoded, decoded in-browser) |

### Step 4: Generates the explanation
The app formats the fetched data into a structured summary:
- Repository name as a heading
- Description as a quote
- Topics (if any)
- Stats: stars, forks, open issues, license
- README excerpt: first heading + first meaningful paragraph
- Link to view the original repository on GitHub

### Step 5: Renders the result
The explanation is displayed in a clean card with:
- Repo name and "View on GitHub" link
- Explanation text (markdown-style rendering)
- Metadata badges (Stars, Forks, Language, License, Open Issues)

---

## 🖼️ Example

**Input:**
```
https://github.com/public-apis/public-apis
```

**Output:**
> **public-apis/public-apis** is a Python repository.
> > A collective list of free APIs
>
> **Topics:** api, apis, dataset, development, free, list, lists, open-source, public, public-api, public-apis, resources, software
>
> **Stats:** 507,253 ⭐ stars · 58,038 🍴 forks · MIT license · 0 open issues
>
> **From the README:**
> # Public APIs
> A collective list of free APIs for use in software and web development.
>
> View the repository: https://github.com/public-apis/public-apis

---

## 🛠️ Tech stack

| Layer | Technology |
|-------|------------|
| Frontend | HTML5, CSS3, Vanilla JavaScript (no frameworks) |
| API | GitHub REST API (v3), called directly from the browser |
| Hosting | GitHub Pages (static site, free) |
| Styling | Custom CSS with dark theme, responsive layout |
| Icons | Emoji (⭐ 🍴 💬 📄 🐛) |

**No backend server, no database, no API key, no user authentication.**

---

## 🚀 How to use

### Option 1: Use the live site (recommended)
1. Open: **https://dev-ai-builder.github.io/github-repo-explainer/**
2. Paste any public GitHub repository URL
3. Click **Explain Repository**
4. Read the generated summary
5. Click **View on GitHub →** to visit the original repo

### Option 2: Run locally (Flask/Python version)
This repository also includes an optional Flask backend version (`app.py`) if you want to run it locally:

```bash
# Clone the repository
git clone https://github.com/Dev-AI-Builder/github-repo-explainer.git
cd github-repo-explainer

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

Then open `http://localhost:5000` in your browser.

---

## 📁 Repository structure

```
github-repo-explainer/
├── index.html          # Main static site (HTML + CSS + JavaScript)
├── README.md           # This documentation file
├── app.py              # Optional Flask backend (reference version)
├── requirements.txt    # Python dependencies for Flask version
├── .gitignore          # Git ignore rules
├── static/
│   ├── style.css       # Stylesheet (Flask version reference)
│   └── script.js       # Client-side JavaScript (Flask version reference)
└── templates/
    └── index.html      # HTML template (Flask version reference)
```

The live GitHub Pages site uses only the root `index.html`. The `app.py`, `static/`, and `templates/` folders are kept as a reference if you want to run a Python/Flask backend version locally instead of the static site.

---

## 🌟 Features

- ✅ **Explains any public GitHub repo** — just paste the URL
- ✅ **No signup or API key required** — uses GitHub's public API
- ✅ **Runs entirely in your browser** — no backend server
- ✅ **Displays key metadata** — stars, forks, language, license, topics, open issues
- ✅ **README excerpt** — shows the first heading and first paragraph from the repo's README
- ✅ **Dark theme** — easy on the eyes
- ✅ **Mobile-friendly** — works on phones and tablets
- ✅ **Free to use** — hosted on GitHub Pages

---

## ⚠️ Limitations

- Only works with **public** repositories (private repos require authentication)
- GitHub's unauthenticated API is rate-limited to **60 requests per hour per IP address**
- Large READMEs are truncated to the first heading and first paragraph for readability
- Does not analyze source code — it only reads repository metadata and README

---

## 📜 License

This project is licensed under the **MIT License**. See the repository for details.

---

## 🙋‍♂️ About the author

Built by **Dev-AI-Builder**.  
Feel free to fork, modify, and deploy your own version.
