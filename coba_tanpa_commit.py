"""coba_tanpa_commit.py — Prak 12 Bagian 2 Soal 4.

Sama seperti coba.py, tetapi baris db.commit() DIHAPUS. Data yang ditambah
dengan session.add() hanya ditandai di session, tidak pernah ditulis ke
PostgreSQL, sehingga saat session ditutup perubahan dibatalkan (rollback).
Bukti: setelah skrip ini jalan, SELECT di psql / coba.py tidak menemukan
kode IF25-22031.
Jalankan: python coba_tanpa_commit.py
"""

from sqlalchemy import select

from app.database import Session, engine
from app.models import Matkul

BARU = {"kode": "IF25-22031", "nama": "Rekayasa Perangkat Lunak", "sks": 3}

with Session(engine) as db:
    db.add(Matkul(**BARU))
    # db.commit() dihapus — tidak ada commit di sini.
    print("Ditambahkan ke session (tanpa commit):", BARU["kode"])

with Session(engine) as db:
    cek = db.execute(
        select(Matkul).where(Matkul.kode == BARU["kode"])
    ).scalar_one_or_none()
    print("Setelah session ditutup, ditemukan di database:", cek is not None)
