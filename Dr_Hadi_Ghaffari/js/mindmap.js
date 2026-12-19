/* ==========================================================================
   MEDICAL VIROLOGY PORTAL — INTERACTIVE MINDMAP ENGINE (js/mindmap.js)
   Supports Zoom/Pan, Collapse/Expand, History API, and Dual-Mode Export
   (Python Flask API -> Pre-built Static A4 Landscape Exports fallback)
   ========================================================================== */
(function () {
  'use strict';

  const STORAGE_PREFIX = 'viro_public_';
  const maps = window.VIRO_MINDMAPS || {};
  const orderedIds = Object.keys(maps).sort((a, b) => (maps[a].order || 0) - (maps[b].order || 0));

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

  const state = {
    modId: 'mod1',
    langMode: localStorage.getItem(STORAGE_PREFIX + 'lang') || 'fa',
    themeMode: localStorage.getItem(STORAGE_PREFIX + 'theme') || 'light',
    scale: 1,
    tx: 0,
    ty: 0,
    dragging: false,
    dragStartX: 0,
    dragStartY: 0,
    dragTx0: 0,
    dragTy0: 0,
  };

  function getModFromUrl() {
    const params = new URLSearchParams(window.location.search);
    const q = params.get('mod');
    if (q && maps[q]) return q;
    const hash = window.location.hash.replace(/^#/, '');
    if (hash && maps[hash]) return hash;
    return orderedIds[0] || 'mod1';
  }

  function applyLang(mode) {
    state.langMode = (mode === 'en' || mode === 'bilingual') ? mode : 'fa';
    document.documentElement.setAttribute('data-lang-mode', state.langMode);
    document.documentElement.setAttribute('dir', state.langMode === 'en' ? 'ltr' : 'rtl');
    document.documentElement.setAttribute('lang', state.langMode === 'en' ? 'en' : 'fa');
    try { localStorage.setItem(STORAGE_PREFIX + 'lang', state.langMode); } catch (e) { /* ignore */ }
    $$('[data-lang-switch]').forEach(b => b.classList.toggle('active', b.dataset.langSwitch === state.langMode));
    requestAnimationFrame(drawConnectors);
  }

  function applyTheme(mode) {
    state.themeMode = mode === 'dark' ? 'dark' : 'light';
    document.documentElement.setAttribute('data-theme', state.themeMode);
    try { localStorage.setItem(STORAGE_PREFIX + 'theme', state.themeMode); } catch (e) { /* ignore */ }
    $$('[data-theme-switch]').forEach(b => b.classList.toggle('active', b.dataset.themeSwitch === state.themeMode));
  }

  let toastTimer = null;
  function showToast(msg) {
    const el = $('#mmToast');
    if (!el) return;
    el.textContent = msg;
    el.classList.remove('hidden');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.add('hidden'), 3200);
  }

  function populateSelector() {
    const sel = $('#mmSessionSelect');
    if (!sel) return;
    sel.innerHTML = orderedIds.map(id => {
      const m = maps[id];
      return `<option value="${id}">${m.titleFa}</option>`;
    }).join('');
    sel.value = state.modId;
  }

  function buildBranchHTML(branch, idx, side) {
    const leaves = (branch.items || []).map(item => `
      <li class="mm-leaf">
        <span class="lang-fa">${item.fa}</span>
        <span class="lang-en">${item.en}</span>
      </li>
    `).join('');
    return `
      <article class="mm-branch" data-branch-idx="${idx}" data-side="${side}" style="--branch-color:${branch.color || '#2f6b46'}">
        <button type="button" class="mm-branch-head" aria-expanded="true">
          <span class="mm-branch-title">
            <span class="lang-fa">${branch.titleFa}</span>
            <span class="lang-en">${branch.titleEn}</span>
          </span>
          <span class="mm-branch-toggle" aria-hidden="true">−</span>
        </button>
        <ul class="mm-branch-list">${leaves}</ul>
      </article>
    `;
  }

  function renderMindmap(modId, opts) {
    const fromPopstate = !!(opts && opts.fromPopstate);
    const m = maps[modId];
    if (!m) return;
    state.modId = modId;

    const sel = $('#mmSessionSelect');
    if (sel) sel.value = modId;

    document.title = `مایندمپ ${m.titleFa} | Medical Virology Mindmap`;
    const guideLink = $('#mmOpenGuideBtn');
    if (guideLink) guideLink.setAttribute('href', `index.html#${modId}`);

    if (!fromPopstate) {
      try {
        const nextUrl = `?mod=${encodeURIComponent(modId)}`;
        if (window.location.search !== nextUrl) {
          window.history.pushState({ modId }, '', nextUrl);
        }
      } catch (e) { /* ignore file:// query restrictions */ }
    }

    const branches = m.branches || [];
    const mid = Math.ceil(branches.length / 2);
    const rightBranches = branches.slice(0, mid);
    const leftBranches = branches.slice(mid);

    const board = $('#mmBoard');
    board.innerHTML = `
      <div class="mm-col mm-col-right">
        ${rightBranches.map((b, i) => buildBranchHTML(b, i, 'right')).join('')}
      </div>
      <div class="mm-center-hub" id="mmCenterHub">
        <h1 class="mm-hub-title">
          <span class="lang-fa">${m.titleFa}</span>
          <span class="lang-en">${m.titleEn}</span>
        </h1>
        <p class="mm-hub-sub">
          <span class="lang-fa">${m.subtitleFa}</span>
          <span class="lang-en">${m.subtitleEn}</span>
        </p>
        <div class="mm-hub-footer">
          <span class="lang-fa">دکتر هادی غفاری • شایان زحمت‌کش، ستایش جاویدپور</span>
          <span class="lang-en">Dr. H. Ghaffari • S. Zahmatkesh, S. Javidpour</span>
        </div>
      </div>
      <div class="mm-col mm-col-left">
        ${leftBranches.map((b, i) => buildBranchHTML(b, mid + i, 'left')).join('')}
      </div>
    `;

    $$('.mm-branch-head', board).forEach(btn => {
      btn.addEventListener('click', () => {
        const card = btn.closest('.mm-branch');
        const collapsed = card.classList.toggle('is-collapsed');
        btn.setAttribute('aria-expanded', String(!collapsed));
        const tog = $('.mm-branch-toggle', btn);
        if (tog) tog.textContent = collapsed ? '+' : '−';
        requestAnimationFrame(drawConnectors);
      });
    });

    requestAnimationFrame(() => {
      drawConnectors();
      fitToViewport();
    });
  }

  function drawConnectors() {
    const svg = $('#mmConnectors');
    const stage = $('#mmStage');
    const hub = $('#mmCenterHub');
    const board = $('#mmBoard');
    if (!svg || !stage || !hub || !board) return;

    const w = board.offsetWidth;
    const h = board.offsetHeight;
    svg.setAttribute('width', w);
    svg.setAttribute('height', h);
    svg.setAttribute('viewBox', `0 0 ${w} ${h}`);

    const stageRect = board.getBoundingClientRect();
    const scaleX = w / (stageRect.width || w);
    const scaleY = h / (stageRect.height || h);

    const hubRect = hub.getBoundingClientRect();
    const hubLeft = (hubRect.left - stageRect.left) * scaleX;
    const hubRight = (hubRect.right - stageRect.left) * scaleX;
    const hubCy = ((hubRect.top + hubRect.bottom) / 2 - stageRect.top) * scaleY;

    const paths = [];
    $$('.mm-branch', board).forEach(card => {
      const r = card.getBoundingClientRect();
      const color = card.style.getPropertyValue('--branch-color') || '#2f6b46';
      const cardCy = ((r.top + r.bottom) / 2 - stageRect.top) * scaleY;
      const cardLeft = (r.left - stageRect.left) * scaleX;
      const cardRight = (r.right - stageRect.left) * scaleX;

      let x1, x2;
      if (cardRight <= hubLeft + 10) {
        x1 = hubLeft;
        x2 = cardRight;
      } else {
        x1 = hubRight;
        x2 = cardLeft;
      }
      const dx = (x2 - x1) * 0.52;
      paths.push(
        `<path d="M ${x1.toFixed(1)} ${hubCy.toFixed(1)} C ${(x1 + dx).toFixed(1)} ${hubCy.toFixed(1)}, ${(x2 - dx).toFixed(1)} ${cardCy.toFixed(1)}, ${x2.toFixed(1)} ${cardCy.toFixed(1)}" fill="none" stroke="${color}" stroke-width="3.2" stroke-opacity="0.72" stroke-linecap="round"/>`
      );
      paths.push(
        `<circle cx="${x2.toFixed(1)}" cy="${cardCy.toFixed(1)}" r="4.5" fill="${color}"/>`
      );
    });

    svg.innerHTML = paths.join('');
  }

  function applyTransform() {
    const stage = $('#mmStage');
    if (!stage) return;
    stage.style.transform = `translate(${state.tx}px, ${state.ty}px) scale(${state.scale})`;
    const lbl = $('#mmZoomLabel');
    if (lbl) lbl.textContent = Math.round(state.scale * 100) + '%';
  }

  function fitToViewport() {
    const vp = $('#mmViewport');
    const board = $('#mmBoard');
    if (!vp || !board) return;
    const vw = vp.clientWidth;
    const vh = vp.clientHeight;
    const bw = board.offsetWidth || 1280;
    const bh = board.offsetHeight || 720;
    const pad = 28;
    const s = Math.min((vw - pad * 2) / bw, (vh - pad * 2) / bh, 1.05);
    state.scale = Math.max(0.35, Math.min(1.6, s));
    state.tx = (vw - bw * state.scale) / 2;
    state.ty = (vh - bh * state.scale) / 2 + 12;
    applyTransform();
  }

  function setZoom(nextScale, cx, cy) {
    const vp = $('#mmViewport');
    const clamped = Math.max(0.3, Math.min(2.2, nextScale));
    if (vp && cx != null && cy != null) {
      const r = vp.getBoundingClientRect();
      const px = cx - r.left;
      const py = cy - r.top;
      const ratio = clamped / state.scale;
      state.tx = px - (px - state.tx) * ratio;
      state.ty = py - (py - state.ty) * ratio;
    }
    state.scale = clamped;
    applyTransform();
  }

  function triggerDownload(url, filename) {
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
  }

  async function exportMindmap(format) {
    const m = maps[state.modId];
    if (!m) return;
    const fileKey = m.fileKey || state.modId;
    const ext = format === 'docx' ? 'docx' : (format === 'pdf' ? 'pdf' : 'png');
    const filename = `${fileKey}_mindmap.${ext}`;
    const staticPath = `exports/mindmaps/${fileKey}/${filename}`;

    showToast(state.langMode === 'en' ? `Preparing ${ext.toUpperCase()} download…` : `در حال آماده‌سازی فایل ${ext.toUpperCase()}…`);

    // 1. If running on Python server (http/https), try live API first
    if (window.location.protocol === 'http:' || window.location.protocol === 'https:') {
      try {
        const apiUrl = `/api/mindmap/${encodeURIComponent(state.modId)}?format=${ext}&lang=${encodeURIComponent(state.langMode)}`;
        const resp = await fetch(apiUrl, { method: 'GET' });
        if (resp.ok) {
          const blob = await resp.blob();
          const blobUrl = URL.createObjectURL(blob);
          triggerDownload(blobUrl, filename);
          setTimeout(() => URL.revokeObjectURL(blobUrl), 15000);
          showToast(state.langMode === 'en' ? `${ext.toUpperCase()} downloaded ✓` : `فایل ${ext.toUpperCase()} با موفقیت دانلود شد ✓`);
          return;
        }
      } catch (e) {
        // Static hosting (GitHub Pages) — fall through cleanly to pre-built export
      }
    }

    // 2. Fallback to pre-built static A4 landscape export
    triggerDownload(staticPath, filename);
    showToast(state.langMode === 'en' ? `Downloading ${filename}…` : `دانلود فایل آمادهٔ ${filename} آغاز شد ✓`);
  }

  function bindEvents() {
    $$('[data-lang-switch]').forEach(b => b.addEventListener('click', () => applyLang(b.dataset.langSwitch)));
    $$('[data-theme-switch]').forEach(b => b.addEventListener('click', () => applyTheme(b.dataset.themeSwitch)));

    $('#mmSessionSelect').addEventListener('change', e => renderMindmap(e.target.value));
    $$('[data-export]').forEach(b => b.addEventListener('click', () => exportMindmap(b.dataset.export)));

    $('#mmZoomIn').addEventListener('click', () => setZoom(state.scale + 0.15));
    $('#mmZoomOut').addEventListener('click', () => setZoom(state.scale - 0.15));
    $('#mmFitBtn').addEventListener('click', fitToViewport);

    $('#mmExpandAll').addEventListener('click', () => {
      $$('.mm-branch').forEach(c => {
        c.classList.remove('is-collapsed');
        const t = $('.mm-branch-toggle', c);
        if (t) t.textContent = '−';
      });
      requestAnimationFrame(drawConnectors);
    });
    $('#mmCollapseAll').addEventListener('click', () => {
      $$('.mm-branch').forEach(c => {
        c.classList.add('is-collapsed');
        const t = $('.mm-branch-toggle', c);
        if (t) t.textContent = '+';
      });
      requestAnimationFrame(drawConnectors);
    });

    const vp = $('#mmViewport');
    vp.addEventListener('wheel', e => {
      e.preventDefault();
      const factor = Math.exp(-e.deltaY * 0.0014);
      setZoom(state.scale * factor, e.clientX, e.clientY);
    }, { passive: false });

    vp.addEventListener('pointerdown', e => {
      if (e.target.closest('button, a, select')) return;
      state.dragging = true;
      state.dragStartX = e.clientX;
      state.dragStartY = e.clientY;
      state.dragTx0 = state.tx;
      state.dragTy0 = state.ty;
      vp.classList.add('is-dragging');
      vp.setPointerCapture(e.pointerId);
    });
    vp.addEventListener('pointermove', e => {
      if (!state.dragging) return;
      state.tx = state.dragTx0 + (e.clientX - state.dragStartX);
      state.ty = state.dragTy0 + (e.clientY - state.dragStartY);
      applyTransform();
    });
    const endDrag = () => {
      state.dragging = false;
      vp.classList.remove('is-dragging');
    };
    vp.addEventListener('pointerup', endDrag);
    vp.addEventListener('pointercancel', endDrag);

    window.addEventListener('resize', () => {
      drawConnectors();
    });

    window.addEventListener('popstate', () => {
      renderMindmap(getModFromUrl(), { fromPopstate: true });
    });
  }

  function init() {
    state.modId = getModFromUrl();
    populateSelector();
    applyLang(state.langMode);
    applyTheme(state.themeMode);
    bindEvents();
    renderMindmap(state.modId, { fromPopstate: true });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
