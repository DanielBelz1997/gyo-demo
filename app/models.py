from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class InvoiceModel(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True)
    customer_email = Column(String, nullable=False)
    amount_cents = Column(Integer, nullable=False)
    refunded_at = Column(DateTime, nullable=True)
