import csv
from collections import defaultdict
from pathlib import Path


def summarize_sales(csv_path: Path) -> dict:
    """Read a sales CSV file and compute summary metrics.

    Rows with missing or non-numeric units_sold / unit_price are skipped
    and counted in `skipped_rows` so dirty client data does not crash the app.
    """
    total_revenue = 0.0
    total_units = 0
    valid_rows = 0
    skipped_rows = 0
    revenue_by_product: dict[str, float] = defaultdict(float)

    with csv_path.open(mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                units = int(row["units_sold"])
                price = float(row["unit_price"])
            except (TypeError, ValueError, KeyError):
                skipped_rows += 1
                continue

            revenue = units * price
            total_revenue += revenue
            total_units += units
            valid_rows += 1
            product = (row.get("product") or "Unknown").strip()
            revenue_by_product[product] += revenue

    top_product = (
        max(revenue_by_product, key=revenue_by_product.get)
        if revenue_by_product
        else None
    )

    # TODO (TICKET-2): Add `revenue_by_region` breakdown to the returned dict.
    return {
        "valid_rows": valid_rows,
        "skipped_rows": skipped_rows,
        "total_units": total_units,
        "total_revenue": round(total_revenue, 2),
        "top_product": top_product,
    }
