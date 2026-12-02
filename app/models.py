from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class TeamModel(Base):
    __tablename__ = "teams"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)


class InvoiceModel(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True)
    team_id = Column(Integer, ForeignKey("teams.id"), nullable=False)
    billing_email = Column(String, nullable=False)
    amount_cents = Column(Integer, nullable=False)
    notes = Column(String, nullable=True)
