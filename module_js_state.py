# -*- coding: utf-8 -*-

JS_STATE = """
  // ==========================================
  // GRANTTRACE STATE & DATA STORE (MODUL 1 - 6)
  // ==========================================
  const OFFICIAL_ADMIN_WALLETS = [
    "9xKz6jW4vYq9Nm8Bv6Fk5tV2xXy3qZn7Mp2Lm4Qq14Qm",
    "4jVw7bN3xP8zKy6Tm9Lq2Rt5vYw1aBv8Nc3Mq6Xz91Wk"
  ];

  const APP_STATE = {
    currentRole: 'admin',
    currentRoute: 'landing',
    connectedWallet: null,
    currentSlot: 312854920,
    activeTxInspector: null,
    latestProgramId: null,
    latestTxSig: null,
    lastSyncAt: null,
    realtimeConnected: false,
    registeredAdminWallets: [...OFFICIAL_ADMIN_WALLETS],

    // 5 Scholarship Programs
    programs: [
      {
        id: "BEA-2025-001",
        title: "Beasiswa Prestasi Akademik Unggulan 2025",
        category: "Prestasi",
        totalFund: 180000000,
        quota: 30,
        fundPerStudent: 6000000,
        terminsTotal: 3,
        terminsReleased: 1, // Termin 1 released, termin 2 ready
        status: "Aktif",
        batchHash: "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        authority: "9xKz6jW4vYq9Nm8Bv6Fk5tV2xXy3qZn7Mp2Lm4Qq14Qm",
        createdDate: "2025-01-15",
        description: "Bantuan UKT dan biaya hidup bagi mahasiswa berprestasi IPK >= 3.75 Fakultas TIK."
      },
      {
        id: "BEA-2025-002",
        title: "Beasiswa Afirmasi KIP-Kuliah Perintis 2025",
        category: "Afirmasi",
        totalFund: 250000000,
        quota: 50,
        fundPerStudent: 5000000,
        terminsTotal: 3,
        terminsReleased: 1,
        status: "Aktif",
        batchHash: "7d1a54127b222502f5b79b5fb0803061152a44f92b37e23c65dd0f32957ff417",
        authority: "9xKz6jW4vYq9Nm8Bv6Fk5tV2xXy3qZn7Mp2Lm4Qq14Qm",
        createdDate: "2025-02-01",
        description: "Bantuan pendidikan untuk mahasiswa dari daerah 3T dan keluarga prasejahtera."
      },
      {
        id: "BEA-2025-003",
        title: "Hibah Riset Skripsi & Inovasi Web3",
        category: "Riset",
        totalFund: 75000000,
        quota: 15,
        fundPerStudent: 5000000,
        terminsTotal: 2,
        terminsReleased: 0,
        status: "Allocated",
        batchHash: "9f83c60517b4d07f5b392c7335b7f9d6f302061fce0df848e0116407b4632451",
        authority: "9xKz6jW4vYq9Nm8Bv6Fk5tV2xXy3qZn7Mp2Lm4Qq14Qm",
        createdDate: "2025-02-18",
        description: "Pendanaan eksperimen capstone project, smart contract auditing, dan dApps."
      },
      {
        id: "BEA-2024-010",
        title: "Beasiswa Alumni Peduli Almamater 2024",
        category: "Alumni",
        totalFund: 80000000,
        quota: 20,
        fundPerStudent: 4000000,
        terminsTotal: 2,
        terminsReleased: 2,
        status: "Selesai",
        batchHash: "ef2d127de37b942baad06145e54b0c619a1f22327b2ebbcfbec78f5564afe39d",
        authority: "4jVw7bN3xP8zKy6Tm9Lq2Rt5vYw1aBv8Nc3Mq6Xz91Wk",
        createdDate: "2024-08-10",
        description: "Donasi ikatan alumni bagi mahasiswa tingkat akhir yang menyusun tugas akhir."
      },
      {
        id: "BEA-2024-011",
        title: "Bantuan Prestasi Atlet & Seni Kreatif",
        category: "Bakat",
        totalFund: 25000000,
        quota: 5,
        fundPerStudent: 5000000,
        terminsTotal: 1,
        terminsReleased: 1,
        status: "Selesai",
        batchHash: "3a9f0e8a7c2b5d4e1f8a9c0b2d3e4f5a6b7c8d9e0f1a2b3c4d5e6f7a8b9c0d1e",
        authority: "4jVw7bN3xP8zKy6Tm9Lq2Rt5vYw1aBv8Nc3Mq6Xz91Wk",
        createdDate: "2024-09-01",
        description: "Penghargaan bagi delegasi mahasiswa juara Pekan Ilmiah & Seni Nasional."
      }
    ],

    // Beneficiaries (Zero PII on-chain, masked display)
    beneficiaries: [
      {
        id: "MHS-001",
        name: "Aulia Rachman",
        maskedName: "Au*** Ra*****",
        nim: "G.231.24.0065",
        maskedNim: "G.231.24.0065",
        prodi: "Teknik Informatika",
        semester: 4,
        programId: "BEA-2025-001",
        bankName: "Bank Mandiri",
        maskedAccount: "136-00-****-4491",
        termin1Status: "Acknowledged",
        termin2Status: "Released", // Ready to be signed by Aulia Rachman!
        termin3Status: "Allocated",
        totalDisbursed: 2000000,
        totalAllocated: 6000000,
        isCurrentUser: true
      },
      {
        id: "MHS-002",
        name: "Siti Nurhaliza",
        maskedName: "Si** Nu******",
        nim: "G.231.24.0088",
        maskedNim: "G.231.24.0088",
        prodi: "Sistem Informasi",
        semester: 4,
        programId: "BEA-2025-001",
        bankName: "Bank BNI",
        maskedAccount: "098-12-****-8812",
        termin1Status: "Acknowledged",
        termin2Status: "Released",
        termin3Status: "Allocated",
        totalDisbursed: 2000000,
        totalAllocated: 6000000,
        isCurrentUser: false
      },
      {
        id: "MHS-003",
        name: "Budi Santoso",
        maskedName: "Bu** Sa*****",
        nim: "G.231.23.0112",
        maskedNim: "G.231.23.0112",
        prodi: "Ilmu Komunikasi",
        semester: 6,
        programId: "BEA-2025-002",
        bankName: "Bank BRI",
        maskedAccount: "330-10-****-1029",
        termin1Status: "Acknowledged",
        termin2Status: "Allocated",
        termin3Status: "Allocated",
        totalDisbursed: 1660000,
        totalAllocated: 5000000,
        isCurrentUser: false
      },
      {
        id: "MHS-004",
        name: "Dewi Lestari",
        maskedName: "De** Le*****",
        nim: "G.231.24.0042",
        maskedNim: "G.231.24.0042",
        prodi: "Teknik Informatika",
        semester: 4,
        programId: "BEA-2025-003",
        bankName: "Bank BCA",
        maskedAccount: "822-01-****-9921",
        termin1Status: "Allocated",
        termin2Status: "Allocated",
        termin3Status: "-",
        totalDisbursed: 0,
        totalAllocated: 5000000,
        isCurrentUser: false
      }
    ],

    // On-Chain Audit Trail Logs (Solana Devnet Finalized)
    auditLogs: [
      {
        txSig: "5UxN8jK4wVq9Nm8Bv6Fk5tV2xXy3qZn7Mp2Lm4Qq14Qm9LwK7jF2aZ8rN1mB3vC5x",
        slot: 312854821,
        timestamp: "2025-03-20 14:32:10 UTC",
        action: "RELEASE_TERMIN",
        programId: "BEA-2025-001",
        termin: 2,
        amount: 60000000,
        authority: "9xKz6jW4vYq9Nm8Bv6Fk5tV2xXy3qZn7Mp2Lm4Qq14Qm",
        signerLabel: "Admin Kampus (Issuer)",
        payloadMemo: {
          app: "GrantTrace",
          ver: "1.0",
          act: "RELEASE_TERMIN",
          pid: "BEA-2025-001",
          trm: 2,
          amt: 60000000,
          cnt: 30,
          bth: "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
          ts: 1742481130
        }
      },
      {
        txSig: "3mFk9pL2vXw7bN3xP8zKy6Tm9Lq2Rt5vYw1aBv8Nc3Mq6Xz91Wk4jVw7bN3xP8zK",
        slot: 312842109,
        timestamp: "2025-03-16 09:15:42 UTC",
        action: "ACKNOWLEDGE_GRANT",
        programId: "BEA-2025-001",
        termin: 1,
        amount: 2000000,
        authority: "7qPn8vXw3bN2xM9Lq4Rt6vYw1aBv8Nc3Mq5Xz92Wk8La",
        signerLabel: "Aulia Rachman (MHS-001)",
        payloadMemo: {
          app: "GrantTrace",
          ver: "1.0",
          act: "ACKNOWLEDGE_GRANT",
          pid: "BEA-2025-001",
          mhs: "MHS-001",
          trm: 1,
          amt: 2000000,
          bnk: "Mandiri",
          ref: "TRF-MDR-20250316-00412",
          ts: 1742116542
        }
      },
      {
        txSig: "4nLq2Rt5vYw1aBv8Nc3Mq6Xz91Wk4jVw7bN3xP8zKy6Tm9Lq2Rt5vYw1aBv8Nc3M",
        slot: 312839442,
        timestamp: "2025-03-15 16:40:05 UTC",
        action: "RELEASE_TERMIN",
        programId: "BEA-2025-001",
        termin: 1,
        amount: 60000000,
        authority: "9xKz6jW4vYq9Nm8Bv6Fk5tV2xXy3qZn7Mp2Lm4Qq14Qm",
        signerLabel: "Admin Kampus (Issuer)",
        payloadMemo: {
          app: "GrantTrace",
          ver: "1.0",
          act: "RELEASE_TERMIN",
          pid: "BEA-2025-001",
          trm: 1,
          amt: 60000000,
          cnt: 30,
          bth: "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
          ts: 1742056805
        }
      },
      {
        txSig: "2bWv8Nc3Mq6Xz91Wk4jVw7bN3xP8zKy6Tm9Lq2Rt5vYw1aBv8Nc3Mq6Xz91Wk4jV",
        slot: 312798120,
        timestamp: "2025-02-18 11:20:18 UTC",
        action: "ALLOCATE_PROGRAM",
        programId: "BEA-2025-003",
        termin: 0,
        amount: 75000000,
        authority: "9xKz6jW4vYq9Nm8Bv6Fk5tV2xXy3qZn7Mp2Lm4Qq14Qm",
        signerLabel: "Admin Kampus (Issuer)",
        payloadMemo: {
          app: "GrantTrace",
          ver: "1.0",
          act: "ALLOCATE_PROGRAM",
          pid: "BEA-2025-003",
          ttl: "Hibah Riset Skripsi & Inovasi Web3",
          tot: 75000000,
          qta: 15,
          trm: 2,
          bth: "9f83c60517b4d07f5b392c7335b7f9d6f302061fce0df848e0116407b4632451",
          ts: 1739877618
        }
      },
      {
        txSig: "8jF2aZ8rN1mB3vC5x5UxN8jK4wVq9Nm8Bv6Fk5tV2xXy3qZn7Mp2Lm4Qq14Qm9Lw",
        slot: 312720455,
        timestamp: "2025-02-01 10:00:12 UTC",
        action: "ALLOCATE_PROGRAM",
        programId: "BEA-2025-002",
        termin: 0,
        amount: 250000000,
        authority: "9xKz6jW4vYq9Nm8Bv6Fk5tV2xXy3qZn7Mp2Lm4Qq14Qm",
        signerLabel: "Admin Kampus (Issuer)",
        payloadMemo: {
          app: "GrantTrace",
          ver: "1.0",
          act: "ALLOCATE_PROGRAM",
          pid: "BEA-2025-002",
          ttl: "Beasiswa Afirmasi KIP-Kuliah Perintis 2025",
          tot: 250000000,
          qta: 50,
          trm: 3,
          bth: "7d1a54127b222502f5b79b5fb0803061152a44f92b37e23c65dd0f32957ff417",
          ts: 1738404012
        }
      },
      {
        txSig: "9Lm4Qq14Qm9LwK7jF2aZ8rN1mB3vC5x5UxN8jK4wVq9Nm8Bv6Fk5tV2xXy3qZn7M",
        slot: 312680100,
        timestamp: "2025-01-15 08:45:00 UTC",
        action: "ALLOCATE_PROGRAM",
        programId: "BEA-2025-001",
        termin: 0,
        amount: 180000000,
        authority: "9xKz6jW4vYq9Nm8Bv6Fk5tV2xXy3qZn7Mp2Lm4Qq14Qm",
        signerLabel: "Admin Kampus (Issuer)",
        payloadMemo: {
          app: "GrantTrace",
          ver: "1.0",
          act: "ALLOCATE_PROGRAM",
          pid: "BEA-2025-001",
          ttl: "Beasiswa Prestasi Akademik Unggulan 2025",
          tot: 180000000,
          qta: 30,
          trm: 3,
          bth: "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
          ts: 1736930700
        }
      }
    ],

    // Modul 1 STRIDE Threat Analysis Matrix
    strideThreats: [
      {
        category: "Spoofing (Pemalsuan Identitas)",
        threat: "Pihak luar atau staf unauthorized mencoba mengatasnamakan Admin Kampus untuk mengunggah alokasi dana fiktif.",
        impact: "Tinggi",
        mitigation: "Setiap transaksi on-chain wajib ditandatangani secara kriptografis oleh Private Key ed25519 milik Admin Kampus yang terdaftar pada Program Derived Address (PDA) smart contract.",
        status: "Mitigated (Solana Keypair ed25519)"
      },
      {
        category: "Tampering (Manipulasi Data)",
        threat: "Oknum mengubah jumlah nominal pencairan, menambahkan nama mahasiswa siluman, atau memotong termin di tengah jalan.",
        impact: "Kritis",
        mitigation: "Buku besar terdistribusi Solana bersifat append-only dan immutable. Daftar penerima diikat dalam batch hash SHA-256 yang ditanam pada transaksi alokasi.",
        status: "Mitigated (Immutable Ledger & Merkle Hash)"
      },
      {
        category: "Repudiation (Penyangkalan Tindakan)",
        threat: "Admin mengklaim sudah mentransfer dana padahal belum, atau mahasiswa menyangkal telah menerima dana beasiswa.",
        impact: "Sedang",
        mitigation: "Dua lapis pengakuan: (1) Bukti mutasi perbankan dengan kode referensi unik, dan (2) Penandatanganan digital tanda terima oleh mahasiswa via wallet Web3.",
        status: "Mitigated (Dual Acknowledgment Proof)"
      },
      {
        category: "Information Disclosure (Kebocoran Privasi)",
        threat: "Data pribadi sensitif mahasiswa (Nama lengkap, NIK, No Rekening, Saldo) terekspos ke publik melalui blockchain explorer.",
        impact: "Kritis",
        mitigation: "Arsitektur Zero PII on-chain: Data sensitif disimpan di database off-chain terenkripsi (PostgreSQL). Hanya metadata publik dan hash SHA-256 yang diunggah ke blockchain.",
        status: "Mitigated (UU PDP & GDPR Compliant)"
      },
      {
        category: "Denial of Service (Gangguan Layanan)",
        threat: "Lonjakan trafik atau serangan spam transaksi memblokir audit atau proses rilis termin beasiswa.",
        impact: "Rendah",
        mitigation: "Solana throughput tinggi (~65,000 TPS) dengan arsitektur Proof of History (PoH) dan biaya transaksi rent-exempt yang minimal (0.000005 SOL).",
        status: "Mitigated (Solana PoH Architecture)"
      },
      {
        category: "Elevation of Privilege (Eskalasi Hak Akses)",
        threat: "Mahasiswa atau pihak publik memanggil fungsi rilis termin yang seharusnya hanya dimiliki oleh Otoritas Keuangan Kampus.",
        impact: "Tinggi",
        mitigation: "Validasi kepemilikan otoritas (authority signer check) pada smart contract instruction processor. Transaksi rilis termin otomatis revert jika signer bukan admin program.",
        status: "Mitigated (Smart Contract Role Enforcing)"
      }
    ],

    // Modul 1, 2, 5 & 6 Course Documentation
    modulDocs: {
      studentName: "Aulia Rachman",
      studentNim: "G.231.24.0065",
      course: "Praktikum Keamanan Data dan Blockchain",
      assignment: "Modul 1–7 — Proposal, Prototipe Web3, AI RAG/Agent, Penguatan Keamanan & Pitch Deck",
      targetNetwork: "Solana Devnet (Phantom Wallet SPL Memo + Ed25519 + Read-Only Devnet RPC)",
      initialPrompt: "Buat proposal sistem jejak rekam penyaluran beasiswa kampus berbasis blockchain Solana. Jelaskan latar belakang masalah manipulasi spreadsheet, arsitektur on-chain vs off-chain untuk kepatuhan UU PDP, dan analisis ancaman menggunakan STRIDE.",
      uiPrompt: "Rancang prototipe web responsif bertema terang (light theme) yang elegan dan interaktif untuk GrantTrace. Tampilkan 3 peran utama (Admin Kampus, Mahasiswa, Auditor Publik), visualisasi alur penyaluran 4 tahap, generator hash SHA-256 instan, integrasi Groq AI RAG & Agent, serta penguatan keamanan Modul 6."
    }
  };

  // Navigation Items Config per Role
  const NAV_CONFIG = {
    admin: [
      { id: 'landing', label: 'Beranda & Overview', icon: 'home' },
      { id: 'admin-dashboard', label: 'Ringkasan Dashboard', icon: 'layout-dashboard' },
      { id: 'admin-programs', label: 'Kelola & Alokasi Beasiswa', icon: 'layers' },
      { id: 'admin-beneficiaries', label: 'Daftar Penerima (Masked)', icon: 'users' },
      { id: 'hash-generator', label: 'Generator Hash SHA-256', icon: 'binary' },
      { id: 'ai-assistant', label: 'Asisten AI (RAG & Agent)', icon: 'bot' },
      { id: 'public-audit', label: 'Log Transaksi On-Chain', icon: 'scroll-text' },
      { id: 'architecture-threat', label: 'Arsitektur & STRIDE', icon: 'shield-alert' },
      { id: 'modul-docs', label: 'Dokumen & Prompt Modul', icon: 'file-text' }
    ],
    mahasiswa: [
      { id: 'landing', label: 'Beranda & Overview', icon: 'home' },
      { id: 'student-portal', label: 'Portal Beasiswa Saya', icon: 'user-check' },
      { id: 'student-milestones', label: 'Jejak Milestone & Termin', icon: 'milestone' },
      { id: 'verify-explorer', label: 'Cek Sertifikat & Status', icon: 'shield-check' },
      { id: 'ai-assistant', label: 'Asisten AI (RAG & Agent)', icon: 'bot' },
      { id: 'public-audit', label: 'Audit Trail Transparan', icon: 'scroll-text' },
      { id: 'modul-docs', label: 'Dokumen & Prompt Modul', icon: 'file-text' }
    ],
    auditor: [
      { id: 'landing', label: 'Beranda & Overview', icon: 'home' },
      { id: 'public-dashboard', label: 'Transparansi Publik', icon: 'bar-chart-3' },
      { id: 'public-audit', label: 'Feed Audit On-Chain', icon: 'scroll-text' },
      { id: 'verify-explorer', label: 'Cek Verifikasi Program', icon: 'search-check' },
      { id: 'ai-assistant', label: 'Asisten AI (RAG & Agent)', icon: 'bot' },
      { id: 'architecture-threat', label: 'Arsitektur & STRIDE', icon: 'shield-alert' },
      { id: 'modul-docs', label: 'Dokumen & Prompt Modul', icon: 'file-text' }
    ]
  };
"""
