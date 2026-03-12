from fastapi import FastAPI
from app.routes import resume_routes, opportunity_routes
from app.reminder_scheduler import start_scheduler
from app.database import (
    users_collection,
    opportunities_collection,
    matches_collection,
    reminders_collection,
    ensure_indexes,
)

app = FastAPI(
    title="Opportunity Intelligence API",
    description="Backend for parsing internship/job messages and matching eligibility",
    version="1.0",
)


@app.on_event("startup")
def _startup_event():
    ensure_indexes()
    start_scheduler()


app.include_router(resume_routes.router)
app.include_router(opportunity_routes.router)


@app.get("/")
def home():
    return {"status": "Backend running"}


@app.get("/system_status")
def system_status():
    return {
        "users": users_collection.count_documents({}),
        "opportunities": opportunities_collection.count_documents({}),
        "matches": matches_collection.count_documents({}),
        "reminders": reminders_collection.count_documents({}),
    }
