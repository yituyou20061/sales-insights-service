from pathlib import Path

from fastapi.testclient import TestClient

from src.analyzer import summarize_sales
from src.main import app

client = TestClient(app)


def test_summarize_sales_valid_and_dirty_rows(tmp_path: Path) -> None:
    """Verify valid rows are summed and malformed rows are skipped safely."""
    sample_csv = tmp_path / "sales.csv"
    sample_csv.write_text(
        "date,region,product,units_sold,unit_price\n"
        "2026-10-01,APAC,Widget A,2,10.00\n"
        "2026-10-02,EMEA,Widget B,3,20.00\n"
        "2026-10-03,AMER,Widget A,,10.00\n",
        encoding="utf-8",
    )

    result = summarize_sales(sample_csv)

    assert result["valid_rows"] == 2
    assert result["skipped_rows"] == 1
    assert result["total_units"] == 5
    assert result["total_revenue"] == 80.0
    assert result["top_product"] == "Widget B"
    assert result["revenue_by_region"] == {"APAC": 20.0, "EMEA": 60.0}


def test_health_endpoint() -> None:
    """Verify the /health endpoint returns HTTP 200 and status ok."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_summary_endpoint() -> None:
    """Verify /summary reads the sample CSV and returns expected metrics."""
    response = client.get("/summary")
    assert response.status_code == 200
    payload = response.json()
    assert payload["valid_rows"] == 7
    assert payload["skipped_rows"] == 1
    assert payload["total_units"] == 57
