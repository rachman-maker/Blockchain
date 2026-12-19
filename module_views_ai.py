# -*- coding: utf-8 -*-

VIEWS_AI = r"""
  // ==========================================
  // VIEW: ASISTEN AI GROQ (RAG & AGENT DEVNET)
  // ==========================================

  const AI_STATE = {
    tanyaLoading: false,
    agentLoading: false,
    agentHashHex: '',
    agentFileName: ''
  };

  function renderAiAssistantPage(container) {
    AI_STATE.agentHashHex = '';
    AI_STATE.agentFileName = '';
    container.innerHTML = `
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-2 border-b border-slate-200">
        <div>
          <div class="flex items-center gap-2">
            <span class="w-3 h-3 rounded-full bg-indigo-600"></span>
            <h2 class="text-2xl font-black text-slate-900 font-serif">Asisten Audit AI • RAG &amp; Devnet Agent</h2>
          </div>
          <p class="text-xs text-slate-500 mt-1">
            Modul 5: Groq AI (<code class="font-mono text-indigo-700 font-semibold">openai/gpt-oss-20b</code>) — AI membantu menjelaskan, blockchain membuktikan.
          </p>
        </div>
        <div class="flex items-center gap-2">
          <span id="ai-health-badge" class="text-[11px] font-mono font-bold bg-slate-100 text-slate-600 px-3 py-1.5 rounded-full border border-slate-200">
            Mengecek server AI...
          </span>
        </div>
      </div>

      <!-- Prinsip Keamanan Banner -->
      <div class="p-4 rounded-2xl bg-indigo-50/70 border border-indigo-200/80 flex flex-col sm:flex-row sm:items-center justify-between gap-3 text-xs text-indigo-950">
        <div class="flex items-start gap-2.5">
          <span class="text-base leading-none mt-0.5">🛡️</span>
          <div>
            <div class="font-bold">Batasan Ketat AI (Read-Only &amp; Zero PII)</div>
            <p class="text-[11px] text-indigo-900/80 mt-0.5 leading-relaxed">
              Backend AI tidak memiliki private key dan tidak bisa menandatangani transaksi. AI hanya memberi indikasi berdasarkan catatan lokal &amp; status Solana Devnet, tidak memvonis sah/palsu.
            </p>
          </div>
        </div>
        <span class="shrink-0 text-[10px] font-mono font-bold px-2.5 py-1 rounded-lg bg-white border border-indigo-200 text-indigo-700">
          API: /api/tanya-rag &amp; /api/agent
        </span>
      </div>

      <!-- 2 Columns: TanyaAI (RAG) & CekKeaslianAI (Agent) -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 items-start">

        <!-- KARTU 1: TANYA AI (RAG PENGETAHUAN LOKAL) -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-4">
          <div class="flex items-start justify-between gap-3">
            <div>
              <span class="text-[10px] font-bold uppercase tracking-wider text-brand-700 bg-brand-50 px-2.5 py-0.5 rounded-full border border-brand-200">
                Langkah 9 &amp; 10 • RAG Lokal
              </span>
              <h3 class="text-lg font-bold text-slate-900 font-serif mt-1.5">Kotak Tanya AI (Catatan Audit)</h3>
              <p class="text-xs text-slate-500 mt-0.5">
                Menjawab HANYA dari <code class="font-mono text-slate-700">pengetahuan-lokal.json</code> dan menyebut ID catatan (<code class="font-mono">GT-01..GT-06</code>).
              </p>
            </div>
          </div>

          <!-- Quick sample prompts -->
          <div class="flex flex-wrap gap-1.5">
            <button type="button" onclick="fillTanyaPrompt('Bagaimana aturan pencairan termin beasiswa?')" class="text-[11px] bg-slate-100 hover:bg-brand-50 hover:text-brand-800 text-slate-700 px-2.5 py-1 rounded-lg border border-slate-200 transition font-medium">
              Aturan termin?
            </button>
            <button type="button" onclick="fillTanyaPrompt('Apakah NIK dan rekening disimpan di blockchain?')" class="text-[11px] bg-slate-100 hover:bg-brand-50 hover:text-brand-800 text-slate-700 px-2.5 py-1 rounded-lg border border-slate-200 transition font-medium">
              Privasi NIK &amp; rekening?
            </button>
            <button type="button" onclick="fillTanyaPrompt('Bagaimana aturan dual-acknowledgment mahasiswa?')" class="text-[11px] bg-slate-100 hover:bg-brand-50 hover:text-brand-800 text-slate-700 px-2.5 py-1 rounded-lg border border-slate-200 transition font-medium">
              Dual-acknowledgment?
            </button>
            <button type="button" onclick="fillTanyaPrompt('Siapa presiden pertama Indonesia?')" class="text-[11px] bg-amber-50 hover:bg-amber-100 text-amber-800 px-2.5 py-1 rounded-lg border border-amber-200 transition font-medium">
              Uji di luar catatan
            </button>
          </div>

          <form onsubmit="submitTanyaRag(event)" class="space-y-3">
            <div>
              <div class="flex justify-between items-center mb-1">
                <label for="tanya-ai-input" class="text-xs font-bold text-slate-700">Pertanyaan Anda</label>
                <span id="tanya-char-count" class="text-[10px] font-mono text-slate-400">0/500</span>
              </div>
              <textarea
                id="tanya-ai-input"
                rows="3"
                maxlength="500"
                oninput="onTanyaInputChange()"
                placeholder="Contoh: Bagaimana aturan pencairan termin beasiswa?"
                class="w-full bg-slate-50 text-slate-900 text-xs p-3 rounded-2xl border border-slate-200 focus:ring-2 focus:ring-brand-500 focus:bg-white outline-none resize-none"
              ></textarea>
            </div>

            <button
              id="btn-tanya-ai"
              type="submit"
              disabled
              class="w-full bg-brand-600 hover:bg-brand-700 disabled:bg-slate-200 disabled:text-slate-400 disabled:cursor-not-allowed text-white text-xs font-bold py-2.5 px-4 rounded-xl shadow-xs transition flex items-center justify-center gap-2"
            >
              <span>Tanya</span>
            </button>
          </form>

          <!-- Output RAG -->
          <div id="tanya-ai-result" class="hidden p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-2.5">
            <div class="text-[10px] font-bold uppercase tracking-wider text-slate-400">Jawaban Asisten RAG</div>
            <div id="tanya-ai-answer" class="text-xs text-slate-800 leading-relaxed whitespace-pre-wrap break-words"></div>
            <div id="tanya-ai-sources" class="hidden pt-2 border-t border-slate-200 text-[11px] text-brand-700 font-semibold break-words"></div>
          </div>

          <div id="tanya-ai-error" class="hidden p-3.5 rounded-2xl bg-rose-50 border border-rose-200 text-xs text-rose-800 font-medium"></div>
        </div>

        <!-- KARTU 2: CEK KEASLIAN AI (AI AGENT DEVNET) -->
        <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-4">
          <div class="flex items-start justify-between gap-3">
            <div>
              <span class="text-[10px] font-bold uppercase tracking-wider text-purple-700 bg-purple-50 px-2.5 py-0.5 rounded-full border border-purple-200">
                Langkah 11 • AI Agent Devnet
              </span>
              <h3 class="text-lg font-bold text-slate-900 font-serif mt-1.5">Cek Keaslian Dokumen Batch (Agent)</h3>
              <p class="text-xs text-slate-500 mt-0.5">
                Agent memakai tool <code class="font-mono text-slate-700">cek_bukti_onchain</code> &amp; <code class="font-mono text-slate-700">cari_pengetahuan_lokal</code>.
              </p>
            </div>
          </div>

          <!-- Upload File (Hanya Hash SHA-256 yang dikirim) -->
          <div class="p-4 rounded-2xl bg-slate-50 border border-dashed border-slate-300 space-y-2.5">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
              <label for="agent-file-input" class="text-xs font-bold text-slate-700">Unggah File SK / Batch (Opsional):</label>
              <button type="button" onclick="clearAgentFile()" class="text-[11px] text-slate-500 hover:text-rose-600 font-semibold self-start sm:self-auto">
                Reset File
              </button>
            </div>
            <input
              id="agent-file-input"
              type="file"
              onchange="handleAgentFileSelect(event)"
              class="block w-full text-xs text-slate-600 file:mr-3 file:py-1.5 file:px-3 file:rounded-xl file:border-0 file:text-xs file:font-bold file:bg-purple-100 file:text-purple-700 hover:file:bg-purple-200 cursor-pointer"
            />
            <p class="text-[11px] text-emerald-700 font-medium flex items-center gap-1.5">
              <span>🔒</span>
              <span>File nggak dikirim ke mana-mana. Yang dikirim cuma hash SHA-256-nya.</span>
            </p>

            <!-- Preset Uji 4 Skenario Modul -->
            <div class="pt-1 flex flex-wrap gap-1.5">
              <button type="button" onclick="setAgentSampleHash('e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', 'batch-resmi-BEA-2025-001.json')" class="text-[10px] bg-white hover:bg-emerald-50 text-emerald-700 px-2 py-1 rounded-lg border border-emerald-200 font-semibold">
                Uji Hash Resmi (BEA-2025-001)
              </button>
              <button type="button" onclick="setAgentSampleHash('b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9', 'dokumen-wallet-lain.txt')" class="text-[10px] bg-white hover:bg-amber-50 text-amber-800 px-2 py-1 rounded-lg border border-amber-200 font-semibold">
                Uji Wallet Non-Resmi
              </button>
              <button type="button" onclick="setAgentSampleHash('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'dokumen-belum-tercatat.pdf')" class="text-[10px] bg-white hover:bg-rose-50 text-rose-700 px-2 py-1 rounded-lg border border-rose-200 font-semibold">
                Uji Belum Tercatat
              </button>
            </div>

            <div id="agent-hash-box" class="hidden p-2.5 rounded-xl bg-white border border-slate-200 space-y-1">
              <div class="flex items-center justify-between text-[10px] text-slate-500">
                <span id="agent-file-label" class="font-semibold truncate max-w-[200px]"></span>
                <span class="font-mono font-bold text-purple-700">SHA-256 (64 hex)</span>
              </div>
              <div id="agent-hash-display" class="font-mono text-[11px] text-slate-800 break-all"></div>
            </div>
          </div>

          <form onsubmit="submitAgentCheck(event)" class="space-y-3">
            <div>
              <div class="flex justify-between items-center mb-1">
                <label for="agent-question-input" class="text-xs font-bold text-slate-700">Pertanyaan ke Agent</label>
                <span id="agent-char-count" class="text-[10px] font-mono text-slate-400">58/500</span>
              </div>
              <textarea
                id="agent-question-input"
                rows="3"
                maxlength="500"
                oninput="onAgentInputChange()"
                class="w-full bg-slate-50 text-slate-900 text-xs p-3 rounded-2xl border border-slate-200 focus:ring-2 focus:ring-purple-500 focus:bg-white outline-none resize-none"
              >Dokumen batch ini sudah tercatat belum? Siapa yang mencatat?</textarea>
            </div>

            <button
              id="btn-cek-agent"
              type="submit"
              class="w-full bg-gradient-to-r from-purple-600 to-indigo-700 hover:from-purple-700 hover:to-indigo-800 disabled:from-slate-200 disabled:to-slate-200 disabled:text-slate-400 disabled:cursor-not-allowed text-white text-xs font-bold py-2.5 px-4 rounded-xl shadow-xs transition flex items-center justify-center gap-2"
            >
              <span>Cek</span>
            </button>
          </form>

          <!-- Output Agent + Jejak Tool -->
          <div id="agent-ai-result" class="hidden p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-3">
            <div id="agent-trace-wrapper" class="hidden space-y-1.5">
              <div class="text-[10px] font-bold uppercase tracking-wider text-slate-400">Jejak Pemanggilan Tool Agent</div>
              <ul id="agent-trace-list" class="space-y-1 text-[11px] text-slate-500 font-mono"></ul>
            </div>
            <div class="space-y-1">
              <div class="text-[10px] font-bold uppercase tracking-wider text-purple-700">Kesimpulan Indikatif Agent</div>
              <div id="agent-ai-answer" class="text-xs text-slate-800 leading-relaxed whitespace-pre-wrap break-words"></div>
            </div>
          </div>

          <div id="agent-ai-error" class="hidden p-3.5 rounded-2xl bg-rose-50 border border-rose-200 text-xs text-rose-800 font-medium"></div>
        </div>

      </div>

      <!-- Kartu Fitur Ringkas (Laporan UTS Modul 5) -->
      <div class="p-6 rounded-3xl bg-white border border-slate-200 shadow-xs space-y-3">
        <div class="flex items-center justify-between flex-wrap gap-2">
          <h3 class="text-sm font-bold text-slate-900 font-serif">Kartu Fitur AI GrantTrace (Referensi Laporan UTS)</h3>
          <span class="text-[10px] font-mono bg-slate-100 text-slate-600 px-2.5 py-0.5 rounded-full border border-slate-200">Langkah 4 &amp; 12</span>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
          <div class="p-3 rounded-2xl bg-slate-50 border border-slate-200">
            <div class="text-[10px] font-bold text-slate-400 uppercase">Jenis &amp; Model</div>
            <div class="font-bold text-slate-900 mt-0.5">AI Agent + RAG</div>
            <div class="font-mono text-[11px] text-indigo-700 mt-0.5">openai/gpt-oss-20b</div>
          </div>
          <div class="p-3 rounded-2xl bg-slate-50 border border-slate-200">
            <div class="text-[10px] font-bold text-slate-400 uppercase">Data Dikirim ke Groq</div>
            <div class="font-semibold text-slate-800 mt-0.5">Pertanyaan + Hash SHA-256 + Catatan Dummy GT-01..06</div>
          </div>
          <div class="p-3 rounded-2xl bg-slate-50 border border-slate-200">
            <div class="text-[10px] font-bold text-slate-400 uppercase">Tool Agent</div>
            <div class="font-mono text-[11px] text-slate-800 mt-0.5">cek_bukti_onchain<br>cari_pengetahuan_lokal</div>
          </div>
          <div class="p-3 rounded-2xl bg-slate-50 border border-slate-200">
            <div class="text-[10px] font-bold text-slate-400 uppercase">Batas &amp; Pengaman</div>
            <div class="font-semibold text-slate-800 mt-0.5">Maks 5 putaran, backend tanpa wallet, dilarang memvonis.</div>
          </div>
        </div>
      </div>
    `;

    checkAiServerHealth();
    onAgentInputChange();
  }

  async function checkAiServerHealth() {
    const badge = document.getElementById('ai-health-badge');
    if (!badge) return;
    try {
      const res = await fetch('/api/health');
      const data = await res.json();
      if (data?.ok && data?.hasGroqKey) {
        badge.className = 'text-[11px] font-mono font-bold bg-emerald-50 text-emerald-700 px-3 py-1.5 rounded-full border border-emerald-200';
        badge.textContent = `● Server AI Aktif (${data.model})`;
      } else if (data?.ok) {
        badge.className = 'text-[11px] font-mono font-bold bg-amber-50 text-amber-800 px-3 py-1.5 rounded-full border border-amber-200';
        badge.textContent = '● Server AI Jalan (GROQ_API_KEY belum diisi)';
      } else {
        throw new Error('offline');
      }
    } catch {
      badge.className = 'text-[11px] font-mono font-bold bg-rose-50 text-rose-700 px-3 py-1.5 rounded-full border border-rose-200';
      badge.textContent = '● Server AI Belum Jalan (npm run server)';
    }
  }

  function fillTanyaPrompt(text) {
    const input = document.getElementById('tanya-ai-input');
    if (!input) return;
    input.value = text;
    onTanyaInputChange();
  }

  function onTanyaInputChange() {
    const input = document.getElementById('tanya-ai-input');
    const countEl = document.getElementById('tanya-char-count');
    const btn = document.getElementById('btn-tanya-ai');
    if (!input || !btn) return;
    const len = input.value.trim().length;
    if (countEl) countEl.textContent = `${input.value.length}/500`;
    btn.disabled = AI_STATE.tanyaLoading || len === 0;
  }

  async function submitTanyaRag(event) {
    event.preventDefault();
    const input = document.getElementById('tanya-ai-input');
    const btn = document.getElementById('btn-tanya-ai');
    const resBox = document.getElementById('tanya-ai-result');
    const ansEl = document.getElementById('tanya-ai-answer');
    const srcEl = document.getElementById('tanya-ai-sources');
    const errEl = document.getElementById('tanya-ai-error');

    if (!input || !btn) return;
    const pertanyaan = input.value.trim();
    if (!pertanyaan || AI_STATE.tanyaLoading) return;

    AI_STATE.tanyaLoading = true;
    btn.disabled = true;
    btn.textContent = 'Mikir dulu...';
    if (errEl) errEl.classList.add('hidden');
    if (resBox) resBox.classList.add('hidden');

    try {
      const response = await fetch('/api/tanya-rag', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ pertanyaan })
      });

      const rawText = await response.text();
      let data;
      try {
        data = JSON.parse(rawText);
      } catch {
        throw new Error('Server AI belum jalan? Cek terminal npm run server.');
      }

      if (!response.ok) {
        throw new Error(data?.error || 'Terjadi kesalahan pada server AI.');
      }

      if (ansEl) ansEl.textContent = data.jawaban || '';
      if (srcEl) {
        if (Array.isArray(data.sumber) && data.sumber.length > 0) {
          srcEl.textContent = 'Sumber: ' + data.sumber.map(s => `${s.id} ${s.judul}`).join(', ');
          srcEl.classList.remove('hidden');
        } else {
          srcEl.classList.add('hidden');
        }
      }
      if (resBox) resBox.classList.remove('hidden');
    } catch (err) {
      if (errEl) {
        errEl.textContent = err.message || 'Server AI belum jalan? Cek terminal npm run server.';
        errEl.classList.remove('hidden');
      }
    } finally {
      AI_STATE.tanyaLoading = false;
      btn.textContent = 'Tanya';
      onTanyaInputChange();
    }
  }

  async function handleAgentFileSelect(event) {
    const file = event.target?.files?.[0];
    if (!file) {
      clearAgentFile();
      return;
    }

    const MAX_FILE_BYTES = 25 * 1024 * 1024;
    if (file.size > MAX_FILE_BYTES) {
      showToast('File Terlalu Besar', 'Maksimal ukuran file untuk hashing browser adalah 25 MB.', 'warning');
      clearAgentFile();
      return;
    }

    const buffer = await file.arrayBuffer();
    const digest = await window.crypto.subtle.digest('SHA-256', buffer);
    const hashHex = Array.from(new Uint8Array(digest))
      .map(b => b.toString(16).padStart(2, '0'))
      .join('');

    setAgentSampleHash(hashHex, file.name);
  }

  function setAgentSampleHash(hashHex, labelName) {
    AI_STATE.agentHashHex = hashHex;
    AI_STATE.agentFileName = labelName || 'hash-sampel';

    const box = document.getElementById('agent-hash-box');
    const lbl = document.getElementById('agent-file-label');
    const disp = document.getElementById('agent-hash-display');
    if (lbl) lbl.textContent = AI_STATE.agentFileName;
    if (disp) disp.textContent = hashHex;
    if (box) box.classList.remove('hidden');
    showToast('Hash SHA-256 Siap', `Sidik jari file dihitung di browser: ${formatShortKey(hashHex, 8, 8)}`, 'info');
  }

  function clearAgentFile() {
    AI_STATE.agentHashHex = '';
    AI_STATE.agentFileName = '';
    const fileInput = document.getElementById('agent-file-input');
    const box = document.getElementById('agent-hash-box');
    if (fileInput) fileInput.value = '';
    if (box) box.classList.add('hidden');
  }

  function onAgentInputChange() {
    const input = document.getElementById('agent-question-input');
    const countEl = document.getElementById('agent-char-count');
    const btn = document.getElementById('btn-cek-agent');
    if (!input || !btn) return;
    const len = input.value.trim().length;
    if (countEl) countEl.textContent = `${input.value.length}/500`;
    btn.disabled = AI_STATE.agentLoading || len === 0;
  }

  async function submitAgentCheck(event) {
    event.preventDefault();
    const input = document.getElementById('agent-question-input');
    const btn = document.getElementById('btn-cek-agent');
    const resBox = document.getElementById('agent-ai-result');
    const traceWrapper = document.getElementById('agent-trace-wrapper');
    const traceList = document.getElementById('agent-trace-list');
    const ansEl = document.getElementById('agent-ai-answer');
    const errEl = document.getElementById('agent-ai-error');

    if (!input || !btn) return;
    const pertanyaan = input.value.trim();
    if (!pertanyaan || AI_STATE.agentLoading) return;

    AI_STATE.agentLoading = true;
    btn.disabled = true;
    btn.textContent = 'Agent lagi ngecek...';
    if (errEl) errEl.classList.add('hidden');
    if (resBox) resBox.classList.add('hidden');

    try {
      const response = await fetch('/api/agent', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          pertanyaan,
          hashHex: AI_STATE.agentHashHex || ''
        })
      });

      const rawText = await response.text();
      let data;
      try {
        data = JSON.parse(rawText);
      } catch {
        throw new Error('Server AI belum jalan? Cek terminal npm run server.');
      }

      if (!response.ok) {
        throw new Error(data?.error || 'Terjadi kesalahan pada agent AI.');
      }

      if (traceList && traceWrapper) {
        traceList.innerHTML = '';
        if (Array.isArray(data.jejak) && data.jejak.length > 0) {
          data.jejak.forEach(item => {
            const li = document.createElement('li');
            li.className = 'p-2 rounded-xl bg-white border border-slate-200 break-all';
            const outJson = JSON.stringify(item.output || {});
            const truncated = outJson.length > 120 ? outJson.slice(0, 120) + '...' : outJson;
            li.textContent = `AI memanggil ${item.tool}: ${truncated}`;
            traceList.appendChild(li);
          });
          traceWrapper.classList.remove('hidden');
        } else {
          traceWrapper.classList.add('hidden');
        }
      }

      if (ansEl) ansEl.textContent = data.jawaban || '';
      if (resBox) resBox.classList.remove('hidden');
    } catch (err) {
      if (errEl) {
        errEl.textContent = err.message || 'Server AI belum jalan? Cek terminal npm run server.';
        errEl.classList.remove('hidden');
      }
    } finally {
      AI_STATE.agentLoading = false;
      btn.textContent = 'Cek';
      onAgentInputChange();
    }
  }
"""
