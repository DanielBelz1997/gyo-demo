from pydantic import BaseModel


class Invoice(BaseModel):
    id: int
    customer_email: str
    amount_cents: int


class Partner(BaseModel):
    id: int
    name: str
    email: str
    phone: str
    iban: str


class Payout(BaseModel):
    id: int
    partner_id: int
    amount_cents: int
    transfer_id: str
