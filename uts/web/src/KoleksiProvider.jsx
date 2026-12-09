// KoleksiProvider.jsx — Prak 12 Bagian 4 Soal 3
// Pengganti KoleksiProvider UTS yang lama: data TIDAK lagi dari
// localStorage (useLocalStorage dihapus) dan bukan lagi dari
// data/koleksi.json, melainkan fetch ke API FastAPI + PostgreSQL.
// API: GET /items, POST /items, DELETE /items/{id} di http://localhost:8000
// (lihat app/main.py di repo ini). Tambah/hapus memanggil API lalu
// memuat ulang daftar dari server, jadi data tersimpan permanen di database.
import { useEffect, useState } from 'react'
import { KoleksiContext } from './koleksiContext.js'

const API = 'http://localhost:8000'

export function KoleksiProvider({ children }) {
  const [items, setItems] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  async function muat() {
    setLoading(true)
    setError(null)
    try {
      const res = await fetch(`${API}/items`)
      if (!res.ok) throw new Error(`Gagal memuat data (status ${res.status})`)
      setItems(await res.json())
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => { muat() }, [])

  async function tambah(item) {
    const res = await fetch(`${API}/items`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(item),
    })
    if (!res.ok) throw new Error(`Gagal menambah (status ${res.status})`)
    await muat()
  }

  async function hapus(id) {
    const res = await fetch(`${API}/items/${id}`, { method: 'DELETE' })
    if (!res.ok && res.status !== 204) throw new Error(`Gagal menghapus (status ${res.status})`)
    await muat()
  }

  return (
    <KoleksiContext.Provider value={{ items, loading, error, tambah, hapus }}>
      {children}
    </KoleksiContext.Provider>
  )
}
