from datetime import datetime, timezone
from typing import Optional

def get_current_timestamp() -> datetime:
    """Get current UTC timestamp"""
    return datetime.now(timezone.utc)

def format_response(data: dict, message: str = "Success") -> dict:
    """Format standard API response"""
    return {
        "message": message,
        "data": data,
        "timestamp": get_current_timestamp().isoformat()
    }

def validate_email(email: str) -> bool:
    """Basic email validation"""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None
