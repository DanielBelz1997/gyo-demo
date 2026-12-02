from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.invoices import router as invoices_router
from app.routes.teams import router as teams_router

app = FastAPI(title="Gyo demo: invoices")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(invoices_router, prefix="/api")
app.include_router(teams_router, prefix="/api")
