from typing import Optional

def top_item(rows: list[dict]) -> Optional[dict]:
    if not rows:
        return None

    return max(
        rows,
        key=lambda row: float(row["quantity"]) * float(row["price"])
    )
