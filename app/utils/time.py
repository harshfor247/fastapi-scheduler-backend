from datetime import datetime, timezone

def utc_now() -> datetime:
    """Return the current UTC time with timezone awareness."""
    return datetime.now(timezone.utc)
