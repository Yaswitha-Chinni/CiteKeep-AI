# CiteKeep AI

**Your business data. Your history. Your smarter listings.**

CiteKeep AI is a memory-driven local business data quality and SEO assistant. It extracts business details, audits NAP consistency (Name, Address, Phone), compares records with verified history, and proposes changes for human approval.

## Core novelty

A feedback-driven business memory loop:
1. Extract business details from an uploaded record.
2. Compare them with the structured source of truth and historical context.
3. Explain inconsistencies and suggest corrections.
4. Require a human to approve or reject changes.
5. Retain approved facts and corrections in Hindsight so later audits can recall them.

## Architecture

- `frontend/`: Next.js dashboard starter.
- `backend/`: FastAPI API and agent services.
- `database/schema.sql`: Supabase/PostgreSQL schema.
- Supabase/PostgreSQL is the structured source of truth.
- Hindsight is contextual memory, not a replacement for the database.
- LLM integration is isolated behind a service interface.

## Quick start

### 1. Backend (Python 3.11+ recommended)

```powershell
cd backend
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```

API docs: http://127.0.0.1:8000/docs

### 2. Frontend

```powershell
cd frontend
npm install
Copy-Item .env.local.example .env.local
npm run dev
```

Open http://localhost:3000.

### 3. Database

Run `database/schema.sql` in the Supabase SQL Editor.

### 4. Hindsight

The Hindsight adapter is deliberately isolated in `backend/app/memory/`. Add the current Hindsight Cloud SDK/API configuration there using the official documentation: https://docs.hindsight.ai/cloud/

Do not claim that memory is active until the adapter is configured and a retain/recall round-trip test passes.

## MVP workflow

- Create a business record.
- Submit a record snapshot (manual JSON in this starter).
- Compare submitted fields with verified business data.
- Review suggested changes.
- Approve or reject suggestions.
- On approval, update PostgreSQL and retain the approved fact in Hindsight.

## API endpoints

- `GET /health`
- `GET /api/businesses`
- `POST /api/businesses`
- `GET /api/businesses/{business_id}`
- `POST /api/businesses/{business_id}/audit`
- `POST /api/approvals/{suggestion_id}`

## Safety and data handling

- Never publish to third-party directories automatically in the MVP.
- Require explicit approval before changing verified business data.
- Use synthetic business records in demos.
- Keep API keys in environment variables; never commit `.env`.
- If URL ingestion is added, block private, loopback, link-local and internal network destinations to prevent SSRF.
- Add authentication and tenant-level authorization before using real customer data.

## Current implementation status

This repository is a runnable starter scaffold. The in-memory repository is for local development only. Replace it with Supabase persistence and configure the Hindsight adapter before presenting the full learning loop as implemented.
