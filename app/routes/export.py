from fastapi import APIRouter

from app.routes.invoices import INVOICES
from app.schemas import Invoice

router = APIRouter(prefix="/invoices", tags=["invoices"])


@router.get("/export", response_model=list[Invoice])
def export_invoices() -> list[Invoice]:
    return INVOICES
