from fastapi import APIRouter, Depends

from app.auth import ensure_admin, get_current_user
from app.mail import send_invite
from app.routes.invoices import INVOICES
from app.schemas import Invite, Invoice, Team, TeamCreate

router = APIRouter(prefix="/teams", tags=["teams"])

TEAMS = [Team(id=1, name="Finance")]


@router.get("", response_model=list[Team])
def list_teams(user: dict = Depends(get_current_user)) -> list[Team]:
    return TEAMS


@router.post("", response_model=Team)
def create_team(body: TeamCreate, user: dict = Depends(get_current_user)) -> Team:
    ensure_admin(user)
    team = Team(id=len(TEAMS) + 1, name=body.name)
    TEAMS.append(team)

    return team


@router.post("/{team_id}/invites")
def invite_member(team_id: int, body: Invite, user: dict = Depends(get_current_user)) -> dict:
    team = next(team for team in TEAMS if team.id == team_id)
    send_invite(body.email, team.name)

    return {"invited": body.email, "role": body.role}


@router.get("/{team_id}/invoices", response_model=list[Invoice])
def list_team_invoices(team_id: int, user: dict = Depends(get_current_user)) -> list[Invoice]:
    return [invoice for invoice in INVOICES if invoice.team_id == team_id]
