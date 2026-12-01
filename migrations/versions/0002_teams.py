import sqlalchemy as sa
from alembic import op

revision = "0002"
down_revision = "0001"


def upgrade() -> None:
    op.create_table(
        "teams",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(), nullable=False),
    )
    op.add_column("invoices", sa.Column("team_id", sa.Integer(), sa.ForeignKey("teams.id"), nullable=False))
    op.alter_column("invoices", "customer_email", new_column_name="billing_email")


def downgrade() -> None:
    op.alter_column("invoices", "billing_email", new_column_name="customer_email")
    op.drop_column("invoices", "team_id")
    op.drop_table("teams")
