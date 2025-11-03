"""create jobs table


Revision ID: 0001_create_jobs_table
Revises:
Create Date: 2025-10-31 00:00:00.000000
"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '0001_create_jobs_table'
down_revision = None
branch_labels = None
depends_on = None




def upgrade():
    op.create_table(
    'jobs',
    sa.Column('id', sa.Integer(), primary_key=True),
    sa.Column('name', sa.String(length=255), nullable=False),
    sa.Column('payload', sa.JSON(), nullable=True),
    sa.Column('status', sa.String(length=50), nullable=False, server_default='scheduled'),
    sa.Column('last_run_at', sa.DateTime(timezone=True), nullable=True),
    sa.Column('next_run_at', sa.DateTime(timezone=True), nullable=True),
    sa.Column('interval_seconds', sa.Integer(), nullable=True),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now()),
    sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.func.now(), onupdate=sa.func.now()),
    )




def downgrade():
    op.drop_table('jobs')