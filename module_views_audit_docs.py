# -*- coding: utf-8 -*-

VIEWS_AUDIT_DOCS = """
  // ==========================================
  // VIEW: AUDIT LOGS, EXPLORER, STRIDE & DOCS
  // ==========================================

  // View: Public Transparency Dashboard
  function renderPublicDashboardPage(container) {
    const totalFunds = APP_STATE.programs.reduce((acc, p) => acc + p.totalFund, 0);
    const totalStudents = APP_STATE.programs.reduce((acc, p) => acc + p.quota, 0);

    container.innerHTML = `
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-2 border-b border-slate-200">
        <div>
          <div class="flex items-center gap-2">
            <span class="w-3 h-3 rounded-full bg-purple-600"></span>
            <h2 class="text-2xl font-black text-slate-900 font-serif">Dashboard Transparansi Publik & Donatur</h2>
          </div>
          <p class="text-xs text-slate-500 mt-1">Audit terbuka jejak penyaluran dana beasiswa tanpa akses data rahasia pribadi</p>
        </div>
        <div class="flex items-center gap-2">
          <button onclick="navigate('verify-explorer')" class="bg-purple-600 hover:bg-purple-700 text-white text-xs font-bold py-2.5 px-4 rounded-xl shadow-xs transition btn-lift">
            Verifikasi Sertifikat On-Chain &rarr;
          </button>
        </div>
      </div>

      <!-- Public Key Stats -->
      <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
        <div class="p-5 rounded-3xl bg-white border border-slate-200 shadow-xs">
          <div class="text-xs font-bold text-slate-500 uppercase tracking-wider mb-1">Total Dana Terpantau</div>
          <div class="text-2xl font-black text-slate-900 font-mono">${formatCurrency(totalFunds)}</div>
          <div class="mt-2 text-xs text-purple-600 font-semibold">100% Diawasi Publik</div>
        </div>

        <div class="p-5 rounded-3xl bg-white border border-slate-200 shadow-xs">
          <div class="text-xs font-bold text-slate-500 uppercase tracking-wider mb-1">Mahasiswa Terbantu</div>
          <div class="text-2xl font-black text-slate-900 font-mono">${totalStudents} Penerima</div>
          <div class="mt-2 text-xs text-emerald-600 font-semibold">Identitas Tersamar (UU PDP)</div>
        </div>

        <div class="p-5 rounded-3xl bg-white border border-slate-200 shadow-xs">
          <div class="text-xs font-bold text-slate-500 uppercase tracking-wider mb-1">Integritas Transaksi</div>
          <div class="text-2xl font-black text-emerald-600 font-mono">100% Terverifikasi</div>
          <div class="mt-2 text-xs text-emerald-600 font-semibold">Solana Memo Cluster</div>
        </div>
      </div>

      <!-- Programs Public Overview -->
      <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-4">
        <h3 class="text-base font-bold text-slate-900 font-serif">Alokasi & Penyerapan Dana per Program</h3>
        <div class="space-y-4">
          ${APP_STATE.programs.length === 0 ? `
            <div class="p-8 rounded-2xl bg-slate-50 border border-slate-200 text-center text-xs text-slate-500">
              Belum ada program beasiswa yang tersedia untuk diaudit.
            </div>
          ` : APP_STATE.programs.map(p => {
            const percent = Math.round((p.terminsReleased / p.terminsTotal) * 100);
            const progTx = APP_STATE.auditLogs.find(l => l.programId === p.id);
            return `
              <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2">
                <div class="flex items-center justify-between flex-wrap gap-2">
                  <div>
                    <h4 class="font-bold text-slate-900 text-sm">${escapeHtml(p.title)}</h4>
                    <span class="font-mono text-xs text-slate-400">${escapeHtml(p.id)} • Kategori: ${escapeHtml(p.category)}</span>
                  </div>
                  <div class="text-right">
                    <div class="font-mono font-bold text-slate-900 text-sm">${formatCurrency(p.totalFund)}</div>
                    <span class="text-xs text-slate-500">${p.quota} Mahasiswa (${formatCurrency(p.fundPerStudent)} / mhs)</span>
                  </div>
                </div>

                <div class="space-y-1">
                  <div class="flex justify-between text-xs font-bold text-slate-600">
                    <span>Penyerapan Termin: ${p.terminsReleased} dari ${p.terminsTotal}</span>
                    <span>${percent}%</span>
                  </div>
                  <div class="w-full h-2.5 rounded-full bg-slate-200 overflow-hidden">
                    <div class="h-full bg-gradient-to-r from-purple-500 to-indigo-600 rounded-full" style="width: ${percent}%"></div>
                  </div>
                </div>

                <div class="pt-2 flex items-center justify-between text-[11px] text-slate-500">
                  <div class="truncate max-w-xs font-mono">Batch Root: ${escapeHtml(p.batchHash.slice(0, 16))}...</div>
                  ${progTx ? `
                    <button onclick="openTxInspector('${escapeHtml(progTx.txSig)}')" class="text-purple-600 font-bold hover:underline">
                      Periksa Tx On-Chain &rarr;
                    </button>
                  ` : `
                    <span class="text-slate-400 italic">Belum ada Tx</span>
                  `}
                </div>
              </div>
            `;
          }).join('')}
        </div>
      </div>
    `;
  }

  // View: Public Audit Trail Feed (Realtime)
  function renderPublicAuditPage(container) {
    container.innerHTML = `
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-2 border-b border-slate-200">
        <div>
          <div class="flex items-center gap-2">
            <span class="w-3 h-3 rounded-full bg-brand-600"></span>
            <h2 class="text-2xl font-black text-slate-900 font-serif">Audit Trail On-Chain Solana Devnet</h2>
            <span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-bold bg-emerald-50 text-emerald-700 border border-emerald-200">
              <span class="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-ping"></span>
              <span>REALTIME</span>
            </span>
          </div>
          <p class="text-xs text-slate-500 mt-1">Daftar transaksi memo SPL &amp; tanda tangan Phantom yang tersinkronisasi otomatis saat beasiswa baru ditambahkan</p>
        </div>
        <div class="flex items-center gap-2">
          <span class="text-xs font-mono font-bold text-slate-700 bg-slate-100 px-3 py-1.5 rounded-xl border border-slate-200">
            Total: ${APP_STATE.auditLogs.length} Transaksi
          </span>
        </div>
      </div>

      <!-- Filter Controls -->
      <div class="flex flex-wrap items-center gap-3">
        <input id="audit-search-input" oninput="filterAuditLogsTable()" type="text" placeholder="Cari Tx Signature, Program ID, atau Tindakan..." class="flex-1 min-w-[240px] bg-white text-xs p-2.5 rounded-xl border border-slate-200 focus:ring-2 focus:ring-brand-500 outline-none">
        <select id="audit-filter-action" onchange="filterAuditLogsTable()" class="bg-white text-xs p-2.5 rounded-xl border border-slate-200 focus:ring-2 focus:ring-brand-500 outline-none font-semibold">
          <option value="">Semua Tindakan</option>
          <option value="RELEASE_TERMIN">RELEASE_TERMIN</option>
          <option value="ACKNOWLEDGE_GRANT">ACKNOWLEDGE_GRANT</option>
          <option value="ALLOCATE_PROGRAM">ALLOCATE_PROGRAM</option>
        </select>
      </div>

      <!-- Audit Table -->
      <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-4">
        <div class="overflow-x-auto">
          <table class="w-full text-left text-xs" id="audit-logs-table">
            <thead>
              <tr class="border-b border-slate-200 text-slate-400 font-bold uppercase tracking-wider">
                <th class="py-3 px-3">Slot / Waktu</th>
                <th class="py-3 px-3">Aksi On-Chain</th>
                <th class="py-3 px-3">Program ID</th>
                <th class="py-3 px-3">Nominal Transaksi</th>
                <th class="py-3 px-3">Penandatangan (Authority)</th>
                <th class="py-3 px-3 text-right">Detail</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100" id="audit-logs-body">
              ${renderAuditLogRows(APP_STATE.auditLogs)}
            </tbody>
          </table>
        </div>
      </div>
    `;
  }

  function renderAuditLogRows(logs) {
    if (!logs.length) {
      return `<tr><td colspan="6" class="text-center py-8 text-slate-400">Tidak ada log transaksi yang sesuai filter.</td></tr>`;
    }
    return logs.map(tx => `
      <tr class="hover:bg-slate-50/80 transition-colors">
        <td class="py-3.5 px-3">
          <div class="font-mono font-bold text-slate-900">#${tx.slot.toLocaleString()}</div>
          <div class="text-[10px] text-slate-400">${escapeHtml(tx.timestamp)}</div>
        </td>
        <td class="py-3.5 px-3">
          <span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full font-bold text-[10px] ${tx.action === 'RELEASE_TERMIN' ? 'bg-blue-100 text-blue-800' : tx.action === 'ACKNOWLEDGE_GRANT' ? 'bg-emerald-100 text-emerald-800' : 'bg-purple-100 text-purple-800'}">
            ${escapeHtml(tx.action)}
          </span>
        </td>
        <td class="py-3.5 px-3 font-semibold text-slate-800">${escapeHtml(tx.programId)}</td>
        <td class="py-3.5 px-3 font-mono font-bold text-slate-900">${formatCurrency(tx.amount)}</td>
        <td class="py-3.5 px-3 font-mono text-slate-600">
          <div>${escapeHtml(formatShortKey(tx.authority))}</div>
          <div class="text-[10px] text-slate-400">${escapeHtml(tx.signerLabel)}</div>
        </td>
        <td class="py-3.5 px-3 text-right">
          <button onclick="openTxInspector('${escapeHtml(tx.txSig)}')" class="bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold px-3 py-1.5 rounded-xl text-[11px] transition">
            Inspeksi
          </button>
        </td>
      </tr>
    `).join('');
  }

  function filterAuditLogsTable() {
    const q = (document.getElementById('audit-search-input')?.value || '').toLowerCase();
    const action = document.getElementById('audit-filter-action')?.value || '';

    const filtered = APP_STATE.auditLogs.filter(tx => {
      const matchQ = tx.txSig.toLowerCase().includes(q) ||
                     tx.programId.toLowerCase().includes(q) ||
                     tx.action.toLowerCase().includes(q) ||
                     tx.signerLabel.toLowerCase().includes(q);
      const matchAction = !action || tx.action === action;
      return matchQ && matchAction;
    });

    const body = document.getElementById('audit-logs-body');
    if (body) body.innerHTML = renderAuditLogRows(filtered);
  }

  // View: On-Chain Certificate & Program Explorer (Realtime mengikuti program terbaru)
  function renderVerifyExplorerPage(container) {
    const activeProgId = APP_STATE.latestProgramId || APP_STATE.programs[0]?.id;
    const defaultProg = APP_STATE.programs.find(p => p.id === activeProgId) || APP_STATE.programs[0];

    container.innerHTML = `
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 pb-2 border-b border-slate-200">
        <div>
          <div class="flex items-center gap-2">
            <h2 class="text-2xl font-black text-slate-900 font-serif">Verifikasi Sertifikat & Status On-Chain</h2>
            <span class="inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-bold bg-emerald-50 text-emerald-700 border border-emerald-200">
              <span class="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-ping"></span>
              <span>LIVE TERBARU</span>
            </span>
          </div>
          <p class="text-xs text-slate-500 mt-1">Otomatis menampilkan program beasiswa &amp; tanda tangan digital terbaru setelah input atau konfirmasi</p>
        </div>
        <span class="text-xs font-semibold bg-emerald-50 text-emerald-700 px-3 py-1 rounded-full border border-emerald-200 self-start sm:self-auto">
          Zero-Trust Verification
        </span>
      </div>

      <!-- Search Program Selector -->
      <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-4">
        <div class="flex flex-col sm:flex-row items-center gap-3">
          <label class="text-xs font-bold text-slate-600 sm:w-40 shrink-0">Pilih Program Beasiswa:</label>
          <select id="verify-program-select" onchange="updateVerificationCertificate(this.value)" class="flex-1 w-full bg-slate-50 text-xs font-bold p-2.5 rounded-xl border border-slate-200 outline-none">
            ${APP_STATE.programs.length === 0
              ? '<option value="">Belum ada program terdaftar</option>'
              : APP_STATE.programs.map(p => `
              <option value="${escapeHtml(p.id)}" ${defaultProg && p.id === defaultProg.id ? 'selected' : ''}>${escapeHtml(p.id)} — ${escapeHtml(p.title)}${p.id === APP_STATE.latestProgramId ? ' (Terbaru)' : ''}</option>
            `).join('')}
          </select>
        </div>
      </div>

      <!-- Verification Certificate Card -->
      <div id="certificate-container">
        ${defaultProg ? renderCertificateHtml(defaultProg) : `
          <div class="p-8 rounded-3xl bg-white border border-slate-200 text-center text-xs text-slate-500">
            Belum ada program beasiswa yang tersedia untuk diverifikasi.
          </div>
        `}
      </div>
    `;
  }

  function updateVerificationCertificate(progId) {
    const prog = APP_STATE.programs.find(p => p.id === progId) || APP_STATE.programs[0];
    const container = document.getElementById('certificate-container');
    if (!prog) {
      if (container) container.innerHTML = '<div class="p-8 rounded-3xl bg-white border border-slate-200 text-center text-xs text-slate-500">Belum ada program beasiswa yang tersedia.</div>';
      return;
    }
    APP_STATE.latestProgramId = prog.id;
    if (container) container.innerHTML = renderCertificateHtml(prog);
    showToast('Sertifikat Diperbarui', `Memuat data audit on-chain untuk ${prog.id}`, 'info');
  }

  function renderCertificateHtml(prog) {
    const progLogs = APP_STATE.auditLogs.filter(l => l.programId === prog.id);
    const allocTx = progLogs.find(l => l.action === 'ALLOCATE_PROGRAM') || progLogs[0];
    const ackTx = progLogs.find(l => l.action === 'ACKNOWLEDGE_GRANT');
    const releaseTx = progLogs.find(l => l.action === 'RELEASE_TERMIN');

    return `
      <div class="p-8 sm:p-10 rounded-3xl bg-gradient-to-b from-white via-slate-50/50 to-emerald-50/20 border-2 border-emerald-500/30 shadow-lg relative overflow-hidden space-y-6">
        
        <!-- Watermark / Seal Icon -->
        <div class="absolute -right-8 -bottom-8 w-64 h-64 text-emerald-600/5 pointer-events-none">
          <svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2L3 7v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V7l-9-5zm0 18c-3.75-1.02-6.5-4.88-6.5-9V8.3l6.5-3.61 6.5 3.61V11c0 4.12-2.75 7.98-6.5 9z"/></svg>
        </div>

        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-6 border-b border-slate-200">
          <div class="flex items-center gap-3">
            <div class="w-12 h-12 rounded-2xl bg-emerald-600 text-white flex items-center justify-center font-bold text-xl shadow-md">
              🛡️
            </div>
            <div>
              <span class="text-[10px] font-bold uppercase tracking-wider text-emerald-700 bg-emerald-50 px-2.5 py-0.5 rounded border border-emerald-200">SERTIFIKAT AUDIT ON-CHAIN RESMI</span>
              <h3 class="text-xl font-bold text-slate-900 mt-0.5">${escapeHtml(prog.title)}</h3>
            </div>
          </div>
          <div class="text-right">
            <div class="text-xs text-slate-400 font-mono">Status Verifikasi</div>
            <div class="text-sm font-black text-emerald-600 flex items-center justify-end gap-1 font-mono">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7"/></svg>
              <span>VALID & IMMUTABLE</span>
            </div>
          </div>
        </div>

        <!-- Certificate Details Grid -->
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4 text-xs">
          <div class="p-3.5 rounded-2xl bg-white border border-slate-200 space-y-1">
            <span class="text-slate-400 font-medium">Program Identifier:</span>
            <div class="font-mono font-bold text-slate-900">${escapeHtml(prog.id)}</div>
          </div>
          <div class="p-3.5 rounded-2xl bg-white border border-slate-200 space-y-1">
            <span class="text-slate-400 font-medium">Total Anggaran:</span>
            <div class="font-mono font-bold text-slate-900">${formatCurrency(prog.totalFund)}</div>
          </div>
          <div class="p-3.5 rounded-2xl bg-white border border-slate-200 space-y-1">
            <span class="text-slate-400 font-medium">Jumlah Penerima:</span>
            <div class="font-mono font-bold text-slate-900">${prog.quota} Mahasiswa (@ ${formatCurrency(prog.fundPerStudent)})</div>
          </div>
          <div class="p-3.5 rounded-2xl bg-white border border-slate-200 space-y-1">
            <span class="text-slate-400 font-medium">Tahap Termin:</span>
            <div class="font-mono font-bold text-slate-900">${prog.terminsReleased} dari ${prog.terminsTotal} Termin Dirilis</div>
          </div>
          <div class="p-3.5 rounded-2xl bg-white border border-slate-200 space-y-1 sm:col-span-2">
            <span class="text-slate-400 font-medium">Authority Signer (Kampus • Phantom):</span>
            <div class="font-mono font-bold text-slate-900 truncate">${escapeHtml(prog.authority)}</div>
          </div>
        </div>

        <!-- Digital Signatures Verification Panel -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
          <div class="p-4 rounded-2xl bg-purple-50/70 border border-purple-200 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-purple-900">🔐 Tanda Tangan Digital Alokasi (Admin)</span>
              <span class="text-[10px] font-mono font-bold px-2 py-0.5 rounded bg-white text-purple-700 border border-purple-200">${escapeHtml(allocTx?.signMethod || 'Phantom Ledger')}</span>
            </div>
            ${allocTx ? `
              <div class="font-mono text-[11px] text-slate-700 break-all">Tx/Sig: ${escapeHtml(allocTx.txSig)}</div>
              <div class="flex items-center justify-between text-[11px] text-slate-500 pt-1">
                <span>Slot #${Number(allocTx.slot || 0).toLocaleString()}</span>
                <button onclick="openTxInspector('${escapeHtml(allocTx.txSig)}')" class="text-purple-700 font-bold hover:underline">Inspeksi Payload &rarr;</button>
              </div>
            ` : '<div class="text-slate-400 italic">Belum ada transaksi alokasi</div>'}
          </div>

          <div class="p-4 rounded-2xl bg-emerald-50/70 border border-emerald-200 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-emerald-900">✍️ Tanda Tangan Digital Penerima / Rilis</span>
              <span class="text-[10px] font-mono font-bold px-2 py-0.5 rounded bg-white text-emerald-700 border border-emerald-200">${ackTx ? 'Dual-Ack Selesai' : releaseTx ? 'Termin Dirilis' : 'Menunggu Rilis'}</span>
            </div>
            ${(ackTx || releaseTx) ? `
              <div class="font-mono text-[11px] text-slate-700 break-all">Tx/Sig: ${escapeHtml((ackTx || releaseTx).txSig)}</div>
              <div class="flex items-center justify-between text-[11px] text-slate-500 pt-1">
                <span>Signer: ${escapeHtml((ackTx || releaseTx).signerLabel)}</span>
                <button onclick="openTxInspector('${escapeHtml((ackTx || releaseTx).txSig)}')" class="text-emerald-700 font-bold hover:underline">Inspeksi Bukti &rarr;</button>
              </div>
            ` : '<div class="text-slate-500">Menunggu Admin merilis termin &amp; konfirmasi tanda tangan digital Mahasiswa.</div>'}
          </div>
        </div>

        <!-- Merkle Root Batch Hash Box -->
        <div class="space-y-1.5">
          <span class="text-xs font-bold text-slate-500 uppercase tracking-wider">Merkle Root Batch Hash (SHA-256):</span>
          <div class="p-4 rounded-2xl bg-slate-900 text-emerald-400 font-mono text-xs break-all leading-relaxed border border-slate-800">
            ${escapeHtml(prog.batchHash)}
          </div>
        </div>

        <!-- Program Transaction History -->
        ${progLogs.length ? `
          <div class="space-y-2">
            <span class="text-xs font-bold text-slate-500 uppercase tracking-wider">Jejak Transaksi Program (${progLogs.length} Entri):</span>
            <div class="space-y-1.5">
              ${progLogs.slice(0, 5).map(l => `
                <div class="flex flex-wrap items-center justify-between gap-2 p-2.5 rounded-xl bg-white border border-slate-200 text-[11px]">
                  <div class="flex items-center gap-2">
                    <span class="font-bold px-2 py-0.5 rounded bg-slate-100 text-slate-700">${escapeHtml(l.action)}</span>
                    <span class="font-mono text-slate-500">#${Number(l.slot || 0).toLocaleString()}</span>
                    <span class="text-slate-600">${escapeHtml(l.signerLabel)}</span>
                  </div>
                  <button onclick="openTxInspector('${escapeHtml(l.txSig)}')" class="font-mono font-bold text-brand-600 hover:underline">${escapeHtml(formatShortKey(l.txSig, 8, 6))} &rarr;</button>
                </div>
              `).join('')}
            </div>
          </div>
        ` : ''}

        <div class="pt-4 border-t border-slate-200 flex flex-col sm:flex-row sm:items-center justify-between gap-4 text-xs text-slate-500">
          <div>
            Protokol: <strong>Solana SPL Memo 2.0 + Ed25519</strong> • Kluster: <strong>Solana Devnet (Phantom)</strong>
          </div>
          <button onclick="window.print()" class="bg-white hover:bg-slate-50 text-slate-700 font-bold px-4 py-2 rounded-xl border border-slate-200 shadow-xs transition flex items-center gap-2">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 17h2a2 2 0 002-2v-4a2 2 0 00-2-2H5a2 2 0 00-2 2v4a2 2 0 002 2h2m2 4h6a2 2 0 002-2v-4a2 2 0 00-2-2H9a2 2 0 00-2 2v4a2 2 0 002 2zm8-12V5a2 2 0 00-2-2H9a2 2 0 00-2 2v4h10z"/></svg>
            <span>Cetak / Ekspor PDF</span>
          </button>
        </div>

      </div>
    `;
  }

  // View: Modul 1 STRIDE Threat Model & Dual-Storage Architecture
  function renderArchitectureThreatPage(container) {
    container.innerHTML = `
      <div class="flex items-center justify-between pb-2 border-b border-slate-200">
        <div>
          <h2 class="text-2xl font-black text-slate-900 font-serif">Arsitektur Sistem & Model Ancaman STRIDE</h2>
          <p class="text-xs text-slate-500 mt-1">Kajian Keamanan Data & Privasi Mahasiswa (Modul 1 Capstone Project)</p>
        </div>
        <span class="text-xs font-semibold bg-indigo-50 text-indigo-700 px-3 py-1 rounded-full border border-indigo-200">
          STRIDE Matrix
        </span>
      </div>

      <!-- Architecture Diagram Overview -->
      <div class="p-6 sm:p-8 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-6">
        <div>
          <h3 class="text-base font-bold text-slate-900 font-serif">Arsitektur Hibrida: Off-Chain Private vs On-Chain Public</h3>
          <p class="text-xs text-slate-500">Pemisahan data sensitif untuk memastikan kepatuhan regulasi UU PDP No. 27/2022</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <!-- Off-Chain Box -->
          <div class="p-5 rounded-2xl bg-slate-50 border border-slate-200 space-y-3">
            <div class="flex items-center justify-between">
              <span class="font-bold text-slate-900 text-sm flex items-center gap-2">
                <span class="w-3 h-3 rounded-full bg-slate-700"></span>
                Database Internal Kampus (Off-Chain)
              </span>
              <span class="text-[10px] font-bold bg-slate-200 text-slate-700 px-2 py-0.5 rounded">TERENKRIPSI AES-256</span>
            </div>
            <p class="text-xs text-slate-600 leading-relaxed">
              Menyimpan data identitas pribadi mahasiswa (PII) yang bersifat rahasia dan tidak boleh dipublikasikan secara terbuka:
            </p>
            <ul class="text-xs text-slate-600 space-y-1 list-disc list-inside">
              <li>Nama Lengkap & NIK KTP</li>
              <li>Nomor Rekening Bank & Saldo Riil</li>
              <li>Transkrip Nilai & Penghasilan Orang Tua</li>
            </ul>
          </div>

          <!-- On-Chain Box -->
          <div class="p-5 rounded-2xl bg-brand-50/70 border border-brand-200 space-y-3">
            <div class="flex items-center justify-between">
              <span class="font-bold text-brand-900 text-sm flex items-center gap-2">
                <span class="w-3 h-3 rounded-full bg-brand-600"></span>
                Solana Devnet Blockchain (On-Chain)
              </span>
              <span class="text-[10px] font-bold bg-brand-200 text-brand-800 px-2 py-0.5 rounded">PUBLIK & IMMUTABLE</span>
            </div>
            <p class="text-xs text-slate-600 leading-relaxed">
              Hanya mencatat metadata transaksi dan bukti matematis tak terbantahkan untuk audit independen:
            </p>
            <ul class="text-xs text-slate-600 space-y-1 list-disc list-inside">
              <li>Root Batch Hash SHA-256 Daftar Penerima</li>
              <li>Status Rilis Termin & Nominal Kumulatif</li>
              <li>Tanda Terima Digital Mahasiswa (ed25519)</li>
            </ul>
          </div>
        </div>
      </div>

      <!-- Modul 6: Data Classification Table -->
      <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-4">
        <div class="flex items-center justify-between flex-wrap gap-2">
          <div>
            <h3 class="text-base font-bold text-slate-900 font-serif">Klasifikasi &amp; Pemetaan Data (Modul 6 Bagian 3)</h3>
            <p class="text-xs text-slate-500">Pemisahan tegas antara data sensitif off-chain, bukti on-chain, dan data chat AI</p>
          </div>
          <span class="text-[10px] font-bold bg-emerald-50 text-emerald-700 px-2.5 py-1 rounded-full border border-emerald-200">Zero-PII On-Chain</span>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-left text-xs">
            <thead>
              <tr class="border-b border-slate-200 text-slate-400 font-bold uppercase tracking-wider">
                <th class="py-2.5 px-3">Jenis Data</th>
                <th class="py-2.5 px-3">Lokasi Penyimpanan</th>
                <th class="py-2.5 px-3">Alasan Arsitektur &amp; Keamanan</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100">
              <tr><td class="py-2.5 px-3 font-bold text-slate-800">Nama Lengkap &amp; Prodi</td><td class="py-2.5 px-3 font-mono text-slate-700">Off-Chain (Masked di UI)</td><td class="py-2.5 px-3 text-slate-600">Data pribadi mahasiswa sesuai UU PDP; disamarkan pada tampilan publik.</td></tr>
              <tr><td class="py-2.5 px-3 font-bold text-slate-800">NIM / Identitas &amp; NIK</td><td class="py-2.5 px-3 font-mono text-slate-700">Off-Chain</td><td class="py-2.5 px-3 text-slate-600">Data sensitif yang tidak boleh terekspos permanen di ledger publik.</td></tr>
              <tr><td class="py-2.5 px-3 font-bold text-slate-800">Nomor Rekening Bank</td><td class="py-2.5 px-3 font-mono text-slate-700">Off-Chain (Masked ****)</td><td class="py-2.5 px-3 text-slate-600">Data finansial pribadi; hanya kode referensi transfer tersanitasi yang dicatat.</td></tr>
              <tr><td class="py-2.5 px-3 font-bold text-slate-800">Dokumen SK / Batch Penerima</td><td class="py-2.5 px-3 font-mono text-slate-700">Off-Chain / Lokal Browser</td><td class="py-2.5 px-3 text-slate-600">Ukuran besar &amp; berisi PII; dihitung SHA-256-nya di browser tanpa diunggah ke AI/blockchain.</td></tr>
              <tr><td class="py-2.5 px-3 font-bold text-slate-800">Public Key Wallet</td><td class="py-2.5 px-3 font-mono text-brand-700">Off-Chain &amp; On-Chain</td><td class="py-2.5 px-3 text-slate-600">Identitas publik otoritas Admin/Mahasiswa untuk verifikasi signature.</td></tr>
              <tr><td class="py-2.5 px-3 font-bold text-slate-800">Hash Dokumen Batch (SHA-256)</td><td class="py-2.5 px-3 font-mono text-brand-700">On-Chain (Solana Devnet)</td><td class="py-2.5 px-3 text-slate-600">Bukti integritas matematis 64-hex tanpa membocorkan isi dokumen.</td></tr>
              <tr><td class="py-2.5 px-3 font-bold text-slate-800">Status Termin &amp; Riwayat Audit</td><td class="py-2.5 px-3 font-mono text-brand-700">On-Chain / Append-Only Log</td><td class="py-2.5 px-3 text-slate-600">Audit trail transparan &amp; anti-ubah (Allocated, Released, Acknowledged).</td></tr>
              <tr><td class="py-2.5 px-3 font-bold text-slate-800">Pertanyaan Chat AI &amp; Catatan RAG</td><td class="py-2.5 px-3 font-mono text-indigo-700">Off-Chain (Server API / Groq)</td><td class="py-2.5 px-3 text-slate-600">Hanya mengirim pertanyaan tersanitasi, hash 64-hex, dan catatan dummy GT-01..GT-06 (tanpa PII).</td></tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- STRIDE 6-Dimensions Table -->
      <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-4">
        <div>
          <h3 class="text-base font-bold text-slate-900 font-serif">Matriks Model Ancaman STRIDE (6 Dimensi)</h3>
          <p class="text-xs text-slate-500">Analisis risiko keamanan siber dan mitigasi kriptografis yang diterapkan pada GrantTrace</p>
        </div>

        <div class="overflow-x-auto">
          <table class="w-full text-left text-xs">
            <thead>
              <tr class="border-b border-slate-200 text-slate-400 font-bold uppercase tracking-wider">
                <th class="py-3 px-3">Kategori STRIDE</th>
                <th class="py-3 px-3">Skenario Ancaman</th>
                <th class="py-3 px-3">Tingkat Risiko</th>
                <th class="py-3 px-3">Strategi Mitigasi GrantTrace</th>
                <th class="py-3 px-3">Status Kontrol</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100">
              ${APP_STATE.strideThreats.map(t => `
                <tr class="hover:bg-slate-50/70 transition-colors">
                  <td class="py-3.5 px-3 font-bold text-slate-900">${escapeHtml(t.category)}</td>
                  <td class="py-3.5 px-3 text-slate-600 leading-relaxed">${escapeHtml(t.threat)}</td>
                  <td class="py-3.5 px-3">
                    <span class="px-2 py-0.5 rounded-full text-[10px] font-bold ${t.impact === 'Kritis' ? 'bg-rose-100 text-rose-800' : t.impact === 'Tinggi' ? 'bg-amber-100 text-amber-800' : 'bg-slate-100 text-slate-800'}">
                      ${escapeHtml(t.impact)}
                    </span>
                  </td>
                  <td class="py-3.5 px-3 text-slate-700 font-medium leading-relaxed">${escapeHtml(t.mitigation)}</td>
                  <td class="py-3.5 px-3 font-semibold text-emerald-700">${escapeHtml(t.status)}</td>
                </tr>
              `).join('')}
            </tbody>
          </table>
        </div>
      </div>
    `;
  }

  // View: Modul Documentation & 1-Click Copy Prompts
  function renderModulDocsPage(container) {
    const docs = APP_STATE.modulDocs;

    container.innerHTML = `
      <div class="flex items-center justify-between pb-2 border-b border-slate-200">
        <div>
          <h2 class="text-2xl font-black text-slate-900 font-serif">Dokumentasi Tugas &amp; Peta Modul 1–7</h2>
          <p class="text-xs text-slate-500 mt-1">Identitas Praktikum, Kepatuhan Modul 1–7, dan Prompt AI Asli</p>
        </div>
        <span class="text-xs font-semibold bg-brand-50 text-brand-700 px-3 py-1 rounded-full border border-brand-200">
          Modul 1–7
        </span>
      </div>

      <!-- Identity Card -->
      <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-4">
        <h3 class="text-base font-bold text-slate-900 font-serif">Data Praktikan &amp; Mata Kuliah</h3>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 text-xs">
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 space-y-0.5">
            <span class="text-slate-400 font-medium">Nama Mahasiswa:</span>
            <div class="font-bold text-slate-900">${escapeHtml(docs.studentName)}</div>
          </div>
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 space-y-0.5">
            <span class="text-slate-400 font-medium">NIM:</span>
            <div class="font-mono font-bold text-slate-900">${escapeHtml(docs.studentNim)}</div>
          </div>
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 space-y-0.5">
            <span class="text-slate-400 font-medium">Mata Kuliah:</span>
            <div class="font-bold text-slate-900">${escapeHtml(docs.course)}</div>
          </div>
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 space-y-0.5">
            <span class="text-slate-400 font-medium">Target Blockchain:</span>
            <div class="font-bold text-emerald-600">${escapeHtml(docs.targetNetwork)}</div>
          </div>
        </div>
      </div>

      <!-- Kepatuhan Modul 1-7 -->
      <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-4">
        <div>
          <h3 class="text-base font-bold text-slate-900 font-serif">Peta Kesesuaian GrantTrace terhadap Modul 1–7</h3>
          <p class="text-xs text-slate-500">Ringkasan implementasi tiap pertemuan praktikum di dalam aplikasi ini</p>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3 text-xs">
          <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-1">
            <div class="font-bold text-brand-700">Modul 1 • Fondasi &amp; STRIDE</div>
            <p class="text-slate-600 leading-relaxed">Problem statement anti-fraud beasiswa, pemisahan On-Chain vs Off-Chain (Zero-PII UU PDP), dan matriks ancaman STRIDE 6 dimensi.</p>
          </div>
          <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-1">
            <div class="font-bold text-brand-700">Modul 2 • Build Prototipe Web3</div>
            <p class="text-slate-600 leading-relaxed">3 peran (Admin, Mahasiswa, Auditor), dashboard statistik, alokasi program, milestone termin, sertifikat publik, dan sinkronisasi GitHub.</p>
          </div>
          <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-1">
            <div class="font-bold text-brand-700">Modul 3–4 • Kriptografi &amp; Alur</div>
            <p class="text-slate-600 leading-relaxed">Hashing batch SHA-256 via WebCrypto di browser, koneksi Phantom Wallet Devnet, transaksi SPL Memo, serta tanda tangan digital ed25519 (signMessage) realtime.</p>
          </div>
          <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-1">
            <div class="font-bold text-indigo-700">Modul 5 • AI Groq (RAG &amp; Agent)</div>
            <p class="text-slate-600 leading-relaxed">Backend Express aman (<code class="font-mono">127.0.0.1:3001</code>), model <code class="font-mono">openai/gpt-oss-20b</code>, RAG catatan <code class="font-mono">GT-01..GT-06</code>, serta Agent cek bukti Devnet.</p>
          </div>
          <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-1">
            <div class="font-bold text-emerald-700">Modul 6 • Audit &amp; Pengamanan</div>
            <p class="text-slate-600 leading-relaxed">Route guard per peran, validasi wallet admin, <code class="font-mono">escapeHtml()</code> anti-XSS, idempotency konfirmasi, filter prompt injection, dan <code class="font-mono">LAPORAN_MODUL_6.md</code>.</p>
          </div>
          <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-1">
            <div class="font-bold text-purple-700">Modul 7 • Pitch Deck &amp; Demo</div>
            <p class="text-slate-600 leading-relaxed">Deck presentasi 10 slide (<code class="font-mono">Pitch-Deck-GrantTrace-Modul7.pptx</code>), naskah demo 6 langkah, pengakuan jujur simulasi vs Devnet RPC, dan QR repo.</p>
          </div>
        </div>
      </div>

      <!-- 1-Click Copy Prompts Section -->
      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <!-- Initial Prompt Box -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-3 flex flex-col justify-between">
          <div class="space-y-2">
            <div class="flex items-center justify-between">
              <h4 class="font-bold text-slate-900 text-sm font-serif">Prompt Awal Proposal (Modul 1)</h4>
              <span class="text-[10px] bg-slate-100 text-slate-600 px-2 py-0.5 rounded font-mono">Ide Konsep</span>
            </div>
            <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 text-xs text-slate-700 leading-relaxed font-sans" id="prompt-initial-text">
              ${docs.initialPrompt}
            </div>
          </div>
          <div class="pt-3 border-t border-slate-100">
            <button onclick="copyPrompt('prompt-initial-text')" class="w-full bg-slate-100 hover:bg-slate-200 text-slate-800 text-xs font-bold py-2.5 px-4 rounded-xl transition flex items-center justify-center gap-2">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg>
              <span>Salin Prompt Awal</span>
            </button>
          </div>
        </div>

        <!-- UI System Prompt Box -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-3 flex flex-col justify-between">
          <div class="space-y-2">
            <div class="flex items-center justify-between">
              <h4 class="font-bold text-slate-900 text-sm font-serif">Prompt Perancangan Antarmuka (Modul 2)</h4>
              <span class="text-[10px] bg-brand-100 text-brand-700 px-2 py-0.5 rounded font-mono">UI Design</span>
            </div>
            <div class="p-4 rounded-2xl bg-brand-50/50 border border-brand-200 text-xs text-slate-700 leading-relaxed font-sans" id="prompt-ui-text">
              ${docs.uiPrompt}
            </div>
          </div>
          <div class="pt-3 border-t border-slate-100">
            <button onclick="copyPrompt('prompt-ui-text')" class="w-full bg-brand-600 hover:bg-brand-700 text-white text-xs font-bold py-2.5 px-4 rounded-xl transition flex items-center justify-center gap-2 shadow-xs">
              <svg class="w-4 h-4 text-emerald-200" fill="none" stroke="currentColor" viewBox="0 0 24 24"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg>
              <span>Salin Prompt UI Web3</span>
            </button>
          </div>
        </div>
      </div>
    `;
  }

  function copyPrompt(elementId) {
    const el = document.getElementById(elementId);
    if (el) {
      navigator.clipboard.writeText(el.textContent.trim());
      showToast('Prompt Tersalin', 'Teks prompt disalin ke clipboard untuk dokumentasi tugas.', 'success');
    }
  }
"""
