"""coba.py — Prak 12 Bagian 2 Soal 2 dan Soal 3.

Mencetak mata kuliah ber-SKS 3 urut nama. Sebelum mencetak, menambahkan
satu mata kuliah (IF25-22030 Kecerdasan Buatan, 3 SKS) bila belum ada,
lalu db.commit() sehingga data tersimpan permanen di PostgreSQL.
Jalankan dua kali: jalankan kedua tidak menambah data lagi karena kode
sudah ada (UNIQUE), jadi data tetap ada dan jumlahnya tidak berubah.
Jalankan: python coba.py
"""

from sqlalchemy import select

from app.database import Session, engine
from app.models import Matkul

BARU = {"kode": "IF25-22030", "nama": "Kecerdasan Buatan", "sks": 3}

with Session(engine) as db:
    sudah_ada = db.execute(
        select(Matkul).where(Matkul.kode == BARU["kode"])
    ).scalar_one_or_none()
    if sudah_ada is None:
        db.add(Matkul(**BARU))
        db.commit()
        print(f"Ditambahkan: {BARU['kode']} {BARU['nama']} ({BARU['sks']} SKS)")
    else:
        print(f"Sudah ada, tidak ditambah lagi: {BARU['kode']} {BARU['nama']}")

    hasil = db.execute(
        select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
    ).scalars().all()
    print("Mata kuliah ber-SKS 3 urut nama:")
    for m in hasil:
        print(f"- {m.kode} {m.nama} ({m.sks} SKS)")
    print(f"Jumlah: {len(hasil)}")
