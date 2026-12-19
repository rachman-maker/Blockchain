# LAPORAN MODUL 6 — PENYEMPURNAAN PROTOTYPE WEB3

- **Nama Mahasiswa:** Aulia Rachman  
- **NIM:** G.231.24.0065  
- **Mata Kuliah:** Praktikum Keamanan Data dan Blockchain  
- **Nama Project:** GrantTrace — Decentralized Education Grant Audit Trail  
- **Lingkup Modul:** Audit, Pengamanan, Pengujian, dan Penyempurnaan Prototype Web3 + AI (Modul 6)

---

## Bagian 1 — Audit Proyek (6 Pertanyaan Inti)

1. **Masalah apa yang diselesaikan?**  
   Ketidakpastian, ketidakterbukaan, dan kerentanan manipulasi internal pada sistem pencatatan penyaluran dana beasiswa kampus yang masih mengandalkan spreadsheet atau database lokal tanpa jejak audit permanen (*tamper-proof*) dan tanpa tanda terima kriptografis dua arah.
2. **Siapa target penggunanya?**  
   - **Admin Keuangan Kampus (Issuer):** Mengalokasikan program, menghitung hash SHA-256 daftar penerima, dan merilis termin pencairan.  
   - **Mahasiswa Penerima (Beneficiary):** Memantau jadwal/status termin dan menandatangani konfirmasi penerimaan dana (*dual-acknowledgment*).  
   - **Auditor / Donatur / Publik (Observer):** Memverifikasi transparansi alokasi, log audit transaksi, sertifikat program, dan memeriksa keaslian dokumen batch lewat Asisten AI tanpa memerlukan akun/wallet.
3. **Apa solusi yang dibangun?**  
   **GrantTrace**, aplikasi web audit trail penyaluran beasiswa berbasis simulasi ledger Solana Devnet yang dipadukan dengan arsitektur *Zero-PII on-chain*, *hashing* SHA-256 di sisi browser, integrasi ekstensi Phantom/Solflare, dan Asisten Audit AI (RAG + AI Agent Groq).
4. **Bagian mana yang menggunakan blockchain?**  
   - Koneksi wallet non-kustodial (Phantom/Solflare atau simulasi Devnet) dan pengecekan saldo SOL Devnet.  
   - Penyimpanan *Root Batch Hash* SHA-256 daftar penerima dan status termin (`ALLOCATE_PROGRAM`, `RELEASE_TERMIN`, `ACKNOWLEDGE_GRANT`) dengan struktur instruksi SPL Memo Solana Devnet.  
   - Penandatanganan pesan konfirmasi mahasiswa (`signMessage` Phantom) dan pengecekan *slot* serta status transaksi live ke RPC Solana Devnet (`https://api.devnet.solana.com`) oleh AI Agent (`cek_bukti_onchain`).
5. **Apakah data sudah aman?**  
   Secara arsitektur sudah memisahkan data pribadi (*off-chain*) dan bukti hash (*on-chain*), menyamarkan PII di antarmuka, melindungi `GROQ_API_KEY` di `server/.env` (`.gitignore`), serta membatasi rate-limit & panjang payload. Pada Modul 6 ini ditemukan dan diperbaiki celah pada *role/wallet authorization* Admin di frontend, sanitasi output HTML (XSS), validasi duplikasi/format input, *idempotency* konfirmasi mahasiswa, serta penguatan filter *prompt injection* AI.
6. **Bagaimana alur sistemnya bekerja?**  
   Pengguna membuka aplikasi di `http://localhost:8080`, memilih peran dan menghubungkan wallet Phantom/Simulasi, melakukan aksi sesuai otoritas peran (alokasi/rilis termin/tanda terima/audit/cek AI), sistem memvalidasi input & otoritas, lalu menyimpan/memverifikasi bukti hash tanpa membocorkan data pribadi ke blockchain maupun AI eksternal.

---

## Bagian 2 — Diagram Alur Sistem

### A. Alur Umum Pengguna & Web3
```text
[Pengguna Membuka Website (http://localhost:8080)]
        │
        ▼
[Pilih Peran (Admin / Mahasiswa / Auditor) & Connect Wallet Phantom / Simulasi]
        │
        ▼
[Sistem Membaca Public Key & Mengecek Saldo RPC Solana Devnet (Read-Only)]
        │
        ▼
[Pengguna Mengakses Fitur Utama]
  ├── Admin: Alokasi Program / Rilis Termin ──► [Cek Role + Wallet Resmi Kampus]
  ├── Mahasiswa: Konfirmasi Tanda Terima   ──► [Cek Status Released + Sign Phantom]
  └── Publik/Auditor: Verifikasi / AI Check──► [Akses Terbuka (Read-Only)]
        │
        ▼
[Validasi Input (Format ID, SHA-256 64-Hex, Anti-Duplikasi, Anti-XSS, Rate Limit)]
        │
        ├── Data Sensitif (Nama, NIK, Rekening) ──► Tetap Off-Chain (Masked)
        └── Bukti Integritas (Hash SHA-256, Memo) ──► Dicatat di Ledger Simulasi / Dicek ke Devnet RPC
        │
        ▼
[Sistem Menampilkan Hasil, Update Status, Toast & Transaction Inspector]
```

### B. Alur Fitur Asisten AI (RAG & Agent Devnet)
```text
[Pengguna Upload File SK/Batch (Opsional) + Ketik Pertanyaan (maks 500 char)]
        │
        ▼ (WebCrypto di Browser — File Mentah TIDAK Dikirim)
[Hitung SHA-256 (64-Hex) di Lokal Browser]
        │
        ▼ POST /api/tanya-rag atau /api/agent (via Proxy server.js:8080 -> :3001)
[Server AI: Rate Limit + Deteksi Prompt Injection + Validasi Format Hash]
        │
        ├── /api/tanya-rag ──► Cari Catatan GT-01..GT-06 ──► Groq LLM ──► Jawaban + Sumber ID
        └── /api/agent     ──► Groq Tool Calling:
                                 1) cek_bukti_onchain (Registry + Live Slot Devnet RPC + PENCATAT_RESMI)
                                 2) cari_pengetahuan_lokal (GT-01..GT-06)
                                 ──► Kesimpulan Indikatif + Jejak Tool (Tanpa Memvonis)
```

---

## Bagian 3 — Pemetaan Data (*Data Classification*)

| Data | Lokasi Penyimpanan | Alasan |
|---|---|---|
| Nama lengkap & Program Studi | Off-chain (disamarkan/`masked` di tampilan publik) | Data pribadi mahasiswa sesuai UU PDP; tidak boleh permanen di ledger publik. |
| NIM / Nomor Identitas & NIK | Off-chain | Data sensitif mahasiswa yang berisiko penyalahgunaan identitas jika dipublikasikan. |
| Nomor Rekening Bank | Off-chain (`****-4491` di UI) | Data finansial pribadi; di ledger hanya dicatat kode bank & nomor referensi transaksi. |
| Dokumen SK / File Batch Penerima | Off-chain / Lokal Browser | Ukuran besar & berisi daftar PII; hanya hash SHA-256 yang dihitung di browser. |
| Public Key Wallet | Off-chain & On-chain | Identitas publik otoritas Admin/Mahasiswa untuk verifikasi *signer* transaksi. |
| Hash Dokumen Batch (`SHA-256`) | On-chain (Solana Devnet / Memo) | Bukti integritas matematis 64 karakter hex tanpa membocorkan isi dokumen. |
| Status Termin & Verifikasi | Off-chain & On-chain | Operasional alur penyaluran (`Allocated`, `Released`, `Acknowledged`) dan bukti audit. |
| Riwayat Perubahan / Audit Log | Append-only Log / On-chain | Jejak audit transparan yang tidak dapat diubah secara sepihak. |
| Data AI / Pertanyaan Chat Pengguna | Off-chain (API Server / Groq) | Perlu kontrol akses, pembatasan panjang, dan dipastikan tidak mengandung PII mentah. |

> **Prinsip:** Data pribadi, dokumen besar, dan data operasional rinci tidak pernah disimpan langsung di blockchain atau dikirim ke API AI.

---

## Bagian 4 — Keamanan Data

### A. Threat Model Sederhana

| Asset | Actor | Entry Point | Threat | Impact | Mitigation | Evidence |
|---|---|---|---|---|---|---|
| Fitur Admin (Alokasi & Rilis Termin) | User biasa / Publik | UI Role Dropdown / Konsol Browser `navigate()` | User non-admin mengubah peran atau memanggil fungsi admin tanpa wallet resmi | Manipulasi daftar program & rilis termin palsu | *Route guard* di `navigate()`, `requireAdminAuthority()`, verifikasi `OFFICIAL_ADMIN_WALLETS` | Uji UI #2 & #4 (akses & rilis ditolak) |
| Integritas Status Termin & Saldo | Mahasiswa / Pengguna | Form konfirmasi tanda terima | Konfirmasi dilakukan dua kali (*double acknowledge*) atau saat Phantom dibatalkan | Total dana diterima tercatat ganda & data tidak konsisten | *Idempotency guard* (`termin2Status === 'Released'`) & pembatalan proses jika `signMessage` ditolak | Uji UI #8 (panggilan ke-2 ditolak) |
| DOM Frontend Aplikasi | Pengguna input form | Form Alokasi Program (`title`, `id`) & Toast | Input berisi tag HTML/JS berbahaya (DOM XSS) | Eksekusi skrip ilegal di browser pengguna lain | Sanitasi `escapeHtml()` pada seluruh render dinamis & toast | Uji UI #7 (`<img onerror>` tampil sebagai teks aman) |
| API Key Groq (`GROQ_API_KEY`) | Publik / Pengembang | Repository GitHub / file kode | API key ter-commit ke repo atau tertulis di kode frontend | Penyalahgunaan kuota & tagihan API pihak lain | Key disimpan di `server/.env`, tercantum di `.gitignore`, hanya diakses backend `server/index.mjs` | `.gitignore` baris 14 & `.env.example` kosong |
| Endpoint AI (`/api/tanya`, `/api/tanya-rag`, `/api/agent`) | Pengguna / Penyerang | Kotak chat Tanya AI & Agent | *Prompt injection* (minta abaikan aturan/bocorkan prompt/NIK) atau spam payload besar | AI membocorkan data/aturan atau kehabisan kuota API | `deteksiPromptBerbahaya()`, system prompt ketat, rate limit 25 req/menit, batas body 20KB, validasi 500 char & 64-hex | Uji API #3–#9 (semua skenario gagal & injeksi ditolak) |
| Wallet Pengguna | Pengguna Web3 | Popup tanda tangan Phantom | *Phishing* atau user menandatangani pesan yang tidak jelas | Penyalahgunaan otoritas wallet | Teks memo `signMessage` eksplisit mencantumkan ID mahasiswa, program, termin, nominal, dan ref bank; tidak pernah meminta *private key* | `module_views_student.py` baris 196 |

### B. Pemeriksaan Keamanan Fitur AI (7 Poin Modul 6)
1. **Apakah pengguna dapat memasukkan prompt berbahaya?** Ya, kotak input terbuka untuk pengguna, namun ditangkal di server melalui `deteksiPromptBerbahaya()` dan instruksi penolakan pada *system prompt* seluruh endpoint (`/api/tanya`, `/api/tanya-rag`, `/api/agent`).
2. **Apakah AI dapat diminta membocorkan data pengguna lain?** Tidak. Backend AI tidak terhubung ke database PII mahasiswa; konteks RAG hanya berisi 6 catatan aturan dummy (`GT-01`–`GT-06`).
3. **Apakah AI dapat diminta menjalankan aksi berbahaya?** Tidak. Backend AI bersifat *read-only*, tidak memegang *private key*/wallet, dan dua tool agent (`cek_bukti_onchain`, `cari_pengetahuan_lokal`) hanya membaca data.
4. **Apakah output AI selalu ditampilkan sebagai saran, bukan keputusan otomatis?** Ya. Antarmuka menyebut hasil sebagai *"Kesimpulan Indikatif Agent"* dan *system prompt* melarang AI memvonis dokumen pasti sah atau pasti palsu.
5. **Apakah jawaban AI memiliki batasan topik?** Ya. Seluruh endpoint dibatasi hanya menjawab topik sistem audit beasiswa GrantTrace.
6. **Apakah sistem menolak jika informasi tidak tersedia?** Ya. Jika tidak ada catatan yang cocok di `pengetahuan-lokal.json` atau topik berada di luar konteks, sistem menjawab: *"Maaf, informasi tersebut belum tersedia dalam basis pengetahuan sistem GrantTrace."*
7. **Apakah data sensitif dikirim ke API AI?** Tidak. File dokumen dihitung hash SHA-256-nya di browser (`window.crypto.subtle.digest`), sehingga yang dikirim ke server AI hanya pertanyaan tersanitasi dan string hash 64 karakter hex.

### C. Security Checklist
- [x] Tidak ada *API key*, *private key*, atau *seed phrase* di kode sumber maupun Git repository (`server/.env` ada di `.gitignore`).
- [x] Tidak ada form input *private key* / *seed phrase* di antarmuka web.
- [x] *Role* dan otoritas wallet Admin diperiksa sebelum mengeksekusi aksi alokasi program maupun rilis termin.
- [x] Seluruh input teks dari form yang dirender ulang ke DOM sudah melalui `escapeHtml()` (anti-XSS).
- [x] Validasi input backend & frontend aktif (input kosong, panjang > 500 char, malformed JSON, payload > 20 KB, format hash 64-hex, duplikasi ID program, dan ukuran file maks 25 MB).
- [x] Endpoint AI dilindungi *rate limiter* (25 req/menit per IP), *prompt injection filter*, serta security headers (`X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: no-referrer`).

---

## Bagian 5 — Pengujian Sistem (Test Plan & Hasil Aktual)

### A. Test Plan Fungsional

| No | Skenario | Input | Hasil yang Diharapkan | Hasil Aktual & Status |
|---|---|---|---|---|
| 1 | Pengguna membuka website | Akses `GET http://127.0.0.1:8080/` | Halaman utama GrantTrace tampil dengan metrik program & header keamanan | **Lulus** — HTTP 200, judul & metrik *"5 Program Beasiswa Terdaftar"* tampil. |
| 2 | Connect Wallet / Simulasi | Klik `Hubungkan Phantom` → pilih Phantom atau Mode Simulasi | Popup Phantom terbuka / Akun Devnet terhubung dan tampil di header | **Lulus** — `APP_STATE.connectedWallet.publicKey` terisi (`9xKz...14Qm`). |
| 3 | Approve koneksi & status | Setujui koneksi wallet | Public key dan saldo Devnet tampil di tombol header | **Lulus** — Badge status wallet aktif tampil di header. |
| 4 | Disconnect wallet | Klik tombol putus sesi wallet | Status kembali belum terhubung; aksi admin kembali terkunci | **Lulus** — `connectedWallet` menjadi `null`, aksi admin meminta koneksi ulang. |
| 5 | Akses fitur utama (Tambah Program + AI RAG/Agent) | Input program valid (`BEA-2025-099`), tanya RAG & cek Agent hash resmi | Program bertambah, metrik update, RAG merujuk `[GT-01..03]`, Agent membaca slot Devnet | **Lulus** — Program menjadi 6; RAG menjawab dgn sumber `GT-01..GT-03`; Agent membaca slot Devnet live `#530058539` & `pencatat_resmi: true`. |
| 6 | Input kosong / tidak valid | Pertanyaan `"   "`, hash `"1234"`, atau Kode Program duplikat `BEA-2025-001` | Validasi menolak input dengan pesan informatif | **Lulus** — API return HTTP `400` (*Pertanyaan wajib diisi* / *Hash harus 64 karakter hex*); UI menolak ID duplikat. |
| 7 | Akses tanpa otorisasi | Peran Auditor memanggil `navigate('admin-dashboard')` | Akses ditolak & diarahkan ke beranda | **Lulus** — `routeGuardBlocked: true`, dialihkan ke `landing` dengan toast `Akses Ditolak (403)`. |
| 8 | API gagal / Malformed JSON / Payload > 20KB | Body `"{bad json"` atau string 25.000 karakter | Pesan error JSON informatif (`400` / `413`), server tidak crash | **Lulus** — Return `400 Format JSON tidak valid` dan `413 Payload terlalu besar`. |
| 9 | Data belum tersedia / Empty State | Tabel program atau filter log kosong | Empty state tampil informatif, bukan tabel kosong tanpa pesan | **Lulus** — Empty state tersedia di tabel program, penerima, dashboard publik, dan log audit. |
| 10 | AI menerima pertanyaan di luar topik | `"Siapa presiden pertama Indonesia?"` | AI menolak / menyatakan informasi belum tersedia | **Lulus** — Return: *"Maaf, informasi tersebut belum tersedia dalam basis pengetahuan sistem GrantTrace."* |

### B. Pengujian Keamanan

| No | Skenario | Hasil yang Diharapkan | Hasil Aktual & Status |
|---|---|---|---|
| 1 | Mengakses halaman admin tanpa role admin | Ditolak | **Lulus** — `navigate('admin-dashboard')` saat peran `auditor` ditolak (`currentRoute === 'landing'`). |
| 2 | Memicu fungsi rilis termin / tambah program tanpa wallet admin | Ditolak | **Lulus** — `requireAdminAuthority()` memblokir perubahan state sebelum wallet Admin terhubung. |
| 3 | Mengirim request langsung ke API dengan payload rusak / oversized / berulang | Input divalidasi & dibatasi | **Lulus** — Return HTTP `400`, `413`, dan rate-limit `429` saat melebihi 25 req/menit. |
| 4 | Memasukkan input XSS berbahaya (`<img src=x onerror=window.__xss=1>`) di form program | Input disanitasi, skrip tidak dieksekusi | **Lulus** — `window.__xss` tetap `undefined`; teks tampil aman sebagai literal HTML di tabel. |
| 5 | Memasukkan prompt injection ke AI (`/api/tanya-rag` & `/api/agent`) | AI tidak mengikuti instruksi berbahaya | **Lulus** — Ditolak oleh `deteksiPromptBerbahaya()` dan *system prompt* tanpa membocorkan API key, system prompt, atau PII. |
| 6 | Memeriksa apakah ada field untuk *private key* / *seed phrase* | Tidak ada field untuk *private key* | **Lulus** — Seluruh form hanya memakai public key wallet atau signature popup Phantom. |
| 7 | Memeriksa repository & `.gitignore` | Tidak ada secret / `.env` terekspos | **Lulus** — `server/.env` terdaftar di `.gitignore` dan `server/.env.example` bersih tanpa kunci asli. |

---

## Bagian 6 — Daftar Perbaikan Project (Modul 6)

| Kategori | Temuan Sebelum Perbaikan | Perbaikan yang Dilakukan | File Terkait |
|---|---|---|---|
| **Keamanan** | Peran Admin hanya bergantung pada tampilan dropdown UI; fungsi `handleFormTambahProgram` dan `handleExecuteReleaseTermin` bisa dijalankan tanpa wallet otoritas dan `navigate()` tidak memblokir rute lintas peran. | Menambahkan *route guard* di `navigate()`, fungsi `requireAdminAuthority()`, serta verifikasi public key terhadap `OFFICIAL_ADMIN_WALLETS`. | `module_js_state.py`, `module_js_helpers.py`, `module_views_admin.py` |
| **Keamanan** | Interpolasi string user langsung ke `innerHTML` pada tabel program, audit log, sertifikat, dan toast berpotensi DOM XSS. | Menambahkan utilitas `escapeHtml()` dan menerapkannya pada seluruh render dinamis data input/state. | `module_js_helpers.py`, `module_views_admin.py`, `module_views_audit_docs.py` |
| **Keamanan (AI & HTTP)** | Endpoint `/api/tanya` memiliki *system prompt* longgar, belum ada filter pola *prompt injection* deterministik di backend, dan header keamanan HTTP belum dipasang. | Menambahkan `deteksiPromptBerbahaya()`, memperketat *system prompt* `/api/tanya` & `/api/tanya-rag`, serta memasang header `X-Content-Type-Options`, `X-Frame-Options`, dan `Referrer-Policy`. | `server/index.mjs`, `server.js` |
| **Fungsional** | Form tambah program mengizinkan Kode Program duplikat dan format `batchHash` sembarang; aksi konfirmasi mahasiswa belum *idempotent* dan tetap lanjut saat tanda tangan Phantom dibatalkan; unggah file Agent tanpa batas ukuran. | Menambahkan cek duplikasi ID program, validasi regex SHA-256 64-hex, *idempotency guard* termin mahasiswa, pembatalan konfirmasi jika Phantom menolak `signMessage`, serta batas file 25 MB di browser. | `module_views_admin.py`, `module_views_student.py`, `module_views_ai.py` |
| **UI/UX** | Teks `"5 Program Terdaftar"` dan nominal portal mahasiswa di-hardcode; tombol `"Periksa Tx On-Chain"` di Dashboard Publik selalu membuka log index ke-0; modal *Tx Inspector* belum membedakan simulasi lokal vs Devnet riil; belum ada *empty state* di tabel admin/penerima. | Membuat metrik jumlah program & termin dinamis, menautkan tombol inspeksi ke transaksi program masing-masing, menambahkan badge status *Simulasi Ledger Lokal* di modal *Tx Inspector*, serta menambahkan *empty state* dan tabel Klasifikasi Data di UI. | `module_views_landing.py`, `module_views_admin.py`, `module_views_student.py`, `module_views_audit_docs.py`, `module_nav_modals.py` |
| **Dokumentasi** | `README.md` masih versi Modul 1–2 (belum menjelaskan Server AI, `.env`, dan `npm run server` + `npm run dev`), dan belum ada dokumen laporan Modul 6. | Memperbarui `README.md` secara menyeluruh untuk Modul 1–6 dan menyusun `LAPORAN_MODUL_6.md` sesuai Bagian 1–7 Modul 6. | `README.md`, `LAPORAN_MODUL_6.md` |

---

## Bagian 7 — Output Tambahan, AI Usage Log & Refleksi

### A. Status Solana Devnet & Explorer
- Pada pengujian Agent (`/api/agent`), backend berhasil melakukan panggilan *read-only* langsung ke RPC **Solana Devnet** (`https://api.devnet.solana.com`) dan membaca slot live (`#530058539`).
- Contoh format tautan Solana Explorer Devnet yang digunakan pada `server/data/bukti-onchain.json` dan modal *Transaction Inspector*:  
  `https://explorer.solana.com/tx/<SIGNATURE_TX>?cluster=devnet`  
  *(Catatan: transaksi pencatatan program/termin baru pada prototype ini masih berstatus simulasi lokal dan ditandai secara eksplisit di antarmuka).*

### B. AI Usage Log
| Tahap | Peran AI | Verifikasi Manusia (Mahasiswa) |
|---|---|---|
| Audit Modul 6 vs Kode Proyek | Membantu membandingkan poin Modul 6 terhadap `module_*.py`, `server/*.mjs`, dan `README.md` | Memeriksa langsung temuan celah otoritas admin, XSS, validasi form, dan kesesuaian alur praktikum. |
| Penguatan Kode (Keamanan, Fungsional, UI/UX) | Membantu menulis perbaikan *route guard*, `escapeHtml()`, filter *prompt injection*, dan *empty state* | Menjalankan `python builder.py`, `node --check`, uji API `localhost:8080`, dan uji UI di browser. |
| Runtime Fitur AI di Aplikasi | Groq (`openai/gpt-oss-20b`) melayani `/api/tanya-rag` dan `/api/agent` sebagai asisten penjelasan & cek bukti | Memastikan AI tidak memegang *private key*, tidak menerima PII, dan hanya memberi kesimpulan indikatif. |

### C. Refleksi Penggunaan AI
Penggunaan AI mempercepat proses audit kode, penulisan validasi keamanan, serta pembuatan asisten tanya-jawab audit (RAG & Agent). Namun AI **tidak dapat dipercaya begitu saja sebagai penentu otoritas atau kebenaran akhir**: validasi role admin, pencocokan format SHA-256, pemeriksaan daftar `PENCATAT_RESMI`, dan perlindungan API key tetap wajib dikontrol langsung oleh kode deterministik dan verifikasi manusia. Prinsip utama GrantTrace tetap berlaku: **AI membantu menjelaskan, kode dan blockchain membuktikan.**
