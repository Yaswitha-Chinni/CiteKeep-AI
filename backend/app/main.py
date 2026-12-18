from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import businesses, approvals
from app.settings import settings

app = FastAPI(title="CiteKeep AI API", version="0.1.0")

origins = [x.strip() for x in settings.cors_origins.split(",") if x.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins or ["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(businesses.router, prefix="/api")
app.include_router(approvals.router, prefix="/api")

@app.get("/health")
def health():
    return {"status": "ok", "service": "citekeep-api"}
