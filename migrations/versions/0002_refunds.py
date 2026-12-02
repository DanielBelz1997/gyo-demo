import sqlalchemy as sa
from alembic import op

revision = "0002"
down_revision = "0001"


def upgrade() -> None:
    op.add_column("invoices", sa.Column("refunded_at", sa.DateTime(), nullable=True))
    op.drop_column("invoices", "notes")


def downgrade() -> None:
    raise NotImplementedError
