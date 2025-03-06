"""Add api_rules table

Revision ID: 483a17469efe
Revises: 0a2c187b94eb
Create Date: 2025-03-05 17:47:35.559920

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import UUID
import uuid

# revision identifiers, used by Alembic.
revision = '483a17469efe'
down_revision = '0a2c187b94eb'
branch_labels = None
depends_on = None


def upgrade():
    """Crear tabla api_rules."""
    op.create_table(
        "api_rules",
        sa.Column("id", UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, nullable=False),
        sa.Column("topic", sa.String, index=True, nullable=False),
        sa.Column("source", sa.String, nullable=True),
        sa.Column("query_params", sa.JSON, nullable=True, server_default="{}"),
        sa.Column("condition", sa.JSON, nullable=True, server_default="{}"),
        sa.Column("active", sa.Boolean, nullable=False, server_default="false"),
        sa.Column("feedback", sa.String, nullable=True),
    )


def downgrade():
    """Eliminar tabla api_rules si se hace rollback."""
    op.drop_table("api_rules")