from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail


def send_invite(email: str, team_name: str) -> None:
    message = Mail(
        from_email="no-reply@example.com",
        to_emails=email,
        subject=f"You're invited to {team_name}",
        html_content=f"Join {team_name} on the invoices app.",
    )
    SendGridAPIClient("SG.demo").send(message)
