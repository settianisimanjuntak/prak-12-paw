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
    # Ditambahkan di Bagian 3 Soal 2 (migrasi Alembic 0002).
    deskripsi: Mapped[str | None] = mapped_column(Text, nullable=True)

    __table_args__ = (CheckConstraint("sks BETWEEN 1 AND 6", name="matkul_sks_check"),)


class Kategori(Base):
    __tablename__ = "kategori"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nama: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    deskripsi: Mapped[str | None] = mapped_column(Text, nullable=True)


class Item(Base):
    __tablename__ = "item"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    kategori_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("kategori.id", ondelete="CASCADE"), nullable=False
    )
    judul: Mapped[str] = mapped_column(String(100), nullable=False)
    kabupaten: Mapped[str] = mapped_column(String(50), nullable=False)
    harga_tiket: Mapped[int] = mapped_column(Integer, nullable=False)
    jam_buka: Mapped[str] = mapped_column(String(20), nullable=False)
    deskripsi: Mapped[str | None] = mapped_column(Text, nullable=True)

    __table_args__ = (
        CheckConstraint("harga_tiket >= 0", name="item_harga_tiket_check"),
    )
