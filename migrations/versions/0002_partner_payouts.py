import sqlalchemy as sa
from alembic import op

revision = "0002"
down_revision = "0001"


def upgrade() -> None:
    op.create_table(
        "partners",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("email", sa.String(), nullable=False),
        sa.Column("phone", sa.String(), nullable=False),
        sa.Column("iban", sa.String(), nullable=False),
    )
    op.alter_column("invoices", "customer_email", new_column_name="billing_email")
    op.add_column("invoices", sa.Column("partner_id", sa.Integer(), sa.ForeignKey("partners.id"), nullable=False))


def downgrade() -> None:
    op.drop_column("invoices", "partner_id")
    op.alter_column("invoices", "billing_email", new_column_name="customer_email")
    op.drop_table("partners")
