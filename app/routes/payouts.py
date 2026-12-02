import logging

from fastapi import APIRouter, Depends

from app.auth import ensure_admin, get_current_user
from app.schemas import Partner, Payout
from app.services.notify import notify_finance
from app.services.stripe_transfers import send_transfer

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/payouts", tags=["payouts"])

PARTNERS = [
    Partner(id=1, name="Acme Studio", email="billing@acme.example", phone="+1 555 0100", iban="DE89370400440532013000"),
]
PAYOUTS: list[Payout] = []


@router.get("", response_model=list[Payout])
def list_payouts(user: dict = Depends(get_current_user)) -> list[Payout]:
    return PAYOUTS


@router.get("/partners/export", response_model=list[Partner])
def export_partners() -> list[Partner]:
    return PARTNERS


@router.post("/{partner_id}/send", response_model=Payout)
def send_payout(partner_id: int, amount_cents: int, user: dict = Depends(get_current_user)) -> Payout:
    partner = next(partner for partner in PARTNERS if partner.id == partner_id)
    transfer_id = send_transfer(partner.iban, amount_cents)
    logger.info("payout sent to %s", partner.email)
    notify_finance(partner.email, amount_cents)
    payout = Payout(id=len(PAYOUTS) + 1, partner_id=partner_id, amount_cents=amount_cents, transfer_id=transfer_id)
    PAYOUTS.append(payout)

    return payout


@router.post("/{payout_id}/cancel")
def cancel_payout(payout_id: int, user: dict = Depends(get_current_user)) -> dict:
    ensure_admin(user)

    return {"cancelled": payout_id}
