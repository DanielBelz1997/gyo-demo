import httpx
import stripe


def refund_charge(invoice_id: int, amount_cents: int) -> None:
    stripe.Refund.create(charge=f"ch_{invoice_id}", amount=amount_cents)
    httpx.post(
        "https://hooks.slack.com/services/T000/B000/finance",
        json={"text": f"Refunded invoice {invoice_id}"},
    )
