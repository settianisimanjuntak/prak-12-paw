"""models.py — Prak 12 Bagian 2 Soal 1 dan Bagian 3 Soal 2 / Bagian 4 Soal 2.

Tabel matkul sesuai schema.sql.
Tabel kategori dan item untuk studi kasus UTS (Bagian 4) ditambahkan di B4.
"""

from sqlalchemy import CheckConstraint, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Matkul(Base):
    __tablename__ = "matkul"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    kode: Mapped[str] = mapped_column(String(12), unique=True, nullable=False)
    nama: Mapped[str] = mapped_column(Text, nullable=False)
    sks: Mapped[int] = mapped_column(Integer, nullable=False)
    # Kolom deskripsi ditambahkan di Bagian 3 Soal 2 (migrasi Alembic 0002);
    # di Bagian 2 model ini masih tanpa deskripsi, sesuai tabel schema.sql.

    __table_args__ = (CheckConstraint("sks BETWEEN 1 AND 6", name="matkul_sks_check"),)
