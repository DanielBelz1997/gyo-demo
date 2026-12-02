import httpx

FINANCE_WEBHOOK_URL = "https://hooks.slack.com/services/T000/B000/finance-payouts"


def notify_finance(partner_email: str, amount_cents: int) -> None:
    httpx.post(FINANCE_WEBHOOK_URL, json={"text": f"Payout of {amount_cents / 100} sent to {partner_email}"})
