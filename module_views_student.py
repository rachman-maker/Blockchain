# -*- coding: utf-8 -*-

VIEWS_STUDENT = """
  // ==========================================
  // VIEW: STUDENT PORTAL & MILESTONE ACKNOWLEDGMENT
  // ==========================================

  function getStudentActiveRecord() {
    const records = APP_STATE.beneficiaries.filter(b => b.isCurrentUser || b.nim === 'G.231.24.0065');
    if (!records.length) return APP_STATE.beneficiaries[0];
    if (APP_STATE.selectedStudentProgramId) {
      const chosen = records.find(r => r.programId === APP_STATE.selectedStudentProgramId);
      if (chosen) return chosen;
    }
    if (APP_STATE.latestProgramId) {
      const latest = records.find(r => r.programId === APP_STATE.latestProgramId);
      if (latest) return latest;
    }
    return records[0];
  }

  function getNextAckTerminInfo(student, prog) {
    const totalT = prog?.terminsTotal || 3;
    for (let t = 1; t <= totalT; t++) {
      const key = `termin${t}Status`;
      if (student[key] === 'Released') {
        return { terminNum: t, status: 'Released' };
      }
    }
    for (let t = 1; t <= totalT; t++) {
      const key = `termin${t}Status`;
      if (student[key] === 'Allocated') {
        return { terminNum: t, status: 'Allocated' };
      }
    }
    return { terminNum: totalT, status: 'Acknowledged' };
  }

  function selectStudentProgram(progId) {
    APP_STATE.selectedStudentProgramId = progId;
    const container = document.getElementById('view-container');
    if (container) renderStudentPortalPage(container);
  }

  let isSubmittingAck = false;

  function renderStudentPortalPage(container) {
    const studentRecords = APP_STATE.beneficiaries.filter(b => b.isCurrentUser || b.nim === 'G.231.24.0065');
    const student = getStudentActiveRecord();
    const prog = APP_STATE.programs.find(p => p.id === student.programId) || APP_STATE.programs[0];

    const ackInfo = getNextAckTerminInfo(student, prog);
    const activeTerminNum = ackInfo.terminNum;
    const canAcknowledge = ackInfo.status === 'Released';
    const isAllDone = ackInfo.status === 'Acknowledged';
    const perTerminAmount = Math.floor(student.totalAllocated / (prog.terminsTotal || 3));

    container.innerHTML = `
      <!-- Student Header Banner -->
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-2 border-b border-slate-200">
        <div>
          <div class="flex items-center gap-2">
            <span class="w-3 h-3 rounded-full bg-indigo-600"></span>
            <h2 class="text-2xl font-black text-slate-900 font-serif">Portal Penerima Beasiswa</h2>
          </div>
          <p class="text-xs text-slate-500 mt-1">Sistem Konfirmasi Tanda Terima Digital Kriptografis Phantom • Dual-Acknowledgment Realtime</p>
        </div>
        <div class="flex items-center gap-2 flex-wrap">
          ${studentRecords.length > 1 ? `
            <select onchange="selectStudentProgram(this.value)" class="bg-white text-xs font-bold text-slate-700 py-2 px-3 rounded-xl border border-slate-200 outline-none">
              ${studentRecords.map(r => {
                const p = APP_STATE.programs.find(pr => pr.id === r.programId);
                return `<option value="${escapeHtml(r.programId)}" ${r.programId === student.programId ? 'selected' : ''}>${escapeHtml(r.programId)} — ${escapeHtml(p?.title || 'Program')}</option>`;
              }).join('')}
            </select>
          ` : ''}
          <button onclick="navigate('student-milestones')" class="bg-indigo-50 hover:bg-indigo-100 text-indigo-700 text-xs font-bold py-2.5 px-4 rounded-xl border border-indigo-200 transition">
            Lihat Timeline Lengkap &rarr;
          </button>
        </div>
      </div>

      <!-- Student Profile Card -->
      <div class="p-6 rounded-3xl bg-gradient-to-r from-indigo-900 via-indigo-950 to-slate-900 text-white shadow-md relative overflow-hidden">
        <div class="absolute right-0 top-0 w-80 h-80 bg-[radial-gradient(circle,rgba(16,185,129,0.18)_0%,transparent_70%)] rounded-full pointer-events-none"></div>

        <div class="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-6">
          <div class="flex items-center gap-4">
            <div class="w-16 h-16 rounded-2xl bg-gradient-to-tr from-brand-500 to-emerald-400 flex items-center justify-center text-white text-2xl font-bold shadow-md">
              🎓
            </div>
            <div class="space-y-1">
              <div class="flex items-center gap-2">
                <h3 class="text-xl font-bold text-white">${escapeHtml(student.name)}</h3>
                <span class="bg-emerald-500/20 text-emerald-300 text-[10px] font-bold px-2 py-0.5 rounded-full border border-emerald-500/30">Penerima Aktif</span>
              </div>
              <p class="text-xs text-indigo-200">NIM: <strong class="text-white font-mono">${escapeHtml(student.nim)}</strong> • ${escapeHtml(student.prodi)} (Semester ${escapeHtml(student.semester)})</p>
              <p class="text-[11px] text-slate-300">${escapeHtml(prog.title)} (<strong class="text-emerald-300">${escapeHtml(prog.id)}</strong>)</p>
            </div>
          </div>

          <div class="bg-white/15 p-4 rounded-2xl border border-white/20 text-xs space-y-1.5 md:min-w-[240px]">
            <div class="text-[10px] uppercase font-bold text-indigo-200 tracking-wider">Rekening Terdaftar:</div>
            <div class="font-bold text-white flex items-center gap-2">
              <span>${escapeHtml(student.bankName)}</span>
              <span class="font-mono text-emerald-300">${escapeHtml(student.maskedAccount)}</span>
            </div>
            <div class="text-[10px] text-slate-300">Tervalidasi Bagian Keuangan Kampus</div>
          </div>
        </div>
      </div>

      <!-- Financial Status Cards -->
      <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
        <div class="p-5 rounded-3xl bg-white border border-slate-200 shadow-xs">
          <div class="text-xs font-bold text-slate-500 uppercase tracking-wider mb-1">Total Hak Beasiswa</div>
          <div class="text-2xl font-black text-slate-900 font-mono">${formatCurrency(student.totalAllocated)}</div>
          <div class="mt-2 text-xs text-slate-500 font-medium">${prog.terminsTotal || 3} Termin (@ ${formatCurrency(perTerminAmount)})</div>
        </div>

        <div class="p-5 rounded-3xl bg-white border border-slate-200 shadow-xs">
          <div class="text-xs font-bold text-slate-500 uppercase tracking-wider mb-1">Dana Telah Diterima</div>
          <div class="text-2xl font-black text-emerald-600 font-mono">${formatCurrency(student.totalDisbursed)}</div>
          <div class="mt-2 text-xs text-emerald-600 font-semibold flex items-center gap-1">
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7"/></svg>
            <span>Telah Dikonfirmasi On-Chain</span>
          </div>
        </div>

        <div class="p-5 rounded-3xl bg-white border border-slate-200 shadow-xs">
          <div class="text-xs font-bold text-slate-500 uppercase tracking-wider mb-1">Sisa Alokasi Belum Cair</div>
          <div class="text-2xl font-black text-indigo-600 font-mono">${formatCurrency(Math.max(0, student.totalAllocated - student.totalDisbursed))}</div>
          <div class="mt-2 text-xs text-slate-500 font-medium">Sesuai Kalender Akademik</div>
        </div>
      </div>

      <!-- Interactive Action Card: Dynamic Termin Confirmation -->
      <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-4">
        <div class="flex items-center justify-between pb-3 border-b border-slate-100">
          <div>
            <h3 class="text-base font-bold text-slate-900 font-serif">Aksi Konfirmasi Tanda Terima: Termin ke-${activeTerminNum}</h3>
            <p class="text-xs text-slate-500">Mencegah penyangkalan sepihak (Anti-Repudiation) dengan tanda tangan digital Phantom Wallet</p>
          </div>
          <div>
            ${isAllDone ? `
              <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-bold bg-emerald-100 text-emerald-800 border border-emerald-300">
                <svg class="w-3.5 h-3.5 text-emerald-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/></svg>
                <span>Seluruh Termin Dikonfirmasi</span>
              </span>
            ` : canAcknowledge ? `
              <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-bold bg-blue-100 text-blue-800 border border-blue-300 animate-pulse">
                <span class="w-2 h-2 rounded-full bg-blue-500"></span>
                <span>Dana Siap Dikonfirmasi</span>
              </span>
            ` : `
              <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-bold bg-slate-100 text-slate-700 border border-slate-300">
                <span>Menunggu Rilis Admin</span>
              </span>
            `}
          </div>
        </div>

        ${isAllDone ? `
          <div class="p-5 rounded-2xl bg-emerald-50 border border-emerald-200 space-y-2">
            <div class="flex items-center gap-2 text-emerald-800 font-bold text-sm">
              <svg class="w-5 h-5 text-emerald-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
              <span>Konfirmasi Program ${escapeHtml(prog.id)} Berhasil Tercatat Realtime!</span>
            </div>
            <p class="text-xs text-slate-600 leading-relaxed">
              Tanda terima digital Phantom Anda telah tercatat di Log Transaksi On-Chain dan Verifikasi Beasiswa. Anda telah menerima total ${formatCurrency(student.totalDisbursed)} dari program ini.
            </p>
            <div class="pt-2 flex flex-wrap gap-4">
              <button onclick="navigate('public-audit')" class="text-xs font-bold text-brand-700 hover:text-brand-800">
                Lihat Log Transaksi On-Chain &rarr;
              </button>
              <button onclick="navigate('verify-explorer')" class="text-xs font-bold text-purple-700 hover:text-purple-800">
                Lihat Verifikasi Beasiswa &rarr;
              </button>
            </div>
          </div>
        ` : canAcknowledge ? `
          <div class="space-y-4">
            <div class="p-4 rounded-2xl bg-blue-50/70 border border-blue-200 text-xs text-slate-700 leading-relaxed">
              <strong>Pemberitahuan:</strong> Admin Kampus telah merilis pencairan dana <strong>Termin ${activeTerminNum} sebesar ${formatCurrency(perTerminAmount)}</strong> untuk program <strong>${escapeHtml(prog.id)}</strong> ke rekening <strong>${escapeHtml(student.bankName)} (${escapeHtml(student.maskedAccount)})</strong>. Silakan tanda tangani konfirmasi digital menggunakan <strong>Phantom Wallet</strong> di bawah ini.
            </div>

            <form id="form-confirm-termin" onsubmit="handleExecuteStudentAcknowledge(event, ${activeTerminNum})" class="space-y-3">
              <div class="space-y-1">
                <label class="text-xs font-bold text-slate-700">Kode Referensi Mutasi Bank (Tercetak di M-Banking):</label>
                <input id="input-mhs-ref" type="text" class="w-full bg-slate-50 font-mono text-xs p-2.5 rounded-xl border border-slate-200 focus:bg-white focus:ring-2 focus:ring-indigo-500 outline-none" value="TRF-MDR-${new Date().toISOString().slice(0,10).replace(/-/g,'')}-009${activeTerminNum}2" required>
              </div>

              <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-600">
                <label class="flex items-start gap-2.5 cursor-pointer">
                  <input type="checkbox" checked required class="mt-0.5 rounded text-indigo-600 focus:ring-indigo-500">
                  <span>Saya menyatakan dengan sebenarnya bahwa dana beasiswa termin ke-${activeTerminNum} sejumlah ${formatCurrency(perTerminAmount)} telah masuk secara utuh ke rekening saya tanpa potongan ilegal apapun.</span>
                </label>
              </div>

              <button id="btn-student-ack" type="submit" class="w-full flex items-center justify-center gap-2 bg-gradient-to-r from-indigo-600 to-purple-600 hover:from-indigo-700 hover:to-purple-700 text-white font-bold py-3 px-6 rounded-2xl shadow-sm transition btn-lift">
                <svg class="w-4 h-4 text-emerald-200" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15.232 5.232l3.536 3.536m-2.036-5.036a2.5 2.5 0 113.536 3.536L6.5 21.036H3v-3.572L16.732 3.732z"/></svg>
                <span>Tanda Tangani via Phantom &amp; Simpan Realtime</span>
              </button>
            </form>
          </div>
        ` : `
          <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200 text-xs text-slate-500 text-center py-6">
            Termin ke-${activeTerminNum} untuk program ${escapeHtml(prog.id)} belum dirilis oleh Otoritas Keuangan Kampus. Silakan rilis termin terlebih dahulu di Dashboard Admin.
          </div>
        `}
      </div>
    `;
  }

  // Handle Student Acknowledgment (Phantom Sign + Realtime Sync)
  async function handleExecuteStudentAcknowledge(event, terminNum = 2) {
    event.preventDefault();
    if (isSubmittingAck) return;

    if (APP_STATE.currentRole !== 'mahasiswa') {
      showToast('Akses Ditolak', 'Konfirmasi tanda terima hanya dapat dilakukan dengan peran Mahasiswa.', 'error');
      return;
    }

    const ref = document.getElementById('input-mhs-ref').value.trim();
    if (!ref || ref.length < 5) {
      showToast('Referensi Tidak Valid', 'Masukkan kode referensi mutasi bank yang valid (minimal 5 karakter).', 'warning');
      return;
    }

    const student = getStudentActiveRecord();
    if (!student) return;

    const statusKey = `termin${terminNum}Status`;
    if (student[statusKey] !== 'Released') {
      showToast('Sudah Dikonfirmasi / Belum Dirilis', `Termin ke-${terminNum} tidak berada pada status siap konfirmasi.`, 'warning');
      return;
    }

    const prog = APP_STATE.programs.find(p => p.id === student.programId) || APP_STATE.programs[0];
    const perTerminAmount = Math.floor(student.totalAllocated / (prog?.terminsTotal || 3));
    const tsUnix = Math.floor(Date.now() / 1000);
    const memoPayload = {
      app: "GrantTrace",
      ver: "1.0",
      act: "ACKNOWLEDGE_GRANT",
      pid: student.programId,
      mhs: student.id,
      trm: terminNum,
      amt: perTerminAmount,
      bnk: student.bankName,
      ref: ref,
      ts: tsUnix
    };
    const humanMsg = `GrantTrace Dual-Acknowledgment:\nMahasiswa: ${student.name} (${student.id})\nProgram: ${student.programId}\nTermin: ${terminNum}\nNominal: ${formatCurrency(perTerminAmount)}\nRef Bank: ${ref}\nSlot: ${APP_STATE.currentSlot}`;

    const btn = document.getElementById('btn-student-ack');
    const prevHtml = btn ? btn.innerHTML : '';
    isSubmittingAck = true;
    if (btn) {
      btn.disabled = true;
      btn.innerHTML = '<span>⏳ Menunggu Tanda Tangan Phantom...</span>';
    }

    let sigResult;
    try {
      sigResult = await signGrantTracePayloadWithPhantom(memoPayload, humanMsg);
    } finally {
      isSubmittingAck = false;
      if (btn) {
        btn.disabled = false;
        btn.innerHTML = prevHtml;
      }
    }

    if (!sigResult || !sigResult.ok) return;

    student[statusKey] = 'Acknowledged';
    student.totalDisbursed += perTerminAmount;

    const newTx = {
      txSig: sigResult.txSig,
      isRealDevnetTx: sigResult.isRealDevnetTx,
      signMethod: sigResult.signMethod,
      signatureHex: sigResult.signatureHex,
      slot: sigResult.slot,
      timestamp: new Date().toISOString().replace('T', ' ').slice(0, 19) + ' UTC',
      action: "ACKNOWLEDGE_GRANT",
      programId: student.programId,
      termin: terminNum,
      amount: perTerminAmount,
      authority: sigResult.authority,
      signerLabel: `${student.name} (${student.id})`,
      payloadMemo: memoPayload
    };

    APP_STATE.auditLogs.unshift(newTx);

    await saveLedgerState('ACKNOWLEDGE_GRANT', student.programId, sigResult.txSig);

    showToast('Tanda Terima Tercatat Realtime!', `Konfirmasi termin ${terminNum} untuk ${student.programId} diterbitkan di Slot #${sigResult.slot.toLocaleString()}`, 'success');
    renderStudentPortalPage(document.getElementById('view-container'));
  }

  // View: Student Milestones Timeline
  function renderStudentMilestonesPage(container) {
    const student = getStudentActiveRecord();
    const prog = APP_STATE.programs.find(p => p.id === student.programId) || APP_STATE.programs[0];
    const perTerminAmount = Math.floor(student.totalAllocated / (prog?.terminsTotal || 3));

    container.innerHTML = `
      <div class="flex items-center justify-between pb-2 border-b border-slate-200">
        <div>
          <h2 class="text-2xl font-black text-slate-900 font-serif">Jejak Milestone & Termin Beasiswa</h2>
          <p class="text-xs text-slate-500 mt-1">Timeline transparan tahapan pencairan dana beasiswa untuk ${escapeHtml(student.name)} (${escapeHtml(student.nim)})</p>
        </div>
        <button onclick="navigate('student-portal')" class="bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-bold py-2 px-3.5 rounded-xl transition">
          &larr; Kembali ke Portal
        </button>
      </div>

      <!-- Milestone Timeline Card -->
      <div class="p-6 sm:p-8 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-8">
        
        <!-- Step 1 -->
        <div class="flex gap-4 sm:gap-6 relative">
          <div class="flex flex-col items-center">
            <div class="w-10 h-10 rounded-2xl bg-emerald-600 text-white flex items-center justify-center font-bold shadow-sm">
              ✓
            </div>
            <div class="w-0.5 h-full bg-emerald-300 my-2"></div>
          </div>
          <div class="flex-1 pb-6 space-y-1.5">
            <div class="flex items-center justify-between flex-wrap gap-2">
              <h4 class="font-bold text-slate-900 text-sm">Termin 1: Bantuan Awal Semester (40%)</h4>
              <span class="text-xs font-mono font-bold text-emerald-600 bg-emerald-50 px-2.5 py-0.5 rounded-full border border-emerald-200">
                Lunas & Terverifikasi
              </span>
            </div>
            <p class="text-xs text-slate-600 leading-relaxed">
              Nominal: <strong>${formatCurrency(perTerminAmount)}</strong> • Dicairkan pada 15 Maret 2025 ke ${escapeHtml(student.bankName)}. Telah ditandatangani digital oleh mahasiswa pada Slot #312842109.
            </p>
            <div class="pt-1 flex items-center gap-3 text-[11px] text-slate-400 font-mono">
              <span>Ref: TRF-MDR-20250316-00412</span>
              <span>•</span>
              <a href="javascript:void(0)" onclick="openTxInspector('3mFk9pL2vXw7bN3xP8zKy6Tm9Lq2Rt5vYw1aBv8Nc3Mq6Xz91Wk4jVw7bN3xP8zK')" class="text-brand-600 hover:underline">Inspeksi Tx</a>
            </div>
          </div>
        </div>

        <!-- Step 2 -->
        <div class="flex gap-4 sm:gap-6 relative">
          <div class="flex flex-col items-center">
            <div class="w-10 h-10 rounded-2xl ${student.termin2Status === 'Acknowledged' ? 'bg-emerald-600 text-white' : 'bg-indigo-600 text-white'} flex items-center justify-center font-bold shadow-sm">
              ${student.termin2Status === 'Acknowledged' ? '✓' : '2'}
            </div>
            <div class="w-0.5 h-full bg-slate-200 my-2"></div>
          </div>
          <div class="flex-1 pb-6 space-y-1.5">
            <div class="flex items-center justify-between flex-wrap gap-2">
              <h4 class="font-bold text-slate-900 text-sm">Termin 2: Evaluasi Tengah Semester (30%)</h4>
              <div>
                ${getStatusBadge(student.termin2Status)}
              </div>
            </div>
            <p class="text-xs text-slate-600 leading-relaxed">
              Nominal: <strong>${formatCurrency(perTerminAmount)}</strong> • Syarat: Laporan kemajuan studi IPK >= 3.75. ${student.termin2Status === 'Acknowledged' ? 'Telah dikonfirmasi masuk rekening oleh mahasiswa.' : 'Telah dirilis admin kampus, menunggu konfirmasi penerimaan mahasiswa.'}
            </p>
            <div class="pt-1">
              ${student.termin2Status !== 'Acknowledged' ? `
                <button onclick="navigate('student-portal')" class="bg-indigo-600 hover:bg-indigo-700 text-white text-xs font-bold py-1.5 px-3 rounded-lg shadow-xs transition">
                  Konfirmasi Sekarang &rarr;
                </button>
              ` : `
                <span class="text-[11px] text-emerald-600 font-semibold font-mono">Status: Selesai Tercatat</span>
              `}
            </div>
          </div>
        </div>

        <!-- Step 3 -->
        <div class="flex gap-4 sm:gap-6">
          <div class="flex flex-col items-center">
            <div class="w-10 h-10 rounded-2xl ${student.termin3Status === 'Released' ? 'bg-blue-600 text-white' : 'bg-slate-200 text-slate-600'} flex items-center justify-center font-bold">
              3
            </div>
          </div>
          <div class="flex-1 space-y-1.5">
            <div class="flex items-center justify-between flex-wrap gap-2">
              <h4 class="font-bold ${student.termin3Status === 'Released' ? 'text-slate-900' : 'text-slate-500'} text-sm">Termin 3: Akhir Semester & Evaluasi Final (30%)</h4>
              <div>
                ${student.termin3Status === 'Allocated' ? '<span class="text-xs font-bold text-slate-500 bg-slate-100 px-2.5 py-0.5 rounded-full border border-slate-200">Terjadwal / Teralokasi</span>' : getStatusBadge(student.termin3Status)}
              </div>
            </div>
            <p class="text-xs text-slate-500 leading-relaxed">
              Nominal: <strong>${formatCurrency(perTerminAmount)}</strong> • Menunggu penyerahan transkrip nilai KHS resmi dan publikasi riset/karya ilmiah.
            </p>
          </div>
        </div>

      </div>
    `;
  }
"""
