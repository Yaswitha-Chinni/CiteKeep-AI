from pydantic import BaseModel, Field
from typing import Any
from uuid import UUID

class BusinessCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    address: str | None = None
    phone: str | None = None
    website: str | None = None
    category: str | None = None
    description: str | None = None

class Business(BusinessCreate):
    id: UUID

class AuditRequest(BaseModel):
    source_type: str = "manual"
    source_label: str | None = None
    extracted_data: dict[str, Any]

class Suggestion(BaseModel):
    id: UUID
    business_id: UUID
    field_name: str
    current_value: str | None
    proposed_value: str
    reason: str
    status: str = "pending"

class ApprovalRequest(BaseModel):
    decision: str = Field(pattern="^(approved|rejected)$")
