from datetime import date
import re
from dateutil import parser

def normalize_date(value: str | None):
    if not value:
        return None

    try:
        # If full date already
        return parser.parse(value).date()
    except Exception:
        pass

    # Handle "January 2026"
    match = re.match(r"([A-Za-z]+)\s+(\d{4})", value)
    if match:
        month, year = match.groups()
        return parser.parse(f"{month} 1 {year}").date()

    return None
