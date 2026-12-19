# Naskah Presentasi & Panduan Pitch Deck — GrantTrace (Modul 7)

> **Proyek:** GrantTrace — *Decentralized Education Grant Audit Trail*  
> **Pengusul:** Aulia Rachman (`NIM: G.231.24.0065`)  
> **Mata Kuliah:** Praktikum Keamanan Data dan Blockchain (Modul 7: *How to Make a Good Pitch Deck*)  
> **File Slide:** `Pitch-Deck-GrantTrace-Modul7.pptx` (10 Slide, 16:9, dilengkapi *Speaker Notes* di tiap slide)  
> **Repository:** `https://github.com/rachman-maker/granttrace`  
> **Target Durasi Presentasi:** 5–7 Menit (Pitch + Demo Singkat 6 Langkah)

---

## A. Cek Kesesuaian terhadap 6 Prinsip Presentasi Modul 7

| Poin Modul 7 | Implementasi pada Pitch GrantTrace |
|---|---|
| **1. Mulai dengan Masalah** | Presentasi dibuka dengan cerita nyata penyaluran beasiswa kampus yang sulit diaudit dan rentan manipulasi *spreadsheet*, bukan langsung membahas istilah teknis blockchain. |
| **2. Jelaskan Solusi dengan Sederhana** | Memakai formula kalimat Modul 7: *"Kami membangun **GrantTrace** untuk membantu **admin kampus, mahasiswa penerima, dan donatur** membuktikan keaslian penyaluran beasiswa secara transparan tanpa membuka data pribadi."* |
| **3. Tunjukkan Demo, Bukan Hanya Slide** | Skenario demo live 6 langkah disiapkan langsung di aplikasi `http://localhost:8080` (beranda → Hubungkan Phantom wajib → input program baru + hash SHA-256 otomatis & sign Phantom → cek Log On-Chain & Verifikasi Beasiswa realtime → tanya Asisten AI). |
| **4. Jelaskan Blockchain dengan Jujur** | Menegaskan bahwa **tidak semua data** masuk blockchain: hanya **hash SHA-256**, kode program, status termin, dan *public key signer* yang dicatat via Phantom; PII mahasiswa tetap **off-chain**. |
| **5. Akui Keterbatasan** | Menyampaikan secara terbuka bahwa data mahasiswa masih dummy (`MHS-001`–`MHS-004`), sinkronisasi ledger realtime masih memakai backend JSON/SSE & `LocalStorage` sebelum deploy *smart contract* Anchor di fase 3 bulan, sementara Phantom mengirim SPL Memo Devnet saat saldo SOL cukup (atau fallback `Ed25519 signMessage` saat 0 SOL). |
| **6. Akhiri dengan Call to Action** | Ditutup dengan ajakan kolaborasi *pilot* kampus dan QR Code langsung menuju repository GitHub. |

---

## B. Naskah Presentasi Lengkap Per Slide (± 5–7 Menit)

### Slide 1 — Judul *(± 30 detik)*
> *"Selamat pagi/siang Bapak/Ibu dosen pengampu, juri, dan rekan-rekan sekalian. Setiap tahun, ratusan juta rupiah dana beasiswa kampus disalurkan kepada mahasiswa. Namun ketika mahasiswa menunggu kejelasan pencairan, atau ketika donatur ingin memastikan dananya benar-benar tersalurkan sesuai SK awal, pencatatan berbasis spreadsheet internal sering kali sulit diverifikasi secara terbuka. Perkenalkan, saya **Aulia Rachman** (`G.231.24.0065`), pengembang **GrantTrace** — platform jejak rekam audit penyaluran beasiswa kampus yang transparan, menjaga privasi data pribadi, dan dapat diverifikasi berbasis Solana Devnet serta Asisten AI."*

### Slide 2 — Masalah *(± 40 detik)*
> *"Mari kita lihat masalah nyatanya dalam tiga poin. Pertama, **apa yang terjadi?** Pencatatan manual atau spreadsheet internal bersifat tamper-prone — nominal maupun status bisa diubah diam-diam tanpa meninggalkan jejak audit kriptografis. Kedua, **siapa yang mengalaminya?** Tiga pihak sekaligus: mahasiswa yang sering tidak punya kepastian jadwal termin, admin kampus yang kerepotan membuktikan akuntabilitas saat audit, dan donatur atau auditor eksternal yang tidak bisa memverifikasi penyaluran secara mandiri. Ketiga, **mengapa ini penting?** Tanpa transparansi, kepercayaan publik menurun; tetapi jika daftar nama, NIK, dan nomor rekening mahasiswa dipublikasikan mentah-mentah, itu justru melanggar privasi dan UU PDP No. 27 Tahun 2022."*

### Slide 3 — Solusi *(± 35 detik)*
> *"Oleh karena itu, kami membangun **GrantTrace** untuk membantu **admin kampus, mahasiswa penerima, dan donatur** menyelesaikan masalah ketidakterbukaan dan kerentanan manipulasi audit penyaluran beasiswa. Ada empat fitur utama yang sudah berjalan di prototype kami: pertama, alokasi program dengan penghitungan hash SHA-256 otomatis di browser dari data yang baru diisi; kedua, rilis termin bertahap yang dijaga otoritas wallet Phantom Admin; ketiga, konfirmasi digital tanda terima oleh mahasiswa via Phantom Wallet secara realtime; dan keempat, dashboard verifikasi publik beserta Asisten Audit AI berbasis RAG dan Agent."*

### Slide 4 — Target Pengguna *(± 35 detik)*
> *"Sistem kami melayani tiga peran pengguna utama. Pertama, **Admin Keuangan Kampus** sebagai penerbit yang wajib menghubungkan ekstensi Phantom Wallet saat memulai untuk mengalokasikan program dan merilis termin secara berurutan. Kedua, **Mahasiswa Penerima** yang memantau milestone pencairan Termin 1 hingga Termin 3 dan menandatangani bukti tanda terima digital via Phantom. Ketiga, **Auditor, Donatur, dan Publik** yang dapat langsung memeriksa program terbaru di Verifikasi Beasiswa, Log On-Chain realtime, Transaction Inspector, maupun Asisten AI secara permissionless tanpa perlu membuat akun."*

### Slide 5 — Mengapa Web3? *(± 45 detik)*
> *"Mengapa di sini kami memerlukan blockchain, dan bukan sekadar database biasa? Kami menggunakan blockchain secara jujur dan proporsional: kami **hanya** menyimpan bukti kriptografis dan status penting di on-chain — yaitu **hash SHA-256 daftar penerima**, kode program, status termin (`Allocated`, `Released`, `Acknowledged`), serta public key wallet penandatangan dan timestamp. Sementara itu, data pribadi seperti nama lengkap, NIM, NIK, nomor rekening bank, dan file SK mentah tetap disimpan **off-chain** dan disamarkan di antarmuka publik demi privasi sesuai UU PDP serta efisiensi biaya. Dengan cara ini, pemilik server tidak bisa mengubah riwayat audit secara diam-diam."*

### Slide 6 — Alur Sistem *(± 40 detik)*
> *"Alur sistem GrantTrace berjalan realtime dalam enam langkah sederhana. Pertama, Admin menginput program baru dan browser langsung menghitung hash SHA-256 daftar penerima secara otomatis via WebCrypto — jadi file PII tidak pernah dikirim ke mana pun. Kedua, payload program & hash ditandatangani via Phantom Wallet (SPL Memo Devnet jika bersaldo SOL, atau Ed25519 signMessage jika 0 SOL) lalu disinkronkan realtime lewat SSE & LocalStorage ke Log On-Chain dan Verifikasi Beasiswa. Ketiga, admin merilis termin menjadi `Released`. Keempat, mahasiswa menerima dana dan menandatangani pesan konfirmasi lewat Phantom Wallet sehingga status menjadi `Acknowledged`. Kelima, donatur atau auditor langsung melihat program & tanda tangan digital terbaru di Verifikasi Beasiswa dan Transaction Inspector. Keenam, pengguna dapat mengecek hash dokumen melalui Asisten AI Agent yang mengenali wallet Admin terbaru dan live slot Solana Devnet."*

### Slide 7 — Keunggulan Kompetitif & Keamanan *(± 40 detik)*
> *"Apa yang membuat GrantTrace berbeda? Ada empat keunggulan teknis utama yang juga sudah kami perkuat dan uji pada Modul 6. Pertama, **Zero-PII** dan nol penyimpanan private key atau seed phrase. Kedua, **Dual-Acknowledgment dengan proteksi idempotency**, sehingga konfirmasi tanda terima tidak bisa dilakukan dua kali atau dimanipulasi sepihak. Ketiga, **Asisten AI yang terkendali**: backend AI bersifat read-only, merujuk catatan lokal `GT-01`–`GT-06`, dilindungi filter prompt injection serta rate limiter 25 request per menit, dan selalu memberi kesimpulan indikatif tanpa memvonis. Keempat, sistem sudah lulus **10 uji fungsional dan 7 uji keamanan**, termasuk route guard lintas peran dan sanitasi anti-XSS `escapeHtml()`."*

### Slide 8 — Skenario Demo Live & Model Keberlanjutan *(± 1 menit — sambil demo)*
> *"Izinkan saya mendemokan alur prototype GrantTrace secara langsung dalam enam langkah:*
> 1. *Buka halaman utama aplikasi di `http://localhost:8080` — terlihat 5 program terdaftar dan metrik dana real-time.*
> 2. *Hubungkan ekstensi **Phantom Wallet** yang wajib aktif saat memulai (mode simulasi telah dihapus).*
> 3. *Setelah terhubung, public key Phantom dan saldo **Solana Devnet** langsung tampil di header.*
> 4. *Saya jalankan fitur utama: Admin menambah beasiswa baru (hash SHA-256 otomatis dihitung dari data baru lalu ditandatangani Phantom) & rilis termin, atau Mahasiswa menandatangani konfirmasi penerimaan di Portal Mahasiswa.*
> 5. *Secara realtime, hasilnya langsung tampil di **Log Transaksi On-Chain** dan **Verifikasi Beasiswa** lengkap dengan tanda tangan digital Admin & Mahasiswa.*
> 6. *Terakhir, di menu **Asisten AI**, saya masukkan pertanyaan audit dan hash dokumen — AI RAG menjawab berdasarkan catatan `GT-01`–`GT-06` dan AI Agent langsung membaca slot live dari Solana Devnet.*
>
> *Dari sisi keberlanjutan, GrantTrace dirancang dengan model **freemium** untuk organisasi kemahasiswaan dan **lisensi tahunan B2B** bagi biro kemahasiswaan kampus atau yayasan beasiswa, dengan biaya transaksi on-chain sangat rendah karena hanya hash dan status yang dicatat."*

### Slide 9 — Roadmap & Keterbatasan Jujur *(± 35 detik)*
> *"Kami juga menyampaikan keterbatasan prototype ini secara jujur. Saat ini data mahasiswa (`MHS-001`–`MHS-004`) masih bersifat dummy, dan sinkronisasi ledger realtime masih disimpan di state backend JSON/SSE serta `LocalStorage` sebelum deploy smart contract Anchor di fase 3 bulan. Sementara itu, koneksi **Phantom Wallet** sudah wajib tanpa mode simulasi, tanda tangan kriptografis Ed25519 sudah aktif, dan transaksi SPL Memo Devnet langsung berjalan saat wallet memiliki saldo SOL Devnet. Dalam **3 bulan** kami menargetkan deploy smart contract **Anchor/Rust** ke Solana Devnet, **6 bulan** integrasi database off-chain terenkripsi dan audit keamanan, serta **12 bulan** uji coba pilot bersama organisasi atau biro beasiswa kampus."*

### Slide 10 — Tim & Call to Action *(± 25 detik)*
> *"Sebagai penutup, kami percaya verifikasi penyaluran beasiswa tidak harus rumit dan tidak harus mengorbankan privasi mahasiswa. GrantTrace membantu institusi membangun kepercayaan melalui bukti kriptografis yang dapat diverifikasi. Silakan scan QR Code pada layar untuk melihat source code dan dokumentasi lengkap kami di GitHub (`github.com/rachman-maker/granttrace`). Saya Aulia Rachman siap menerima masukan, kolaborasi pengembangan, maupun pertanyaan teknis dari Bapak/Ibu juri. Terima kasih."*

---

## C. Panduan Persiapan Demo Live (Checklist Sebelum Presentasi)

1. Pastikan `server/.env` sudah terisi `GROQ_API_KEY` yang valid dan `SOLANA_RPC_URL=https://api.devnet.solana.com`.
2. Jalankan **Server AI** di Terminal 1:
   ```bash
   npm run server
   ```
   Pastikan muncul: `Server AI jalan di http://127.0.0.1:3001`
3. Jalankan **Web Server & Reverse Proxy** di Terminal 2:
   ```bash
   npm run dev
   ```
   Pastikan muncul: `GrantTrace Web Server Aktif` di `http://localhost:8080`
4. Buka `http://localhost:8080` di browser sebelum giliran presentasi, pastikan status koneksi AI (`/api/health`) aktif, dan siapkan 1 file contoh (PDF/CSV dummy) untuk di-hash lokal saat demo AI Agent.

---

## D. Antisipasi Pertanyaan Teknis Juri / Investor (Q&A Defense)

1. **Mengapa memilih Solana (Devnet) dibandingkan Ethereum atau database SQL biasa?**  
   *Jawaban:* Database SQL biasa memberi otoritas penuh kepada pengelola server untuk mengubah catatan historis secara diam-diam. Solana dipilih karena memiliki finalitas cepat dan biaya transaksi sangat rendah (fraksi sen), cocok untuk pencatatan frekuensi bukti hash & status termin beasiswa tanpa membebani anggaran operasional kampus.

2. **Bagaimana jika Admin memasukkan daftar penerima palsu sejak awal sebelum di-hash?**  
   *Jawaban:* Blockchain menjamin integritas *setelah* hash dicatat (*tamper-evident*), bukan menggantikan verifikasi administratif awal. Namun karena hash batch SK awal langsung dikunci publik, perubahan sekecil apa pun pada daftar penerima setelah SK terbit akan menghasilkan hash SHA-256 yang berbeda. Selain itu, fitur **Dual-Acknowledgment** memastikan mahasiswa penerima riil juga ikut menandatangani tanda terima di sisi akhir.

3. **Bagaimana GrantTrace menjamin kepatuhan terhadap UU PDP No. 27 Tahun 2022?**  
   *Jawaban:* Melalui prinsip **Zero-PII on-chain**. File SK/daftar penerima di-hash secara lokal di browser menggunakan Web Crypto API (`crypto.subtle.digest('SHA-256')`), sehingga isi file mentah tidak pernah dikirim ke blockchain maupun ke server AI Groq. Pada UI publik, nama, NIM, dan nomor rekening disamarkan (`masked`, misalnya `****-4491`).

4. **Bagaimana jika Asisten AI berhalusinasi atau diserang *prompt injection*?**  
   *Jawaban:* Server AI (`/api/tanya`, `/api/tanya-rag`, `/api/agent`) bersifat *read-only*, tidak memiliki wallet/private key, dibatasi *rate limiter* 25 req/menit, batas payload 20 KB, dan filter deterministik `deteksiPromptBerbahaya()`. Untuk RAG, jawaban dibatasi hanya pada catatan `GT-01`–`GT-06`, dan hasil AI Agent selalu ditampilkan sebagai **Kesimpulan Indikatif** (bukan keputusan hukum/vonis otomatis).

5. **Bagian mana yang sudah benar-benar live dan bagian mana yang masih sinkronisasi lokal?**  
   *Jawaban (Jujur sesuai Modul 7):* Koneksi wajib ekstensi **Phantom Wallet** (tanpa mode simulasi), penghitungan hash SHA-256 WebCrypto di browser, tanda tangan digital Phantom (`SPL Memo` Devnet jika bersaldo SOL / `Ed25519 signMessage` jika 0 SOL), sinkronisasi realtime (`SSE /api/ledger/stream` + `LocalStorage`), layanan AI Groq (RAG + Tool Calling), dan pembacaan slot/saldo RPC ke `https://api.devnet.solana.com` sudah **live**. Sementara data mahasiswa (`MHS-001`–`MHS-004`) masih dummy dan ledger bersama masih tersimpan di backend JSON/LocalStorage sebelum deploy smart contract Anchor pada fase 3 bulan.
