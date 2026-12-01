"""A small usage-report service used to demonstrate CI automation."""

from dataclasses import dataclass


@dataclass(frozen=True)
class UsageRecord:
    customer_id: str
    requests: int
    storage_mb: float


def summarise_usage(records: list[UsageRecord]) -> dict[str, int | float]:
    """Return total requests, total storage, and number of customers."""
    if not records:
        return {"customers": 0, "total_requests": 0, "total_storage_mb": 0.0}

    if any(record.requests < 0 or record.storage_mb < 0 for record in records):
        raise ValueError("Usage values cannot be negative.")

    return {
        "customers": len({record.customer_id for record in records}),
        "total_requests": sum(record.requests for record in records),
        "total_storage_mb": round(sum(record.storage_mb for record in records), 2),
    }


def customer_report(records: list[UsageRecord], customer_id: str) -> dict[str, int | float | str]:
    """Create a report for one customer without exposing other customers' data."""
    selected = [record for record in records if record.customer_id == customer_id]
    summary = summarise_usage(selected)
    return {
        "customer_id": customer_id,
        "requests": summary["total_requests"],
        "storage_mb": summary["total_storage_mb"],
    }
