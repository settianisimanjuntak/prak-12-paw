"""database.py — Prak 12 Bagian 2 Soal 1.

Nama: Settiani Simanjuntak, NIM: 124140055.
DATABASE_URL dibaca dari .env (jangan commit .env ke GitHub).
"""

import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session

load_dotenv()
engine = create_engine(os.environ["DATABASE_URL"])


class Base(DeclarativeBase):
    pass


def get_db():
    """Dependency FastAPI: membuka Session(engine) dan yield, lalu menutupnya."""
    db = Session(engine)
    try:
        yield db
    finally:
        db.close()
