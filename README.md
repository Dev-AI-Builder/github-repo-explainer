# GitHub Repo Explainer

A small web app that explains any public GitHub repository from its link.

Paste a repository URL (e.g. `https://github.com/owner/repo`) and the app fetches its metadata and README via the GitHub REST API, then produces a plain-English summary of what the repository does.

## Features

- Accepts any public GitHub repo URL
- Fetches repo name, description, stars, forks, language, license, and topics
- Reads the repository README for context
- Generates a human-readable explanation
- Clean, responsive dark-theme UI

## Run locally

```bash
# Clone the repo
git clone <your-repo-url>
cd github-repo-explainer

# Create a virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

Then open `http://localhost:5000` in your browser.

## Deployment

This is a standard Flask app. You can deploy it to:

- [Render](https://render.com)
- [Railway](https://railway.app)
- [Fly.io](https://fly.io)
- [PythonAnywhere](https://www.pythonanywhere.com)
- Any platform that supports Python/WSGI

Set the `PORT` environment variable if your platform requires it.

## Example

Input: `https://github.com/public-apis/public-apis`

Output:
> **public-apis/public-apis** is a Python repository.
> > A collective list of free APIs
>
> **Topics:** apis, public-apis, free-apis
>
> **Stats:** 250,000 ⭐ stars · 30,000 🍴 forks · 400 open issues
> **License:** MIT
>
> **From the README:**
> # Public APIs
> A collective list of free APIs for use in software and web development.
>
> View the repository: https://github.com/public-apis/public-apis

## License

MIT