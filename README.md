# GrantTrace — Decentralized Education Grant Audit Trail

> **Praktikum Keamanan Data dan Blockchain — Modul 1, 2, 5 & 6**  
> **Nama Pengusul:** Aulia Rachman  
> **NIM:** G.231.24.0065  
> **Jaringan Target:** Solana Devnet (`read-only RPC` + Wallet Phantom/Solflare + Simulasi Ledger)

---

## 1. Deskripsi Singkat
**GrantTrace** adalah prototipe aplikasi web Web3 & AI untuk jejak rekam audit penyaluran dana beasiswa kampus (*decentralized audit trail*). Sistem ini memisahkan data pribadi sensitif di sisi *off-chain* (prinsip Zero-PII / UU PDP No. 27 Tahun 2022) dan mencatat bukti integritas kriptografis (hash SHA-256 batch penerima, status rilis termin, dan konfirmasi tanda terima mahasiswa) dengan format standar Solana Devnet, dilengkapi **Asisten Audit AI (RAG & Agent)**.

---

## 2. Masalah & Target Pengguna
- **Masalah:** Pencatatan penyaluran beasiswa berbasis spreadsheet internal rentan manipulasi diam-diam, sulit diaudit publik/donatur, dan rawan penyangkalan sepihak (*repudiation*) antara pengelola dan penerima.
- **Target Pengguna:**
  1. **Admin Keuangan Kampus (Issuer):** Mengalokasikan program beasiswa, menghitung *batch hash* SHA-256 daftar penerima, dan merilis termin pencairan.
  2. **Mahasiswa Penerima (Beneficiary):** Memantau status termin (*milestone stepper*) dan menandatangani konfirmasi tanda terima dana (*dual-acknowledgment*).
  3. **Auditor / Donatur / Publik (Observer):** Memeriksa transparansi alokasi, log audit transaksi, verifikasi sertifikat program, serta berkonsultasi dengan Asisten AI secara *permissionless*.

---

## 3. Arsitektur Sistem (Web + AI + Solana Devnet)
```text
Browser (index.html - SPA Vanilla JS + Tailwind + WebCrypto SHA-256 + Phantom/Solflare)
   │
   ├──► Web Server & Reverse Proxy (server.js @ http://localhost:8080)
   │        │
   │        └── /api/* ──► Server AI Express (server/index.mjs @ http://127.0.0.1:3001)
   │                            ├── /api/health     (Status model & GROQ_API_KEY)
   │                            ├── /api/tanya      (Tanya dasar berbatas topik)
   │                            ├── /api/tanya-rag  (RAG dari server/data/pengetahuan-lokal.json)
   │                            └── /api/agent      (AI Agent Groq + 2 tool:
   │                                                 cek_bukti_onchain & cari_pengetahuan_lokal)
   │                                                      │
   │                                                      ▼
   └──► Solana Devnet RPC (https://api.devnet.solana.com — Read-Only Slot/Balance/Signature)
```

---

## 4. Fitur Utama
1. **Alokasi Program & Generator Root Hash SHA-256 (Admin):** Validasi kode program unik, format SHA-256 64-hex, kuota/nominal, serta otorisasi wallet Admin sebelum pencatatan.
2. **Rilis Termin Bertahap (Admin):** Pelepasan termin berurutan (`Allocated` → `Released`) dengan penjagaan urutan & otoritas wallet resmi.
3. **Konfirmasi Digital Tanda Terima Mahasiswa (Dual-Acknowledgment):** Mendukung tanda tangan kriptografis via ekstensi **Phantom Wallet** (`signMessage`) atau mode simulasi lokal dengan proteksi *idempotency*.
4. **Dashboard Transparansi Publik, Audit Log & Verifikasi Sertifikat:** Filter log transaksi, *Transaction Inspector* (membedakan transaksi simulasi lokal vs Devnet riil), dan tabel **Klasifikasi Data + Matriks STRIDE 6-Dimensi**.
5. **Asisten Audit AI (`RAG & Agent`):**
   - **Tanya AI (RAG):** Menjawab hanya dari `server/data/pengetahuan-lokal.json` (`GT-01`–`GT-06`) dan menolak pertanyaan di luar topik atau *prompt injection*.
   - **AI Agent Devnet:** Menerima hash SHA-256 file (dihitung lokal di browser tanpa mengunggah isi file), mengecek kecocokan terhadap `server/data/bukti-onchain.json`, menguji koneksi live Solana Devnet (`getSlot`), memverifikasi `PENCATAT_RESMI`, dan memberi kesimpulan indikatif tanpa memvonis.

---

## 5. Cara Menjalankan Project

### Prasyarat
- **Node.js** v18+ (disarankan v20+ agar mendukung `--env-file`)
- **Python 3** (hanya diperlukan jika mengubah modul `module_*.py` dan ingin kompilasi ulang `index.html` via `python builder.py`)
- **API Key Groq** (dari [console.groq.com](https://console.groq.com))

### Langkah Instalasi & Menjalankan
1. **Install dependensi:**
   ```bash
   npm install
   ```
2. **Siapkan konfigurasi environment AI:**
   Salin `server/.env.example` menjadi `server/.env`, lalu isi `GROQ_API_KEY`:
   ```env
   GROQ_API_KEY=gsk_isi_api_key_groq_anda_di_sini
   SOLANA_RPC_URL=https://api.devnet.solana.com
   ```
   > **Penting:** File `server/.env` sudah terdaftar di `.gitignore` agar API key tidak ikut ter-commit ke GitHub.

3. **Jalankan Server AI (Terminal 1):**
   ```bash
   npm run server
   ```
   Akan muncul: `Server AI jalan di http://127.0.0.1:3001`

4. **Jalankan Web Server & Proxy (Terminal 2):**
   ```bash
   npm run dev
   ```
   Akan muncul: `GrantTrace Web Server Aktif` di `http://localhost:8080`

5. **Buka di Browser:**
   Akses **`http://localhost:8080/`** *(jangan buka `index.html` langsung via `file://`, karena proxy `/api/*` ke Server AI membutuhkan server Node aktif)*.

6. *(Opsional)* Jika mengubah file `module_*.py`, kompilasi ulang `index.html` dengan:
   ```bash
   python builder.py
   ```

---

## 6. Batasan Keamanan, Data Dummy & Simulasi
- **Data Dummy:** Seluruh data mahasiswa (`MHS-001`–`MHS-004`), rekening bank tersamar (`****`), bukti registry (`server/data/bukti-onchain.json`), dan catatan pengetahuan (`GT-01`–`GT-06`) bersifat dummy/sintetis.
- **Zero Private Key / Mainnet:** Aplikasi tidak pernah meminta atau menyimpan *private key* maupun *seed phrase*, tidak memakai dana nyata, dan tidak terhubung ke Solana Mainnet.
- **Simulasi vs Devnet Riil:** Koneksi wallet mendukung ekstensi **Phantom / Solflare** asli dan pengecekan saldo/slot live ke RPC Solana Devnet. Namun pencatatan mutasi program/termin di prototype ini masih disimpan sebagai *in-memory state* simulasi lokal (ditandai jelas di *Transaction Inspector*).
- **Batasan AI:** Server AI bekerja secara *read-only*, tidak memiliki wallet, tidak mengeksekusi transaksi, dan tidak menerima file mentah pengguna (hanya string pertanyaan + hash SHA-256 64-hex).

---

## 7. Penyempurnaan Modul 6 & Dokumen Terkait
Audit lengkap, diagram alur sistem, tabel klasifikasi data, threat model, security checklist, rencana & hasil pengujian, daftar perbaikan, serta refleksi AI tersedia di:
- 📄 **`LAPORAN_MODUL_6.md`** — Laporan Penyempurnaan Prototype Web3 (Modul 6)
- 📄 **`LAPORAN_MODUL_2.md`** — Laporan Build Prototype Awal (Modul 2)
