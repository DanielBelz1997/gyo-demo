from pydantic import BaseModel


class Invoice(BaseModel):
    id: int
    customer_email: str
    amount_cents: int
    notes: str | None = None
