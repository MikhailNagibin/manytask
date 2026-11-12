"""add recording_url to task_groups

Revision ID: a275f898cc2f
Revises: a1b2c3d4e5f6
Create Date: 2026-11-12 10:26:27.313689

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a275f898cc2f'
down_revision: Union[str, None] = 'a1b2c3d4e5f6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade():
    op.add_column(
        "task_groups",
        sa.Column("recording_url", sa.String(), nullable=True),
    )


def downgrade():
    op.drop_column("task_groups", "recording_url")
