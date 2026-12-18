\"\"\"Local in-memory store for the starter. Replace with Supabase repository.

This intentionally makes the demo runnable without credentials. Data resets on restart.
\"\"\"
from uuid import uuid4
from app.models import Business, Suggestion

BUSINESSES: dict[str, Business] = {}
SUGGESTIONS: dict[str, Suggestion] = {}
RECORDS: list[dict] = []
MEMORY_EVENTS: list[dict] = []

def add_business(payload):
    item = Business(id=uuid4(), **payload.model_dump())
    BUSINESSES[str(item.id)] = item
    return item

def list_businesses():
    return list(BUSINESSES.values())
