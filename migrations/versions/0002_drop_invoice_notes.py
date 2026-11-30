from alembic import op

revision = "0002"
down_revision = "0001"


def upgrade() -> None:
    op.drop_column("invoices", "notes")


def downgrade() -> None:
    raise NotImplementedError
