import os

import httpx

STRIPE_TRANSFERS_URL = "https://api.stripe.com/v1/transfers"


def send_transfer(iban: str, amount_cents: int) -> str:
    response = httpx.post(
        STRIPE_TRANSFERS_URL,
        auth=(os.environ["STRIPE_SECRET_KEY"], ""),
        data={"amount": amount_cents, "currency": "eur", "destination": iban},
    )
    response.raise_for_status()

    return response.json()["id"]
