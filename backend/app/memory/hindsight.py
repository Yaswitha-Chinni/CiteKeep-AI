\"\"\"Hindsight integration boundary.

Implement these methods with the current official Hindsight Cloud API/SDK.
Keep Hindsight calls here so agent logic does not depend on SDK details.

Suggested memory-bank strategy:
- directory_rules: shared, non-customer-specific SEO/category conventions.
- business_<business_id>: isolated facts, approved corrections and audit history.

Do not store unverified suggestions as verified facts. Retain only approved changes.
\"\"\"
from app.settings import settings

class HindsightMemory:
    def __init__(self):
        self.configured = bool(settings.hindsight_api_key and settings.hindsight_base_url)

    async def retain(self, bank_id: str, content: str, metadata: dict | None = None):
        if not self.configured:
            return {"stored": False, "mode": "memory_not_configured"}
        raise NotImplementedError(
            "Connect the official Hindsight Cloud retain operation here. "
            "See https://docs.hindsight.ai/cloud/"
        )

    async def recall(self, bank_id: str, query: str):
        if not self.configured:
            return {"memories": [], "mode": "memory_not_configured"}
        raise NotImplementedError(
            "Connect the official Hindsight Cloud recall operation here. "
            "See https://docs.hindsight.ai/cloud/recall/"
        )
