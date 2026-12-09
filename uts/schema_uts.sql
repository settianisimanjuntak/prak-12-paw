-- schema_uts.sql — Prak 12 Bagian 4 Soal 1
-- Tema UTS: Destinasi Wisata Lampung (Settiani Simanjuntak, NIM 124140055, kelas RA)
-- Referensi data: uts-paw/app/public/data/koleksi.json (10 destinasi)
-- Tabel kategori (jenis destinasi) dan item (destinasi wisata).
-- Jalankan setelah schema.sql: psql -d krs_124140055 -f uts/schema_uts.sql

CREATE TABLE kategori (
  id SERIAL PRIMARY KEY,
  nama VARCHAR(50) UNIQUE NOT NULL,
  deskripsi TEXT
);

CREATE TABLE item (
  id SERIAL PRIMARY KEY,
  kategori_id INT NOT NULL REFERENCES kategori(id) ON DELETE CASCADE,
  judul VARCHAR(100) NOT NULL,
  kabupaten VARCHAR(50) NOT NULL,
  harga_tiket INT NOT NULL CHECK (harga_tiket >= 0),
  jam_buka VARCHAR(20) NOT NULL,
  deskripsi TEXT
);
