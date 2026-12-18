from fastapi import APIRouter, HTTPException
from app.models import BusinessCreate, AuditRequest
from app.store import BUSINESSES, SUGGESTIONS, RECORDS, add_business, list_businesses
from app.agents.audit_agent import build_suggestions
from app.memory.hindsight import HindsightMemory

router = APIRouter(tags=["businesses"])
memory = HindsightMemory()

@router.get("/businesses")
def get_businesses():
    return list_businesses()

@router.post("/businesses")
def create_business(payload: BusinessCreate):
    return add_business(payload)

@router.get("/businesses/{business_id}")
def get_business(business_id: str):
    item = BUSINESSES.get(business_id)
    if not item:
        raise HTTPException(404, "Business not found")
    return item

@router.post("/businesses/{business_id}/audit")
async def audit_business(business_id: str, payload: AuditRequest):
    business = BUSINESSES.get(business_id)
    if not business:
        raise HTTPException(404, "Business not found")

    RECORDS.append({
        "business_id": business_id,
        "source_type": payload.source_type,
        "source_label": payload.source_label,
        "extracted_data": payload.extracted_data,
    })

    bank_id = f"business_{business_id}"
    recalled = await memory.recall(bank_id, "verified business details and previous corrections")
    suggestions = build_suggestions(business, payload.extracted_data)
    for suggestion in suggestions:
        SUGGESTIONS[str(suggestion.id)] = suggestion

    return {
        "business_id": business_id,
        "memory": recalled,
        "suggestions": suggestions,
        "note": "Suggestions require human approval; no business data was changed."
    }
