# -*- coding: utf-8 -*-

NAV_MODALS_HTML = """
  <!-- Ambient Hardware-Composited Background -->
  <div class="bg-mesh-canvas" aria-hidden="true"></div>

  <!-- Top Academic Notice Bar -->
  <div class="bg-gradient-to-r from-slate-900 via-indigo-950 to-emerald-950 text-white text-xs py-2 px-4 shadow-sm border-b border-emerald-900/40">
    <div class="max-w-7xl mx-auto flex flex-wrap items-center justify-between gap-3">
      <div class="flex items-center gap-3">
        <div class="flex items-center gap-1.5 bg-emerald-500/20 text-emerald-300 px-2 py-0.5 rounded-full border border-emerald-500/30 font-medium">
          <span class="relative flex h-2 w-2">
            <span id="header-devnet-ping" class="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
            <span id="header-devnet-dot" class="relative inline-flex rounded-full h-2 w-2 bg-emerald-400"></span>
          </span>
          <span id="header-devnet-status-text">Solana Devnet Active</span>
        </div>
        <span class="text-slate-400 hidden sm:inline">•</span>
        <span class="text-slate-300 hidden sm:inline">Slot: <strong id="header-slot-val" class="text-white font-mono font-semibold">312,854,920</strong></span>
        <span class="text-slate-400 hidden md:inline">•</span>
        <span class="text-emerald-200/90 font-medium hidden md:inline">Akademik: <strong class="text-white">Aulia Rachman (G.231.24.0065)</strong></span>
      </div>

      <div class="flex items-center gap-2">
        <button onclick="openDemoTourModal()" class="flex items-center gap-1.5 bg-white/10 hover:bg-white/20 text-white px-2.5 py-1 rounded-lg text-xs font-semibold transition border border-white/15">
          <svg class="w-3.5 h-3.5 text-amber-300" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M11.3 1.046A1 1 0 0112 2v5h4a1 1 0 01.82 1.573l-7 10A1 1 0 018 18v-5H4a1 1 0 01-.82-1.573l7-10a1 1 0 011.12-.38z" clip-rule="evenodd"/></svg>
          <span>Demo Alur 1-Klik</span>
        </button>
        <button onclick="navigate('modul-docs')" class="flex items-center gap-1.5 bg-emerald-600/60 hover:bg-emerald-600 text-white px-2.5 py-1 rounded-lg text-xs font-semibold transition border border-emerald-400/40">
          <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253"/></svg>
          <span class="hidden sm:inline">Dokumen Modul</span>
        </button>
      </div>
    </div>
  </div>

  <!-- Main Sticky Header -->
  <header class="sticky top-0 z-40 bg-white border-b border-slate-200 shadow-xs">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-18 py-3 flex items-center justify-between gap-4">
      
      <!-- Brand Logo -->
      <div class="flex items-center gap-3">
        <!-- Mobile Menu Toggle Button -->
        <button onclick="toggleMobileSidebar()" class="lg:hidden p-2 text-slate-600 hover:text-slate-900 hover:bg-slate-100 rounded-lg focus:outline-none" aria-label="Toggle Navigation">
          <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/></svg>
        </button>

        <a href="javascript:void(0)" onclick="navigate('landing')" class="flex items-center gap-3 group">
          <div class="w-11 h-11 rounded-xl bg-gradient-to-tr from-brand-700 via-solana-indigo to-solana-purple flex items-center justify-center text-white shadow-md shadow-brand-500/20 group-hover:scale-105 transition-transform duration-200">
            <!-- Custom Graduation Cap + Blockchain Node Icon -->
            <svg class="w-6 h-6 text-white" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M22 10v6M2 10l10-5 10 5-10 5z"/>
              <path d="M6 12v5c3 3 9 3 12 0v-5"/>
              <circle cx="12" cy="19" r="1.5" fill="currentColor"/>
            </svg>
          </div>
          <div>
            <div class="flex items-center gap-1.5">
              <span class="text-xl font-bold tracking-tight text-slate-900 group-hover:text-brand-600 transition font-sans">Grant<span class="text-brand-600">Trace</span></span>
              <span class="bg-brand-100 text-brand-800 text-[10px] font-bold px-1.5 py-0.5 rounded uppercase tracking-wider border border-brand-200">Web3</span>
            </div>
            <p class="text-[11px] font-medium text-slate-500 hidden sm:block">Decentralized Education Grant Audit Trail • Solana Devnet</p>
          </div>
        </a>
      </div>

      <!-- Header Controls: Role Selector & Wallet -->
      <div class="flex items-center gap-3">
        <!-- Interactive Role Selector -->
        <div class="flex items-center bg-slate-100/90 p-1 rounded-xl border border-slate-200">
          <span class="text-xs font-semibold text-slate-500 px-2.5 hidden md:inline">Peran:</span>
          <select id="role-selector-header" onchange="onRoleChange(this.value)" class="bg-white text-slate-800 text-xs font-semibold py-1.5 px-3 rounded-lg border border-slate-200 shadow-sm focus:outline-none focus:ring-2 focus:ring-brand-500 cursor-pointer">
            <option value="admin">🔑 Admin Kampus (Issuer)</option>
            <option value="mahasiswa">🎓 Mahasiswa (Beneficiary)</option>
            <option value="auditor">🔍 Auditor / Publik (Observer)</option>
          </select>
        </div>

        <!-- Connect Wallet Button -->
        <div id="wallet-button-container">
          <button id="btn-connect-wallet" onclick="openWalletModal()" class="flex items-center gap-2 bg-gradient-to-r from-brand-600 to-emerald-700 hover:from-brand-700 hover:to-emerald-800 text-white text-xs font-bold py-2 px-3.5 rounded-xl shadow-sm btn-lift border border-brand-500/30">
            <svg class="w-4 h-4 text-emerald-200" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="4" width="20" height="16" rx="3"/><path d="M16 10a2 2 0 100 4 2 2 0 000-4z"/></svg>
            <span id="wallet-btn-label">Hubungkan Wallet</span>
          </button>
        </div>
      </div>
    </div>
  </header>

  <!-- App Main Layout -->
  <div class="flex-1 flex max-w-7xl w-full mx-auto">
    
    <!-- Desktop Left Sidebar -->
    <aside id="desktop-sidebar" class="hidden lg:flex flex-col w-64 bg-white border-r border-slate-200/90 py-6 px-4 gap-6 shrink-0 shadow-sm">
      
      <!-- Current Role Profile Box -->
      <div id="sidebar-role-card" class="p-3.5 rounded-2xl bg-gradient-to-br from-brand-50 to-emerald-50/50 border border-brand-200/80 shadow-xs">
        <div class="flex items-center gap-3">
          <div id="sidebar-avatar-icon" class="w-10 h-10 rounded-xl bg-brand-600 text-white flex items-center justify-center font-bold text-lg shadow-sm">
            🔑
          </div>
          <div class="overflow-hidden">
            <div id="sidebar-role-badge" class="text-[10px] font-bold text-brand-700 uppercase tracking-wider">PENGELOLA KAMPUS</div>
            <div id="sidebar-role-name" class="text-sm font-bold text-slate-900 truncate">Admin Keuangan</div>
            <div id="sidebar-role-sub" class="text-[11px] text-slate-500 truncate">Solana Authority Active</div>
          </div>
        </div>
      </div>

      <!-- Navigation Links Container -->
      <nav class="flex-1 flex flex-col gap-1.5" id="sidebar-nav-container">
        <!-- Injected via JavaScript based on role -->
      </nav>

      <!-- Solana Devnet Status Card -->
      <div class="p-3.5 rounded-2xl bg-slate-50 border border-slate-200 text-xs">
        <div class="flex items-center justify-between mb-2">
          <span class="font-bold text-slate-700 flex items-center gap-1.5">
            <span id="sidebar-devnet-dot" class="w-2 h-2 rounded-full bg-amber-400 animate-pulse"></span>
            Solana Devnet
          </span>
          <span id="sidebar-devnet-version" class="text-[10px] bg-slate-200 text-slate-700 px-1.5 py-0.5 rounded font-mono font-bold">Mengecek...</span>
        </div>
        <div class="space-y-1 text-slate-600 text-[11px]">
          <div class="flex justify-between">
            <span>Latency RPC:</span>
            <span id="sidebar-devnet-latency" class="font-semibold text-slate-700 font-mono">Memeriksa...</span>
          </div>
          <div class="flex justify-between">
            <span>Tipe Transaksi:</span>
            <span class="font-semibold text-purple-700">Phantom SPL Memo</span>
          </div>
          <div class="flex justify-between">
            <span>Keamanan Data:</span>
            <span class="font-semibold text-brand-700">Non-PII (UU PDP)</span>
          </div>
        </div>
        <button onclick="checkDevnetRpcHealth(true)" class="mt-2.5 w-full text-[10px] font-bold text-brand-700 bg-white hover:bg-brand-50 border border-slate-200 py-1.5 rounded-lg transition">
          Tes Koneksi RPC Devnet
        </button>
      </div>

    </aside>

    <!-- Mobile Drawer Sidebar (Hidden by default) -->
    <div id="mobile-sidebar-drawer" class="fixed inset-0 z-50 bg-slate-900/60 lg:hidden hidden transition-opacity">
      <div class="w-72 max-w-[85vw] h-full bg-white p-5 flex flex-col gap-6 shadow-2xl overflow-y-auto">
        <div class="flex items-center justify-between pb-3 border-b border-slate-200">
          <div class="flex items-center gap-2">
            <div class="w-8 h-8 rounded-lg bg-brand-600 text-white flex items-center justify-center font-bold">GT</div>
            <span class="font-bold text-slate-900">GrantTrace</span>
          </div>
          <button onclick="toggleMobileSidebar()" class="p-1.5 text-slate-500 hover:text-slate-800 rounded-lg">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>
          </button>
        </div>

        <div class="space-y-2">
          <label class="text-xs font-bold text-slate-500 uppercase tracking-wider">Pilih Peran:</label>
          <select id="role-selector-mobile" onchange="onRoleChange(this.value); toggleMobileSidebar();" class="w-full bg-slate-50 text-slate-800 text-sm font-semibold p-2.5 rounded-xl border border-slate-300">
            <option value="admin">🔑 Admin Kampus</option>
            <option value="mahasiswa">🎓 Mahasiswa (Aulia Rachman)</option>
            <option value="auditor">🔍 Auditor / Publik</option>
          </select>
        </div>

        <nav class="flex-1 flex flex-col gap-1.5" id="mobile-sidebar-nav-container">
          <!-- Injected via JS -->
        </nav>
      </div>
    </div>

    <!-- Main Content Dynamic Container -->
    <main id="main-content" class="flex-1 p-4 sm:p-6 lg:p-8 overflow-y-auto w-full space-y-6">
      
      <!-- Mandatory Phantom Connection Banner (shown when disconnected) -->
      <div id="phantom-required-banner" class="p-4 rounded-2xl bg-gradient-to-r from-purple-600 via-indigo-600 to-brand-600 text-white shadow-md flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <div class="flex items-start gap-3">
          <div class="w-10 h-10 rounded-xl bg-white/15 border border-white/25 flex items-center justify-center text-xl shrink-0">👻</div>
          <div>
            <div class="font-bold text-sm">Hubungkan Phantom Wallet untuk Memulai</div>
            <p class="text-xs text-purple-100 mt-0.5 leading-relaxed">
              GrantTrace menggunakan autentikasi &amp; tanda tangan digital langsung dari ekstensi Phantom (Solana Devnet). Hubungkan dompet Phantom Anda agar dapat mencatat beasiswa, menandatangani konfirmasi, dan melakukan audit realtime.
            </p>
          </div>
        </div>
        <button onclick="openWalletModal()" class="shrink-0 bg-white text-purple-700 hover:bg-purple-50 font-bold text-xs px-4 py-2.5 rounded-xl shadow-sm transition btn-lift">
          Hubungkan Phantom Sekarang &rarr;
        </button>
      </div>

      <!-- Container for dynamic views -->
      <div id="view-container" class="space-y-8">
        <!-- Views are rendered dynamically into this container -->
      </div>

    </main>

  </div>

  <!-- Footer -->
  <footer class="bg-white border-t border-slate-200/90 text-slate-600 py-10 mt-12 text-sm">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 grid grid-cols-1 md:grid-cols-4 gap-8">
      
      <div class="space-y-3 md:col-span-2">
        <div class="flex items-center gap-2.5">
          <div class="w-8 h-8 rounded-lg bg-gradient-to-tr from-brand-600 to-solana-indigo flex items-center justify-center text-white font-bold">GT</div>
          <span class="text-lg font-bold text-slate-900">GrantTrace</span>
        </div>
        <p class="text-xs text-slate-500 max-w-md leading-relaxed">
          Prototipe Desentralisasi Jejak Rekam Penyaluran Beasiswa Kampus Menggunakan Solana Devnet. Menjamin transparansi 100%, akuntabilitas anti-fraud, dan kepatuhan perlindungan data pribadi (UU PDP/GDPR).
        </p>
        <div class="text-xs text-slate-400">
          Praktikum Keamanan Data dan Blockchain • Modul 1–7<br>
          Pengembang: <strong class="text-slate-700">Aulia Rachman (NIM: G.231.24.0065)</strong>
        </div>
      </div>

      <div class="space-y-2">
        <h4 class="font-bold text-xs uppercase tracking-wider text-slate-900">Navigasi Langsung</h4>
        <ul class="space-y-1.5 text-xs">
          <li><a href="javascript:void(0)" onclick="navigate('landing')" class="hover:text-brand-600 transition">Beranda & Overview</a></li>
          <li><a href="javascript:void(0)" onclick="onRoleChange('admin'); navigate('admin-dashboard');" class="hover:text-brand-600 transition">Dashboard Admin Kampus</a></li>
          <li><a href="javascript:void(0)" onclick="onRoleChange('mahasiswa'); navigate('student-portal');" class="hover:text-brand-600 transition">Portal Mahasiswa</a></li>
          <li><a href="javascript:void(0)" onclick="onRoleChange('auditor'); navigate('public-dashboard');" class="hover:text-brand-600 transition">Dashboard Transparansi Publik</a></li>
          <li><a href="javascript:void(0)" onclick="navigate('verify-explorer')" class="hover:text-brand-600 transition">Verifikasi Sertifikat On-Chain</a></li>
        </ul>
      </div>

      <div class="space-y-2">
        <h4 class="font-bold text-xs uppercase tracking-wider text-slate-900">Spesifikasi Modul</h4>
        <ul class="space-y-1.5 text-xs text-slate-500">
          <li>Network: <span class="text-slate-800 font-semibold">Solana Devnet</span></li>
          <li>Security: <span class="text-slate-800 font-semibold">SHA-256 Merkle Hash</span></li>
          <li>Privacy: <span class="text-slate-800 font-semibold">Masked PII (Off-Chain DB)</span></li>
          <li>Smart Contract: <span class="text-slate-800 font-semibold">SPL Memo Instruction</span></li>
          <li>Threat Model: <span class="text-slate-800 font-semibold">STRIDE 6-Dimensions</span></li>
        </ul>
      </div>

    </div>

    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 mt-8 pt-6 border-t border-slate-100 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-slate-500">
      <div>&copy; 2025 - 2026 GrantTrace. Didesain untuk Ujian & Praktikum Keamanan Data dan Blockchain.</div>
      <div class="flex items-center gap-4">
        <a href="javascript:void(0)" onclick="navigate('architecture-threat')" class="hover:text-brand-600">Model Ancaman STRIDE</a>
        <span>•</span>
        <a href="javascript:void(0)" onclick="navigate('modul-docs')" class="hover:text-brand-600">Dokumentasi Tugas</a>
      </div>
    </div>
  </footer>

  <!-- Toast Notification Container -->
  <div id="toast-container" class="fixed bottom-6 right-6 z-50 flex flex-col gap-3 pointer-events-none"></div>

  <!-- Wallet Connection Modal -->
  <div id="modal-wallet" class="fixed inset-0 z-50 bg-slate-900/60 hidden flex items-center justify-center p-4">
    <div class="bg-white rounded-3xl max-w-lg w-full p-6 shadow-2xl border border-slate-200 transform transition-all space-y-4">
      <div class="flex items-center justify-between pb-3 border-b border-slate-100">
        <div class="flex items-center gap-2.5">
          <div class="w-10 h-10 rounded-2xl bg-purple-100 flex items-center justify-center text-purple-600 font-bold text-xl">
            👻
          </div>
          <div>
            <h3 class="font-bold text-slate-900 text-base">Hubungkan Ekstensi Web Phantom</h3>
            <p class="text-xs text-slate-500">Solana Devnet dApp Integration</p>
          </div>
        </div>
        <button onclick="closeWalletModal()" class="text-slate-400 hover:text-slate-600 p-1 rounded-lg">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>
        </button>
      </div>

      <!-- Live Extension Detection Banner -->
      <div id="phantom-detect-banner" class="p-3.5 rounded-2xl border text-xs">
        <!-- Injected via checkPhantomExtension() -->
      </div>

      <!-- Live Devnet RPC Status Banner -->
      <div id="devnet-rpc-banner" class="p-3 rounded-2xl border border-slate-200 bg-slate-50 text-[11px] flex items-center justify-between gap-2">
        <span id="devnet-rpc-banner-text" class="text-slate-600 font-medium">Memeriksa koneksi ke Solana Devnet RPC...</span>
        <button type="button" onclick="checkDevnetRpcHealth(true)" class="shrink-0 font-bold text-brand-700 bg-white hover:bg-brand-50 px-2.5 py-1 rounded-lg border border-slate-200 transition">
          Tes RPC
        </button>
      </div>

      <div class="space-y-3">
        <!-- Real Phantom Extension Button -->
        <button id="btn-connect-phantom-real" onclick="connectPhantomReal()" class="w-full flex items-center justify-between p-4 rounded-2xl border-2 border-purple-500 bg-purple-50/60 hover:bg-purple-100/70 hover:border-purple-600 transition group text-left shadow-xs">
          <div class="flex items-center gap-3">
            <div class="w-11 h-11 rounded-xl bg-purple-600 text-white flex items-center justify-center font-bold text-xl shadow-xs">
              👻
            </div>
            <div>
              <div class="font-bold text-slate-900 text-sm group-hover:text-purple-700 flex items-center gap-2">
                <span>Phantom Wallet (Ekstensi Browser)</span>
                <span class="text-[10px] bg-purple-200 text-purple-800 px-2 py-0.5 rounded-full font-semibold">Wajib Devnet</span>
              </div>
              <div class="text-xs text-slate-500 mt-0.5">Koneksi kriptografis resmi • Tanpa mode simulasi</div>
            </div>
          </div>
          <span id="btn-connect-phantom-label" class="text-xs font-bold text-white bg-purple-600 group-hover:bg-purple-700 px-3.5 py-2 rounded-xl shadow-xs shrink-0">
            Hubungkan &rarr;
          </span>
        </button>
      </div>

      <!-- Info Box on Connected Apps & Troubleshooting -->
      <div class="p-3.5 rounded-2xl bg-slate-50 border border-slate-200 text-xs text-slate-600 space-y-1.5">
        <div class="flex items-center gap-1.5 font-bold text-slate-700">
          <svg class="w-4 h-4 text-purple-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
          Panduan Koneksi Phantom Devnet:
        </div>
        <ol class="text-[11px] text-slate-500 list-decimal list-inside space-y-1">
          <li>Pastikan membuka web lewat <strong>http://localhost:8080/</strong> di Chrome/Edge/Brave yang terpasang ekstensi Phantom dan sudah <em>unlocked</em>.</li>
          <li>Aktifkan jaringan Devnet di Phantom: <strong>Settings &rarr; Developer Settings &rarr; Testnet Mode &rarr; Solana Devnet</strong>.</li>
          <li>Jika popup tidak muncul otomatis, klik ikon <strong>Phantom</strong> di pojok kanan atas browser untuk menyetujui izin koneksi.</li>
        </ol>
      </div>
    </div>
  </div>

  <!-- Transaction Inspector Modal -->
  <div id="modal-tx-inspector" class="fixed inset-0 z-50 bg-slate-900/60 hidden flex items-center justify-center p-4">
    <div class="bg-white rounded-3xl max-w-2xl w-full p-6 shadow-2xl border border-slate-200 max-h-[90vh] flex flex-col">
      <div class="flex items-center justify-between pb-4 border-b border-slate-100">
        <div class="flex items-center gap-2.5">
          <div class="w-9 h-9 rounded-xl bg-emerald-100 flex items-center justify-center text-emerald-600">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
          </div>
          <div>
            <h3 class="font-bold text-slate-900 text-base">Solana Devnet Transaction Inspector</h3>
            <p class="text-xs text-slate-500">Verifikasi Integritas Transaksi On-Chain</p>
          </div>
        </div>
        <button onclick="closeTxInspector()" class="text-slate-400 hover:text-slate-600 p-1 rounded-lg">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>
        </button>
      </div>

      <div class="py-5 overflow-y-auto space-y-4 flex-1">
        <!-- Status Header Card -->
        <div id="modal-tx-status-box" class="p-4 rounded-2xl bg-amber-50 border border-amber-200 flex items-center justify-between gap-2 flex-wrap">
          <div class="flex items-center gap-2.5">
            <span id="modal-tx-status-dot" class="w-3 h-3 rounded-full bg-amber-500 animate-pulse"></span>
            <span id="modal-tx-status-label" class="font-bold text-amber-800 text-sm">Status: Simulasi Ledger Lokal (Format Devnet)</span>
          </div>
          <span id="modal-tx-slot" class="text-xs font-mono font-bold text-amber-800 bg-white px-2 py-0.5 rounded border border-amber-200">Slot #312,854,821</span>
        </div>

        <!-- Transaction Signature -->
        <div class="space-y-1">
          <label class="text-xs font-bold text-slate-500 uppercase tracking-wider">Transaction Signature (TxID):</label>
          <div class="flex items-center gap-2">
            <input id="modal-tx-sig" readonly class="flex-1 bg-slate-50 font-mono text-xs text-slate-800 p-2.5 rounded-xl border border-slate-200 select-all" value="">
            <button onclick="copyCurrentTxSig()" class="bg-slate-100 hover:bg-slate-200 text-slate-700 p-2.5 rounded-xl border border-slate-200 text-xs font-bold transition flex items-center gap-1">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg>
              <span>Salin</span>
            </button>
          </div>
        </div>

        <!-- Metadata Grid -->
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 space-y-0.5">
            <span class="text-slate-400 font-medium">Program / Smart Contract:</span>
            <div class="font-mono font-bold text-slate-800 truncate" id="modal-tx-program">MemoSq4gqABAXKb96qnH8TysNcWxMyWCqXgDLGmfcHr</div>
          </div>
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 space-y-0.5">
            <span class="text-slate-400 font-medium">Signer / Authority:</span>
            <div class="font-mono font-bold text-slate-800 truncate" id="modal-tx-signer">9xK...4Qm (Kampus Admin)</div>
          </div>
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 space-y-0.5">
            <span class="text-slate-400 font-medium">Waktu Timestamp:</span>
            <div class="font-semibold text-slate-800" id="modal-tx-time">2025-03-20 14:32:10 UTC</div>
          </div>
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 space-y-0.5">
            <span class="text-slate-400 font-medium">Fee Transaksi:</span>
            <div class="font-semibold text-emerald-600 font-mono">0.000005 SOL (Rent Exempt)</div>
          </div>
        </div>

        <!-- Instruction Memo Payload -->
        <div class="space-y-1">
          <div class="flex items-center justify-between">
            <label class="text-xs font-bold text-slate-500 uppercase tracking-wider">Payload Memo SPL (Sanitized JSON):</label>
            <span class="text-[11px] text-brand-600 font-semibold bg-brand-50 px-2 py-0.5 rounded border border-brand-200">Zero PII Leakage</span>
          </div>
          <pre id="modal-tx-payload" class="bg-slate-900 text-emerald-400 p-4 rounded-2xl text-xs font-mono overflow-x-auto leading-relaxed border border-slate-800"></pre>
        </div>
      </div>

      <div class="pt-4 border-t border-slate-100 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <div class="space-y-0.5">
          <a id="modal-tx-explorer-link" href="#" target="_blank" rel="noopener noreferrer" class="text-xs font-bold text-brand-600 hover:text-brand-700 flex items-center gap-1.5">
            <span id="modal-tx-explorer-text">Lihat di Solana Explorer Devnet</span>
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
          </a>
          <p id="modal-tx-explorer-note" class="text-[10px] text-slate-400">Catatan: Transaksi simulasi lokal tidak tersimpan di node Solana Explorer publik.</p>
        </div>
        <button onclick="closeTxInspector()" class="bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold text-xs py-2 px-4 rounded-xl transition self-end sm:self-auto">
          Tutup
        </button>
      </div>
    </div>
  </div>

  <!-- Interactive Guided Demo Tour Modal -->
  <div id="modal-demo-tour" class="fixed inset-0 z-50 bg-slate-900/60 hidden flex items-center justify-center p-4">
    <div class="bg-white rounded-3xl max-w-2xl w-full p-6 shadow-2xl border border-slate-200 max-h-[92vh] flex flex-col">
      <div class="flex items-center justify-between pb-4 border-b border-slate-100">
        <div class="flex items-center gap-2.5">
          <div class="w-10 h-10 rounded-2xl bg-amber-100 flex items-center justify-center text-amber-600 font-bold text-lg">
            ⚡
          </div>
          <div>
            <h3 class="font-bold text-slate-900 text-base">Panduan Interaktif Alur GrantTrace</h3>
            <p class="text-xs text-slate-500">Simulasi 4 Tahap Penyaluran Dana Beasiswa Bebas Manipulasi</p>
          </div>
        </div>
        <button onclick="closeDemoTourModal()" class="text-slate-400 hover:text-slate-600 p-1 rounded-lg">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>
        </button>
      </div>

      <div class="py-6 overflow-y-auto space-y-4">
        <!-- 4 Step Stepper Cards -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <!-- Step 1 -->
          <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 hover:border-brand-500 transition group cursor-pointer" onclick="onRoleChange('admin'); navigate('admin-programs'); closeDemoTourModal();">
            <div class="flex items-center gap-2.5 mb-2">
              <span class="w-6 h-6 rounded-full bg-brand-600 text-white font-bold text-xs flex items-center justify-center">1</span>
              <span class="text-xs font-bold text-brand-700 uppercase">Tahap Inisialisasi</span>
            </div>
            <h4 class="font-bold text-slate-900 text-sm mb-1 group-hover:text-brand-600">Alokasi Program Beasiswa</h4>
            <p class="text-xs text-slate-600 leading-relaxed">
              Admin Kampus mendata program & mengunggah batch hash SHA-256 daftar mahasiswa ke on-chain Solana.
            </p>
            <div class="mt-3 text-[11px] font-bold text-brand-600 flex items-center gap-1">
              Buka Form Alokasi &rarr;
            </div>
          </div>

          <!-- Step 2 -->
          <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 hover:border-brand-500 transition group cursor-pointer" onclick="onRoleChange('admin'); navigate('admin-programs'); closeDemoTourModal();">
            <div class="flex items-center gap-2.5 mb-2">
              <span class="w-6 h-6 rounded-full bg-indigo-600 text-white font-bold text-xs flex items-center justify-center">2</span>
              <span class="text-xs font-bold text-indigo-700 uppercase">Tahap Penyaluran</span>
            </div>
            <h4 class="font-bold text-slate-900 text-sm mb-1 group-hover:text-indigo-600">Transfer Bank & Rilis Termin</h4>
            <p class="text-xs text-slate-600 leading-relaxed">
              Dana ditransfer via perbankan nasional, lalu admin merilis status termin on-chain sebagai komitmen tak terbantahkan.
            </p>
            <div class="mt-3 text-[11px] font-bold text-indigo-600 flex items-center gap-1">
              Simulasi Rilis Termin &rarr;
            </div>
          </div>

          <!-- Step 3 -->
          <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 hover:border-brand-500 transition group cursor-pointer" onclick="onRoleChange('mahasiswa'); navigate('student-portal'); closeDemoTourModal();">
            <div class="flex items-center gap-2.5 mb-2">
              <span class="w-6 h-6 rounded-full bg-amber-600 text-white font-bold text-xs flex items-center justify-center">3</span>
              <span class="text-xs font-bold text-amber-700 uppercase">Tahap Konfirmasi</span>
            </div>
            <h4 class="font-bold text-slate-900 text-sm mb-1 group-hover:text-amber-600">Tanda Terima Digital Mahasiswa</h4>
            <p class="text-xs text-slate-600 leading-relaxed">
              Mahasiswa penerima (Aulia Rachman) mengonfirmasi bahwa dana telah masuk ke rekening pribadinya dengan signature digital.
            </p>
            <div class="mt-3 text-[11px] font-bold text-amber-600 flex items-center gap-1">
              Coba Tanda Tangan Mahasiswa &rarr;
            </div>
          </div>

          <!-- Step 4 -->
          <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 hover:border-brand-500 transition group cursor-pointer" onclick="onRoleChange('auditor'); navigate('public-audit'); closeDemoTourModal();">
            <div class="flex items-center gap-2.5 mb-2">
              <span class="w-6 h-6 rounded-full bg-purple-600 text-white font-bold text-xs flex items-center justify-center">4</span>
              <span class="text-xs font-bold text-purple-700 uppercase">Tahap Verifikasi</span>
            </div>
            <h4 class="font-bold text-slate-900 text-sm mb-1 group-hover:text-purple-600">Audit Terbuka & Sertifikat</h4>
            <p class="text-xs text-slate-600 leading-relaxed">
              Auditor publik dan donatur memvalidasi bahwa seluruh riwayat dana cocok 1:1 antara perbankan dan buku besar on-chain.
            </p>
            <div class="mt-3 text-[11px] font-bold text-purple-600 flex items-center gap-1">
              Buka Audit Log & Explorer &rarr;
            </div>
          </div>
        </div>
      </div>

      <div class="pt-4 border-t border-slate-100 flex items-center justify-end">
        <button onclick="closeDemoTourModal()" class="bg-brand-600 hover:bg-brand-700 text-white font-bold text-xs py-2.5 px-5 rounded-xl transition shadow-sm">
          Mulai Eksplorasi Sekarang
        </button>
      </div>
    </div>
  </div>
"""
