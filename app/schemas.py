from datetime import datetime

from pydantic import BaseModel


class Invoice(BaseModel):
    id: int
    customer_email: str
    amount_cents: int
    refunded_at: datetime | None = None
