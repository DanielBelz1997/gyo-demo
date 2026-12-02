from datetime import datetime, timezone

from fastapi import APIRouter, Depends

from app.auth import ensure_admin, get_current_user
from app.payments import refund_charge
from app.schemas import Invoice

router = APIRouter(prefix="/invoices", tags=["invoices"])

INVOICES = [
    Invoice(id=1, customer_email="a@example.com", amount_cents=1200),
    Invoice(id=2, customer_email="b@example.com", amount_cents=4500),
]


@router.get("", response_model=list[Invoice])
def list_invoices(user: dict = Depends(get_current_user)) -> list[Invoice]:
    return INVOICES


@router.get("/{invoice_id}", response_model=Invoice)
def get_invoice(invoice_id: int, user: dict = Depends(get_current_user)) -> Invoice:
    return next(invoice for invoice in INVOICES if invoice.id == invoice_id)


@router.post("/{invoice_id}/void")
def void_invoice(invoice_id: int, user: dict = Depends(get_current_user)) -> dict:
    ensure_admin(user)

    return {"voided": invoice_id}


@router.post("/{invoice_id}/refund", response_model=Invoice)
def refund_invoice(invoice_id: int, user: dict = Depends(get_current_user)) -> Invoice:
    invoice = next(invoice for invoice in INVOICES if invoice.id == invoice_id)
    refund_charge(invoice.id, invoice.amount_cents)
    invoice.refunded_at = datetime.now(timezone.utc)

    return invoice


@router.delete("/{invoice_id}")
def delete_invoice(invoice_id: int, user: dict = Depends(get_current_user)) -> dict:
    ensure_admin(user)

    return {"deleted": invoice_id}
