# Bukti Uji Lokal — Prak 12 PostgreSQL

Diuji 9 Des 2026 di local machine (VM Muse), PostgreSQL 16.2,
Python 3.12, SQLAlchemy 2.1.10, FastAPI. NIM 124140055, A=5, B=5.
Basis data `krs_124140055`. Bukti mentah per soal ada di `bukti/`.

## Bagian 1 (psql)

- `schema.sql` + `seed.sql`: 3 mahasiswa, 5 matkul, 6 baris krs.
- B1.1: INSERT Settiani (nim 124140055) + 5 KRS semester 3.
  KRS Settiani: Basis Data 3, Jaringan Komputer 3, Kerja Praktik 2,
  Pengembangan Aplikasi Mobile 3, Pengembangan Aplikasi Web 3.
- B1.2: SKS 3 sebelum UPDATE: 4 baris. `UPDATE matkul SET sks=2
  WHERE kode='IF25-22017'` (UPDATE 1). Sesudah: 3 baris SKS 3;
  IF25-22017 kini 2 SKS.
- B1.3: JOIN tiga tabel semester 3: 11 baris.
- B1.4: `GROUP BY` + `HAVING SUM(sks) > 11`: hanya Settiani, 13 SKS.
  Semua: Settiani 13, Rani 8, Bima 6, Sari 3.

## Bagian 2 (SQLAlchemy)

- B2.2 `python coba.py` (jalankan 1): "Ditambahkan: IF25-22030
  Kecerdasan Buatan (3 SKS)", lalu 4 matkul SKS 3 urut nama:
  Basis Data, Jaringan Komputer, Kecerdasan Buatan,
  Pengembangan Aplikasi Web.
- B2.3 jalankan 2: "Sudah ada, tidak ditambah lagi", jumlah tetap 4.
  Alasan: `db.commit()` menyimpan permanen dan kode UNIQUE mencegah duplikat.
- B2.4 `python coba_tanpa_commit.py`: "Setelah session ditutup,
  ditemukan di database: False". psql: IF25-22031 tidak ada,
  IF25-22030 ada. Alasan: tanpa `commit()`, `add()` hanya menandai
  di session dan dibatalkan saat session ditutup.

## Bagian 3 (Alembic + API)

- B3.1: `alembic revision --autogenerate` -> `f9971efca289` buat tabel
  matkul. `alembic upgrade head` di DB kosong membuat tabel matkul;
  di DB utama di-`stamp head` karena tabel sudah ada dari `schema.sql`.
- B3.2: migrasi `f39946fc1a39` `add_column deskripsi`; `alembic upgrade
  head` -> `f39946fc1a39 (head)`; `\d matkul` menunjukkan kolom deskripsi.
- B3.3: POST /matkul IF25-22040 -> 201 (id 7); duplikat -> 409;
  GET /matkul/IF25-22040 -> 200; GET /matkul/XXX -> 404;
  PUT /matkul/IF25-22040 -> 200; /docs -> 200.
- B3.4: server dimatikan (curl gagal), dinyalakan lagi, GET
  /matkul/IF25-22040 -> 200 dengan deskripsi "RPL - diperbarui",
  GET /matkul -> 7 matkul. Data bertahan karena di PostgreSQL.
- Halaman Next.js P11: `npm run build` Compiled successfully;
  http://localhost:3000 menampilkan "Mata kuliah" dan formulir.

## Bagian 4 (UTS)

- B4.1: tabel `kategori` (id, nama UNIQUE, deskripsi) dan `item`
  (id, kategori_id FK CASCADE, judul, kabupaten, harga_tiket >= 0,
  jam_buka, deskripsi). Seed: 8 kategori, 10 item dari `koleksi.json`.
- B4.2: migrasi `818677881e8f`; GET /items -> 10 item;
  POST /items -> 201 (id 11); PUT /items/11 -> 200;
  PUT /items/999 -> 404; DELETE /items/11 -> 204;
  DELETE ulang -> 404; GET /items -> 10 item lagi.
- B4.3: `uts/web/src/KoleksiProvider.jsx` memakai `fetch` ke
  `http://localhost:8000/items` (GET/POST/DELETE), `useLocalStorage`
  dihapus; tambah/hapus memanggil API lalu memuat ulang dari server.
- B4.4: PDF `docs/124140055_TUGAS3_PEMWEB.pdf` berisi tautan repo,
  diagram tabel, tangkapan /docs, dan bukti data setelah restart.
