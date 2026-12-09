-- seed_uts.sql — Prak 12 Bagian 4 Soal 1
-- Isi kategori dan item dari data UTS (koleksi.json).
-- Jalankan: psql -d krs_124140055 -f uts/seed_uts.sql

INSERT INTO kategori (nama) VALUES
  ('Pantai'), ('Pulau'), ('Wisata Bahari'), ('Wisata Budaya'),
  ('Wisata Alam'), ('Air Terjun'), ('Wisata Rekreasi'), ('Puncak Mas');

INSERT INTO item (kategori_id, judul, kabupaten, harga_tiket, jam_buka) VALUES
  (1, 'Pantai Mutun', 'Pesawaran', 25000, '08.00-17.00'),
  (1, 'Pantai Sari Ringgung', 'Pesawaran', 15000, '08.00-17.00'),
  (2, 'Pulau Pahawang', 'Pesawaran', 15000, '08.00-17.00'),
  (3, 'Teluk Kiluan', 'Tanggamus', 10000, '08.00-17.00'),
  (4, 'Menara Siger', 'Lampung Selatan', 20000, '08.00-18.00'),
  (5, 'Taman Nasional Way Kambas', 'Lampung Timur', 10000, '08.00-17.00'),
  (6, 'Air Terjun Putri Malu', 'Way Kanan', 10000, '08.00-17.00'),
  (1, 'Pantai Tanjung Setia', 'Pesisir Barat', 10000, '08.00-17.00'),
  (7, 'Taman Wisata Lembah Hijau', 'Bandar Lampung', 55000, '08.00-17.00'),
  (8, 'Puncak Mas', 'Bandar Lampung', 20000, '08.00-22.00');
