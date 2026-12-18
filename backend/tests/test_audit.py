from app.models import BusinessCreate
from app.store import BUSINESSES, add_business
from app.agents.audit_agent import build_suggestions

def test_detects_changed_phone():
    BUSINESSES.clear()
    business = add_business(BusinessCreate(name="Demo Cafe", phone="111"))
    suggestions = build_suggestions(business, {"phone": "222"})
    assert len(suggestions) == 1
    assert suggestions[0].field_name == "phone"
    assert suggestions[0].proposed_value == "222"
