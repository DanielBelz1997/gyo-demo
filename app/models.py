from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class InvoiceModel(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True)
    billing_email = Column(String, nullable=False)
    amount_cents = Column(Integer, nullable=False)
    notes = Column(String, nullable=True)
    partner_id = Column(Integer, ForeignKey("partners.id"), nullable=False)


class PartnerModel(Base):
    __tablename__ = "partners"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    iban = Column(String, nullable=False)
