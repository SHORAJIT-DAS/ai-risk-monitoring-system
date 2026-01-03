from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from App.routes.events import router as events_router
from App.routes.alerts import router as alerts_router
from App.routes.dashboard import router as dashboard_router
from App.routes.ingest import router as ingest_router

app = FastAPI(title="AI Risk Management System")

# CORS (Frontend → Backend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(events_router, prefix="/api")
app.include_router(alerts_router, prefix="/api")
app.include_router(dashboard_router, prefix="/api")
app.include_router(ingest_router, prefix="/api")


@app.get("/")
def root():
    return {"status": "Backend running"}
