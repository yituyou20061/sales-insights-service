# Sales Insights Service (Consulting Starter Project)

A small, realistic Data & AI starter project designed to teach **VS Code + Python + Git + pytest + Docker + CI/CD + GCP** using an Agile sprint workflow.

## Project Structure

```text
sales-insights-service/
├── .github/workflows/ci.yml   # GitHub Actions CI pipeline (lint, test, docker build)
├── data/sample_sales.csv      # Sample CSV with one intentionally dirty/missing row
├── docs/SPRINT_BOARD.md       # Agile sprint tickets to work through step by step
├── src/
│   ├── analyzer.py            # Core Python data processing logic
│   └── main.py                # FastAPI web service (/health and /summary)
├── tests/test_analyzer.py     # Automated pytest unit & API tests
├── Dockerfile                 # Container recipe configured for GCP Cloud Run (port 8080)
└── requirements.txt           # Python package dependencies
```

## Quick Start (Local Development)

1. **Create & activate a virtual environment** (PowerShell):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. **Run automated checks:**
   ```powershell
   ruff check .
   pytest -v
   ```
3. **Run the API locally:**
   ```powershell
   uvicorn src.main:app --reload
   ```
   Open your browser to `http://127.0.0.1:8000/summary` or interactive docs at `http://127.0.0.1:8000/docs`.

## Next Steps

Open [docs/SPRINT_BOARD.md](docs/SPRINT_BOARD.md) and work through **TICKET-1** to **TICKET-5** in order.
