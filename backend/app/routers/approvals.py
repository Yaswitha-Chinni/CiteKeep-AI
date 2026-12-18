from fastapi import APIRouter, HTTPException
from app.models import ApprovalRequest
from app.store import BUSINESSES, SUGGESTIONS, MEMORY_EVENTS
from app.memory.hindsight import HindsightMemory

router = APIRouter(tags=["approvals"])
memory = HindsightMemory()

@router.post("/approvals/{suggestion_id}")
async def review_suggestion(suggestion_id: str, payload: ApprovalRequest):
    suggestion = SUGGESTIONS.get(suggestion_id)
    if not suggestion:
        raise HTTPException(404, "Suggestion not found")

    suggestion.status = payload.decision
    if payload.decision == "approved":
        business = BUSINESSES[str(suggestion.business_id)]
        setattr(business, suggestion.field_name, suggestion.proposed_value)
        content = (
            f"Owner-approved business fact: {suggestion.field_name} = "
            f"{suggestion.proposed_value}. Previous value: {suggestion.current_value}."
        )
        result = await memory.retain(
            f"business_{suggestion.business_id}",
            content,
            {"type": "owner_approved_correction", "field": suggestion.field_name}
        )
        MEMORY_EVENTS.append({
            "business_id": str(suggestion.business_id),
            "summary": content,
            "memory_result": result,
        })
    return {"suggestion": suggestion, "business_updated": payload.decision == "approved"}
