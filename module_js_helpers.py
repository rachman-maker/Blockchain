# -*- coding: utf-8 -*-

JS_HELPERS = """
  // ==========================================
  // HELPER FUNCTIONS & ROUTING UTILITIES
  // ==========================================

  // HTML Escaping Utility (XSS Mitigation)
  function escapeHtml(value) {
    return String(value ?? '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  // Toast Notification System
  function showToast(title, message, type = 'success') {
    const container = document.getElementById('toast-container');
    if (!container) return;

    const toast = document.createElement('div');
    toast.className = 'pointer-events-auto flex items-start gap-3 p-4 rounded-2xl shadow-xl border text-sm max-w-sm transition-all duration-300 transform translate-y-4 opacity-0';

    let iconBg = 'bg-emerald-100 text-emerald-600';
    let iconSvg = '<svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7"/></svg>';
    let borderCls = 'border-emerald-200 bg-white/95';

    if (type === 'info') {
      iconBg = 'bg-blue-100 text-blue-600';
      iconSvg = '<svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>';
      borderCls = 'border-blue-200 bg-white/95';
    } else if (type === 'warning') {
      iconBg = 'bg-amber-100 text-amber-600';
      iconSvg = '<svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z"/></svg>';
      borderCls = 'border-amber-200 bg-white/95';
    } else if (type === 'error') {
      iconBg = 'bg-rose-100 text-rose-600';
      iconSvg = '<svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"/></svg>';
      borderCls = 'border-rose-200 bg-white/95';
    }

    toast.classList.add(...borderCls.split(' '));

    toast.innerHTML = `
      <div class="w-8 h-8 rounded-xl ${iconBg} flex items-center justify-center shrink-0">
        ${iconSvg}
      </div>
      <div class="flex-1 pr-1">
        <h5 class="font-bold text-slate-900 text-xs">${escapeHtml(title)}</h5>
        <p class="text-slate-600 text-[11px] mt-0.5 leading-tight">${escapeHtml(message)}</p>
      </div>
      <button onclick="this.parentElement.remove()" class="text-slate-400 hover:text-slate-600 p-1 rounded-md">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>
      </button>
    `;

    container.appendChild(toast);

    // Animate in
    requestAnimationFrame(() => {
      toast.classList.remove('translate-y-4', 'opacity-0');
    });

    // Auto dismiss after 4s
    setTimeout(() => {
      toast.classList.add('opacity-0', 'translate-x-4');
      setTimeout(() => toast.remove(), 300);
    }, 4000);
  }

  // Real SHA-256 calculation via Web Crypto API
  async function calculateRealSHA256(text) {
    if (!window.crypto || !window.crypto.subtle) {
      // Fallback simple hash for older envs
      let hash = 0;
      for (let i = 0; i < text.length; i++) {
        hash = ((hash << 5) - hash) + text.charCodeAt(i);
        hash |= 0;
      }
      return 'hash_' + Math.abs(hash).toString(16).padStart(64, '0');
    }
    const encoder = new TextEncoder();
    const data = encoder.encode(text);
    const hashBuffer = await window.crypto.subtle.digest('SHA-256', data);
    const hashArray = Array.from(new Uint8Array(hashBuffer));
    return hashArray.map(b => b.toString(16).padStart(2, '0')).join('');
  }

  // Base58 Encoder for authentic Ed25519 / Solana signature formatting
  function encodeBase58(bytes) {
    const ALPHABET = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz';
    if (!bytes || !bytes.length) return '';
    const digits = [0];
    for (let i = 0; i < bytes.length; i++) {
      let carry = bytes[i];
      for (let j = 0; j < digits.length; j++) {
        carry += digits[j] << 8;
        digits[j] = carry % 58;
        carry = (carry / 58) | 0;
      }
      while (carry > 0) {
        digits.push(carry % 58);
        carry = (carry / 58) | 0;
      }
    }
    let str = '';
    for (let k = 0; k < bytes.length && bytes[k] === 0; k++) {
      str += ALPHABET[0];
    }
    for (let q = digits.length - 1; q >= 0; q--) {
      str += ALPHABET[digits[q]];
    }
    return str;
  }

  // Real Phantom Signing Helper (Devnet SPL Memo if funded, else Phantom Ed25519 signMessage)
  const SPL_MEMO_PROGRAM_ID = 'MemoSq4gqABAXKb96qnH8TysNcWxMyWCqXgDLGmfcHr';

  async function signGrantTracePayloadWithPhantom(memoObj, humanReadableMessage) {
    const wallet = APP_STATE.connectedWallet;
    const provider = wallet?.rawProvider || getPhantomProvider();
    if (!wallet?.isRealExtension || !wallet?.publicKey || !provider) {
      showToast('Phantom Belum Terhubung', 'Hubungkan Phantom Wallet terlebih dahulu untuk menandatangani transaksi.', 'warning');
      openWalletModal();
      return { ok: false, cancelled: true };
    }

    // Refresh live Devnet slot quickly (non-blocking fallback)
    try {
      const slotRes = await fetchWithTimeout(DEVNET_RPC_ENDPOINTS[0], {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'getSlot' })
      }, 2500);
      const slotJson = await slotRes.json();
      if (typeof slotJson?.result === 'number') {
        APP_STATE.currentSlot = slotJson.result;
        const el = document.getElementById('header-slot-val');
        if (el) el.textContent = APP_STATE.currentSlot.toLocaleString();
      }
    } catch {}

    const authority = wallet.publicKey;
    const slot = APP_STATE.currentSlot;
    const balanceNum = parseFloat(wallet.balance || '0');

    // Try real Solana Devnet SPL Memo transaction first if wallet has Devnet SOL > 0.00001
    if (window.solanaWeb3 && !Number.isNaN(balanceNum) && balanceNum >= 0.00001 && typeof provider.signAndSendTransaction === 'function') {
      try {
        showToast('Membuka Phantom (Devnet Tx)...', 'Silakan setujui transaksi SPL Memo di popup Phantom Anda.', 'info');
        const { Connection, PublicKey, Transaction, TransactionInstruction } = window.solanaWeb3;
        const connection = new Connection(DEVNET_RPC_ENDPOINTS[0], 'confirmed');
        const payerPubkey = new PublicKey(authority);
        const memoProgramPubkey = new PublicKey(SPL_MEMO_PROGRAM_ID);
        const memoBytes = new TextEncoder().encode(JSON.stringify(memoObj));

        const tx = new Transaction();
        tx.add(new TransactionInstruction({
          keys: [{ pubkey: payerPubkey, isSigner: true, isWritable: false }],
          programId: memoProgramPubkey,
          data: memoBytes
        }));

        const { blockhash } = await Promise.race([
          connection.getLatestBlockhash('confirmed'),
          new Promise((_, reject) => setTimeout(() => reject(new Error('BLOCKHASH_TIMEOUT')), 5000))
        ]);
        tx.recentBlockhash = blockhash;
        tx.feePayer = payerPubkey;

        const res = await provider.signAndSendTransaction(tx);
        const txSig = res?.signature;
        if (txSig) {
          setTimeout(refreshConnectedWalletBalance, 2500);
          return {
            ok: true,
            txSig,
            isRealDevnetTx: true,
            signMethod: 'Solana Devnet SPL Memo (Phantom)',
            signatureHex: null,
            slot,
            authority
          };
        }
      } catch (err) {
        const msg = String(err?.message || '').toLowerCase();
        if (err?.code === 4001 || msg.includes('reject') || msg.includes('cancel') || msg.includes('declined')) {
          return { ok: false, cancelled: true };
        }
        console.warn('Devnet SPL Memo fallback ke Phantom signMessage:', err);
      }
    }

    // Primary / Fallback cryptographic signing via Phantom signMessage (works even at 0 SOL)
    try {
      showToast('Meminta Tanda Tangan Phantom...', 'Klik "Sign" pada popup Phantom untuk menandatangani payload terbaru.', 'info');
      const msgBytes = new TextEncoder().encode(humanReadableMessage);
      const signed = await provider.signMessage(msgBytes, 'utf8');
      if (!signed?.signature) {
        showToast('Tanda Tangan Gagal', 'Ekstensi Phantom tidak mengembalikan signature.', 'error');
        return { ok: false, cancelled: true };
      }
      const sigBytes = signed.signature instanceof Uint8Array ? signed.signature : new Uint8Array(signed.signature);
      const txSig = encodeBase58(sigBytes);
      const signatureHex = Array.from(sigBytes).map(b => b.toString(16).padStart(2, '0')).join('');
      return {
        ok: true,
        txSig,
        isRealDevnetTx: false,
        signMethod: 'Phantom Ed25519 Digital Signature',
        signatureHex,
        slot,
        authority
      };
    } catch (err) {
      const msg = String(err?.message || '').toLowerCase();
      if (err?.code === 4001 || msg.includes('reject') || msg.includes('cancel') || msg.includes('declined')) {
        showToast('Dibatalkan di Phantom', 'Penandatanganan dibatalkan oleh pengguna. Tidak ada data yang diubah.', 'warning');
      } else {
        showToast('Gagal Menandatangani', err?.message || 'Ekstensi Phantom gagal memproses tanda tangan.', 'error');
      }
      return { ok: false, cancelled: true };
    }
  }

  // ==========================================
  // REALTIME SYNC ENGINE (API + SSE + BroadcastChannel + LocalStorage)
  // ==========================================
  const LEDGER_STORAGE_KEY = 'granttrace_ledger_v2';
  const realtimeChannel = typeof BroadcastChannel !== 'undefined' ? new BroadcastChannel('granttrace_realtime') : null;
  let ledgerEventSource = null;

  function buildSerializableLedgerState(lastEventType = 'SYNC') {
    return {
      programs: APP_STATE.programs,
      beneficiaries: APP_STATE.beneficiaries,
      auditLogs: APP_STATE.auditLogs,
      registeredAdminWallets: APP_STATE.registeredAdminWallets,
      latestProgramId: APP_STATE.latestProgramId,
      latestTxSig: APP_STATE.latestTxSig,
      lastEventType,
      updatedAt: new Date().toISOString()
    };
  }

  function refreshActiveRealtimeView() {
    const container = document.getElementById('view-container');
    if (!container) return;
    const route = APP_STATE.currentRoute;
    if (['landing', 'admin-dashboard', 'admin-beneficiaries', 'public-dashboard', 'public-audit', 'verify-explorer', 'student-portal', 'student-milestones'].includes(route)) {
      navigate(route, { preserveScroll: true });
    }
  }

  function applyIncomingLedgerState(data, notify = false) {
    if (!data || !Array.isArray(data.programs) || !Array.isArray(data.auditLogs)) return;
    APP_STATE.programs = data.programs;
    if (Array.isArray(data.beneficiaries)) APP_STATE.beneficiaries = data.beneficiaries;
    APP_STATE.auditLogs = data.auditLogs;
    if (Array.isArray(data.registeredAdminWallets)) APP_STATE.registeredAdminWallets = data.registeredAdminWallets;
    if (data.latestProgramId) APP_STATE.latestProgramId = data.latestProgramId;
    if (data.latestTxSig) APP_STATE.latestTxSig = data.latestTxSig;
    APP_STATE.lastSyncAt = data.updatedAt || new Date().toISOString();

    try {
      localStorage.setItem(LEDGER_STORAGE_KEY, JSON.stringify(buildSerializableLedgerState(data.lastEventType || 'SYNC')));
    } catch {}

    refreshActiveRealtimeView();
    if (notify) {
      showToast('Pembaruan Realtime Diterima', `Log on-chain & verifikasi beasiswa disinkronkan (${data.latestProgramId || 'Ledger'}).`, 'info');
    }
  }

  async function saveLedgerState(eventType = 'SYNC', latestProgramId = null, latestTxSig = null) {
    if (latestProgramId) APP_STATE.latestProgramId = latestProgramId;
    if (latestTxSig) APP_STATE.latestTxSig = latestTxSig;
    APP_STATE.lastSyncAt = new Date().toISOString();

    const payload = buildSerializableLedgerState(eventType);
    try {
      localStorage.setItem(LEDGER_STORAGE_KEY, JSON.stringify(payload));
    } catch {}

    if (realtimeChannel) {
      try {
        realtimeChannel.postMessage({ type: 'LEDGER_UPDATE', payload });
      } catch {}
    }

    try {
      await fetchWithTimeout('/api/ledger/sync', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      }, 3500);
      APP_STATE.realtimeConnected = true;
    } catch {
      // Backend AI/Sync optional fallback to localStorage + BroadcastChannel
    }
  }

  async function initRealtimeSync() {
    // 1. Restore from localStorage immediately (instant render)
    try {
      const cached = localStorage.getItem(LEDGER_STORAGE_KEY);
      if (cached) {
        const parsed = JSON.parse(cached);
        if (Array.isArray(parsed?.programs) && Array.isArray(parsed?.auditLogs)) {
          applyIncomingLedgerState(parsed, false);
        }
      }
    } catch {}

    // 2. Listen to cross-tab BroadcastChannel updates
    if (realtimeChannel) {
      realtimeChannel.onmessage = (ev) => {
        if (ev?.data?.type === 'LEDGER_UPDATE' && ev.data.payload) {
          applyIncomingLedgerState(ev.data.payload, true);
        }
      };
    }

    // 3. Hydrate from backend ledger API if running
    try {
      const res = await fetchWithTimeout('/api/ledger', {}, 2500);
      if (res.ok) {
        const remote = await res.json();
        if (remote && !remote.empty && Array.isArray(remote.programs)) {
          const localTime = APP_STATE.lastSyncAt ? Date.parse(APP_STATE.lastSyncAt) : 0;
          const remoteTime = remote.updatedAt ? Date.parse(remote.updatedAt) : 0;
          if (remoteTime >= localTime) {
            applyIncomingLedgerState(remote, false);
          }
        }
      }
    } catch {}

    // 4. Subscribe to SSE stream for live push across tabs/devices
    if (typeof EventSource !== 'undefined' && !ledgerEventSource) {
      try {
        ledgerEventSource = new EventSource('/api/ledger/stream');
        ledgerEventSource.addEventListener('connected', () => {
          APP_STATE.realtimeConnected = true;
          const badge = document.getElementById('realtime-sync-badge');
          if (badge) badge.textContent = 'Realtime SSE Aktif';
        });
        ledgerEventSource.addEventListener('ledger_update', (ev) => {
          try {
            const payload = JSON.parse(ev.data);
            if (payload?.updatedAt && payload.updatedAt !== APP_STATE.lastSyncAt) {
              applyIncomingLedgerState(payload, true);
            }
          } catch {}
        });
        ledgerEventSource.onerror = () => {
          APP_STATE.realtimeConnected = false;
        };
      } catch {}
    }
  }

  // Currency formatter
  function formatCurrency(amount) {
    return 'Rp ' + Number(amount).toLocaleString('id-ID');
  }

  // Short key formatter
  function formatShortKey(key, head = 4, tail = 4) {
    if (!key) return '-';
    if (key.length <= head + tail + 2) return key;
    return `${key.slice(0, head)}...${key.slice(-tail)}`;
  }

  // Status Badge Component
  function getStatusBadge(status) {
    switch (status) {
      case 'Acknowledged':
        return '<span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-emerald-100 text-emerald-800 border border-emerald-300"><span class="w-1.5 h-1.5 rounded-full bg-emerald-500"></span>Diterima</span>';
      case 'Released':
        return '<span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-blue-100 text-blue-800 border border-blue-300"><span class="w-1.5 h-1.5 rounded-full bg-blue-500 animate-pulse"></span>Rilis On-Chain</span>';
      case 'Allocated':
        return '<span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-amber-100 text-amber-800 border border-amber-300"><span class="w-1.5 h-1.5 rounded-full bg-amber-500"></span>Teralokasi</span>';
      case 'Selesai':
      case 'Completed':
        return '<span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-purple-100 text-purple-800 border border-purple-300"><span class="w-1.5 h-1.5 rounded-full bg-purple-500"></span>Selesai</span>';
      default:
        return `<span class="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-slate-100 text-slate-800 border border-slate-300">${status}</span>`;
    }
  }

  // Role & Wallet Authorization Helpers (Modul 6 Security Guard)
  const ADMIN_ONLY_ROUTES = ['admin-dashboard', 'admin-programs', 'admin-beneficiaries'];
  const STUDENT_ONLY_ROUTES = ['student-portal', 'student-milestones'];

  function isAdminWalletAuthorized() {
    const w = APP_STATE.connectedWallet;
    if (!w || !w.publicKey) return false;
    return Boolean(w.isRealExtension);
  }

  function requireAdminAuthority() {
    if (APP_STATE.currentRole !== 'admin') {
      showToast('Akses Ditolak', 'Tindakan ini hanya diizinkan untuk peran Admin Kampus.', 'error');
      return false;
    }
    if (!APP_STATE.connectedWallet?.isRealExtension || !APP_STATE.connectedWallet?.publicKey) {
      showToast('Phantom Wallet Diperlukan', 'Hubungkan Phantom Wallet terlebih dahulu untuk mengakses aksi Admin.', 'warning');
      openWalletModal();
      return false;
    }
    if (!APP_STATE.registeredAdminWallets.includes(APP_STATE.connectedWallet.publicKey)) {
      APP_STATE.registeredAdminWallets.push(APP_STATE.connectedWallet.publicKey);
    }
    return true;
  }

  // Router: Navigate to view (with Role Route Guard)
  function navigate(routeId, opts = {}) {
    if (ADMIN_ONLY_ROUTES.includes(routeId) && APP_STATE.currentRole !== 'admin') {
      showToast('Akses Ditolak (403)', `Halaman "${routeId}" khusus peran Admin Kampus.`, 'error');
      routeId = 'landing';
    } else if (STUDENT_ONLY_ROUTES.includes(routeId) && APP_STATE.currentRole !== 'mahasiswa') {
      showToast('Akses Ditolak (403)', `Halaman "${routeId}" khusus peran Mahasiswa Penerima.`, 'error');
      routeId = 'landing';
    }

    APP_STATE.currentRoute = routeId;
    if (!opts.preserveScroll) {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    // Update active nav styling in sidebar
    updateActiveNavClasses(routeId);

    // Render page into #view-container
    const container = document.getElementById('view-container');
    if (!container) return;

    switch (routeId) {
      case 'landing':
        renderLandingPage(container);
        break;
      case 'admin-dashboard':
        renderAdminDashboardPage(container);
        break;
      case 'admin-programs':
        renderAdminProgramsPage(container);
        break;
      case 'admin-beneficiaries':
        renderAdminBeneficiariesPage(container);
        break;
      case 'hash-generator':
        renderHashGeneratorPage(container);
        break;
      case 'student-portal':
        renderStudentPortalPage(container);
        break;
      case 'student-milestones':
        renderStudentMilestonesPage(container);
        break;
      case 'public-dashboard':
        renderPublicDashboardPage(container);
        break;
      case 'public-audit':
        renderPublicAuditPage(container);
        break;
      case 'verify-explorer':
        renderVerifyExplorerPage(container);
        break;
      case 'architecture-threat':
        renderArchitectureThreatPage(container);
        break;
      case 'modul-docs':
        renderModulDocsPage(container);
        break;
      case 'ai-assistant':
        renderAiAssistantPage(container);
        break;
      default:
        renderLandingPage(container);
        break;
    }

    if (window.lucide) {
      lucide.createIcons();
    }
  }

  // Switch Role
  function onRoleChange(newRole) {
    APP_STATE.currentRole = newRole;

    // Synchronize select controls
    const headerSelect = document.getElementById('role-selector-header');
    if (headerSelect) headerSelect.value = newRole;
    const mobileSelect = document.getElementById('role-selector-mobile');
    if (mobileSelect) mobileSelect.value = newRole;

    // Update sidebar profile card
    updateSidebarProfileCard(newRole);

    // Re-render sidebar navigation items
    renderSidebarNav();

    // Default route per role
    if (newRole === 'admin') {
      navigate('admin-dashboard');
      showToast('Peran Aktif: Admin Kampus', 'Otoritas pencatatan & rilis termin beasiswa aktif.', 'info');
    } else if (newRole === 'mahasiswa') {
      navigate('student-portal');
      showToast('Peran Aktif: Mahasiswa', 'Akses tanda terima & milestone Aulia Rachman (G.231.24.0065).', 'info');
    } else if (newRole === 'auditor') {
      navigate('public-dashboard');
      showToast('Peran Aktif: Auditor / Publik', 'Mode observasi audit trail publik terbuka tanpa batasan.', 'info');
    }
  }

  // Update Sidebar Role Profile Card
  function updateSidebarProfileCard(role) {
    const card = document.getElementById('sidebar-role-card');
    const avatar = document.getElementById('sidebar-avatar-icon');
    const badge = document.getElementById('sidebar-role-badge');
    const name = document.getElementById('sidebar-role-name');
    const sub = document.getElementById('sidebar-role-sub');

    if (!card || !avatar || !badge || !name || !sub) return;

    if (role === 'admin') {
      card.className = 'p-3.5 rounded-2xl bg-gradient-to-br from-brand-50 to-emerald-50/50 border border-brand-200/80 shadow-xs';
      avatar.className = 'w-10 h-10 rounded-xl bg-brand-600 text-white flex items-center justify-center font-bold text-lg shadow-sm';
      avatar.textContent = '🔑';
      badge.className = 'text-[10px] font-bold text-brand-700 uppercase tracking-wider';
      badge.textContent = 'PENGELOLA KAMPUS';
      name.textContent = 'Admin Keuangan';
      sub.textContent = 'Solana Authority Active';
    } else if (role === 'mahasiswa') {
      card.className = 'p-3.5 rounded-2xl bg-gradient-to-br from-indigo-50 to-purple-50/50 border border-indigo-200/80 shadow-xs';
      avatar.className = 'w-10 h-10 rounded-xl bg-indigo-600 text-white flex items-center justify-center font-bold text-lg shadow-sm';
      avatar.textContent = '🎓';
      badge.className = 'text-[10px] font-bold text-indigo-700 uppercase tracking-wider';
      badge.textContent = 'PENERIMA BEASISWA';
      name.textContent = 'Aulia Rachman';
      sub.textContent = 'NIM: G.231.24.0065';
    } else if (role === 'auditor') {
      card.className = 'p-3.5 rounded-2xl bg-gradient-to-br from-purple-50 to-amber-50/50 border border-purple-200/80 shadow-xs';
      avatar.className = 'w-10 h-10 rounded-xl bg-purple-600 text-white flex items-center justify-center font-bold text-lg shadow-sm';
      avatar.textContent = '🔍';
      badge.className = 'text-[10px] font-bold text-purple-700 uppercase tracking-wider';
      badge.textContent = 'AUDITOR INDEPENDEN';
      name.textContent = 'Inspektorat / Publik';
      sub.textContent = 'Zero-Knowledge Observer';
    }
  }

  // Render Sidebar Navigation
  function renderSidebarNav() {
    const desktopContainer = document.getElementById('sidebar-nav-container');
    const mobileContainer = document.getElementById('mobile-sidebar-nav-container');
    const role = APP_STATE.currentRole;
    const items = NAV_CONFIG[role] || NAV_CONFIG.admin;

    const generateHtml = () => {
      return items.map(item => `
        <button onclick="navigate('${item.id}')" data-nav-id="${item.id}" class="nav-item-btn w-full flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-xs font-semibold text-slate-600 hover:text-slate-900 hover:bg-slate-100 transition-all group">
          <i data-lucide="${item.icon}" class="w-4 h-4 text-slate-400 group-hover:text-brand-600 transition-colors"></i>
          <span class="truncate">${item.label}</span>
        </button>
      `).join('');
    };

    if (desktopContainer) desktopContainer.innerHTML = generateHtml();
    if (mobileContainer) mobileContainer.innerHTML = generateHtml();

    updateActiveNavClasses(APP_STATE.currentRoute);
    if (window.lucide) lucide.createIcons();
  }

  // Update Active Navigation Item Styling
  function updateActiveNavClasses(routeId) {
    const btns = document.querySelectorAll('.nav-item-btn');
    btns.forEach(btn => {
      const id = btn.getAttribute('data-nav-id');
      const icon = btn.querySelector('i, svg');
      if (id === routeId) {
        btn.className = 'nav-item-btn w-full flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-xs font-bold text-brand-700 bg-brand-50 border border-brand-200/80 shadow-xs transition-all';
        if (icon) {
          icon.classList.remove('text-slate-400');
          icon.classList.add('text-brand-600');
        }
      } else {
        btn.className = 'nav-item-btn w-full flex items-center gap-3 px-3.5 py-2.5 rounded-xl text-xs font-semibold text-slate-600 hover:text-slate-900 hover:bg-slate-100 transition-all group';
        if (icon) {
          icon.classList.add('text-slate-400');
          icon.classList.remove('text-brand-600');
        }
      }
    });
  }

  // Mobile Sidebar Toggle
  function toggleMobileSidebar() {
    const drawer = document.getElementById('mobile-sidebar-drawer');
    if (!drawer) return;
    drawer.classList.toggle('hidden');
  }

  // ==========================================
  // WEB3 & PHANTOM WALLET INTEGRATION
  // ==========================================

  function getPhantomProvider() {
    if (typeof window !== 'undefined') {
      if ('phantom' in window && window.phantom?.solana?.isPhantom) {
        return window.phantom.solana;
      }
      if ('solana' in window && window.solana?.isPhantom) {
        return window.solana;
      }
    }
    return null;
  }

  function checkPhantomExtension() {
    const banner = document.getElementById('phantom-detect-banner');
    if (!banner) return;

    const provider = getPhantomProvider();
    if (provider) {
      banner.className = 'p-3.5 rounded-2xl border text-xs bg-emerald-50 border-emerald-200 text-emerald-900 flex items-start gap-2.5';
      banner.innerHTML = `
        <span class="text-base leading-none">🟢</span>
        <div>
          <div class="font-bold text-emerald-800">Ekstensi Phantom Terdeteksi di Browser Ini!</div>
          <div class="text-[11px] text-emerald-700/90 mt-0.5">
            Peramban Anda siap melakukan otorisasi. Klik tombol <strong>Hubungkan</strong> di bawah untuk membuka popup resmi Phantom. Sesi web ini akan muncul di menu "Connected Apps" Phantom.
          </div>
        </div>
      `;
    } else {
      banner.className = 'p-3.5 rounded-2xl border text-xs bg-amber-50 border-amber-200 text-amber-900 flex items-start gap-2.5';
      banner.innerHTML = `
        <span class="text-base leading-none">⚠️</span>
        <div>
          <div class="font-bold text-amber-800">Ekstensi Phantom Belum Terdeteksi di Tab Ini</div>
          <div class="text-[11px] text-amber-700/90 mt-0.5 leading-relaxed">
            GrantTrace memerlukan ekstensi <a href="https://phantom.app/download" target="_blank" class="font-bold text-purple-700 underline">Phantom Wallet</a>. Buka <code class="font-mono bg-amber-100/70 px-1 py-0.5 rounded font-bold text-slate-800">http://localhost:8080/</code> di Chrome/Edge/Brave yang sudah terpasang &amp; membuka kunci Phantom.
          </div>
        </div>
      `;
    }
  }

  // Fetch with Timeout (mencegah UI macet jika RPC Devnet lambat/terblokir)
  let isConnectingWallet = false;
  const DEVNET_RPC_ENDPOINTS = [
    'https://api.devnet.solana.com'
  ];

  async function fetchWithTimeout(url, options = {}, timeoutMs = 4500) {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), timeoutMs);
    try {
      return await fetch(url, { ...options, signal: controller.signal });
    } finally {
      clearTimeout(timer);
    }
  }

  async function checkDevnetRpcHealth(showNotification = false) {
    const sideDot = document.getElementById('sidebar-devnet-dot');
    const sideVer = document.getElementById('sidebar-devnet-version');
    const sideLat = document.getElementById('sidebar-devnet-latency');
    const hdrText = document.getElementById('header-devnet-status-text');
    const hdrDot = document.getElementById('header-devnet-dot');
    const hdrPing = document.getElementById('header-devnet-ping');
    const modalBanner = document.getElementById('devnet-rpc-banner');
    const modalBannerText = document.getElementById('devnet-rpc-banner-text');

    const started = performance.now();
    try {
      const slotRes = await fetchWithTimeout(DEVNET_RPC_ENDPOINTS[0], {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'getSlot' })
      }, 4500);
      const slotData = await slotRes.json();
      const latency = Math.max(1, Math.round(performance.now() - started));

      if (typeof slotData?.result === 'number') {
        APP_STATE.currentSlot = slotData.result;
        const headerSlot = document.getElementById('header-slot-val');
        if (headerSlot) headerSlot.textContent = APP_STATE.currentSlot.toLocaleString();

        let coreVer = 'Devnet Live';
        try {
          const verRes = await fetchWithTimeout(DEVNET_RPC_ENDPOINTS[0], {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ jsonrpc: '2.0', id: 2, method: 'getVersion' })
          }, 3000);
          const verData = await verRes.json();
          if (verData?.result?.['solana-core']) {
            coreVer = verData.result['solana-core'];
          }
        } catch {}

        if (sideDot) sideDot.className = 'w-2 h-2 rounded-full bg-emerald-500 animate-pulse';
        if (sideVer) sideVer.textContent = coreVer;
        if (sideLat) {
          sideLat.className = 'font-semibold text-emerald-600 font-mono';
          sideLat.textContent = `~${latency} ms`;
        }
        if (hdrText) hdrText.textContent = 'Solana Devnet Live';
        if (hdrDot) hdrDot.className = 'relative inline-flex rounded-full h-2 w-2 bg-emerald-400';
        if (hdrPing) hdrPing.className = 'animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75';
        if (modalBanner) modalBanner.className = 'p-3 rounded-2xl border border-emerald-200 bg-emerald-50 text-[11px] flex items-center justify-between gap-2';
        if (modalBannerText) modalBannerText.innerHTML = `<span class="text-emerald-800 font-semibold">🟢 RPC Devnet Terhubung (~${latency} ms • Slot #${slotData.result.toLocaleString()})</span>`;
        if (showNotification) {
          showToast('RPC Devnet Terhubung', `Solana Devnet merespons dalam ${latency} ms (Slot #${slotData.result.toLocaleString()}).`, 'success');
        }
        return true;
      }
      throw new Error('Respons RPC tidak valid');
    } catch (e) {
      if (sideDot) sideDot.className = 'w-2 h-2 rounded-full bg-amber-500';
      if (sideVer) sideVer.textContent = 'Simulasi';
      if (sideLat) {
        sideLat.className = 'font-semibold text-amber-600 font-mono';
        sideLat.textContent = 'Offline / Timeout';
      }
      if (hdrText) hdrText.textContent = 'Devnet (Mode Lokal)';
      if (hdrDot) hdrDot.className = 'relative inline-flex rounded-full h-2 w-2 bg-amber-400';
      if (hdrPing) hdrPing.className = 'hidden';
      if (modalBanner) modalBanner.className = 'p-3 rounded-2xl border border-amber-200 bg-amber-50 text-[11px] flex items-center justify-between gap-2';
      if (modalBannerText) modalBannerText.innerHTML = `<span class="text-amber-800 font-semibold">🟡 RPC Devnet lambat/terblokir — Mode Simulasi Lokal tetap siap dipakai.</span>`;
      if (showNotification) {
        showToast('RPC Devnet Tidak Merespons', 'Node api.devnet.solana.com lambat atau diblokir jaringan. Mode simulasi tetap berjalan normal.', 'warning');
      }
      return false;
    }
  }

  // Wallet Modal Controls
  function openWalletModal() {
    checkPhantomExtension();
    checkDevnetRpcHealth(false);
    const m = document.getElementById('modal-wallet');
    if (m) m.classList.remove('hidden');
  }
  function closeWalletModal() {
    const m = document.getElementById('modal-wallet');
    if (m) m.classList.add('hidden');
  }

  // Real Phantom Extension Connection (Non-blocking RPC & Timeout Guard)
  async function connectPhantomReal() {
    if (isConnectingWallet) {
      showToast('Koneksi Sedang Berjalan', 'Periksa popup ekstensi Phantom di pojok kanan atas browser Anda, atau tunggu beberapa detik.', 'info');
      return;
    }

    const provider = getPhantomProvider();
    if (!provider) {
      showToast(
        'Ekstensi Tidak Ditemukan',
        'Buka http://localhost:8080 di Chrome/Edge/Brave yang terpasang ekstensi Phantom (phantom.app).',
        'warning'
      );
      checkPhantomExtension();
      return;
    }

    const btnLabel = document.getElementById('btn-connect-phantom-label');
    isConnectingWallet = true;
    if (btnLabel) btnLabel.textContent = 'Menghubungkan...';

    try {
      showToast('Membuka Phantom...', 'Silakan buka kunci & klik "Connect" pada popup ekstensi Phantom.', 'info');

      // Guard against hung Phantom popup (e.g. locked wallet or hidden popup behind browser)
      const resp = await Promise.race([
        provider.connect(),
        new Promise((_, reject) =>
          setTimeout(() => reject(new Error('TIMEOUT_PHANTOM_POPUP')), 25000)
        )
      ]);

      const pubKey = resp?.publicKey ? resp.publicKey.toString() : (provider.publicKey ? provider.publicKey.toString() : '');
      if (!pubKey) {
        throw new Error('Public key Phantom kosong.');
      }

      // Immediately complete wallet connection in UI so slow Devnet RPC never hangs the modal!
      APP_STATE.connectedWallet = {
        provider: 'Phantom (Ekstensi Browser)',
        publicKey: pubKey,
        balance: 'Memuat...',
        isRealExtension: true,
        rawProvider: provider
      };

      closeWalletModal();
      updateWalletHeaderBtn();
      showToast(
        'Phantom Terhubung!',
        `Ekstensi aktif (${formatShortKey(pubKey)}). Mengecek saldo Devnet di latar belakang...`,
        'success'
      );

      // Fetch Devnet balance non-blocking with strict timeout
      refreshConnectedWalletBalance();

      // Bind events if not already done
      if (!provider._grantTraceBound) {
        provider.on('disconnect', () => {
          APP_STATE.connectedWallet = null;
          updateWalletHeaderBtn();
          showToast('Phantom Terputus', 'Sesi dApp diputus dari ekstensi Phantom.', 'info');
        });

        provider.on('accountChanged', (newPubKey) => {
          if (newPubKey) {
            if (!APP_STATE.connectedWallet) return;
            APP_STATE.connectedWallet.publicKey = newPubKey.toString();
            updateWalletHeaderBtn();
            refreshConnectedWalletBalance();
            showToast('Akun Phantom Berubah', `Beralih ke akun ${formatShortKey(newPubKey.toString())}`, 'info');
          } else {
            disconnectWallet();
          }
        });

        provider._grantTraceBound = true;
      }

    } catch (err) {
      console.error('Phantom connection error:', err);
      if (err?.code === 4001) {
        showToast('Koneksi Dibatalkan', 'Otorisasi koneksi ditolak di popup Phantom.', 'info');
      } else if (err?.message === 'TIMEOUT_PHANTOM_POPUP') {
        showToast(
          'Popup Phantom Tidak Merespons',
          'Pastikan ekstensi Phantom sudah dibuka kuncinya (unlocked) lalu klik ikon Phantom di kanan atas browser untuk menyetujui koneksi.',
          'warning'
        );
      } else {
        showToast('Gagal Menghubungkan', err?.message || 'Ekstensi Phantom tidak merespons.', 'error');
      }
    } finally {
      isConnectingWallet = false;
      if (btnLabel) btnLabel.innerHTML = 'Hubungkan &rarr;';
    }
  }

  // Disconnect Wallet
  async function disconnectWallet() {
    if (APP_STATE.connectedWallet?.isRealExtension && APP_STATE.connectedWallet?.rawProvider?.disconnect) {
      try {
        await APP_STATE.connectedWallet.rawProvider.disconnect();
      } catch (e) {
        console.warn('Disconnect error:', e);
      }
    }
    APP_STATE.connectedWallet = null;
    updateWalletHeaderBtn();
    showToast('Wallet Diputus', 'Sesi wallet telah dinonaktifkan.', 'info');
  }

  // Refresh Connected Balance (Timeout-guarded)
  async function refreshConnectedWalletBalance() {
    if (!APP_STATE.connectedWallet?.publicKey) return;
    try {
      const res = await fetchWithTimeout('https://api.devnet.solana.com', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          jsonrpc: '2.0',
          id: 1,
          method: 'getBalance',
          params: [APP_STATE.connectedWallet.publicKey]
        })
      }, 4500);
      const data = await res.json();
      if (data?.result?.value !== undefined) {
        APP_STATE.connectedWallet.balance = (data.result.value / 1e9).toFixed(4);
        updateWalletHeaderBtn();
        return;
      }
    } catch (e) {
      console.warn('Balance RPC check timeout/error:', e);
    }
    if (APP_STATE.connectedWallet && APP_STATE.connectedWallet.balance === 'Memuat...') {
      APP_STATE.connectedWallet.balance = '0.0000';
      updateWalletHeaderBtn();
    }
  }

  // Request 1 SOL Devnet Airdrop (Timeout-guarded)
  async function requestDevnetAirdrop() {
    if (!APP_STATE.connectedWallet?.publicKey) {
      showToast('Airdrop Gagal', 'Silakan hubungkan wallet terlebih dahulu.', 'error');
      return;
    }
    showToast('Meminta 1 SOL Airdrop...', 'Menghubungi Faucet Solana Devnet...', 'info');
    try {
      const res = await fetchWithTimeout('https://api.devnet.solana.com', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          jsonrpc: '2.0',
          id: 1,
          method: 'requestAirdrop',
          params: [APP_STATE.connectedWallet.publicKey, 1000000000]
        })
      }, 6000);
      const data = await res.json();
      if (data.result) {
        showToast('Airdrop Berhasil!', `1 SOL berhasil dikirim ke dompet Anda! Tx: ${formatShortKey(data.result)}`, 'success');
        setTimeout(refreshConnectedWalletBalance, 2500);
      } else {
        showToast('Devnet Rate-Limit', data.error?.message || 'Faucet sedang membatasi permintaan. Coba beberapa saat lagi.', 'info');
      }
    } catch (e) {
      showToast('Airdrop Gagal / Timeout', 'Faucet Devnet sedang padat atau lambat. Coba lagi atau gunakan faucet.solana.com.', 'warning');
    }
  }

  // Update Header Wallet Button & Startup Phantom Banner
  function updateWalletHeaderBtn() {
    const container = document.getElementById('wallet-button-container');
    const reqBanner = document.getElementById('phantom-required-banner');

    if (reqBanner) {
      if (APP_STATE.connectedWallet?.isRealExtension) {
        reqBanner.classList.add('hidden');
      } else {
        reqBanner.classList.remove('hidden');
      }
    }

    if (container) {
      if (APP_STATE.connectedWallet) {
        const isReal = APP_STATE.connectedWallet.isRealExtension;
        container.innerHTML = `
          <div class="flex items-center gap-1.5">
            <div class="flex items-center gap-2 bg-emerald-50 text-emerald-800 text-xs font-bold py-1.5 px-3 rounded-xl border border-emerald-200">
              <span class="w-2 h-2 rounded-full bg-purple-600 animate-pulse"></span>
              <span title="${escapeHtml(APP_STATE.connectedWallet.provider)}">👻 ${escapeHtml(formatShortKey(APP_STATE.connectedWallet.publicKey))}</span>
              <span class="text-emerald-700/80 font-mono text-[11px] hidden sm:inline">(${escapeHtml(APP_STATE.connectedWallet.balance)} SOL)</span>
            </div>
            <button onclick="requestDevnetAirdrop()" title="Klaim 1 SOL Faucet Devnet" class="p-1.5 text-xs text-purple-700 bg-purple-50 hover:bg-purple-100 border border-purple-200 rounded-xl transition font-mono font-bold">
              +1 SOL
            </button>
            <button onclick="disconnectWallet()" title="Putus Sesi Wallet" class="p-1.5 text-slate-400 hover:text-rose-600 hover:bg-rose-50 rounded-xl transition">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"/></svg>
            </button>
          </div>
        `;
      } else {
        container.innerHTML = `
          <button id="btn-connect-wallet" onclick="openWalletModal()" class="flex items-center gap-2 bg-gradient-to-r from-purple-600 to-indigo-700 hover:from-purple-700 hover:to-indigo-800 text-white text-xs font-bold py-2 px-3.5 rounded-xl shadow-sm btn-lift border border-purple-500/30">
            <span class="text-sm">👻</span>
            <span>Hubungkan Phantom</span>
          </button>
        `;
      }
    }

    if (['admin-dashboard', 'admin-programs', 'student-portal'].includes(APP_STATE.currentRoute)) {
      const vc = document.getElementById('view-container');
      if (vc) navigate(APP_STATE.currentRoute, { preserveScroll: true });
    }
  }

  // Eager Reconnection & Startup Prompt for Phantom (No Simulation Fallback)
  async function tryEagerPhantomConnect(promptIfDisconnected = true) {
    const provider = getPhantomProvider();
    if (provider) {
      try {
        const resp = await provider.connect({ onlyIfTrusted: true });
        const pubKey = resp?.publicKey ? resp.publicKey.toString() : '';
        if (pubKey) {
          APP_STATE.connectedWallet = {
            provider: 'Phantom (Ekstensi Browser)',
            publicKey: pubKey,
            balance: 'Memuat...',
            isRealExtension: true,
            rawProvider: provider
          };
          if (!provider._grantTraceBound) {
            provider.on('disconnect', () => {
              APP_STATE.connectedWallet = null;
              updateWalletHeaderBtn();
              showToast('Phantom Terputus', 'Sesi dApp diputus dari ekstensi Phantom.', 'info');
            });
            provider.on('accountChanged', (newPubKey) => {
              if (newPubKey) {
                if (!APP_STATE.connectedWallet) return;
                APP_STATE.connectedWallet.publicKey = newPubKey.toString();
                updateWalletHeaderBtn();
                refreshConnectedWalletBalance();
                showToast('Akun Phantom Berubah', `Beralih ke akun ${formatShortKey(newPubKey.toString())}`, 'info');
              } else {
                disconnectWallet();
              }
            });
            provider._grantTraceBound = true;
          }
          updateWalletHeaderBtn();
          refreshConnectedWalletBalance();
          return true;
        }
      } catch {}
    }

    updateWalletHeaderBtn();
    if (promptIfDisconnected && !APP_STATE.connectedWallet) {
      // Prompt connecting Phantom on startup gracefully
      setTimeout(() => {
        if (!APP_STATE.connectedWallet) {
          openWalletModal();
        }
      }, 350);
    }
    return false;
  }

  // Open Transaction Inspector Modal
  function openTxInspector(txSig) {
    const tx = APP_STATE.auditLogs.find(l => l.txSig === txSig) || APP_STATE.auditLogs[0];
    if (!tx) return;

    APP_STATE.activeTxInspector = tx;

    const isRealTx = tx.isRealDevnetTx === true;
    const isPhantomSigned = Boolean(tx.signMethod && String(tx.signMethod).includes('Phantom'));
    const statusBox = document.getElementById('modal-tx-status-box');
    const statusDot = document.getElementById('modal-tx-status-dot');
    const statusLabel = document.getElementById('modal-tx-status-label');
    const slotEl = document.getElementById('modal-tx-slot');
    const explorerLink = document.getElementById('modal-tx-explorer-link');
    const explorerText = document.getElementById('modal-tx-explorer-text');
    const explorerNote = document.getElementById('modal-tx-explorer-note');

    if (statusBox && statusDot && statusLabel && slotEl) {
      if (isRealTx) {
        statusBox.className = 'p-4 rounded-2xl bg-emerald-50 border border-emerald-200 flex items-center justify-between gap-2 flex-wrap';
        statusDot.className = 'w-3 h-3 rounded-full bg-emerald-500 animate-pulse';
        statusLabel.className = 'font-bold text-emerald-800 text-sm';
        statusLabel.textContent = 'Status: Finalized di Solana Devnet (SPL Memo)';
        slotEl.className = 'text-xs font-mono font-bold text-emerald-700 bg-white px-2 py-0.5 rounded border border-emerald-200';
      } else if (isPhantomSigned) {
        statusBox.className = 'p-4 rounded-2xl bg-purple-50 border border-purple-200 flex items-center justify-between gap-2 flex-wrap';
        statusDot.className = 'w-3 h-3 rounded-full bg-purple-600 animate-pulse';
        statusLabel.className = 'font-bold text-purple-900 text-sm';
        statusLabel.textContent = `Status: Ditandatangani Phantom (${tx.signMethod})`;
        slotEl.className = 'text-xs font-mono font-bold text-purple-800 bg-white px-2 py-0.5 rounded border border-purple-200';
      } else {
        statusBox.className = 'p-4 rounded-2xl bg-slate-50 border border-slate-200 flex items-center justify-between gap-2 flex-wrap';
        statusDot.className = 'w-3 h-3 rounded-full bg-slate-500';
        statusLabel.className = 'font-bold text-slate-800 text-sm';
        statusLabel.textContent = 'Status: Arsip Historis Ledger GrantTrace';
        slotEl.className = 'text-xs font-mono font-bold text-slate-700 bg-white px-2 py-0.5 rounded border border-slate-200';
      }
    }

    document.getElementById('modal-tx-slot').textContent = `Slot #${Number(tx.slot || 0).toLocaleString()}`;
    document.getElementById('modal-tx-sig').value = tx.txSig;
    document.getElementById('modal-tx-program').textContent = 'MemoSq4gqABAXKb96qnH8TysNcWxMyWCqXgDLGmfcHr';
    document.getElementById('modal-tx-signer').textContent = `${formatShortKey(tx.authority, 6, 6)} (${tx.signerLabel})`;
    document.getElementById('modal-tx-time').textContent = tx.timestamp;
    document.getElementById('modal-tx-payload').textContent = JSON.stringify(tx.payloadMemo, null, 2);

    if (explorerLink) {
      explorerLink.href = `https://explorer.solana.com/tx/${tx.txSig}?cluster=devnet`;
      if (isRealTx) {
        explorerLink.className = 'text-xs font-bold text-brand-600 hover:text-brand-700 flex items-center gap-1.5';
        if (explorerText) explorerText.textContent = 'Lihat di Solana Explorer Devnet';
        if (explorerNote) explorerNote.textContent = 'Transaksi SPL Memo tersimpan permanen di kluster Solana Devnet.';
      } else if (isPhantomSigned) {
        explorerLink.className = 'text-xs font-bold text-purple-600 hover:text-purple-700 flex items-center gap-1.5';
        if (explorerText) explorerText.textContent = 'Pratinjau Link Explorer (Signature Ed25519 Phantom)';
        if (explorerNote) explorerNote.textContent = 'Ditandatangani kriptografis oleh Phantom (signMessage). Isi +1 SOL Devnet untuk broadcast SPL Memo langsung ke explorer.';
      } else {
        explorerLink.className = 'text-xs font-bold text-slate-400 hover:text-slate-600 flex items-center gap-1.5';
        if (explorerText) explorerText.textContent = 'Pratinjau Format Link Solana Explorer';
        if (explorerNote) explorerNote.textContent = 'Entri arsip awal GrantTrace untuk referensi demo & audit.';
      }
    }

    const m = document.getElementById('modal-tx-inspector');
    if (m) m.classList.remove('hidden');
  }

  function closeTxInspector() {
    const m = document.getElementById('modal-tx-inspector');
    if (m) m.classList.add('hidden');
  }

  function copyCurrentTxSig() {
    const input = document.getElementById('modal-tx-sig');
    if (input) {
      navigator.clipboard.writeText(input.value);
      showToast('Tersalin', 'Signature transaksi berhasil disalin ke clipboard.', 'success');
    }
  }

  // Demo Tour Modal Controls
  function openDemoTourModal() {
    const m = document.getElementById('modal-demo-tour');
    if (m) m.classList.remove('hidden');
  }
  function closeDemoTourModal() {
    const m = document.getElementById('modal-demo-tour');
    if (m) m.classList.add('hidden');
  }

  // Live Slot Ticker Simulation
  function startSlotTicker() {
    setInterval(() => {
      APP_STATE.currentSlot += 1;
      const el = document.getElementById('header-slot-val');
      if (el) el.textContent = APP_STATE.currentSlot.toLocaleString();
    }, 400);
  }

  // Animated Numbers Counter
  function animateCounters() {
    const counters = document.querySelectorAll('.counter-animate');
    counters.forEach(counter => {
      const target = Number(counter.getAttribute('data-target')) || 0;
      const duration = 1200;
      const startTime = performance.now();

      const update = (now) => {
        const elapsed = now - startTime;
        const progress = Math.min(elapsed / duration, 1);
        // easeOutQuart
        const ease = 1 - Math.pow(1 - progress, 4);
        const current = Math.floor(ease * target);
        counter.textContent = current.toLocaleString('id-ID');

        if (progress < 1) {
          requestAnimationFrame(update);
        } else {
          counter.textContent = target.toLocaleString('id-ID');
        }
      };

      requestAnimationFrame(update);
    });
  }
"""
