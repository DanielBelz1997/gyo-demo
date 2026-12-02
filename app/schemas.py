from pydantic import BaseModel


class Invoice(BaseModel):
    id: int
    team_id: int
    billing_email: str
    amount_cents: int
    notes: str | None = None


class Team(BaseModel):
    id: int
    name: str


class TeamCreate(BaseModel):
    name: str


class Invite(BaseModel):
    email: str
    role: str
