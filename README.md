# Prak 12 PAW — Basis Data PostgreSQL

Nama: Settiani Simanjuntak
NIM: 124140055, Kelas RA
Mata kuliah: IF25-22014 Pengembangan Aplikasi Web, Pertemuan 12 (sesi 58)
Sumber starter: `02 Hands-on/P12 - PostgreSQL - Hands-on/starter/` dari
https://github.com/informatika-itera/IF25-22014-Pengembangan-Aplikasi-Web.git
Referensi UTS: https://github.com/settianisimanjuntak/uts-paw
("Jelajah Lampung", Destinasi Wisata Lampung, dipakai di Bagian 4)

A = digit terakhir NIM = **5**. B = digit kedua dari belakang = **5**.
Basis data: `krs_124140055`.
Soal 1.1: 3 + (A mod 3) = 3 + 2 = **5** mata kuliah semester 3.
Soal 2.2: total SKS di atas 6 + B = **11**.

## Ringkasan per Bagian

- **Bagian 1** — `schema.sql` + `seed.sql`, lalu semua query di `query.sql`:
  tambah diri ke `mahasiswa` + 5 KRS semester 3, query SKS 3 urut nama
  sebelum/sesudah `UPDATE`, JOIN tiga tabel (KRS lengkap semester 3,
  11 baris), dan `GROUP BY` + `HAVING SUM(sks) > 11` (hanya Settiani, 13 SKS).
- **Bagian 2** — `app/database.py` (`get_db`), `app/models.py` (`Matkul`),
  `coba.py` mencetak matkul SKS 3 urut nama. Dijalankan dua kali, data
  tetap ada karena `db.commit()` dan kode UNIQUE. `coba_tanpa_commit.py`
  membuktikan tanpa `commit()` data tidak tersimpan.
- **Bagian 3** — Alembic: migrasi 1 `f9971efca289` buat tabel `matkul`,
  migrasi 2 `f39946fc1a39` tambah kolom `deskripsi`, lalu `alembic upgrade head`.
  API di `app/main.py` mengganti list Python P11 dengan PostgreSQL:
  `GET`/`POST /matkul` (duplikat 409), `PUT`/`DELETE` 404 bila tidak ada.
  Bukti restart ada di `bukti/b3-4-restart.txt`.
- **Bagian 4** — Studi kasus UTS: `uts/schema_uts.sql` merancang tabel
  `kategori` dan `item` (destinasi wisata Lampung, data dari `koleksi.json`
  repo UTS), migrasi 3 `818677881e8f`, API CRUD `/items`, dan
  `uts/web/src/KoleksiProvider.jsx` yang memakai `fetch` ke API,
  tidak lagi `localStorage`. Dokumen pengumpulan:
  `docs/124140055_TUGAS3_PEMWEB.pdf`.

Setiap soal punya commit sendiri di riwayat repo ini (pesan commit
diawali kode soal, misalnya `B1.1:`, `B3.2:`). Bukti uji per soal ada di
`bukti/` dan ringkasannya di `TESTS.md`.

## Menjalankan

```bash
# 1. PostgreSQL: buat basis data dan pengguna sendiri, lalu
psql -d krs_124140055 -f schema.sql
psql -d krs_124140055 -f seed.sql
psql -d krs_124140055 -f query.sql   # query Bagian 1 (berisi INSERT/UPDATE)

# 2. Salin .env.example menjadi .env dan isi DATABASE_URL
#    (password basis data hanya di .env, jangan commit .env)
cp .env.example .env

# 3. Pasang pustaka dan jalankan API
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
fastapi dev app/main.py   # http://localhost:8000, docs di /docs

# 4. Halaman KRS P11 (tanpa diubah)
cd web && npm install && npm run dev   # http://localhost:3000
```

Catatan pengujian di mesin ini: PostgreSQL 16.2 dijalankan lewat
`pgserver` (socket `/tmp/pgdata-krs`) karena `apt` di mesin ini
macet di mirror; `.env` lokal memakai URL socket itu, sedangkan
`.env.example` memakai bentuk standar `localhost:5432` untuk laptop.
Semua query, migrasi, dan endpoint diuji terhadap PostgreSQL sungguhan.
