"""API KRS dengan PostgreSQL — Prak 12.

Nama: Settiani Simanjuntak, NIM: 124140055 (A=5, B=5).
Menggantikan list Python di API P11 dengan SQLAlchemy + PostgreSQL (B3.3).
Bagian 4: API item UTS (Destinasi Wisata Lampung) dengan tabel kategori/item.
Jalankan: fastapi dev app/main.py  ->  http://localhost:8000, docs di /docs
DATABASE_URL di .env (jangan commit .env).
"""

from fastapi import Depends, FastAPI, HTTPException, Response, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Item, Kategori, Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------- Pydantic ----------
class MatkulIn(BaseModel):
    kode: str = Field(..., pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(..., min_length=3)
    sks: int = Field(..., ge=1, le=6)
    deskripsi: str | None = None


class MatkulOut(MatkulIn):
    id: int


class ItemIn(BaseModel):
    kategori_id: int
    judul: str = Field(..., min_length=3)
    kabupaten: str = Field(..., min_length=3)
    harga_tiket: int = Field(..., ge=0)
    jam_buka: str = Field(..., min_length=3)
    deskripsi: str | None = None


class ItemOut(ItemIn):
    id: int


def _matkul_out(m: Matkul) -> MatkulOut:
    return MatkulOut(id=m.id, kode=m.kode, nama=m.nama, sks=m.sks, deskripsi=m.deskripsi)


def _item_out(i: Item) -> ItemOut:
    return ItemOut(
        id=i.id,
        kategori_id=i.kategori_id,
        judul=i.judul,
        kabupaten=i.kabupaten,
        harga_tiket=i.harga_tiket,
        jam_buka=i.jam_buka,
        deskripsi=i.deskripsi,
    )


# ---------- Beranda / halo (dari P11) ----------
@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}


@app.get("/halo/{nama}")
def sapa(nama: str):
    return {"pesan": f"Halo, {nama}! Selamat datang di API KRS"}


# ---------- B3.3: /matkul dari PostgreSQL ----------
@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(sks: int | None = None, batas: int = 10, db: Session = Depends(get_db)):
    stmt = select(Matkul).order_by(Matkul.kode)
    if sks is not None:
        stmt = stmt.where(Matkul.sks == sks)
    return [_matkul_out(m) for m in db.execute(stmt).scalars().all()[:batas]]


@app.get("/matkul/{kode}", response_model=MatkulOut)
def detail_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = db.execute(select(Matkul).where(Matkul.kode == kode)).scalar_one_or_none()
    if matkul is None:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")
    return _matkul_out(matkul)


@app.post("/matkul", response_model=MatkulOut, status_code=status.HTTP_201_CREATED)
def tambah_matkul(body: MatkulIn, db: Session = Depends(get_db)):
    if db.execute(select(Matkul).where(Matkul.kode == body.kode)).scalar_one_or_none():
        raise HTTPException(status_code=409, detail="Kode mata kuliah sudah ada")
    matkul = Matkul(kode=body.kode, nama=body.nama, sks=body.sks, deskripsi=body.deskripsi)
    db.add(matkul)
    db.commit()
    db.refresh(matkul)
    return _matkul_out(matkul)


@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, body: MatkulIn, db: Session = Depends(get_db)):
    matkul = db.execute(select(Matkul).where(Matkul.kode == kode)).scalar_one_or_none()
    if matkul is None:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")
    matkul.nama = body.nama
    matkul.sks = body.sks
    matkul.deskripsi = body.deskripsi
    db.commit()
    db.refresh(matkul)
    return _matkul_out(matkul)


@app.delete("/matkul/{kode}", status_code=status.HTTP_204_NO_CONTENT)
def hapus_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = db.execute(select(Matkul).where(Matkul.kode == kode)).scalar_one_or_none()
    if matkul is None:
        raise HTTPException(status_code=404, detail="Mata kuliah tidak ditemukan")
    db.delete(matkul)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


# ---------- B4.2: /items (UTS) dari PostgreSQL ----------
@app.get("/items", response_model=list[ItemOut])
def daftar_item(db: Session = Depends(get_db)):
    items = db.execute(select(Item).order_by(Item.id)).scalars().all()
    return [_item_out(i) for i in items]


@app.get("/items/{item_id}", response_model=ItemOut)
def detail_item(item_id: int, db: Session = Depends(get_db)):
    item = db.get(Item, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item tidak ditemukan")
    return _item_out(item)


@app.post("/items", response_model=ItemOut, status_code=status.HTTP_201_CREATED)
def tambah_item(body: ItemIn, db: Session = Depends(get_db)):
    if db.get(Kategori, body.kategori_id) is None:
        raise HTTPException(status_code=404, detail="Kategori tidak ditemukan")
    item = Item(**body.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return _item_out(item)


@app.put("/items/{item_id}", response_model=ItemOut)
def ubah_item(item_id: int, body: ItemIn, db: Session = Depends(get_db)):
    item = db.get(Item, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item tidak ditemukan")
    for k, v in body.model_dump().items():
        setattr(item, k, v)
    db.commit()
    db.refresh(item)
    return _item_out(item)


@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def hapus_item(item_id: int, db: Session = Depends(get_db)):
    item = db.get(Item, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item tidak ditemukan")
    db.delete(item)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
