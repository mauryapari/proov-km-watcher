# fleet_utils.py
# Helpers for Vossberg Mobility fleet reporting. Modernized 2026.
# Dead code removed: is_due, parse_service_date, chunk_list, format_percent, mean.

KM_PER_MILE: float = 1.60934


def km_to_miles(km: float) -> float:
    """Convert kilometres to miles. Used by the nightly UK partner report."""
    return km / KM_PER_MILE


def format_number(value: float) -> str:
    """Format a float to one decimal place."""
    return f"{value:.1f}"
