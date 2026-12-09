-- query.sql — Prak 12, Bagian 1
-- Nama: Settiani Simanjuntak, NIM: 124140055 (A=5, B=5)
-- Basis data: krs_124140055
-- Simpan semua query di berkas ini; dipakai lagi di hands-on.
-- Jalankan: psql -d krs_124140055 -f query.sql

-- ============ B1.1 / Soal 1.1 Data diri ============
-- A = 5, jadi 3 + (A mod 3) = 3 + 2 = 5 mata kuliah semester 3.
-- Tambahkan diri sendiri ke tabel mahasiswa (id menjadi 4, setelah Rani, Bima, Sari).
INSERT INTO mahasiswa (nim, nama) VALUES ('124140055', 'Settiani Simanjuntak');

-- Ambil 5 mata kuliah lewat INSERT ke krs semester 3 (id matkul 1-5 dari seed.sql).
INSERT INTO krs (mahasiswa_id, matkul_id, semester) VALUES
  (4, 1, 3), (4, 2, 3), (4, 3, 3), (4, 4, 3), (4, 5, 3);

-- Bukti: KRS Settiani semester 3 (5 baris, total SKS 14).
-- SELECT m.nama, mk.kode, mk.nama, mk.sks FROM mahasiswa m
--   JOIN krs k ON k.mahasiswa_id = m.id
--   JOIN matkul mk ON mk.id = k.matkul_id
--   WHERE m.nim = '124140055' AND k.semester = 3;

-- ============ B1.2 / Soal 1.2 Tanya data ============
-- Tampilkan mata kuliah ber-SKS 3 urut nama (sebelum UPDATE: 4 baris).
SELECT kode, nama, sks FROM matkul WHERE sks = 3 ORDER BY nama;

-- Ubah SKS satu mata kuliah pilihan dengan UPDATE ... WHERE.
-- Pengembangan Aplikasi Mobile (IF25-22017) diubah dari 3 menjadi 2 SKS.
UPDATE matkul SET sks = 2 WHERE kode = 'IF25-22017';

-- Tampilkan lagi sesudah UPDATE (3 baris SKS 3) dan mata kuliah yang diubah.
SELECT kode, nama, sks FROM matkul WHERE sks = 3 ORDER BY nama;
SELECT kode, nama, sks FROM matkul WHERE kode = 'IF25-22017';

-- ============ B1.3 / Soal 2.1 KRS lengkap ============
-- Nama mahasiswa, nama mata kuliah, dan SKS untuk semester 3, JOIN tiga tabel.
SELECT m.nama AS mahasiswa, mk.nama AS matkul, mk.sks
FROM mahasiswa m
JOIN krs k ON k.mahasiswa_id = m.id
JOIN matkul mk ON mk.id = k.matkul_id
WHERE k.semester = 3
ORDER BY m.nama, mk.nama;

-- ============ B1.4 / Soal 2.2 Rekap ============
-- Total SKS setiap mahasiswa; hanya yang totalnya di atas 6 + B = 6 + 5 = 11.
SELECT m.nama AS mahasiswa, SUM(mk.sks) AS total_sks
FROM mahasiswa m
JOIN krs k ON k.mahasiswa_id = m.id
JOIN matkul mk ON mk.id = k.matkul_id
GROUP BY m.nama
HAVING SUM(mk.sks) > 11
ORDER BY total_sks DESC;
