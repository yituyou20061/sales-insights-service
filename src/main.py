from pathlib import Path

from fastapi import FastAPI, HTTPException

from src.analyzer import summarize_sales

app = FastAPI(
    title="Sales Insights Service",
    description="Sample Data & AI consulting starter service for Docker + CI/CD + GCP.",
    version="0.1.0",
)

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "sample_sales.csv"


@app.get("/health")
def health_check() -> dict[str, str]:
    """Liveness check used by Docker and GCP Cloud Run."""
    return {"status": "ok"}


@app.get("/summary")
def get_sales_summary() -> dict:
    """Return summary metrics computed from the sample sales CSV."""
    if not DATA_FILE.exists():
        raise HTTPException(status_code=404, detail="Sales data file not found")
    return summarize_sales(DATA_FILE)
