"""Seed PlaceOfService Codes

Revision ID: 1e096d5f9637
Revises: 38a70644499b
Create Date: 2026-12-26 15:26:37.928670

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
import sqlmodel
import csv
from pathlib import Path
from sqlalchemy.dialects.postgresql import insert as pg_insert


CSV_PATH = Path(__file__).resolve().parent.parent / "seed_data" / "placeofservice.csv"

placeofservice = sa.table(
    "placeofservice",
    sa.column("PlaceOfServiceCd", sa.String),
    sa.column("PlacePinCode", sa.String),
    sa.column("PlaceDistrict", sa.String),
    sa.column("PlaceState", sa.String),
)

def _read_rows():
    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

# revision identifiers, used by Alembic.
revision: str = '1e096d5f9637'
down_revision: Union[str, Sequence[str], None] = '38a70644499b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    rows = _read_rows()
    op.execute(
        pg_insert(placeofservice).values(rows)
        .on_conflict_do_nothing(index_elements=["PlaceOfServiceCd"])
    )


def downgrade() -> None:
    """Downgrade schema."""
    codes = [r["PlaceOfServiceCd"] for r in _read_rows()]
    op.execute(placeofservice.delete().where(placeofservice.c.PlaceOfServiceCd.in_(codes)))
