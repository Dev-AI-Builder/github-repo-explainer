"""
GitHub Repo Explainer

A simple web application that explains any public GitHub repository
by fetching its metadata and README via the GitHub REST API.
"""

import os
import re
import requests
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

GITHUB_API = "https://api.github.com"


def parse_github_url(url):
    """Extract owner and repo name from a GitHub URL."""
    url = url.strip().rstrip("/")
    # Accept forms like:
    # https://github.com/owner/repo
    # https://github.com/owner/repo/
    # owner/repo
    patterns = [
        r"^github\.com/([^/]+)/([^/]+?)(?:\.git)?/?$",
        r"^https?://github\.com/([^/]+)/([^/]+?)(?:\.git)?/?$",
        r"^([^/]+)/([^/]+?)$",
    ]
    for pattern in patterns:
        m = re.match(pattern, url)
        if m:
            return m.group(1), m.group(2)
    return None, None


def fetch_repo_info(owner, repo):
    """Fetch repository metadata and README from the GitHub API."""
    headers = {"Accept": "application/vnd.github+json"}
    repo_url = f"{GITHUB_API}/repos/{owner}/{repo}"
    readme_url = f"{repo_url}/readme"

    repo_resp = requests.get(repo_url, headers=headers, timeout=20)
    if repo_resp.status_code == 404:
        return None, "Repository not found or is private."
    if repo_resp.status_code != 200:
        return None, f"GitHub API error: {repo_resp.status_code}"

    data = repo_resp.json()

    readme_resp = requests.get(readme_url, headers=headers, timeout=20)
    readme_content = ""
    if readme_resp.status_code == 200:
        readme_data = readme_resp.json()
        import base64
        readme_content = base64.b64decode(readme_data.get("content", "")).decode("utf-8", errors="replace")

    return {
        "full_name": data.get("full_name"),
        "description": data.get("description") or "No description provided.",
        "html_url": data.get("html_url"),
        "stars": data.get("stargazers_count", 0),
        "forks": data.get("forks_count", 0),
        "language": data.get("language") or "Not specified",
        "topics": data.get("topics", []),
        "open_issues": data.get("open_issues_count", 0),
        "license": (data.get("license") or {}).get("spdx_id") or "No license",
        "created_at": data.get("created_at"),
        "updated_at": data.get("updated_at"),
        "readme": readme_content,
    }, None


def explain_repo(info):
    """Produce a human-friendly explanation of the repository."""
    parts = []

    parts.append(f"**{info['full_name']}** is a {info['language']} repository.")
    parts.append(f"> {info['description']}")

    if info["topics"]:
        parts.append(f"\n**Topics:** {', '.join(info['topics'])}")

    parts.append(f"\n**Stats:** {info['stars']} ⭐ stars · {info['forks']} 🍴 forks · {info['open_issues']} open issues")
    parts.append(f"**License:** {info['license']}")

    if info.get("readme"):
        # Summarize README: take first meaningful heading + first paragraph
        readme = info["readme"]
        lines = [l.strip() for l in readme.splitlines() if l.strip()]
        summary = []
        in_code = False
        for line in lines:
            if line.startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            if line.startswith("#"):
                summary.append(line)
                break
        # Grab first non-heading paragraph
        for line in lines:
            if line.startswith("#") or line.startswith("!["):
                continue
            if len(line) > 20:
                summary.append(line)
                break

        if summary:
            parts.append("\n**From the README:**")
            parts.append("\n".join(summary[:3]))

    parts.append(f"\nView the repository: {info['html_url']}")
    return "\n".join(parts)


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/explain", methods=["POST"])
def explain():
    data = request.get_json(silent=True) or {}
    url = data.get("repo_url", "")

    owner, repo = parse_github_url(url)
    if not owner or not repo:
        return jsonify({"error": "Please enter a valid GitHub repository URL (e.g. https://github.com/owner/repo)."}), 400

    info, err = fetch_repo_info(owner, repo)
    if err:
        return jsonify({"error": err}), 404

    explanation = explain_repo(info)
    return jsonify({"explanation": explanation, "repo": info})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
