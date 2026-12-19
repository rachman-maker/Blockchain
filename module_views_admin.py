# -*- coding: utf-8 -*-

VIEWS_ADMIN = """
  // ==========================================
  // VIEW: ADMIN DASHBOARD & PROGRAM MANAGEMENT
  // ==========================================

  function renderAdminDashboardPage(container) {
    const totalFunds = APP_STATE.programs.reduce((acc, p) => acc + p.totalFund, 0);
    const totalStudents = APP_STATE.programs.reduce((acc, p) => acc + p.quota, 0);
    const activePrograms = APP_STATE.programs.filter(p => p.status === 'Aktif').length;
    const completedPrograms = APP_STATE.programs.filter(p => p.status === 'Selesai').length;

    container.innerHTML = `
      <!-- Admin Header Banner -->
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-2 border-b border-slate-200">
        <div>
          <div class="flex items-center gap-2">
            <span class="w-3 h-3 rounded-full bg-brand-600"></span>
            <h2 class="text-2xl font-black text-slate-900 font-serif">Dashboard Admin Pengelola Beasiswa</h2>
          </div>
          <p class="text-xs text-slate-500 mt-1">Otoritas Kampus • Penjadwalan Termin & Verifikasi Batch Kriptografis</p>
        </div>
        <div class="flex items-center gap-2">
          <button onclick="navigate('admin-programs')" class="flex items-center gap-1.5 bg-brand-600 hover:bg-brand-700 text-white text-xs font-bold py-2.5 px-4 rounded-xl shadow-xs transition btn-lift">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/></svg>
            <span>Alokasi Program Baru</span>
          </button>
          <button onclick="navigate('hash-generator')" class="flex items-center gap-1.5 bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-bold py-2.5 px-4 rounded-xl border border-slate-200 transition">
            <svg class="w-4 h-4 text-brand-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"/></svg>
            <span>Generator Hash</span>
          </button>
        </div>
      </div>

      <!-- Admin Authority Banner (Modul 6 Security Guard) -->
      <div class="p-4 rounded-2xl ${isAdminWalletAuthorized() ? 'bg-emerald-50 border-emerald-200 text-emerald-900' : 'bg-amber-50 border-amber-200 text-amber-900'} border text-xs flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <div class="flex items-start gap-2.5">
          <span class="text-base leading-none mt-0.5">${isAdminWalletAuthorized() ? '🔐' : '⚠️'}</span>
          <div>
            <div class="font-bold">${isAdminWalletAuthorized() ? 'Otoritas Wallet Admin Terverifikasi' : 'Wallet Admin Belum Terhubung / Tidak Terdaftar'}</div>
            <div class="text-[11px] opacity-85 mt-0.5">
              ${isAdminWalletAuthorized()
                ? `Signer aktif: ${escapeHtml(formatShortKey(APP_STATE.connectedWallet.publicKey, 6, 6))} — Siap mengalokasikan program & merilis termin.`
                : 'Sesuai pengamanan Modul 6, aksi alokasi program dan rilis termin dikunci hingga wallet Admin resmi (atau Mode Simulasi Admin) terhubung.'}
            </div>
          </div>
        </div>
        ${!isAdminWalletAuthorized() ? `
          <div class="flex flex-wrap items-center gap-2 shrink-0">
            <button onclick="openWalletModal()" class="bg-purple-600 hover:bg-purple-700 text-white font-bold px-4 py-2 rounded-xl text-xs transition shadow-xs">
              👻 Hubungkan Phantom Admin
            </button>
          </div>
        ` : ''}
      </div>

      <!-- Quick Metrics -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <div class="p-5 rounded-3xl bg-white border border-slate-200 shadow-xs">
          <div class="text-xs font-bold text-slate-500 uppercase tracking-wider mb-1">Total Dana Alokasi</div>
          <div class="text-2xl font-black text-slate-900 font-mono">${formatCurrency(totalFunds)}</div>
          <div class="mt-2 text-xs text-brand-700 font-semibold flex items-center gap-1">
            <span>${APP_STATE.programs.length} Program Terdaftar</span>
          </div>
        </div>

        <div class="p-5 rounded-3xl bg-white border border-slate-200 shadow-xs">
          <div class="text-xs font-bold text-slate-500 uppercase tracking-wider mb-1">Total Penerima</div>
          <div class="text-2xl font-black text-slate-900 font-mono">${totalStudents} Mahasiswa</div>
          <div class="mt-2 text-xs text-emerald-600 font-semibold flex items-center gap-1">
            <span>100% Terverifikasi PD-DIKTI</span>
          </div>
        </div>

        <div class="p-5 rounded-3xl bg-white border border-slate-200 shadow-xs">
          <div class="text-xs font-bold text-slate-500 uppercase tracking-wider mb-1">Program Berjalan</div>
          <div class="text-2xl font-black text-brand-700 font-mono">${activePrograms} Program</div>
          <div class="mt-2 text-xs text-blue-600 font-semibold flex items-center gap-1">
            <span>Termin Sedang Diproses</span>
          </div>
        </div>

        <div class="p-5 rounded-3xl bg-white border border-slate-200 shadow-xs">
          <div class="text-xs font-bold text-slate-500 uppercase tracking-wider mb-1">Program Selesai</div>
          <div class="text-2xl font-black text-purple-700 font-mono">${completedPrograms} Program</div>
          <div class="mt-2 text-xs text-purple-600 font-semibold flex items-center gap-1">
            <span>Audit Trail Lengkap</span>
          </div>
        </div>
      </div>

      <!-- Active Program Management Table -->
      <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-4">
        <div class="flex items-center justify-between">
          <div>
            <h3 class="text-base font-bold text-slate-900 font-serif">Daftar Program & Progres Termin Pencairan</h3>
            <p class="text-xs text-slate-500">Klik 'Rilis Termin' untuk mengeksekusi instruksi Memo on-chain ke Solana Devnet</p>
          </div>
          <span class="text-xs font-semibold bg-emerald-50 text-emerald-700 px-3 py-1 rounded-full border border-emerald-200">
            Devnet Live
          </span>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-left text-xs">
            <thead>
              <tr class="border-b border-slate-200 text-slate-400 font-bold uppercase tracking-wider">
                <th class="py-3 px-3">Kode / Program</th>
                <th class="py-3 px-3">Kategori</th>
                <th class="py-3 px-3">Total Anggaran</th>
                <th class="py-3 px-3">Kuota Mhs</th>
                <th class="py-3 px-3">Progres Termin</th>
                <th class="py-3 px-3">Status</th>
                <th class="py-3 px-3 text-right">Tindakan Admin</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100">
              ${APP_STATE.programs.length === 0 ? `
                <tr>
                  <td colspan="7" class="py-10 px-4 text-center text-slate-500">
                    <div class="font-bold text-slate-700 text-sm">Belum ada program beasiswa terdaftar</div>
                    <p class="text-xs text-slate-400 mt-1">Klik "Alokasi Program Baru" untuk menambahkan program pertama.</p>
                  </td>
                </tr>
              ` : APP_STATE.programs.map(p => {
                const percent = Math.round((p.terminsReleased / p.terminsTotal) * 100);
                const nextTermin = p.terminsReleased + 1;
                const canRelease = p.terminsReleased < p.terminsTotal;
                const safeId = escapeHtml(p.id);

                return `
                  <tr class="hover:bg-slate-50/70 transition-colors">
                    <td class="py-3.5 px-3">
                      <div class="font-bold text-slate-900">${escapeHtml(p.title)}</div>
                      <div class="font-mono text-[11px] text-slate-400">${safeId}</div>
                    </td>
                    <td class="py-3.5 px-3">
                      <span class="px-2 py-0.5 rounded-lg text-[10px] font-bold bg-slate-100 text-slate-700 border border-slate-200">
                        ${escapeHtml(p.category)}
                      </span>
                    </td>
                    <td class="py-3.5 px-3 font-mono font-bold text-slate-800">
                      ${formatCurrency(p.totalFund)}
                    </td>
                    <td class="py-3.5 px-3 font-semibold text-slate-700">
                      ${p.quota} Mhs
                    </td>
                    <td class="py-3.5 px-3">
                      <div class="w-32 space-y-1">
                        <div class="flex justify-between text-[10px] font-bold text-slate-600">
                          <span>${p.terminsReleased}/${p.terminsTotal} Termin</span>
                          <span>${percent}%</span>
                        </div>
                        <div class="w-full h-2 rounded-full bg-slate-100 overflow-hidden">
                          <div class="h-full bg-gradient-to-r from-brand-500 to-emerald-500 rounded-full" style="width: ${percent}%"></div>
                        </div>
                      </div>
                    </td>
                    <td class="py-3.5 px-3">
                      ${getStatusBadge(p.status)}
                    </td>
                    <td class="py-3.5 px-3 text-right space-x-1">
                      ${canRelease ? `
                        <button onclick="handleExecuteReleaseTermin('${safeId}', ${nextTermin})" class="bg-gradient-to-r from-brand-600 to-emerald-600 hover:from-brand-700 hover:to-emerald-700 text-white font-bold px-3 py-1.5 rounded-xl text-[11px] shadow-xs transition btn-lift">
                          Rilis Termin ${nextTermin}
                        </button>
                      ` : `
                        <span class="text-xs font-semibold text-emerald-600 bg-emerald-50 px-2.5 py-1 rounded-lg border border-emerald-200">Lengkap</span>
                      `}
                      <button onclick="navigate('verify-explorer');" class="bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold px-2.5 py-1.5 rounded-xl text-[11px] transition">
                        Detail
                      </button>
                    </td>
                  </tr>
                `;
              }).join('')}
            </tbody>
          </table>
        </div>
      </div>
    `;
  }

  function getNextAvailableProgramId() {
    let idx = 4;
    while (APP_STATE.programs.some(p => p.id.toUpperCase() === `BEA-2025-${String(idx).padStart(3, '0')}`)) {
      idx += 1;
    }
    return `BEA-2025-${String(idx).padStart(3, '0')}`;
  }

  let isSubmittingProgram = false;
  let isReleasingTermin = false;

  async function updateProgramAutoBatchHash(showNotice = false) {
    const id = (document.getElementById('input-prog-id')?.value || '').trim();
    const title = (document.getElementById('input-prog-title')?.value || '').trim();
    const category = document.getElementById('input-prog-category')?.value || '';
    const quota = document.getElementById('input-prog-quota')?.value || '0';
    const amountPer = document.getElementById('input-prog-amount-per')?.value || '0';
    const termins = document.getElementById('input-prog-termins')?.value || '3';
    const batchRaw = (document.getElementById('input-prog-batch-raw')?.value || '').trim();

    const canonicalString = `${id}|${title}|${category}|${quota}|${amountPer}|${termins}|${batchRaw || 'G.231.24.0065'}`;
    const hash = await calculateRealSHA256(canonicalString);
    const hashInput = document.getElementById('input-prog-batchhash');
    if (hashInput) hashInput.value = hash;

    const previewEl = document.getElementById('prog-sig-preview');
    if (previewEl) {
      const totalFund = Number(quota || 0) * Number(amountPer || 0);
      previewEl.textContent = `Program: ${id || '-'} | ${title || '(Judul Baru)'} | Total: ${formatCurrency(totalFund)} | Hash: ${hash.slice(0, 16)}...`;
    }
    if (showNotice) {
      showToast('Hash SHA-256 Dihitung Ulang', 'Root Batch Hash mengikuti data beasiswa yang sedang diisi.', 'info');
    }
  }

  // View: Add New Program & Manage
  function renderAdminProgramsPage(container) {
    const suggestedId = getNextAvailableProgramId();
    container.innerHTML = `
      <div class="flex items-center justify-between pb-2 border-b border-slate-200">
        <div>
          <h2 class="text-2xl font-black text-slate-900 font-serif">Alokasi Program Beasiswa Baru</h2>
          <p class="text-xs text-slate-500 mt-1">Isi detail program baru, hitung hash SHA-256 otomatis, dan tanda tangani dengan Phantom Wallet</p>
        </div>
        <button onclick="navigate('admin-dashboard')" class="bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-bold py-2 px-3.5 rounded-xl transition">
          &larr; Kembali ke Ringkasan
        </button>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- Form Allocation -->
        <div class="lg:col-span-2 p-6 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-4">
          <div class="flex items-center justify-between pb-2 border-b border-slate-100">
            <h3 class="text-base font-bold text-slate-900 font-serif">Formulir Alokasi Program</h3>
            <span class="text-[10px] font-bold bg-purple-50 text-purple-700 px-2.5 py-1 rounded-full border border-purple-200">Phantom Sign + Realtime Sync</span>
          </div>
          
          <form id="form-tambah-program" onsubmit="handleFormTambahProgram(event)" class="space-y-4">
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div class="space-y-1">
                <label class="text-xs font-bold text-slate-700">Kode Program:</label>
                <input id="input-prog-id" oninput="updateProgramAutoBatchHash()" type="text" class="w-full bg-slate-50 font-mono text-xs p-2.5 rounded-xl border border-slate-200 focus:bg-white focus:ring-2 focus:ring-brand-500 outline-none" value="${escapeHtml(suggestedId)}" required>
              </div>
              <div class="space-y-1">
                <label class="text-xs font-bold text-slate-700">Kategori Beasiswa:</label>
                <select id="input-prog-category" onchange="updateProgramAutoBatchHash()" class="w-full bg-slate-50 text-xs p-2.5 rounded-xl border border-slate-200 focus:bg-white focus:ring-2 focus:ring-brand-500 outline-none">
                  <option value="Prestasi">Prestasi Akademik</option>
                  <option value="Afirmasi">Afirmasi & 3T</option>
                  <option value="Riset">Hibah Riset / Skripsi</option>
                  <option value="Alumni">Donasi Alumni</option>
                  <option value="Bakat">Bakat Seni / Olahraga</option>
                </select>
              </div>
            </div>

            <div class="space-y-1">
              <label class="text-xs font-bold text-slate-700">Nama Program Beasiswa:</label>
              <input id="input-prog-title" oninput="updateProgramAutoBatchHash()" type="text" placeholder="Contoh: Beasiswa Talenta Digital AI & Cloud 2025" class="w-full bg-slate-50 text-xs p-2.5 rounded-xl border border-slate-200 focus:bg-white focus:ring-2 focus:ring-brand-500 outline-none" required>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
              <div class="space-y-1">
                <label class="text-xs font-bold text-slate-700">Kuota Mahasiswa:</label>
                <input id="input-prog-quota" oninput="updateProgramAutoBatchHash()" type="number" min="1" value="20" class="w-full bg-slate-50 font-mono text-xs p-2.5 rounded-xl border border-slate-200 focus:bg-white focus:ring-2 focus:ring-brand-500 outline-none" required>
              </div>
              <div class="space-y-1">
                <label class="text-xs font-bold text-slate-700">Nominal / Mahasiswa (Rp):</label>
                <input id="input-prog-amount-per" oninput="updateProgramAutoBatchHash()" type="number" min="100000" step="100000" value="5000000" class="w-full bg-slate-50 font-mono text-xs p-2.5 rounded-xl border border-slate-200 focus:bg-white focus:ring-2 focus:ring-brand-500 outline-none" required>
              </div>
              <div class="space-y-1">
                <label class="text-xs font-bold text-slate-700">Jumlah Termin Pencairan:</label>
                <select id="input-prog-termins" onchange="updateProgramAutoBatchHash()" class="w-full bg-slate-50 font-mono text-xs p-2.5 rounded-xl border border-slate-200 focus:bg-white focus:ring-2 focus:ring-brand-500 outline-none">
                  <option value="1">1 Termin (Sekaligus)</option>
                  <option value="2">2 Termin (50% - 50%)</option>
                  <option value="3" selected>3 Termin (40% - 30% - 30%)</option>
                </select>
              </div>
            </div>

            <div class="space-y-1">
              <label class="text-xs font-bold text-slate-700">Data Daftar Penerima / Catatan Batch (Off-Chain, untuk Hash):</label>
              <textarea id="input-prog-batch-raw" oninput="updateProgramAutoBatchHash()" rows="2" class="w-full bg-slate-50 font-mono text-xs p-2.5 rounded-xl border border-slate-200 focus:bg-white focus:ring-2 focus:ring-brand-500 outline-none" placeholder="G.231.24.0065,5000000,Mandiri">G.231.24.0065,5000000,Bank Mandiri</textarea>
            </div>

            <div class="space-y-1">
              <div class="flex items-center justify-between">
                <label class="text-xs font-bold text-slate-700">Root Batch Hash SHA-256 (Otomatis dari Data Baru):</label>
                <button type="button" onclick="updateProgramAutoBatchHash(true)" class="text-[11px] font-bold text-brand-600 hover:text-brand-700">Hitung Ulang SHA-256</button>
              </div>
              <input id="input-prog-batchhash" type="text" class="w-full bg-slate-900 text-emerald-400 font-mono text-xs p-2.5 rounded-xl border border-slate-800 focus:ring-2 focus:ring-brand-500 outline-none" value="" required>
              <p class="text-[11px] text-slate-400">Hash SHA-256 &amp; tanda tangan digital Phantom otomatis mengikuti data beasiswa baru yang Anda isi.</p>
            </div>

            <!-- Live Signature Payload Preview -->
            <div class="p-3.5 rounded-2xl bg-purple-50/70 border border-purple-200 text-xs space-y-1.5">
              <div class="flex items-center justify-between">
                <span class="font-bold text-purple-900">🔐 Ringkasan Payload Tanda Tangan Digital Phantom:</span>
                <span class="text-[10px] font-mono font-bold text-purple-700 bg-white px-2 py-0.5 rounded border border-purple-200">Dinamis</span>
              </div>
              <div id="prog-sig-preview" class="font-mono text-[11px] text-purple-800 break-all">Menghitung payload...</div>
            </div>

            <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-700">
              <label class="flex items-start gap-2.5 cursor-pointer">
                <input id="input-prog-include-student" type="checkbox" checked class="mt-0.5 rounded text-brand-600 focus:ring-brand-500">
                <span>Sertakan mahasiswa aktif (<strong>Aulia Rachman • G.231.24.0065</strong>) sebagai penerima program ini agar langsung bisa diuji <strong>Rilis Termin &rarr; Tanda Tangan Digital Mahasiswa &rarr; Verifikasi Beasiswa</strong> secara realtime.</span>
              </label>
            </div>

            <div class="pt-2">
              <button id="btn-submit-program" type="submit" class="w-full flex items-center justify-center gap-2 bg-gradient-to-r from-brand-600 via-emerald-600 to-purple-600 hover:from-brand-700 hover:to-purple-700 text-white font-bold py-3 px-6 rounded-2xl shadow-md transition btn-lift">
                <svg class="w-4 h-4 text-emerald-200" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"/></svg>
                <span>Tanda Tangani via Phantom &amp; Publikasikan Realtime</span>
              </button>
            </div>
          </form>
        </div>

        <!-- Sidebar Info -->
        <div class="space-y-4">
          <div class="p-5 rounded-3xl bg-brand-50/70 border border-brand-200 text-xs space-y-3">
            <div class="flex items-center gap-2 font-bold text-brand-900">
              <span class="text-base">💡</span>
              <span>Prinsip Zero-PII UU PDP</span>
            </div>
            <p class="text-slate-600 leading-relaxed">
              Sesuai amanat UU Perlindungan Data Pribadi No. 27 Tahun 2022, data sensitif mahasiswa seperti Nama Lengkap, NIK, dan Nomor Rekening tidak boleh diunggah mentah ke jaringan blockchain publik.
            </p>
            <p class="text-slate-600 leading-relaxed">
              GrantTrace menerapkan metode <strong>Kriptografi SHA-256 Merkle Root</strong>: setiap beasiswa baru dihitung hash-nya di browser lalu ditandatangani oleh <strong>Phantom Wallet</strong> dan langsung muncul di Log On-Chain &amp; Verifikasi Beasiswa.
            </p>
          </div>

          <div class="p-5 rounded-3xl bg-white border border-slate-200 text-xs space-y-2">
            <span class="font-bold text-slate-700 block">Karakteristik Transaksi Phantom:</span>
            <div class="flex justify-between py-1 border-b border-slate-100">
              <span class="text-slate-500">Program ID:</span>
              <span class="font-mono font-bold text-slate-800">MemoSq4g...cHr</span>
            </div>
            <div class="flex justify-between py-1 border-b border-slate-100">
              <span class="text-slate-500">Mode Tanda Tangan:</span>
              <span class="font-mono text-purple-700 font-bold">SPL Memo / Ed25519</span>
            </div>
            <div class="flex justify-between py-1">
              <span class="text-slate-500">Sinkronisasi UI:</span>
              <span class="font-bold text-emerald-600">Realtime (SSE + Local)</span>
            </div>
          </div>
        </div>
      </div>
    `;

    updateProgramAutoBatchHash(false);
  }

  // Handle Form Submit: Add New Program (Phantom Sign + Realtime Sync)
  async function handleFormTambahProgram(event) {
    event.preventDefault();
    if (isSubmittingProgram) return;
    if (!requireAdminAuthority()) return;

    const id = document.getElementById('input-prog-id').value.trim();
    const title = document.getElementById('input-prog-title').value.trim();
    const category = document.getElementById('input-prog-category').value;
    const quota = Number(document.getElementById('input-prog-quota').value);
    const amountPer = Number(document.getElementById('input-prog-amount-per').value);
    const termins = Number(document.getElementById('input-prog-termins').value);
    const batchHash = document.getElementById('input-prog-batchhash').value.trim().toLowerCase();
    const includeStudent = Boolean(document.getElementById('input-prog-include-student')?.checked);

    if (!/^[A-Za-z0-9_-]{3,32}$/.test(id)) {
      showToast('Kode Program Tidak Valid', 'Gunakan 3-32 karakter huruf, angka, atau tanda hubung (misal BEA-2025-004).', 'warning');
      return;
    }
    if (APP_STATE.programs.some(p => p.id.toLowerCase() === id.toLowerCase())) {
      showToast('Kode Program Duplikat', `Program dengan kode ${id} sudah terdaftar di sistem.`, 'error');
      return;
    }
    if (!title || title.length < 5) {
      showToast('Nama Program Terlalu Singkat', 'Masukkan nama program minimal 5 karakter.', 'warning');
      return;
    }
    if (!Number.isInteger(quota) || quota < 1 || !Number.isInteger(amountPer) || amountPer < 100000) {
      showToast('Nominal / Kuota Tidak Valid', 'Kuota minimal 1 mahasiswa dan nominal minimal Rp 100.000.', 'warning');
      return;
    }
    if (!Number.isInteger(termins) || termins < 1 || termins > 3) {
      showToast('Jumlah Termin Tidak Valid', 'Pilih jumlah termin antara 1 sampai 3.', 'warning');
      return;
    }
    if (!/^[0-9a-f]{64}$/.test(batchHash)) {
      showToast('Hash SHA-256 Tidak Valid', 'Root Batch Hash harus tepat 64 karakter heksadesimal (0-9, a-f).', 'error');
      return;
    }

    const totalFund = quota * amountPer;
    const tsUnix = Math.floor(Date.now() / 1000);
    const memoPayload = {
      app: "GrantTrace",
      ver: "1.0",
      act: "ALLOCATE_PROGRAM",
      pid: id,
      ttl: title,
      tot: totalFund,
      qta: quota,
      trm: termins,
      bth: batchHash,
      ts: tsUnix
    };
    const humanMsg = `GrantTrace Alokasi Program Baru:\nKode: ${id}\nProgram: ${title}\nKategori: ${category}\nTotal Dana: ${formatCurrency(totalFund)}\nKuota: ${quota} Mahasiswa (${termins} Termin)\nBatch Hash SHA-256: ${batchHash}\nSlot: ${APP_STATE.currentSlot}`;

    const btn = document.getElementById('btn-submit-program');
    const prevBtnHtml = btn ? btn.innerHTML : '';
    isSubmittingProgram = true;
    if (btn) {
      btn.disabled = true;
      btn.innerHTML = '<span>⏳ Menunggu Tanda Tangan Phantom...</span>';
    }

    let sigResult;
    try {
      sigResult = await signGrantTracePayloadWithPhantom(memoPayload, humanMsg);
    } finally {
      isSubmittingProgram = false;
      if (btn) {
        btn.disabled = false;
        btn.innerHTML = prevBtnHtml;
      }
    }

    if (!sigResult || !sigResult.ok) return;

    const authorityKey = sigResult.authority;
    const newProg = {
      id: id,
      title: title,
      category: category,
      totalFund: totalFund,
      quota: quota,
      fundPerStudent: amountPer,
      terminsTotal: termins,
      terminsReleased: 0,
      status: "Aktif",
      batchHash: batchHash,
      authority: authorityKey,
      createdDate: new Date().toISOString().slice(0, 10),
      description: `Program beasiswa ${category} dengan kuota ${quota} penerima.`
    };

    APP_STATE.programs.unshift(newProg);

    const newTx = {
      txSig: sigResult.txSig,
      isRealDevnetTx: sigResult.isRealDevnetTx,
      signMethod: sigResult.signMethod,
      signatureHex: sigResult.signatureHex,
      slot: sigResult.slot,
      timestamp: new Date().toISOString().replace('T', ' ').slice(0, 19) + ' UTC',
      action: "ALLOCATE_PROGRAM",
      programId: id,
      termin: 0,
      amount: totalFund,
      authority: authorityKey,
      signerLabel: "Admin Kampus (Phantom)",
      payloadMemo: memoPayload
    };

    APP_STATE.auditLogs.unshift(newTx);

    if (includeStudent) {
      APP_STATE.beneficiaries.unshift({
        id: "MHS-001",
        name: "Aulia Rachman",
        maskedName: "Au*** Ra*****",
        nim: "G.231.24.0065",
        maskedNim: "G.231.24.0065",
        prodi: "Teknik Informatika",
        semester: 4,
        programId: id,
        bankName: "Bank Mandiri",
        maskedAccount: "136-00-****-4491",
        termin1Status: "Allocated",
        termin2Status: termins >= 2 ? "Allocated" : "-",
        termin3Status: termins >= 3 ? "Allocated" : "-",
        totalDisbursed: 0,
        totalAllocated: amountPer,
        isCurrentUser: true
      });
    }

    await saveLedgerState('ALLOCATE_PROGRAM', id, sigResult.txSig);

    showToast('Beasiswa Baru Tercatat Realtime!', `Program ${id} ditandatangani Phantom dan langsung tampil di Log On-Chain & Verifikasi Beasiswa.`, 'success');
    navigate('verify-explorer');
  }

  function generateRandomSampleHash() {
    updateProgramAutoBatchHash(true);
  }

  // Handle Release Termin (with Modul 6 Auth, Phantom Sign & Idempotency Guard)
  async function handleExecuteReleaseTermin(programId, terminNum) {
    if (isReleasingTermin) return;
    if (!requireAdminAuthority()) return;

    const prog = APP_STATE.programs.find(p => p.id === programId);
    if (!prog) {
      showToast('Program Tidak Ditemukan', `Kode program ${programId} tidak valid.`, 'error');
      return;
    }

    if (prog.terminsReleased >= prog.terminsTotal) {
      showToast('Termin Penuh', 'Seluruh termin program ini telah dirilis.', 'warning');
      return;
    }

    if (terminNum !== prog.terminsReleased + 1) {
      showToast('Urutan Termin Tidak Valid', `Termin berikutnya yang seharusnya dirilis adalah Termin ${prog.terminsReleased + 1}.`, 'warning');
      return;
    }

    const terminAmount = Math.floor(prog.totalFund / prog.terminsTotal);
    const tsUnix = Math.floor(Date.now() / 1000);
    const memoPayload = {
      app: "GrantTrace",
      ver: "1.0",
      act: "RELEASE_TERMIN",
      pid: prog.id,
      trm: terminNum,
      amt: terminAmount,
      cnt: prog.quota,
      bth: prog.batchHash,
      ts: tsUnix
    };
    const humanMsg = `GrantTrace Rilis Termin:\nProgram: ${prog.id} (${prog.title})\nTermin: ${terminNum}/${prog.terminsTotal}\nNominal Termin: ${formatCurrency(terminAmount)}\nBatch Hash: ${prog.batchHash}\nSlot: ${APP_STATE.currentSlot}`;

    isReleasingTermin = true;
    let sigResult;
    try {
      sigResult = await signGrantTracePayloadWithPhantom(memoPayload, humanMsg);
    } finally {
      isReleasingTermin = false;
    }

    if (!sigResult || !sigResult.ok) return;

    prog.terminsReleased = terminNum;
    if (prog.terminsReleased === prog.terminsTotal) {
      prog.status = 'Selesai';
    }

    const authorityKey = sigResult.authority;
    const newTx = {
      txSig: sigResult.txSig,
      isRealDevnetTx: sigResult.isRealDevnetTx,
      signMethod: sigResult.signMethod,
      signatureHex: sigResult.signatureHex,
      slot: sigResult.slot,
      timestamp: new Date().toISOString().replace('T', ' ').slice(0, 19) + ' UTC',
      action: "RELEASE_TERMIN",
      programId: prog.id,
      termin: terminNum,
      amount: terminAmount,
      authority: authorityKey,
      signerLabel: "Admin Kampus (Phantom)",
      payloadMemo: memoPayload
    };

    APP_STATE.auditLogs.unshift(newTx);

    // Update students on that program for termin 1, 2, or 3
    APP_STATE.beneficiaries.forEach(b => {
      if (b.programId === prog.id) {
        if (terminNum === 1) b.termin1Status = 'Released';
        if (terminNum === 2) b.termin2Status = 'Released';
        if (terminNum === 3) b.termin3Status = 'Released';
      }
    });

    await saveLedgerState('RELEASE_TERMIN', prog.id, sigResult.txSig);

    showToast(`Termin ${terminNum} Dirilis Realtime!`, `Dana ${formatCurrency(terminAmount)} untuk ${prog.id} ditandatangani Phantom di Slot #${sigResult.slot.toLocaleString()}`, 'success');
    renderAdminDashboardPage(document.getElementById('view-container'));
  }

  // View: Masked Beneficiaries (UU PDP Compliant)
  function renderAdminBeneficiariesPage(container) {
    container.innerHTML = `
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-2 border-b border-slate-200">
        <div>
          <div class="flex items-center gap-2">
            <span class="w-3 h-3 rounded-full bg-emerald-500"></span>
            <h2 class="text-2xl font-black text-slate-900 font-serif">Daftar Penerima Beasiswa (Masked PII)</h2>
          </div>
          <p class="text-xs text-slate-500 mt-1">Kepatuhan UU PDP No. 27/2022: Identitas nama dan rekening tersamar di tampilan publik</p>
        </div>
        <div class="flex items-center gap-2">
          <button onclick="navigate('hash-generator')" class="bg-brand-50 hover:bg-brand-100 text-brand-700 text-xs font-bold py-2 px-3.5 rounded-xl border border-brand-200 transition">
            Hitung Batch Hash &rarr;
          </button>
        </div>
      </div>

      <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-4">
        <div class="overflow-x-auto">
          <table class="w-full text-left text-xs">
            <thead>
              <tr class="border-b border-slate-200 text-slate-400 font-bold uppercase tracking-wider">
                <th class="py-3 px-3">Mahasiswa</th>
                <th class="py-3 px-3">Program</th>
                <th class="py-3 px-3">Rekening Bank</th>
                <th class="py-3 px-3 text-center">Termin 1</th>
                <th class="py-3 px-3 text-center">Termin 2</th>
                <th class="py-3 px-3 text-center">Termin 3</th>
                <th class="py-3 px-3 text-right">Total Tersalur</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100">
              ${APP_STATE.beneficiaries.length === 0 ? `
                <tr>
                  <td colspan="7" class="py-10 px-4 text-center text-slate-500">
                    <div class="font-bold text-slate-700 text-sm">Belum ada data penerima beasiswa</div>
                    <p class="text-xs text-slate-400 mt-1">Data penerima tersamar akan muncul di sini setelah batch ditambahkan.</p>
                  </td>
                </tr>
              ` : APP_STATE.beneficiaries.map(b => `
                <tr class="hover:bg-slate-50/70 transition-colors">
                  <td class="py-3.5 px-3">
                    <div class="font-bold text-slate-900 flex items-center gap-2">
                      <span>${escapeHtml(b.maskedName)}</span>
                      ${b.isCurrentUser ? '<span class="text-[9px] bg-emerald-100 text-emerald-800 font-bold px-1.5 py-0.2 rounded border border-emerald-300">Akun Anda</span>' : ''}
                    </div>
                    <div class="font-mono text-[11px] text-slate-400">${escapeHtml(b.maskedNim)} • ${escapeHtml(b.prodi)}</div>
                  </td>
                  <td class="py-3.5 px-3">
                    <span class="font-mono font-semibold text-slate-700">${escapeHtml(b.programId)}</span>
                  </td>
                  <td class="py-3.5 px-3">
                    <div class="font-semibold text-slate-800">${escapeHtml(b.bankName)}</div>
                    <div class="font-mono text-[11px] text-slate-400">${escapeHtml(b.maskedAccount)}</div>
                  </td>
                  <td class="py-3.5 px-3 text-center">
                    ${getStatusBadge(b.termin1Status)}
                  </td>
                  <td class="py-3.5 px-3 text-center">
                    ${getStatusBadge(b.termin2Status)}
                  </td>
                  <td class="py-3.5 px-3 text-center">
                    ${getStatusBadge(b.termin3Status)}
                  </td>
                  <td class="py-3.5 px-3 text-right font-mono font-bold text-slate-900">
                    ${formatCurrency(b.totalDisbursed)}
                  </td>
                </tr>
              `).join('')}
            </tbody>
          </table>
        </div>
      </div>
    `;
  }

  // View: Live SHA-256 Batch Generator (Inspired by Kopi Gayo)
  function renderHashGeneratorPage(container) {
    container.innerHTML = `
      <div class="flex items-center justify-between pb-2 border-b border-slate-200">
        <div>
          <h2 class="text-2xl font-black text-slate-900 font-serif">Generator Root Hash SHA-256</h2>
          <p class="text-xs text-slate-500 mt-1">Perhitungan digest kriptografis instan untuk pembuktian integritas daftar mahasiswa</p>
        </div>
        <span class="text-xs font-semibold bg-emerald-50 text-emerald-700 px-3 py-1 rounded-full border border-emerald-200">
          Client-Side WebCrypto
        </span>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <!-- Input Sandbox -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-4">
          <div class="flex items-center justify-between">
            <h3 class="text-base font-bold text-slate-900 font-serif">Input Data Batch Penerima</h3>
            <button onclick="loadSampleBatchData()" class="text-xs font-bold text-brand-600 hover:text-brand-700">
              Gunakan Contoh Data
            </button>
          </div>

          <div class="space-y-1">
            <label class="text-xs font-bold text-slate-600">Daftar NIM & Nominal (CSV / Plaintext Format):</label>
            <textarea id="hash-input-text" rows="8" class="w-full bg-slate-50 font-mono text-xs p-3 rounded-2xl border border-slate-200 focus:bg-white focus:ring-2 focus:ring-brand-500 outline-none leading-relaxed" placeholder="Contoh format:\\nG.231.24.0065,2000000,Mandiri\\nG.231.24.0088,2000000,BNI\\nG.231.23.0112,1660000,BRI"></textarea>
          </div>

          <button onclick="handleCalculateHashLive()" class="w-full flex items-center justify-center gap-2 bg-brand-600 hover:bg-brand-700 text-white font-bold py-3 px-6 rounded-2xl shadow-xs transition btn-lift">
            <svg class="w-4 h-4 text-emerald-200" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"/></svg>
            <span>Kalkulasi Digest SHA-256</span>
          </button>
        </div>

        <!-- Hash Output & Verification Result -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-4 flex flex-col justify-between">
          <div class="space-y-4">
            <h3 class="text-base font-bold text-slate-900 font-serif">Hasil Digest Kriptografis</h3>

            <div class="space-y-1.5">
              <label class="text-xs font-bold text-slate-500 uppercase tracking-wider">Hasil SHA-256 (Hex):</label>
              <div class="p-4 rounded-2xl bg-slate-900 text-emerald-400 font-mono text-xs break-all leading-relaxed border border-slate-800" id="live-hash-result">
                e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
              </div>
            </div>

            <div class="p-4 rounded-2xl bg-emerald-50 border border-emerald-200 space-y-2">
              <div class="flex items-center gap-2 text-emerald-800 font-bold text-xs">
                <svg class="w-4 h-4 text-emerald-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/></svg>
                <span>Kesesuaian dengan On-Chain Ledger</span>
              </div>
              <p class="text-xs text-slate-600 leading-relaxed" id="hash-match-status">
                Hash default di atas (SHA-256 string kosong) dipakai sebagai data uji awal program <strong>BEA-2025-001 (Beasiswa Prestasi Akademik Unggulan 2025)</strong> pada registry Audit Trail.
              </p>
            </div>
          </div>

          <div class="pt-4 border-t border-slate-100 flex items-center justify-between text-xs">
            <span class="text-slate-500">Panjang Output: <strong class="text-slate-800 font-mono">256-bit (64 Hex)</strong></span>
            <button onclick="copyGeneratedHash()" class="text-brand-600 hover:text-brand-700 font-bold">
              Salin Hash
            </button>
          </div>
        </div>
      </div>
    `;
  }

  function loadSampleBatchData() {
    const area = document.getElementById('hash-input-text');
    if (area) {
      area.value = "G.231.24.0065,2000000,Mandiri,Termin1\\nG.231.24.0088,2000000,BNI,Termin1\\nG.231.23.0112,1660000,BRI,Termin1\\nG.231.24.0042,2500000,BCA,Termin1";
      handleCalculateHashLive();
    }
  }

  async function handleCalculateHashLive() {
    const text = document.getElementById('hash-input-text').value;
    const hashEl = document.getElementById('live-hash-result');
    const matchEl = document.getElementById('hash-match-status');

    if (!text.trim()) {
      showToast('Input Kosong', 'Ketik teks data batch untuk menghitung hash.', 'warning');
      return;
    }

    const hash = await calculateRealSHA256(text);
    if (hashEl) hashEl.textContent = hash;

    // Check against active programs
    const matchedProg = APP_STATE.programs.find(p => p.batchHash === hash);
    if (matchedProg) {
      if (matchEl) matchEl.innerHTML = `Digest cocok dengan program <strong>${escapeHtml(matchedProg.id)} (${escapeHtml(matchedProg.title)})</strong> di registry on-chain!`;
      showToast('Hash Cocok!', `Hash terverifikasi sama dengan ${matchedProg.id}`, 'success');
    } else {
      if (matchEl) matchEl.innerHTML = `Digest valid dihitung secara kriptografis (Standar SHA-256). Siap ditautkan ke program baru.`;
      showToast('Kalkulasi Selesai', 'Digest SHA-256 berhasil dihitung.', 'info');
    }
  }

  function copyGeneratedHash() {
    const el = document.getElementById('live-hash-result');
    if (el) {
      navigator.clipboard.writeText(el.textContent.trim());
      showToast('Tersalin', 'Hash SHA-256 disalin ke clipboard.', 'success');
    }
  }
"""
