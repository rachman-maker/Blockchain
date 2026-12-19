# -*- coding: utf-8 -*-

VIEWS_LANDING = """
  // ==========================================
  // VIEW: LANDING & OVERVIEW PAGE
  // ==========================================
  function renderLandingPage(container) {
    const totalFunds = APP_STATE.programs.reduce((acc, p) => acc + p.totalFund, 0);
    const totalQuota = APP_STATE.programs.reduce((acc, p) => acc + p.quota, 0);
    const totalTxCount = APP_STATE.auditLogs.length;

    container.innerHTML = `
      <!-- Hero Section -->
      <section class="relative overflow-hidden rounded-3xl bg-gradient-to-br from-white via-slate-50 to-brand-50/40 p-6 sm:p-10 border border-slate-200/90 shadow-sm">
        <div class="absolute -right-20 -top-20 w-80 h-80 rounded-full bg-[radial-gradient(circle,rgba(209,250,229,0.7)_0%,transparent_70%)] pointer-events-none"></div>
        <div class="absolute -left-20 -bottom-20 w-80 h-80 rounded-full bg-[radial-gradient(circle,rgba(238,242,255,0.7)_0%,transparent_70%)] pointer-events-none"></div>

        <div class="relative z-10 max-w-3xl space-y-5">
          <!-- Modul Badge -->
          <div class="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-emerald-50 border border-emerald-200 text-emerald-800 text-xs font-bold tracking-wide">
            <span class="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
            <span>Modul 1–7 • Keamanan Data &amp; Blockchain</span>
          </div>

          <!-- Main Title -->
          <h1 class="text-3xl sm:text-4xl lg:text-5xl font-black text-slate-900 tracking-tight leading-tight font-serif">
            Jejak Rekam Penyaluran Beasiswa Kampus yang <span class="bg-gradient-to-r from-brand-600 via-emerald-600 to-solana-indigo bg-clip-text text-transparent">Transparan & Anti-Fraud</span>
          </h1>

          <!-- Description -->
          <p class="text-slate-600 text-sm sm:text-base leading-relaxed">
            GrantTrace mentransformasi pelaporan dana hibah kampus dari arsip spreadsheet manual yang rentan manipulasi internal menjadi <strong>buku besar publik tak dapat diubah (immutable ledger)</strong> di Solana Devnet, sekaligus menjamin <strong>privasi mahasiswa (Zero PII on-chain)</strong> sesuai UU PDP.
          </p>

          <!-- Action Buttons -->
          <div class="flex flex-wrap items-center gap-3 pt-2">
            <button onclick="openDemoTourModal()" class="flex items-center gap-2 bg-brand-600 hover:bg-brand-700 text-white text-xs font-bold py-3 px-5 rounded-2xl shadow-md shadow-brand-500/20 btn-lift">
              <svg class="w-4 h-4 text-emerald-200" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M11.3 1.046A1 1 0 0112 2v5h4a1 1 0 01.82 1.573l-7 10A1 1 0 018 18v-5H4a1 1 0 01-.82-1.573l7-10a1 1 0 011.12-.38z" clip-rule="evenodd"/></svg>
              <span>Panduan Alur 4-Tahap</span>
            </button>
            <button onclick="onRoleChange('admin'); navigate('admin-dashboard');" class="flex items-center gap-2 bg-white hover:bg-slate-50 text-slate-700 text-xs font-bold py-3 px-5 rounded-2xl border border-slate-200 shadow-xs btn-lift">
              <svg class="w-4 h-4 text-brand-600" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>
              <span>Dashboard Admin</span>
            </button>
            <button onclick="onRoleChange('mahasiswa'); navigate('student-portal');" class="flex items-center gap-2 bg-emerald-50 hover:bg-emerald-100 text-emerald-800 text-xs font-bold py-3 px-5 rounded-2xl border border-emerald-200 shadow-xs btn-lift">
              <svg class="w-4 h-4 text-emerald-600" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg>
              <span>Portal Aulia Rachman</span>
            </button>
            <button onclick="navigate('ai-assistant');" class="flex items-center gap-2 bg-indigo-50 hover:bg-indigo-100 text-indigo-800 text-xs font-bold py-3 px-5 rounded-2xl border border-indigo-200 shadow-xs btn-lift">
              <svg class="w-4 h-4 text-indigo-600" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 8V4H8"/><rect width="16" height="12" x="4" y="8" rx="2"/><path d="M2 14h2"/><path d="M20 14h2"/><path d="M15 13v2"/><path d="M9 13v2"/></svg>
              <span>Tanya AI &amp; Cek Bukti</span>
            </button>
          </div>
        </div>
      </section>

      <!-- Stat Highlights Cards -->
      <section class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <!-- Card 1 -->
        <div class="stat-card p-5 rounded-3xl bg-white border border-slate-200/90 shadow-xs">
          <div class="flex items-center justify-between mb-3">
            <span class="text-xs font-bold uppercase tracking-wider text-slate-500">Total Dana Dikelola</span>
            <div class="w-9 h-9 rounded-xl bg-brand-50 text-brand-700 flex items-center justify-center font-bold text-sm">
              💰
            </div>
          </div>
          <div class="text-2xl font-black text-slate-900 font-mono tracking-tight">
            ${formatCurrency(totalFunds)}
          </div>
          <div class="mt-2 flex items-center gap-1.5 text-xs text-emerald-600 font-semibold">
            <span class="inline-block w-2 h-2 rounded-full bg-emerald-500"></span>
            <span>${APP_STATE.programs.length} Program Beasiswa Terdaftar</span>
          </div>
        </div>

        <!-- Card 2 -->
        <div class="stat-card p-5 rounded-3xl bg-white border border-slate-200/90 shadow-xs">
          <div class="flex items-center justify-between mb-3">
            <span class="text-xs font-bold uppercase tracking-wider text-slate-500">Target Mahasiswa</span>
            <div class="w-9 h-9 rounded-xl bg-blue-50 text-blue-700 flex items-center justify-center font-bold text-sm">
              🎓
            </div>
          </div>
          <div class="text-2xl font-black text-slate-900 font-mono tracking-tight">
            <span class="counter-animate" data-target="${totalQuota}">${totalQuota}</span> Mahasiswa
          </div>
          <div class="mt-2 flex items-center gap-1.5 text-xs text-blue-600 font-semibold">
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z"/></svg>
            <span>Kerahasiaan NIK Terlindungi</span>
          </div>
        </div>

        <!-- Card 3 -->
        <div class="stat-card p-5 rounded-3xl bg-white border border-slate-200/90 shadow-xs">
          <div class="flex items-center justify-between mb-3">
            <span class="text-xs font-bold uppercase tracking-wider text-slate-500">Audit Trail On-Chain</span>
            <div class="w-9 h-9 rounded-xl bg-purple-50 text-purple-700 flex items-center justify-center font-bold text-sm">
              ⛓️
            </div>
          </div>
          <div class="text-2xl font-black text-slate-900 font-mono tracking-tight">
            <span class="counter-animate" data-target="${totalTxCount}">${totalTxCount}</span> Transaksi
          </div>
          <div class="mt-2 flex items-center gap-1.5 text-xs text-purple-600 font-semibold">
            <span class="w-2 h-2 rounded-full bg-purple-500 animate-pulse"></span>
            <span>Solana Devnet Finalized</span>
          </div>
        </div>

        <!-- Card 4 -->
        <div class="stat-card p-5 rounded-3xl bg-white border border-slate-200/90 shadow-xs">
          <div class="flex items-center justify-between mb-3">
            <span class="text-xs font-bold uppercase tracking-wider text-slate-500">Integritas Hash</span>
            <div class="w-9 h-9 rounded-xl bg-emerald-50 text-emerald-700 flex items-center justify-center font-bold text-sm">
              🔒
            </div>
          </div>
          <div class="text-2xl font-black text-emerald-600 font-mono tracking-tight">
            100% VALID
          </div>
          <div class="mt-2 flex items-center gap-1.5 text-xs text-emerald-600 font-semibold">
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7"/></svg>
            <span>SHA-256 Merkle Consistent</span>
          </div>
        </div>
      </section>

      <!-- Problem Statement vs Solution Comparison Section -->
      <section class="space-y-4">
        <div class="flex items-center justify-between">
          <div>
            <h3 class="text-lg font-bold text-slate-900 font-serif">Mengapa Harus Blockchain Solana?</h3>
            <p class="text-xs text-slate-500">Komparasi sistem konvensional spreadsheet kampus vs arsitektur GrantTrace Web3</p>
          </div>
          <span class="text-xs font-semibold text-brand-600 bg-brand-50 px-3 py-1 rounded-full border border-brand-200 hidden sm:inline">
            Modul 1: Latar Belakang & Analisis
          </span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-5">
          <!-- Conventional Card -->
          <div class="p-6 rounded-3xl bg-rose-50/40 border border-rose-200/80 shadow-xs space-y-3">
            <div class="flex items-center gap-2.5 text-rose-800">
              <div class="w-8 h-8 rounded-xl bg-rose-100 flex items-center justify-center font-bold">⚠️</div>
              <h4 class="font-bold text-base">Sistem Konvensional (Spreadsheet & DB Lokal)</h4>
            </div>
            <ul class="space-y-2.5 text-xs text-slate-600 pt-1">
              <li class="flex items-start gap-2">
                <span class="text-rose-500 font-bold shrink-0">✕</span>
                <span><strong>Rentan Manipulasi Internal:</strong> Data penerima dan termin pencairan dapat diedit diam-diam oleh pemegang akses database kampus tanpa jejak audit permanen.</span>
              </li>
              <li class="flex items-start gap-2">
                <span class="text-rose-500 font-bold shrink-0">✕</span>
                <span><strong>Risiko Mahasiswa Siluman:</strong> Sering terjadi disparitas antara dana yang dialokasikan donatur dengan rekening riil yang menerima dana di lapangan.</span>
              </li>
              <li class="flex items-start gap-2">
                <span class="text-rose-500 font-bold shrink-0">✕</span>
                <span><strong>Penyangkalan Sepihak (Repudiation):</strong> Mahasiswa tidak memiliki bukti digital kriptografis yang sah untuk membantah klaim sepihak dari birokrasi kampus.</span>
              </li>
            </ul>
          </div>

          <!-- GrantTrace Card -->
          <div class="p-6 rounded-3xl bg-emerald-50/40 border border-emerald-200/80 shadow-xs space-y-3">
            <div class="flex items-center gap-2.5 text-emerald-800">
              <div class="w-8 h-8 rounded-xl bg-emerald-100 flex items-center justify-center font-bold">🛡️</div>
              <h4 class="font-bold text-base">GrantTrace (Solana Devnet Memo Ledger)</h4>
            </div>
            <ul class="space-y-2.5 text-xs text-slate-600 pt-1">
              <li class="flex items-start gap-2">
                <span class="text-emerald-600 font-bold shrink-0">✓</span>
                <span><strong>Immutable & Anti-Ubah:</strong> Setiap alokasi dan termin dicatat permanen dalam slot Solana, mustahil dihapus atau diubah oleh pihak manapun.</span>
              </li>
              <li class="flex items-start gap-2">
                <span class="text-emerald-600 font-bold shrink-0">✓</span>
                <span><strong>Zero-PII On-Chain (Kepatuhan UU PDP):</strong> Nama lengkap dan NIK disamarkan (masked) di off-chain; hanya batch hash SHA-256 yang dipublikasikan.</span>
              </li>
              <li class="flex items-start gap-2">
                <span class="text-emerald-600 font-bold shrink-0">✓</span>
                <span><strong>Konfirmasi Dua Arah (Dual-Ack):</strong> Mahasiswa menandatangani tanda terima digital saat dana cair, memberikan bukti perdata tak terbantahkan.</span>
              </li>
            </ul>
          </div>
        </div>
      </section>

      <!-- 4-Stage Workflow Stepper Visual -->
      <section class="p-6 sm:p-8 rounded-3xl bg-white border border-slate-200/90 shadow-xs space-y-6">
        <div>
          <div class="flex items-center gap-2">
            <span class="w-2.5 h-2.5 rounded-full bg-brand-600"></span>
            <h3 class="text-lg font-bold text-slate-900 font-serif">Alur Siklus Hidup Penyaluran Dana 4 Tahap</h3>
          </div>
          <p class="text-xs text-slate-500 mt-0.5">Mekanisme end-to-end dari pembukaan program hingga verifikasi auditor independen</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-4 gap-4 relative">
          <!-- Step 1 -->
          <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 flex flex-col justify-between">
            <div class="space-y-2">
              <div class="flex items-center justify-between">
                <span class="w-7 h-7 rounded-lg bg-brand-600 text-white font-bold text-xs flex items-center justify-center shadow-xs">1</span>
                <span class="text-[10px] font-bold text-brand-700 uppercase bg-brand-100 px-2 py-0.5 rounded">Inisialisasi</span>
              </div>
              <h4 class="font-bold text-slate-900 text-xs sm:text-sm">Alokasi & Batch Hash</h4>
              <p class="text-[11px] text-slate-600 leading-relaxed">
                Admin kampus menginput kuota program & menghitung root hash SHA-256 dari daftar penerima yang diverifikasi.
              </p>
            </div>
            <div class="mt-4 pt-3 border-t border-slate-200 text-[10px] text-slate-400 font-mono">
              Role: Admin Kampus
            </div>
          </div>

          <!-- Step 2 -->
          <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 flex flex-col justify-between">
            <div class="space-y-2">
              <div class="flex items-center justify-between">
                <span class="w-7 h-7 rounded-lg bg-indigo-600 text-white font-bold text-xs flex items-center justify-center shadow-xs">2</span>
                <span class="text-[10px] font-bold text-indigo-700 uppercase bg-indigo-100 px-2 py-0.5 rounded">Penyaluran</span>
              </div>
              <h4 class="font-bold text-slate-900 text-xs sm:text-sm">Transfer & Rilis Termin</h4>
              <p class="text-[11px] text-slate-600 leading-relaxed">
                Bank mentransfer dana riil ke rekening mahasiswa. Admin mencatat status RELEASE_TERMIN di Solana Devnet.
              </p>
            </div>
            <div class="mt-4 pt-3 border-t border-slate-200 text-[10px] text-slate-400 font-mono">
              Action: Broadcast SPL Memo
            </div>
          </div>

          <!-- Step 3 -->
          <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 flex flex-col justify-between">
            <div class="space-y-2">
              <div class="flex items-center justify-between">
                <span class="w-7 h-7 rounded-lg bg-amber-600 text-white font-bold text-xs flex items-center justify-center shadow-xs">3</span>
                <span class="text-[10px] font-bold text-amber-700 uppercase bg-amber-100 px-2 py-0.5 rounded">Konfirmasi</span>
              </div>
              <h4 class="font-bold text-slate-900 text-xs sm:text-sm">Tanda Terima Mahasiswa</h4>
              <p class="text-[11px] text-slate-600 leading-relaxed">
                Mahasiswa login, mengecek mutasi masuk bank, lalu menekan konfirmasi ACKNOWLEDGE_GRANT pada portal.
              </p>
            </div>
            <div class="mt-4 pt-3 border-t border-slate-200 text-[10px] text-slate-400 font-mono">
              Role: Mahasiswa Penerima
            </div>
          </div>

          <!-- Step 4 -->
          <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 flex flex-col justify-between">
            <div class="space-y-2">
              <div class="flex items-center justify-between">
                <span class="w-7 h-7 rounded-lg bg-purple-600 text-white font-bold text-xs flex items-center justify-center shadow-xs">4</span>
                <span class="text-[10px] font-bold text-purple-700 uppercase bg-purple-100 px-2 py-0.5 rounded">Audit</span>
              </div>
              <h4 class="font-bold text-slate-900 text-xs sm:text-sm">Verifikasi Terbuka</h4>
              <p class="text-[11px] text-slate-600 leading-relaxed">
                Auditor & donatur memvalidasi hash dan mencocokkan total termin secara real-time via Solana Explorer.
              </p>
            </div>
            <div class="mt-4 pt-3 border-t border-slate-200 text-[10px] text-slate-400 font-mono">
              Role: Auditor / Publik
            </div>
          </div>
        </div>
      </section>

      <!-- Live On-Chain Activity Stream -->
      <section class="p-6 rounded-3xl bg-white border border-slate-200/90 shadow-xs space-y-4">
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-2">
            <span class="w-2.5 h-2.5 rounded-full bg-emerald-500 animate-ping"></span>
            <h3 class="text-base font-bold text-slate-900 font-serif">Aktivitas Transaksi On-Chain Terkini</h3>
          </div>
          <button onclick="navigate('public-audit')" class="text-xs font-bold text-brand-600 hover:text-brand-700 flex items-center gap-1">
            <span>Lihat Semua Log</span>
            <span>&rarr;</span>
          </button>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-left text-xs">
            <thead>
              <tr class="border-b border-slate-200 text-slate-400 font-bold uppercase tracking-wider">
                <th class="py-2.5 px-3">Slot</th>
                <th class="py-2.5 px-3">Tindakan</th>
                <th class="py-2.5 px-3">Program Beasiswa</th>
                <th class="py-2.5 px-3">Nominal</th>
                <th class="py-2.5 px-3">Otoritas / Signer</th>
                <th class="py-2.5 px-3 text-right">Aksi</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100">
              ${APP_STATE.auditLogs.slice(0, 3).map(tx => `
                <tr class="hover:bg-slate-50/80 transition-colors">
                  <td class="py-3 px-3 font-mono font-bold text-slate-700">#${Number(tx.slot || 0).toLocaleString()}</td>
                  <td class="py-3 px-3">
                    <span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full font-bold text-[10px] ${tx.action === 'RELEASE_TERMIN' ? 'bg-blue-100 text-blue-800' : tx.action === 'ACKNOWLEDGE_GRANT' ? 'bg-emerald-100 text-emerald-800' : 'bg-purple-100 text-purple-800'}">
                      ${escapeHtml(tx.action)}
                    </span>
                  </td>
                  <td class="py-3 px-3 font-medium text-slate-800">${escapeHtml(tx.programId)}</td>
                  <td class="py-3 px-3 font-mono font-bold text-slate-900">${formatCurrency(tx.amount)}</td>
                  <td class="py-3 px-3 font-mono text-slate-500">${escapeHtml(formatShortKey(tx.authority))} (${escapeHtml(String(tx.signerLabel || '').split(' ')[0])})</td>
                  <td class="py-3 px-3 text-right">
                    <button onclick="openTxInspector('${escapeHtml(tx.txSig)}')" class="bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold px-2.5 py-1 rounded-lg text-[11px] transition">
                      Inspeksi Tx
                    </button>
                  </td>
                </tr>
              `).join('')}
            </tbody>
          </table>
        </div>
      </section>
    `;

    animateCounters();
  }
"""
