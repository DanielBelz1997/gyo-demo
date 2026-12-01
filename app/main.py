from fastapi import FastAPI

from app.routes.export import router as export_router
from app.routes.invoices import router as invoices_router

app = FastAPI(title="Gyo demo: invoices")
app.include_router(export_router, prefix="/api")
app.include_router(invoices_router, prefix="/api")
