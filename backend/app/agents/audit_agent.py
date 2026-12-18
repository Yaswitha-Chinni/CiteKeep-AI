from app.models import Suggestion
from uuid import uuid4

TRACKED_FIELDS = ("name", "address", "phone", "website", "category", "description")

def build_suggestions(business, extracted_data: dict):
    \"\"\"Deterministic baseline audit; replace/enrich reasoning with an LLM later.\"\"\"
    suggestions = []
    for field in TRACKED_FIELDS:
        proposed = extracted_data.get(field)
        current = getattr(business, field)
        if proposed is not None and str(proposed).strip() and proposed != current:
            suggestions.append(Suggestion(
                id=uuid4(),
                business_id=business.id,
                field_name=field,
                current_value=current,
                proposed_value=str(proposed),
                reason=(
                    "The newly submitted record differs from the currently verified "
                    f"{field}. Review the source before approving this change."
                ),
            ))
    return suggestions
