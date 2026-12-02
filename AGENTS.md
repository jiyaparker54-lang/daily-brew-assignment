# AGENTS.md

## Project structure

- `part-a/`: Daily Brew product-page HTML, CSS, JavaScript, and product JSON.
- `baseline.py`: baseline Brew Buddy evaluation that sends the full knowledge base.
- `improved.py`: retrieval-based Brew Buddy evaluation that sends up to three relevant entries.
- `kb/`: Daily Brew knowledge-base text files.
- `eval/`: evaluation question set.
- `results_baseline.json`: most recent baseline run.
- `results_improved.json`: most recent improved run.
- `AI_NOTES.md`: real implementation decisions and AI mistakes found during the assignment.
- `ai-logs/`: place exported or copied AI session transcripts here when available.

## Run Part A

Part A does not require Python packages. From VS Code, open `part-a/index.html`
and use the Live Server extension. If another local server is available, serve
the `part-a/` folder and open it at the local URL.

## Run Part B

Create a virtual environment and install the two required packages:

```bash
python -m venv .venv
.venv\Scripts\python -m pip install google-genai python-dotenv
```

Create a local `.env` file with:

```text
GEMINI_API_KEY=your-key-here
```

Do not place a real key in source files or Markdown. Run each script from the
project folder:

```bash
.venv\Scripts\python baseline.py
.venv\Scripts\python improved.py
```

## Project conventions

- Keep relative paths so scripts and product assets work from the project folder.
- Use the 15 questions in `eval/questions.txt` for Part B evaluation.
- Reuse `kb/` for knowledge; do not add unsupported facts.
- Keep API keys in `.env`, which must remain excluded from Git.
- Do not commit virtual environments, caches, result backups, or secret files.
- Review output JSON after reruns and verify it has 15 questions in the expected order.
