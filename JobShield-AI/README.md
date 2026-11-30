# JobShield AI – Voice-First Job Scam Protection Assistant

A small prototype for students, fresh graduates, and first-time job seekers in India.
It checks pasted job-offer text for common warning signs and can optionally attempt
local OCR on uploaded screenshots.

## Current prototype scope

- English and Telugu interface labels and safety guidance.
- Job-offer text analysis with transparent, rule-based warning phrases.
- LOW / MEDIUM / HIGH heuristic result.
- Optional screenshot upload and OCR when Tesseract is installed.
- No paid API key is required to launch the app.
- Device/browser keyboard dictation can be used to enter voice input into the text box.

**Important limitation:** this is not a verified fraud detector. A LOW result does not
mean an offer is genuine, and a HIGH result is not legal proof of fraud. Always verify
the company and recruiter through independently found official channels.

## Run locally

Python 3.11 is recommended.

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Open the local address printed by Streamlit, usually http://localhost:8501.

## Run with Docker

Install Docker Desktop, then run from this project directory:

```bash
docker compose up --build
```

Open http://localhost:8501. Stop with Ctrl+C, or run `docker compose down`.

## Optional screenshot OCR

Install the Tesseract OCR system application as well as the Python packages in
`requirements.txt`. If OCR is unavailable, paste the screenshot text into the app.

## Tests

```bash
python -m unittest discover -s tests -v
```

## GitHub safety

- Do not commit `.env`, passwords, access tokens, or API keys.
- `.gitignore` excludes common secret and temporary files.
- `.env.example` contains placeholders only.
- Keep the repository private while collaborating if required; make it public for
  submission if the event instructions require a public repository.

## Suggested team workflow

1. One teammate creates the repository and adds collaborators.
2. Each teammate works on a separate module or branch.
3. Pull the latest changes before editing.
4. Run the tests and app before merging.
5. Keep a record of who wrote each part of the code.
