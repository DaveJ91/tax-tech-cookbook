#!/usr/bin/env python3
"""
v7.0 Interactive Capabilities Module for The Tax Tech Cookbook Web Edition (80 Spreads)
Modular CSS, HTML, and JS injected cleanly by build_cookbook_m3_web.py:
  1. Interactive Visual Knowledge Graph ('Map' — 4th view mode in #viewSwitcher)
  2. Zero-Upload Live Irish VAT3 & Benford CSV Sandbox (S shortcut + Monday Desk + Cmd+K)
  3. Interactive 'Harvey & LLM Prompt Studio' (H shortcut + Monday Desk + Cmd+K)
  4. True Mobile & Tablet 'Pocket Field Guide' Reflow (< 768px, verified at 390x844 & 768x1024)
  5. 1-Click 'Export Curated Pack PDF' (Print Pack & Print Saved — Cover + selected spreads)
  6. Hands-Free 'Audio Executive Briefing' Mode (A shortcut + Listen button + Present HUD)

Locked to V02 Navy Hero Split + C05 Flat Tonal M3 Slab (6px radius, 0 borders, 0 shadows).
100% Ireland-native tax specificity (TCA 1997, VATCA 2010, SDCA 1999, ROS, DD/MM/YYYY).
"""

from __future__ import annotations

import re

# All 6 v7.0 feature styles + responsive Pocket Field Guide (<768px) + Print Pack CSS
V7_CSS = r"""
  /* ============================================================================
     v7.0 INTERACTIVE CAPABILITIES — KNOWLEDGE GRAPH, VAT3 SANDBOX, PROMPT STUDIO,
     POCKET FIELD GUIDE (<768px), PRINT PACK & AUDIO EXECUTIVE BRIEFING
     ============================================================================ */
  @media (max-width: 1160px) {
    .m3w-seg-btn { padding: 0 10px; font-size: 12px; }
  }

  /* 1. INTERACTIVE VISUAL KNOWLEDGE GRAPH ('Map' 4th View Mode) */
  .m3w-map-view {
    flex: 1 1 auto;
    min-height: 0;
    display: none;
    flex-direction: column;
    overflow: hidden;
    padding: 12px 18px 16px 18px;
    gap: 10px;
  }
  .m3w-map-view.active { display: flex; }
  .m3w-map-toolbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
    background: var(--m3-surface-lowest);
    border-radius: 6px;
    padding: 8px 12px;
  }
  .m3w-map-chips {
    display: flex;
    align-items: center;
    gap: 5px;
    flex-wrap: wrap;
  }
  .m3w-map-chip {
    border: none;
    border-radius: 4px;
    padding: 5px 10px;
    background: var(--m3-surface-container-low);
    color: var(--m3-on-surface);
    font-family: var(--m3-font-display);
    font-size: 11.8px;
    font-weight: 500;
    cursor: pointer;
    transition: background 140ms ease, color 140ms ease;
  }
  .m3w-map-chip:hover { background: var(--m3-surface-container-high); }
  .m3w-map-chip.active { background: #0f172a; color: #34d5d0; font-weight: 600; }
  .m3w-map-legend {
    font-family: var(--m3-font-mono);
    font-size: 11px;
    color: var(--m3-on-surface-variant);
    display: flex;
    align-items: center;
    gap: 10px;
  }
  .m3w-map-canvas-wrap {
    flex: 1 1 auto;
    min-height: 0;
    background: var(--m3-surface-lowest);
    border-radius: 6px;
    position: relative;
    overflow: auto;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 8px;
  }
  .m3w-map-svg {
    width: 100%;
    height: 100%;
    max-width: 1200px;
    max-height: 690px;
    display: block;
    font-family: var(--m3-font-display);
  }
  .m3w-map-edge {
    fill: none;
    stroke: rgba(21, 94, 117, 0.16);
    stroke-width: 1.15;
    transition: opacity 150ms ease, stroke 150ms ease, stroke-width 150ms ease;
  }
  body[data-theme="dark"] .m3w-map-edge { stroke: rgba(52, 213, 208, 0.22); }
  .m3w-map-edge.edge-hi {
    stroke: #34d5d0 !important;
    stroke-width: 2.2 !important;
    opacity: 1 !important;
  }
  .m3w-map-edge.edge-dim { opacity: 0.04 !important; }
  .m3w-map-node {
    cursor: pointer;
    transition: opacity 150ms ease;
  }
  .m3w-map-node.node-dim { opacity: 0.16 !important; }
  .m3w-map-node rect { transition: transform 140ms ease, fill 140ms ease; }
  .m3w-map-node:hover rect { stroke: #34d5d0; stroke-width: 2; }
  .m3w-map-tooltip {
    position: fixed;
    z-index: 160;
    width: 256px;
    box-sizing: border-box;
    background: #0f172a;
    color: #f8fafc;
    border: none;
    border-radius: 6px;
    padding: 9px 11px;
    pointer-events: none;
    opacity: 0;
    transform: translateY(4px);
    transition: opacity 130ms ease, transform 150ms var(--m3-effects-fast);
  }
  .m3w-map-tooltip.open { opacity: 1; transform: translateY(0); }

  /* 2. ZERO-UPLOAD IRISH VAT3 & BENFORD CSV SANDBOX (S) */
  .m3w-sandbox-modal {
    max-width: 860px !important;
    max-height: 90vh;
    overflow-y: auto;
    border-radius: 6px !important;
    box-shadow: none !important;
    padding: 18px 20px !important;
  }
  .m3w-sb-drop {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
    background: #eef3f8;
    border-radius: 6px;
    padding: 10px 12px;
    margin-bottom: 12px;
  }
  body[data-theme="dark"] .m3w-sb-drop { background: #19243d; }
  .m3w-sb-drop.dragover { background: #d2f4f2; }
  .m3w-sb-kpis {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 8px;
    margin-bottom: 12px;
  }
  .m3w-sb-kpi {
    border-radius: 6px;
    padding: 9px 11px;
    font-variant-numeric: tabular-nums;
  }
  .m3w-sb-kpi-lbl { font-family: var(--m3-font-display); font-size: 11px; font-weight: 500; opacity: 0.85; }
  .m3w-sb-kpi-val { font-family: var(--m3-font-display); font-size: 20px; font-weight: 700; margin-top: 2px; }
  .m3w-sb-grid {
    display: grid;
    grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
    gap: 10px;
    margin-bottom: 12px;
  }
  .m3w-sb-panel {
    background: var(--m3-surface-container-low);
    border-radius: 6px;
    padding: 10px 12px;
    min-width: 0;
  }
  .m3w-sb-table-wrap {
    max-height: 176px;
    overflow-y: auto;
    margin-top: 6px;
  }
  .m3w-sb-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 11px;
    font-family: var(--m3-font-body);
  }
  .m3w-sb-table th {
    text-align: left;
    font-family: var(--m3-font-display);
    font-weight: 600;
    font-size: 10.5px;
    color: var(--m3-on-surface-variant);
    padding: 4px 5px;
    border-bottom: 1px solid rgba(15, 23, 42, 0.12);
    position: sticky;
    top: 0;
    background: var(--m3-surface-container-low);
  }
  .m3w-sb-table td {
    padding: 4.5px 5px;
    border-bottom: 1px solid rgba(15, 23, 42, 0.06);
    vertical-align: top;
  }
  .m3w-sb-flag {
    display: inline-block;
    padding: 1px 6px;
    border-radius: 4px;
    font-family: var(--m3-font-mono);
    font-size: 9.8px;
    font-weight: 600;
    white-space: nowrap;
  }
  .m3w-sb-flag.s60 { background: #fcebf3; color: #9d1c58; }
  .m3w-sb-flag.date { background: #e2f4f3; color: #155e75; }
  .m3w-sb-flag.vat { background: #0f172a; color: #ff7eb6; }

  /* 3. HARVEY & LLM PROMPT STUDIO (H) */
  .m3w-prompt-modal {
    max-width: 740px !important;
    max-height: 90vh;
    overflow-y: auto;
    border-radius: 6px !important;
    box-shadow: none !important;
    padding: 18px 20px !important;
  }
  .m3w-ps-presets {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 6px;
    margin-bottom: 11px;
  }
  .m3w-ps-preset {
    border: none;
    border-radius: 6px;
    padding: 7px 9px;
    background: var(--m3-surface-container-low);
    color: var(--m3-on-surface);
    font-family: var(--m3-font-display);
    font-size: 11.5px;
    font-weight: 500;
    text-align: left;
    cursor: pointer;
    transition: background 120ms ease, color 120ms ease;
  }
  .m3w-ps-preset:hover { background: var(--m3-surface-container-high); }
  .m3w-ps-preset.active { background: #0f172a; color: #34d5d0; font-weight: 600; }
  .m3w-ps-switches {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-bottom: 11px;
  }
  .m3w-ps-sw {
    border: none;
    border-radius: 4px;
    padding: 5px 9px;
    background: var(--m3-surface-container-low);
    color: var(--m3-on-surface-variant);
    font-family: var(--m3-font-display);
    font-size: 11.2px;
    font-weight: 500;
    cursor: pointer;
    display: inline-flex;
    align-items: center;
    gap: 5px;
  }
  .m3w-ps-sw.on { background: #e2f4f3; color: #0b3948; font-weight: 600; }
  body[data-theme="dark"] .m3w-ps-sw.on { background: #155e75; color: #d2f4f2; }
  .m3w-ps-out {
    background: #0f172a;
    color: #e2e8f0;
    border-radius: 6px;
    padding: 12px 14px;
    font-family: var(--m3-font-mono);
    font-size: 11.3px;
    line-height: 1.5;
    white-space: pre-wrap;
    max-height: 220px;
    overflow-y: auto;
    margin-bottom: 12px;
  }

  /* 5. PRINT PACK CSS (@media print) */
  @media print {
    body.printing-pack #m3w-print-root .page:not(.print-pack-include) {
      display: none !important;
    }
    .m3w-map-view, .m3w-audio-bar, .m3w-map-tooltip, .m3w-pack-bar {
      display: none !important;
    }
  }

  /* 6. HANDS-FREE AUDIO EXECUTIVE BRIEFING PILL (A) */
  .m3w-audio-bar {
    position: fixed;
    left: 50%;
    bottom: 66px;
    transform: translateX(-50%) translateY(14px);
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 7px 12px;
    border-radius: 6px;
    background: #0f172a;
    color: #f8fafc;
    border: none;
    z-index: 145;
    opacity: 0;
    visibility: hidden;
    pointer-events: none;
    transition: opacity 180ms var(--m3-effects-fast), transform 240ms var(--m3-spring-fast), visibility 180ms ease;
    max-width: calc(100vw - 24px);
  }
  .m3w-audio-bar.open {
    opacity: 1;
    visibility: visible;
    pointer-events: auto;
    transform: translateX(-50%) translateY(0);
  }
  body.present-mode .m3w-audio-bar { bottom: 72px; }
  .m3w-eq-bars {
    display: inline-flex;
    align-items: flex-end;
    gap: 2px;
    height: 14px;
    width: 14px;
  }
  .m3w-eq-bars span {
    width: 3px;
    height: 4px;
    border-radius: 1px;
    background: #34d5d0;
  }
  @keyframes m3EqPulse {
    0%, 100% { height: 4px; }
    50% { height: 14px; }
  }
  .m3w-audio-bar.speaking .m3w-eq-bars span:nth-child(1) { animation: m3EqPulse 0.65s ease-in-out infinite; }
  .m3w-audio-bar.speaking .m3w-eq-bars span:nth-child(2) { animation: m3EqPulse 0.52s ease-in-out 0.14s infinite; }
  .m3w-audio-bar.speaking .m3w-eq-bars span:nth-child(3) { animation: m3EqPulse 0.74s ease-in-out 0.28s infinite; }
  body.m3-motion-paused .m3w-audio-bar.speaking .m3w-eq-bars span { animation: none !important; height: 9px; }
  .m3w-audio-lbl {
    font-family: var(--m3-font-display);
    font-size: 12px;
    font-weight: 500;
    color: #e2e8f0;
    max-width: 185px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .m3w-audio-btn {
    border: none;
    border-radius: 4px;
    padding: 4px 8px;
    background: rgba(255, 255, 255, 0.12);
    color: #f8fafc;
    font-family: var(--m3-font-display);
    font-size: 11.5px;
    font-weight: 600;
    display: inline-flex;
    align-items: center;
    gap: 4px;
    cursor: pointer;
    white-space: nowrap;
  }
  .m3w-audio-btn:hover { background: rgba(255, 255, 255, 0.22); }
  .m3w-audio-btn.active { background: #155e75; color: #34d5d0; }

  /* Compact mobile tools button (hidden on desktop >=768px) */
  .m3w-mob-tools-btn { display: none; }
  .m3w-mob-nav-btn { display: none; }

  /* 4. TRUE MOBILE & TABLET 'POCKET FIELD GUIDE' MODE (< 768px) */
  @media (max-width: 767px) {
    .m3w-topbar {
      height: 54px;
      flex: 0 0 54px;
      gap: 6px;
      padding: 0 8px;
    }
    .m3w-brand { padding: 2px; gap: 0; }
    .m3w-brand-text, .m3w-segmented, .m3w-pdf-btn, #btnMotion, #btnTheme, #btnPresent, #btnFullscreen, #btnHelp, .m3w-rail, .m3w-fab {
      display: none !important;
    }
    .m3w-mob-tools-btn {
      display: inline-flex !important;
      height: 34px;
      padding: 0 10px;
      border-radius: 6px;
      border: none;
      background: #0f172a;
      color: #34d5d0;
      font-family: var(--m3-font-display);
      font-size: 12px;
      font-weight: 600;
      align-items: center;
      gap: 4px;
      cursor: pointer;
      flex-shrink: 0;
    }
    .m3w-search-wrap {
      flex: 1 1 auto;
      min-width: 0;
      max-width: none;
    }
    .m3w-search {
      height: 36px;
      padding: 0 36px 0 34px;
      font-size: 13px;
    }
    .m3w-search-icon { left: 10px; font-size: 18px; }
    #btnCmdHint { display: none; }

    /* Slide-over mobile Drawer */
    .m3w-body.rail-mode .m3w-drawer {
      width: 292px !important;
      flex-basis: 292px !important;
      opacity: 1 !important;
      pointer-events: auto !important;
      transform: translateX(-100%);
    }
    .m3w-drawer {
      position: fixed !important;
      top: 54px !important;
      bottom: 0 !important;
      left: 0 !important;
      width: min(86vw, 310px) !important;
      z-index: 80 !important;
      transform: translateX(-100%);
      transition: transform 240ms var(--m3-effects-default) !important;
      box-shadow: 0 12px 32px rgba(15, 23, 42, 0.35);
    }
    .m3w-body.mob-drawer-open .m3w-drawer {
      transform: translateX(0) !important;
      opacity: 1 !important;
      pointer-events: auto !important;
    }

    /* Pocket vertical reflow for active spread (zero horizontal overflow!) */
    .m3w-stage-area {
      padding: 10px 10px 16px 10px !important;
      overflow-y: auto !important;
      overflow-x: hidden !important;
      align-items: flex-start !important;
      justify-content: flex-start !important;
      perspective: none !important;
      display: block !important;
    }
    .m3w-stage-card {
      width: 100% !important;
      height: auto !important;
      border-radius: 6px !important;
      box-shadow: none !important;
      overflow: visible !important;
    }
    .m3w-scale-box {
      width: 100% !important;
      height: auto !important;
      transform: none !important;
    }
    .m3w-stage-card .page {
      width: 100% !important;
      height: auto !important;
      min-height: 0 !important;
      padding: 14px 12px 16px 12px !important;
      overflow: visible !important;
      display: flex !important;
      flex-direction: column !important;
      gap: 10px !important;
    }
    .m3w-stage-card .page.m3-cover {
      display: flex !important;
      flex-direction: column !important;
      grid-template-columns: 1fr !important;
      padding: 0 !important;
    }
    .m3w-stage-card .page.m3-cover > div {
      padding: 20px 16px !important;
      gap: 14px !important;
    }
    .m3w-stage-card .page.m3-cover div[style*="font-size:56px"] {
      font-size: 36px !important;
      line-height: 1.05 !important;
    }
    .m3w-stage-card .page.ed-fullbleed-split .m3-fb-band {
      margin: -14px -12px 6px -12px !important;
      padding: 12px !important;
    }
    .m3w-stage-card .page .top-bar {
      flex-wrap: wrap !important;
      gap: 4px !important;
      height: auto !important;
      font-size: 10px !important;
    }
    .m3w-stage-card .page .hero {
      display: flex !important;
      flex-direction: column !important;
      gap: 6px !important;
    }
    .m3w-stage-card .page h1 {
      font-size: 18px !important;
      line-height: 1.2 !important;
    }
    .m3w-stage-card .page .deck {
      font-size: 11.5px !important;
      line-height: 1.45 !important;
    }
    .m3w-stage-card .page div[style*="grid-template-columns"],
    .m3w-stage-card .page .split,
    .m3w-stage-card .page .bottom,
    .m3w-stage-card .page .grid-2,
    .m3w-stage-card .page .grid-3,
    .m3w-stage-card .page .grid-4,
    .m3w-stage-card .page .cards-3,
    .m3w-stage-card .page .cards-4 {
      grid-template-columns: 1fr !important;
      grid-template-rows: auto !important;
      gap: 8px !important;
    }
    .m3w-stage-card .page .m3-bento {
      padding: 11px 12px !important;
      height: auto !important;
      overflow: visible !important;
    }
    .m3w-stage-card .page svg {
      max-width: 100% !important;
      height: auto !important;
    }
    .m3w-stage-card .page pre,
    .m3w-stage-card .page code {
      white-space: pre-wrap !important;
      word-break: break-word !important;
    }
    .m3w-stage-card .page .m3-x6-chips,
    .m3w-stage-card .page .m3-cs-chips,
    .m3w-stage-card .page .m3-ag-chips {
      position: static !important;
      max-width: 100% !important;
      flex-wrap: wrap !important;
      margin-bottom: 6px !important;
    }

    /* Thumb-friendly Pocket Bottom Bar */
    .m3w-bottom-bar { padding: 5px 10px 7px 10px; gap: 5px; }
    .m3w-crumb-title, .m3w-crumb-sec, #btnStar, #btnPrintOne, #btnPrintAll { display: none !important; }
    .m3w-bottom-row { justify-content: space-between; gap: 6px; }
    .m3w-crumb { flex: 0 0 auto; }
    .m3w-bottom-controls { flex: 1 1 auto; justify-content: flex-end; gap: 5px; }
    .m3w-mob-nav-btn {
      display: inline-flex !important;
      height: 34px;
      padding: 0 10px;
      border-radius: 6px;
      border: none;
      background: var(--m3-surface-container);
      color: var(--m3-on-surface);
      font-family: var(--m3-font-display);
      font-size: 12px;
      font-weight: 600;
      align-items: center;
      gap: 2px;
      cursor: pointer;
    }
    .m3w-mob-nav-btn:disabled { opacity: 0.35; }
    .m3w-counter-btn { height: 34px; padding: 0 9px; min-width: 62px; font-size: 11.5px; }
    .m3w-sb-kpis { grid-template-columns: repeat(2, 1fr); }
    .m3w-sb-grid { grid-template-columns: 1fr; }
    .m3w-ps-presets { grid-template-columns: repeat(2, 1fr); }
    .m3w-diag-stack { grid-template-columns: 1fr !important; }
    .m3w-pack-bar { flex-wrap: wrap; padding: 6px 10px; gap: 6px; }
    .m3w-audio-lbl { max-width: 110px; }
  }
"""

# HTML modals & views injected by build_cookbook_m3_web.py
V7_MAP_VIEW_HTML = r"""
      <!-- v7.0 INTERACTIVE VISUAL KNOWLEDGE GRAPH ('Map' 4th View Mode) -->
      <section class="m3w-map-view" id="mapView" aria-label="Interactive Knowledge Graph">
        <div class="m3w-map-toolbar">
          <div class="m3w-map-chips" id="mapFocusChips" role="group" aria-label="Focus knowledge cluster">
            <button type="button" class="m3w-map-chip active" data-map-focus="all">All 86</button>
            <button type="button" class="m3w-map-chip" data-map-focus="vat3">VAT3</button>
            <button type="button" class="m3w-map-chip" data-map-focus="ct1">CT1</button>
            <button type="button" class="m3w-map-chip" data-map-focus="form11">Form 11</button>
            <button type="button" class="m3w-map-chip" data-map-focus="ma">M&amp;A &amp; Level 2</button>
            <button type="button" class="m3w-map-chip" data-map-focus="aipy">AI &amp; Python</button>
          </div>
          <div class="m3w-map-legend">
            <span id="mapEdgeCount">86 nodes · 11 chapters</span>
            <span>· Hover node to trace · Click to open</span>
          </div>
        </div>
        <div class="m3w-map-canvas-wrap">
          <svg id="mapSvg" class="m3w-map-svg" viewBox="0 0 1180 660" xmlns="http://www.w3.org/2000/svg"></svg>
        </div>
      </section>
"""

V7_OVERLAYS_HTML = r"""
<!-- v7.0 KNOWLEDGE GRAPH TOOLTIP -->
<div class="m3w-map-tooltip" id="mapTooltip" aria-hidden="true">
  <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;margin-bottom:4px;font-family:var(--m3-font-mono);font-size:10.5px;">
    <span id="mtCode" style="background:#155e75;color:#d2f4f2;padding:1px 6px;border-radius:4px;font-weight:600;">01</span>
    <span id="mtLinks" style="color:#34d5d0;font-weight:600;">4 links</span>
  </div>
  <div id="mtTitle" style="font-family:var(--m3-font-display);font-size:12.5px;font-weight:600;color:#ffffff;line-height:1.25;">Spread Title</div>
  <div id="mtSec" style="font-size:10.5px;color:#94a3b8;margin-top:3px;">Chapter</div>
</div>

<!-- v7.0 HANDS-FREE AUDIO EXECUTIVE BRIEFING PILL (A) -->
<div class="m3w-audio-bar" id="audioBar" role="region" aria-label="Audio executive briefing">
  <span class="m3w-eq-bars" aria-hidden="true"><span></span><span></span><span></span></span>
  <span class="m3w-audio-lbl" id="audioLbl">Ready to brief</span>
  <button type="button" class="m3w-audio-btn active" id="btnAudioPlay" title="Play / Pause"><span class="material-symbols-rounded ms-16" id="audioPlayIcon">play_arrow</span><span id="audioPlayTxt">Play</span></button>
  <button type="button" class="m3w-audio-btn" id="btnAudioSpeed" title="Cycle narration speed">1.0×</button>
  <button type="button" class="m3w-audio-btn" id="btnAudioAuto" title="Auto-advance to next spread">Auto-Next</button>
  <button type="button" class="m3w-audio-btn" id="btnAudioClose" title="Close Audio Briefing"><span class="material-symbols-rounded ms-16">close</span></button>
</div>

<!-- v7.0 ZERO-UPLOAD LIVE IRISH VAT3 & BENFORD CSV SANDBOX (S) -->
<div class="m3w-modal-backdrop" id="sandboxModal" role="dialog" aria-modal="true" aria-label="Irish VAT3 and Benford CSV Sandbox">
  <div class="m3w-modal m3w-sandbox-modal">
    <div class="m3w-modal-head" style="justify-content:space-between;">
      <div style="display:flex;align-items:center;gap:9px;">
        <span class="material-symbols-rounded" style="color:#155e75;">table_chart</span>
        <h3>Zero-Upload Irish VAT3 &amp; Benford CSV Sandbox</h3>
      </div>
      <span style="font-family:var(--m3-font-mono);font-size:10.5px;background:#e2f4f3;color:#0b3948;padding:2px 8px;border-radius:4px;font-weight:600;">0 bytes leave browser</span>
    </div>
    <p style="margin-bottom:10px;">Drop any scrubbed CSV (`Date,Type,Vendor,IE_VAT,Category,Net_EUR,VAT_Rate,VAT_EUR`) or load the 42-row Irish VAT3 ledger to compute ROS boxes, isolate VATCA 2010 s.60 blocks, catch DD/MM flips, and run a Benford first-digit check.</p>

    <div class="m3w-sb-drop" id="sbDropZone">
      <div style="display:flex;align-items:center;gap:8px;min-width:0;">
        <span class="material-symbols-rounded" style="color:#155e75;">upload_file</span>
        <span id="sbFileMeta" style="font-size:12.5px;font-weight:500;">Sample Irish VAT3 Ledger (42 rows loaded)</span>
      </div>
      <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
        <label class="m3w-tonal-btn" style="height:30px;padding:0 10px;font-size:11.5px;background:#ffffff;color:#0f172a;border-radius:4px;">
          Upload .csv<input type="file" id="sbFileInput" accept=".csv,text/csv" style="display:none;" />
        </label>
        <button type="button" class="m3w-tonal-btn" id="btnSbLoadSample" style="height:30px;padding:0 10px;font-size:11.5px;background:#0f172a;color:#34d5d0;border-radius:4px;">Load Sample Irish VAT3 Ledger (42 rows)</button>
      </div>
    </div>

    <div class="m3w-sb-kpis">
      <div class="m3w-sb-kpi" style="background:#0f172a;color:#ffffff;">
        <div class="m3w-sb-kpi-lbl" style="color:#94a3b8;">T1 · Sales VAT</div>
        <div class="m3w-sb-kpi-val" id="sbT1" style="color:#34d5d0;">€0.00</div>
      </div>
      <div class="m3w-sb-kpi" style="background:#e2f4f3;color:#0f172a;">
        <div class="m3w-sb-kpi-lbl" style="color:#155e75;">T2 · Deductible Input</div>
        <div class="m3w-sb-kpi-val" id="sbT2">€0.00</div>
      </div>
      <div class="m3w-sb-kpi" style="background:#fcebf3;color:#0f172a;">
        <div class="m3w-sb-kpi-lbl" style="color:#9d1c58;">VATCA s.60 Blocked</div>
        <div class="m3w-sb-kpi-val" id="sbS60" style="color:#b82568;">€0.00</div>
      </div>
      <div class="m3w-sb-kpi" style="background:#eef3f8;color:#0f172a;">
        <div class="m3w-sb-kpi-lbl" style="color:#475569;">T3 · Net Payable (T1−T2)</div>
        <div class="m3w-sb-kpi-val" id="sbT3">€0.00</div>
      </div>
    </div>

    <div class="m3w-sb-grid">
      <div class="m3w-sb-panel">
        <div style="display:flex;justify-content:space-between;align-items:baseline;">
          <strong style="font-family:var(--m3-font-display);font-size:12px;">Exception Queue (HITL)</strong>
          <span id="sbExcCount" style="font-family:var(--m3-font-mono);font-size:10.5px;color:#b82568;font-weight:600;">0 flags</span>
        </div>
        <div class="m3w-sb-table-wrap">
          <table class="m3w-sb-table">
            <thead><tr><th>Row</th><th>Date</th><th>Vendor</th><th>VAT €</th><th>Flag</th></tr></thead>
            <tbody id="sbExcBody"></tbody>
          </table>
        </div>
      </div>
      <div class="m3w-sb-panel">
        <div style="display:flex;justify-content:space-between;align-items:baseline;">
          <strong style="font-family:var(--m3-font-display);font-size:12px;">Benford's Law First-Digit Check</strong>
          <span id="sbBenfordNote" style="font-family:var(--m3-font-mono);font-size:10px;color:#155e75;font-weight:600;">Actual vs. log10(1+1/d)</span>
        </div>
        <svg id="sbBenfordSvg" viewBox="0 0 320 172" style="width:100%;height:172px;display:block;margin-top:6px;font-family:var(--m3-font-mono);"></svg>
      </div>
    </div>

    <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
      <div style="display:flex;gap:6px;flex-wrap:wrap;">
        <button type="button" class="m3w-tonal-btn" id="btnSbDownload" style="background:#155e75;color:#ffffff;border-radius:4px;">
          <span class="material-symbols-rounded ms-18">download</span>Download Tie-Out CSV
        </button>
        <button type="button" class="m3w-tonal-btn" id="btnSbCopyStamp" style="background:#0f172a;color:#34d5d0;border-radius:4px;">
          <span class="material-symbols-rounded ms-18">content_copy</span>Copy 6-Box Workpaper Stamp
        </button>
      </div>
      <button type="button" class="m3w-tonal-btn filled" id="btnCloseSandbox">Close</button>
    </div>
  </div>
</div>

<!-- v7.0 INTERACTIVE HARVEY & LLM PROMPT STUDIO (H) -->
<div class="m3w-modal-backdrop" id="promptModal" role="dialog" aria-modal="true" aria-label="Harvey and LLM Prompt Studio">
  <div class="m3w-modal m3w-prompt-modal">
    <div class="m3w-modal-head" style="justify-content:space-between;">
      <div style="display:flex;align-items:center;gap:9px;">
        <span class="material-symbols-rounded" style="color:#155e75;">auto_fix_high</span>
        <h3>Harvey &amp; LLM Prompt Studio</h3>
      </div>
      <span id="psTokenCount" style="font-family:var(--m3-font-mono);font-size:11px;background:#e2f4f3;color:#0b3948;padding:2px 8px;border-radius:4px;font-weight:600;font-variant-numeric:tabular-nums;">~0 tokens</span>
    </div>
    <p style="margin-bottom:10px;">Pick an Irish tax task preset and toggle the five deterministic guardrails to assemble a copy-ready, zero-drift Harvey or Enterprise AI prompt.</p>

    <div class="m3w-diag-lbl">1 · Irish tax task preset</div>
    <div class="m3w-ps-presets" id="psPresets">
      <button type="button" class="m3w-ps-preset active" data-ps="deed">Tax Deed Redline Matrix (s.959AA / SDCA s.79)</button>
      <button type="button" class="m3w-ps-preset" data-ps="level2">Revenue Level 2 Chronology (21/28d)</button>
      <button type="button" class="m3w-ps-preset" data-ps="s60">VATCA s.60 Hospitality Triage</button>
      <button type="button" class="m3w-ps-preset" data-ps="reorg">s.615 / s.626B Step-Plan Check</button>
      <button type="button" class="m3w-ps-preset" data-ps="pysandbox">Harvey Sandbox Python Script</button>
      <button type="button" class="m3w-ps-preset" data-ps="form11">Form 11 Client Query</button>
    </div>

    <div class="m3w-diag-lbl">2 · Deterministic guardrail switches</div>
    <div class="m3w-ps-switches" id="psSwitches">
      <button type="button" class="m3w-ps-sw on" data-sw="statute">✓ Lock Irish Statute (TCA 1997 / VATCA 2010)</button>
      <button type="button" class="m3w-ps-sw on" data-sw="quote">✓ Pin Verbatim Quote + Page</button>
      <button type="button" class="m3w-ps-sw on" data-sw="nomath">✓ 0% LLM Math Wall</button>
      <button type="button" class="m3w-ps-sw on" data-sw="matrix">✓ 5-Col Matrix Output</button>
      <button type="button" class="m3w-ps-sw on" data-sw="airlock">✓ Airlock Token Mode ({{CLIENT_01}})</button>
    </div>

    <div class="m3w-ps-out" id="psOutput"></div>

    <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
      <button type="button" class="m3w-tonal-btn" id="btnPsCopy" style="background:#0f172a;color:#34d5d0;border-radius:4px;">
        <span class="material-symbols-rounded ms-18">content_copy</span>Copy for Harvey / LLM
      </button>
      <button type="button" class="m3w-tonal-btn filled" id="btnClosePrompt">Close</button>
    </div>
  </div>
</div>
"""


def extract_knowledge_edges(meta_list: list[dict]) -> list[list[int]]:
    """Parse real cross-references ('Pairs:', 'p. XX', and spread codes) across all 80 spreads."""
    code_to_num: dict[str, int] = {}
    for m in meta_list:
        code_to_num[m["code"].upper()] = m["num"]
        if m["code"] == "R1·2":
            code_to_num["R1"] = m["num"]
            code_to_num["R1-2"] = m["num"]
        if m["code"] == "R3·4":
            code_to_num["R3"] = m["num"]
            code_to_num["R3-4"] = m["num"]

    edges: set[tuple[int, int]] = set()
    # Explicit pattern / code reference extractor
    code_pat = re.compile(
        r"\b(M[1-4]|B[1-3]|F[12]|T[1-3]|R[13]|C1|D1|A[1-3]|U[12]|S[1-5]|X(?:10|[1-9])|Y[1-4]|Z[1-6]|L[1-3]|PY|FT|DS|DO|CS|AG|GY|VL|RC|AN|GR|WR|RP|SC|CG|EX)\b"
    )
    pair_num_pat = re.compile(r"pairs\s*[:·]\s*([0-9a-zA-Z·\s+\-]+)")

    for m in meta_list:
        src = m["num"]
        txt = m["searchText"]
        # 1. Explicit spread codes in text (up to 4 strongest per spread to keep graph clean)
        found_targets: list[int] = []
        for match in code_pat.finditer(txt.upper()):
            tok = match.group(1)
            dst = code_to_num.get(tok)
            if dst and dst != src and dst not in found_targets:
                found_targets.append(dst)
                if len(found_targets) >= 4:
                    break
        # 2. Numeric pattern refs inside "Pairs:" (e.g. Pairs: 05 + 13)
        for pm in pair_num_pat.finditer(txt):
            for num_tok in re.findall(r"\b(0[1-9]|1[0-7])\b", pm.group(1)):
                dst = code_to_num.get(num_tok)
                if dst and dst != src and dst not in found_targets:
                    found_targets.append(dst)
        for dst in found_targets[:5]:
            a, b = (src, dst) if src < dst else (dst, src)
            edges.add((a, b))

    # Add clean spine connections between key hub spreads & chapter anchors
    hub_links = [
        (1, 3), (1, 68), (1, 75), (1, 76), (1, 79), (1, 80),
        (3, 4), (3, 78), (5, 11), (5, 32), (5, 78),
        (6, 14), (6, 15), (12, 71), (12, 76), (12, 80),
        (51, 71), (51, 76), (52, 68), (52, 70),
        (68, 72), (72, 73), (73, 74), (74, 75),
        (76, 77), (77, 79), (78, 79), (79, 80),
        (1, 81), (1, 82), (1, 85), (15, 81), (52, 82), (70, 82),
        (4, 83), (46, 83), (11, 84), (71, 85), (79, 86),
        (81, 82), (82, 83), (83, 84), (84, 85), (85, 86),
    ]
    for a, b in hub_links:
        lo, hi = (a, b) if a < b else (b, a)
        edges.add((lo, hi))

    return [[a, b] for a, b in sorted(edges)]


# Pure JavaScript block (plain string — NOT an f-string, so single braces {} are used cleanly!)
V7_JS = r"""
  // ============================================================================
  // v7.0 INTERACTIVE CAPABILITIES ENGINE
  // ============================================================================

  // 1. INTERACTIVE VISUAL KNOWLEDGE GRAPH ('Map' 4th View Mode)
  const MAP_FOCUS_MAP = {
    vat3: new Set([3, 5, 11, 13, 17, 20, 32, 46, 54, 65, 72, 73, 78, 83, 84, 85]),
    ct1: new Set([4, 6, 14, 15, 20, 33, 36, 49, 71, 72, 73, 74, 79, 81, 83, 85]),
    form11: new Set([5, 16, 18, 21, 22, 32, 37, 42, 49, 74, 78, 84, 85]),
    ma: new Set([10, 15, 37, 52, 68, 69, 70, 72, 75, 78, 81, 82, 86]),
    aipy: new Set([3, 4, 12, 17, 24, 26, 39, 46, 47, 51, 71, 73, 74, 75, 76, 80, 83, 85, 86]),
  };
  let mapFocus = 'all';
  let mapAdj = new Map();
  PAGES.forEach(p => mapAdj.set(p.num, new Set()));
  KNOWLEDGE_EDGES.forEach(([a, b]) => {
    mapAdj.get(a)?.add(b);
    mapAdj.get(b)?.add(a);
  });

  function renderMapView() {
    const svg = $('mapSvg');
    if (!svg) return;
    const ns = 'http://www.w3.org/2000/svg';
    svg.innerHTML = '';

    // Deterministic 11-cluster layout (top row 5 clusters, bottom row 6 clusters — zero overlap!)
    const clusterCoords = [
      { x: 14,  y: 14,  w: 218, h: 298, fill: '#eef3f8', accent: '#0f172a' }, // Start (6)
      { x: 244, y: 14,  w: 248, h: 298, fill: '#e2f4f3', accent: '#155e75' }, // Patterns (17)
      { x: 504, y: 14,  w: 228, h: 298, fill: '#f4f7fa', accent: '#0f172a' }, // Build (12)
      { x: 744, y: 14,  w: 202, h: 298, fill: '#fcebf3', accent: '#b82568' }, // Teams (5)
      { x: 958, y: 14,  w: 208, h: 298, fill: '#eef3f8', accent: '#155e75' }, // Video (5)
      { x: 14,  y: 326, w: 196, h: 318, fill: '#f4f7fa', accent: '#0f172a' }, // Flows (10)
      { x: 220, y: 326, w: 162, h: 318, fill: '#fcebf3', accent: '#b82568' }, // Psych (4)
      { x: 392, y: 326, w: 192, h: 318, fill: '#e2f4f3', accent: '#155e75' }, // M365 (8)
      { x: 594, y: 326, w: 192, h: 318, fill: '#eef3f8', accent: '#0f172a' }, // Steals (8)
      { x: 796, y: 326, w: 176, h: 318, fill: '#fcebf3', accent: '#b82568' }, // Labs (5)
      { x: 982, y: 326, w: 184, h: 318, fill: '#e2f4f3', accent: '#155e75' }, // Sims (6)
    ];

    const pos = new Map();
    const bgGroup = document.createElementNS(ns, 'g');
    const edgeGroup = document.createElementNS(ns, 'g');
    const nodeGroup = document.createElementNS(ns, 'g');

    SECTIONS.forEach((sec, sIdx) => {
      const box = clusterCoords[sIdx] || clusterCoords[0];
      const secPages = PAGES.filter(p => p.sectionId === sec.id);

      const bg = document.createElementNS(ns, 'rect');
      bg.setAttribute('x', box.x);
      bg.setAttribute('y', box.y);
      bg.setAttribute('width', box.w);
      bg.setAttribute('height', box.h);
      bg.setAttribute('rx', '6');
      bg.setAttribute('fill', box.fill);
      bgGroup.appendChild(bg);

      const lbl = document.createElementNS(ns, 'text');
      lbl.setAttribute('x', box.x + 10);
      lbl.setAttribute('y', box.y + 19);
      lbl.setAttribute('font-size', '10.5');
      lbl.setAttribute('font-weight', '600');
      lbl.setAttribute('fill', box.accent);
      lbl.textContent = sec.short + ' (' + secPages.length + ')';
      bgGroup.appendChild(lbl);

      // Arrange nodes cleanly in a neat sub-grid inside each cluster box
      const cols = secPages.length >= 13 ? 3 : (secPages.length >= 6 ? 2 : 1);
      const rows = Math.ceil(secPages.length / cols);
      const innerX = box.x + 10;
      const innerY = box.y + 30;
      const innerW = box.w - 20;
      const innerH = box.h - 40;
      const cellW = innerW / cols;
      const cellH = innerH / Math.max(1, rows);
      const nw = Math.min(cols === 1 ? 156 : (cols === 2 ? 84 : 66), cellW - 6);
      const nh = Math.min(34, cellH - 6);

      secPages.forEach((p, idx) => {
        const c = idx % cols;
        const r = Math.floor(idx / cols);
        const cx = innerX + c * cellW + cellW / 2;
        const cy = innerY + r * cellH + cellH / 2;
        pos.set(p.num, { cx, cy, nw, nh, accent: box.accent, p });
      });
    });

    const edgeEls = [];
    KNOWLEDGE_EDGES.forEach(([a, b]) => {
      const pa = pos.get(a);
      const pb = pos.get(b);
      if (!pa || !pb) return;
      const mx = (pa.cx + pb.cx) / 2;
      const my = (pa.cy + pb.cy) / 2 - (Math.abs(pa.cy - pb.cy) < 40 ? 22 : 0);
      const path = document.createElementNS(ns, 'path');
      path.setAttribute('d', `M ${pa.cx.toFixed(1)} ${pa.cy.toFixed(1)} Q ${mx.toFixed(1)} ${my.toFixed(1)} ${pb.cx.toFixed(1)} ${pb.cy.toFixed(1)}`);
      path.setAttribute('class', 'm3w-map-edge');
      path.dataset.a = String(a);
      path.dataset.b = String(b);
      edgeGroup.appendChild(path);
      edgeEls.push(path);
    });

    const nodeEls = new Map();
    const focusSet = mapFocus === 'all' ? null : (MAP_FOCUS_MAP[mapFocus] || null);
    const tip = $('mapTooltip');

    pos.forEach((info, num) => {
      const { cx, cy, nw, nh, accent, p } = info;
      const g = document.createElementNS(ns, 'g');
      g.setAttribute('class', 'm3w-map-node');
      g.dataset.nodeNum = String(num);
      if (focusSet && !focusSet.has(num)) g.classList.add('node-dim');

      const rect = document.createElementNS(ns, 'rect');
      rect.setAttribute('x', (cx - nw / 2).toFixed(1));
      rect.setAttribute('y', (cy - nh / 2).toFixed(1));
      rect.setAttribute('width', nw.toFixed(1));
      rect.setAttribute('height', nh.toFixed(1));
      rect.setAttribute('rx', '5');
      const isCur = num === state.currentNum;
      rect.setAttribute('fill', isCur ? '#0f172a' : '#ffffff');
      if (isCur) {
        rect.setAttribute('stroke', '#34d5d0');
        rect.setAttribute('stroke-width', '2');
      }
      g.appendChild(rect);

      const tCode = document.createElementNS(ns, 'text');
      tCode.setAttribute('x', cx.toFixed(1));
      tCode.setAttribute('y', (cy + 3.5).toFixed(1));
      tCode.setAttribute('text-anchor', 'middle');
      tCode.setAttribute('font-size', nw > 120 ? '10' : '9.5');
      tCode.setAttribute('font-weight', '700');
      tCode.setAttribute('fill', isCur ? '#34d5d0' : accent);
      tCode.textContent = nw > 120 ? `${p.code} · ${p.title.slice(0, 17)}${p.title.length > 17 ? '…' : ''}` : p.code;
      g.appendChild(tCode);

      g.addEventListener('mouseenter', e => {
        const linked = mapAdj.get(num) || new Set();
        nodeEls.forEach((el, n) => {
          el.classList.toggle('node-dim', n !== num && !linked.has(n));
        });
        edgeEls.forEach(ed => {
          const hit = Number(ed.dataset.a) === num || Number(ed.dataset.b) === num;
          ed.classList.toggle('edge-hi', hit);
          ed.classList.toggle('edge-dim', !hit);
        });
        $('mtCode').textContent = `${p.code} · p.${String(p.num).padStart(2, '0')}`;
        $('mtLinks').textContent = `${linked.size} link${linked.size === 1 ? '' : 's'}`;
        $('mtTitle').textContent = p.title;
        $('mtSec').textContent = p.sectionLabel;
        const left = Math.min(window.innerWidth - 268, Math.max(12, e.clientX + 14));
        const top = Math.min(window.innerHeight - 108, Math.max(12, e.clientY - 14));
        tip.style.left = Math.round(left) + 'px';
        tip.style.top = Math.round(top) + 'px';
        tip.classList.add('open');
      });
      g.addEventListener('mousemove', e => {
        const left = Math.min(window.innerWidth - 268, Math.max(12, e.clientX + 14));
        const top = Math.min(window.innerHeight - 108, Math.max(12, e.clientY - 14));
        tip.style.left = Math.round(left) + 'px';
        tip.style.top = Math.round(top) + 'px';
      });
      g.addEventListener('mouseleave', () => {
        tip.classList.remove('open');
        const activeFocus = mapFocus === 'all' ? null : (MAP_FOCUS_MAP[mapFocus] || null);
        nodeEls.forEach((el, n) => {
          el.classList.toggle('node-dim', Boolean(activeFocus && !activeFocus.has(n)));
        });
        edgeEls.forEach(ed => {
          ed.classList.remove('edge-hi', 'edge-dim');
          if (activeFocus) {
            const both = activeFocus.has(Number(ed.dataset.a)) && activeFocus.has(Number(ed.dataset.b));
            ed.classList.toggle('edge-dim', !both);
          }
        });
      });
      g.addEventListener('click', () => {
        tip.classList.remove('open');
        state.currentNum = num;
        setView('reader');
        goToPage(num);
      });

      nodeGroup.appendChild(g);
      nodeEls.set(num, g);
    });

    if (focusSet) {
      edgeEls.forEach(ed => {
        const both = focusSet.has(Number(ed.dataset.a)) && focusSet.has(Number(ed.dataset.b));
        ed.classList.toggle('edge-dim', !both);
      });
    }

    svg.appendChild(bgGroup);
    svg.appendChild(edgeGroup);
    svg.appendChild(nodeGroup);
    $('mapEdgeCount').textContent = `${PAGES.length} nodes · ${KNOWLEDGE_EDGES.length} cross-links`;
  }

  $('mapFocusChips').querySelectorAll('[data-map-focus]').forEach(btn => {
    btn.onclick = () => {
      mapFocus = btn.dataset.mapFocus || 'all';
      $('mapFocusChips').querySelectorAll('.m3w-map-chip').forEach(b => b.classList.toggle('active', b === btn));
      renderMapView();
    };
  });

  // 2. ZERO-UPLOAD LIVE IRISH VAT3 & BENFORD CSV SANDBOX (S)
  const SAMPLE_VAT3_CSV = [
    'Date,Type,Vendor,IE_VAT,Category,Net_EUR,VAT_Rate,VAT_EUR',
    '15/05/2026,Sale,Acme Retail IE Ltd,IE6384219EW,Standard Goods,18400.00,0.23,4232.00',
    '16/05/2026,Sale,Liffey Logistics DAC,IE4821904K,Standard Services,12600.00,0.23,2898.00',
    '18/05/2026,Sale,Galway Harbour Foods,IE1234567FA,Catering Supply,9400.00,0.135,1269.00',
    '20/05/2026,Sale,Cork BioMed Ltd,IE6384219EW,Standard Goods,24200.00,0.23,5566.00',
    '22/05/2026,Sale,Dublin Cloud SaaS,IE4821904K,Software Licence,15800.00,0.23,3634.00',
    '24/05/2026,Sale,Shannon Exports DAC,IE1234567FA,Zero-Rated Export,11000.00,0.00,0.00',
    '26/05/2026,Sale,Munster Agri Co-op,IE6384219EW,Reduced Service,14500.00,0.135,1957.50',
    '28/05/2026,Sale,Wicklow Print Media,IE4821904K,9% Print Media,6200.00,0.09,558.00',
    '30/05/2026,Sale,Sligo Tech Parts,IE6384219EW,Standard Goods,19100.00,0.23,4393.00',
    '04/05/2026,Sale,Kildare Builders Ltd,IE4821904K,Construction 13.5%,16000.00,0.135,2160.00',
    '02/06/2026,Sale,Meath Packaging Ltd,IE1234567FA,Standard Goods,21300.00,0.23,4899.00',
    '14/06/2026,Sale,Waterford Marine Ltd,IE6384219EW,Standard Goods,13900.00,0.23,3197.00',
    '17/06/2026,Sale,Kilkenny Craft Ltd,IE4821904K,Standard Goods,27400.00,0.23,6302.00',
    '21/06/2026,Sale,Limerick Precision,IE1234567FA,Standard Goods,31200.00,0.23,7176.00',
    '25/06/2026,Sale,Clare Renewables,IE6384219EW,Standard Services,17500.00,0.23,4025.00',
    '29/06/2026,Sale,Mayo Precision Eng,IE4821904K,Standard Goods,22800.00,0.23,5244.00',
    '15/05/2026,Purchase,ESB Networks IE,IE6384219EW,Utilities 13.5%,4200.00,0.135,567.00',
    '17/05/2026,Purchase,Hibernia Cloud IE,IE4821904K,IT Hosting,8100.00,0.23,1863.00',
    '19/05/2026,Purchase,Merrion Bistro Dublin,IE1234567FA,Client Hospitality (s.60),2800.00,0.135,378.00',
    '21/05/2026,Purchase,Circle K M50 Fuel,IE6384219EW,Petrol / Motor Fuel (s.60),1450.00,0.23,333.50',
    '23/05/2026,Purchase,Shelbourne Hotel Stay,IE4821904K,Hotel Accommodation (s.60),3200.00,0.135,432.00',
    '25/05/2026,Purchase,Emerald Paper Supply,IE1234567FA,Office Supplies,1890.00,0.23,434.70',
    '27/05/2026,Purchase,Dublin Couriers DAC,IE6384219EW,Freight Services,3640.00,0.23,837.20',
    '29/05/2026,Purchase,Bayside Hardware Ltd,IE12345,Warehouse Parts,7420.00,0.23,1706.60',
    '05/06/2026,Purchase,Westport Packaging,IE4821904K,Raw Materials,7850.00,0.23,1805.50',
    '08/06/2026,Purchase,Athlone Logistics,,Freight Services,7210.00,0.23,1658.30',
    '14/06/2026,Purchase,Dundalk Steelworks,IE6384219EW,Direct Materials,7640.00,0.23,1757.20',
    '16/06/2026,Purchase,Wexford Solar Tech,IE4821904K,Equipment Parts,7920.00,0.23,1821.60',
    '18/06/2026,Purchase,Navan Machinery IE,IE1234567FA,Maintenance,7310.00,0.23,1681.30',
    '19/06/2026,Purchase,Tralee Packaging Co,IE6384219EW,Direct Materials,7540.00,0.23,1734.20',
    '20/06/2026,Purchase,Carlow Freight DAC,IE4821904K,Haulage,7180.00,0.23,1651.40',
    '21/06/2026,Purchase,Ennis Tooling Ltd,IE1234567FA,Tooling Parts,7890.00,0.23,1814.70',
    '22/06/2026,Purchase,Drogheda Packaging,IE6384219EW,Cartons,7460.00,0.23,1715.80',
    '23/06/2026,Purchase,Swords IT Leasing,IE4821904K,Laptops,5400.00,0.23,1242.00',
    '24/06/2026,Purchase,Bray Advisory Services,IE1234567FA,Legal Fees,4600.00,0.23,1058.00',
    '25/06/2026,Purchase,Naas Cleaning Ltd,IE6384219EW,Facility Mgmt,1920.00,0.135,259.20',
    '26/06/2026,Purchase,Clonmel Print Works,IE4821904K,Print Collateral,2150.00,0.23,494.50',
    '27/06/2026,Purchase,Grafton Wine & Dine,IE1234567FA,Staff Entertainment (s.60),1900.00,0.23,437.00',
    '28/06/2026,Purchase,Ballina Components,IE6384219EW,Components,3400.00,0.23,782.00',
    '29/06/2026,Purchase,Mullingar Security,IE4821904K,Site Security,2600.00,0.23,598.00',
    '30/06/2026,Purchase,Tullamore Telecoms,IE1234567FA,Fibre Broadband,1240.00,0.23,285.20',
    '30/06/2026,Purchase,Portlaoise Storage,IE6384219EW,Warehousing,6100.00,0.23,1403.00',
  ].join('\n');

  let sbLastResult = null;

  function parseCsvRows(text) {
    const lines = text.trim().split(/\r?\n/).filter(l => l.trim());
    if (lines.length < 2) return [];
    const hdr = lines[0].split(',').map(s => s.trim().toLowerCase());
    return lines.slice(1).map((line, i) => {
      const cols = line.split(',').map(s => s.trim());
      const get = (k, fallbackIdx) => {
        const idx = hdr.indexOf(k);
        return cols[idx >= 0 ? idx : fallbackIdx] || '';
      };
      return {
        row: i + 1,
        date: get('date', 0),
        type: get('type', 1),
        vendor: get('vendor', 2),
        ieVat: get('ie_vat', 3),
        category: get('category', 4),
        net: parseFloat(get('net_eur', 5)) || 0,
        rate: parseFloat(get('vat_rate', 6)) || 0,
        vat: parseFloat(get('vat_eur', 7)) || 0,
      };
    });
  }

  function runVat3Sandbox(csvText, label = 'Sample Irish VAT3 Ledger') {
    const rows = parseCsvRows(csvText);
    const ieVatRe = /^IE(\d{7}[A-W][A-W]?|\d[A-Z+*]\d{5}[A-W])$/i;
    const s60Re = /hospitality|hotel|petrol|fuel|entertainment|dinner|s\.60/i;
    let t1 = 0, t2 = 0, s60 = 0;
    const exceptions = [];
    const digitCounts = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0];
    let digitTotal = 0;
    const outCsvLines = ['Row,Date,Type,Vendor,IE_VAT,Category,Net_EUR,VAT_EUR,Treatment,Flag'];

    rows.forEach(r => {
      const isSale = /^sale/i.test(r.type);
      const isS60 = !isSale && s60Re.test(r.category + ' ' + r.vendor);
      const badVat = !ieVatRe.test((r.ieVat || '').trim());
      const dm = (r.date || '').match(/^(\d{2})\/(\d{2})\/(\d{4})$/);
      const dateFlipRisk = Boolean(dm && Number(dm[1]) <= 12 && Number(dm[2]) <= 12 && Number(dm[1]) !== Number(dm[2]));

      let treatment = isSale ? 'T1_OUTPUT' : (isS60 ? 'S60_BLOCKED' : 'T2_DEDUCTIBLE');
      if (isSale) t1 += r.vat;
      else if (isS60) s60 += r.vat;
      else t2 += r.vat;

      const flags = [];
      if (isS60) flags.push({ cls: 's60', txt: 's.60 Blocked' });
      if (dateFlipRisk) flags.push({ cls: 'date', txt: 'DD/MM Risk' });
      if (badVat) flags.push({ cls: 'vat', txt: r.ieVat ? 'Bad IE VAT' : 'Missing VAT#' });
      if (flags.length) exceptions.push({ ...r, flags });

      const absNet = Math.abs(r.net);
      if (absNet >= 1) {
        const lead = Number(String(Math.floor(absNet))[0]);
        if (lead >= 1 && lead <= 9) { digitCounts[lead]++; digitTotal++; }
      }
      outCsvLines.push([
        r.row, r.date, r.type, `"${r.vendor.replace(/"/g, '""')}"`, r.ieVat,
        `"${r.category.replace(/"/g, '""')}"`, r.net.toFixed(2), r.vat.toFixed(2),
        treatment, `"${flags.map(f => f.txt).join(' | ') || 'OK'}"`
      ].join(','));
    });

    const t3 = t1 - t2;
    const fmtEur = n => '€' + n.toLocaleString('en-IE', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    $('sbFileMeta').textContent = `${label} (${rows.length} rows parsed locally)`;
    $('sbT1').textContent = fmtEur(t1);
    $('sbT2').textContent = fmtEur(t2);
    $('sbS60').textContent = fmtEur(s60);
    $('sbT3').textContent = fmtEur(t3);
    $('sbExcCount').textContent = `${exceptions.length} flagged row${exceptions.length === 1 ? '' : 's'}`;
    $('sbExcBody').innerHTML = exceptions.map(ex => `
      <tr>
        <td style="font-family:var(--m3-font-mono);">#${ex.row}</td>
        <td style="font-family:var(--m3-font-mono);">${ex.date}</td>
        <td>${ex.vendor}</td>
        <td style="font-family:var(--m3-font-mono);font-variant-numeric:tabular-nums;">€${ex.vat.toFixed(2)}</td>
        <td>${ex.flags.map(f => `<span class="m3w-sb-flag ${f.cls}">${f.txt}</span>`).join(' ')}</td>
      </tr>
    `).join('') || '<tr><td colspan="5" style="text-align:center;color:#155e75;padding:12px;">✓ Zero exceptions found!</td></tr>';

    // Render Live SVG Benford's Law First-Digit Chart (1-9)
    const svg = $('sbBenfordSvg');
    const maxPct = 0.36;
    const chartH = 128;
    const baseY = 148;
    const pts = [];
    let barsHtml = `<rect x="0" y="0" width="320" height="172" rx="4" fill="#ffffff"/>`;
    let spikeDigit = null;
    for (let d = 1; d <= 9; d++) {
      const actual = digitTotal ? (digitCounts[d] / digitTotal) : 0;
      const expected = Math.log10(1 + 1 / d);
      const x = 16 + (d - 1) * 33;
      const bh = Math.min(chartH, (actual / maxPct) * chartH);
      const isSpike = (actual - expected) > 0.08;
      if (isSpike) spikeDigit = d;
      const fill = isSpike ? '#b82568' : '#155e75';
      barsHtml += `<rect x="${x}" y="${(baseY - bh).toFixed(1)}" width="20" height="${bh.toFixed(1)}" rx="3" fill="${fill}"/>`;
      barsHtml += `<text x="${x + 10}" y="${baseY + 13}" text-anchor="middle" font-size="9" fill="#475569">${d}</text>`;
      if (actual > 0) {
        barsHtml += `<text x="${x + 10}" y="${(baseY - bh - 4).toFixed(1)}" text-anchor="middle" font-size="7.5" font-weight="600" fill="${fill}">${Math.round(actual * 100)}%</text>`;
      }
      const ey = baseY - Math.min(chartH, (expected / maxPct) * chartH);
      pts.push(`${(x + 10).toFixed(1)},${ey.toFixed(1)}`);
    }
    barsHtml += `<polyline points="${pts.join(' ')}" fill="none" stroke="#34d5d0" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>`;
    pts.forEach(pt => {
      const [cx, cy] = pt.split(',');
      barsHtml += `<circle cx="${cx}" cy="${cy}" r="2.8" fill="#0f172a" stroke="#34d5d0" stroke-width="1.4"/>`;
    });
    svg.innerHTML = barsHtml;
    $('sbBenfordNote').textContent = spikeDigit ? `⚠ Anomaly spike on digit ${spikeDigit}` : '✓ Benford distribution normal';
    $('sbBenfordNote').style.color = spikeDigit ? '#b82568' : '#155e75';

    sbLastResult = {
      rows: rows.length, t1, t2, s60, t3, exceptions: exceptions.length, spikeDigit,
      outCsv: outCsvLines.join('\n'),
      stamp: [
        '=== IRISH VAT3 WORKPAPER STAMP (X3 · LOCAL BROWSER SANDBOX) ===',
        `Rows Processed: ${rows.length} · Locale: en-IE (DD/MM/YYYY) · 0% LLM Math`,
        `ROS VAT3 Boxes: T1 ${fmtEur(t1)} | T2 ${fmtEur(t2)} | T3 Net ${fmtEur(t3)}`,
        `VATCA 2010 s.60 Blocked Isolated: ${fmtEur(s60)}`,
        `HITL Exceptions Flagged: ${exceptions.length} | Benford Check: ${spikeDigit ? 'Spike on digit ' + spikeDigit : 'Normal'}`,
        'Sign-Off Gate: M2 90-Sec Review & 4-Eyes ROS Lock Pending',
      ].join('\n'),
    };
  }

  function openSandboxModal() {
    $('quickModal').classList.remove('open');
    if (!sbLastResult) runVat3Sandbox(SAMPLE_VAT3_CSV, 'Sample Irish VAT3 Ledger');
    $('sandboxModal').classList.add('open');
  }
  $('btnCloseSandbox').onclick = () => $('sandboxModal').classList.remove('open');
  $('sandboxModal').onclick = e => { if (e.target === $('sandboxModal')) $('sandboxModal').classList.remove('open'); };
  $('btnSbLoadSample').onclick = () => {
    runVat3Sandbox(SAMPLE_VAT3_CSV, 'Sample Irish VAT3 Ledger');
    toast('✓ Loaded 42-row Irish VAT3 sample ledger');
  };
  $('sbFileInput').addEventListener('change', e => {
    const file = e.target.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => { runVat3Sandbox(String(reader.result || ''), file.name); toast('✓ Parsed ' + file.name + ' locally'); };
    reader.readAsText(file);
  });
  const sbDrop = $('sbDropZone');
  sbDrop.addEventListener('dragover', e => { e.preventDefault(); sbDrop.classList.add('dragover'); });
  sbDrop.addEventListener('dragleave', () => sbDrop.classList.remove('dragover'));
  sbDrop.addEventListener('drop', e => {
    e.preventDefault();
    sbDrop.classList.remove('dragover');
    const file = e.dataTransfer?.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => { runVat3Sandbox(String(reader.result || ''), file.name); toast('✓ Parsed ' + file.name + ' locally'); };
    reader.readAsText(file);
  });
  $('btnSbDownload').onclick = () => {
    if (!sbLastResult) return;
    const blob = new Blob([sbLastResult.outCsv], { type: 'text/csv;charset=utf-8;' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'Irish-VAT3-TieOut-Exceptions.csv';
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
    toast('✓ Downloaded Irish-VAT3-TieOut-Exceptions.csv');
  };
  $('btnSbCopyStamp').onclick = async () => {
    if (!sbLastResult) return;
    try { await navigator.clipboard.writeText(sbLastResult.stamp); toast('✓ Copied 6-Box Workpaper Stamp'); }
    catch { toast('✓ 6-Box Workpaper Stamp ready'); }
  };

  // 3. INTERACTIVE HARVEY & LLM PROMPT STUDIO (H)
  const PS_PRESETS = {
    deed: {
      role: 'Act as a Senior Irish M&A Tax Director reviewing a counterparty Share Purchase Agreement Tax Deed.',
      task: 'Compare the attached Counterparty Tax Deed against our 3-tier Buyer Playbook. Flag every shift on de minimis, basket, aggregate cap, 5-year claim window (4 yrs + 1 yr over TCA 1997 s.959AA), SDCA 1999 s.79/s.80 indemnities, and Revenue dispute conduct.',
    },
    level2: {
      role: 'Act as an Irish Revenue Intervention & Tax Controversy Adviser preparing a Level 2 Risk Review defence.',
      task: 'Build a chronological fact & evidence timeline from the attached scrubbed correspondence ahead of the Day 21 Notice of Intention (+60d) and Day 28 prompted disclosure deadline under Revenue Code of Practice, separating producible compliance records from Smurfit Paribas LPP solicitor advice.',
    },
    s60: {
      role: 'Act as an Irish Indirect Tax (VAT) Manager auditing a bi-monthly VAT3 purchase nominal ledger.',
      task: 'Classify each scrubbed expense description into DEDUCTIBLE (VATCA 2010 s.59), BLOCKED_S60 (food, drink, accommodation, entertainment, petrol under s.60(2)(a)), or PARTIAL_20_MOTOR (qualifying Cat A/B <140g/km WLTP car lease >=60% business under s.59(2)(d)). Flag 01/07/2026 9% catering vs. 13.5% hotel splits.',
    },
    reorg: {
      role: 'Act as an Irish Corporate Reorganisations Tax Specialist reviewing a group hive-out step plan.',
      task: 'Diff the draft Asset Transfer Deed, Share-for-Share Agreement, and Board Minutes against the approved v1 Step Plan. Verify bona fide commercial rationale and conditions under TCA 1997 s.586/s.615/s.626B, SDCA 1999 s.79/s.80 (2-yr clawback), TCA s.623 (10-yr de-grouping), and VATCA 2010 s.20(2)(c) TOGC.',
    },
    pysandbox: {
      role: 'Act as an Irish Tax Technologist writing deterministic Python for Harvey Sandbox or Excel =PY().',
      task: 'Write a clean, self-contained 25-line Python script using pandas to ingest scrubbed_ledger.csv (en-IE DD/MM/YYYY dates), validate Irish PPSN Mod-23 checksums, assert VAT3 T1 - T2 == T3 to €0.00, compute s.284 12.5% Wear & Tear capping strictly at Year 8, and export an exception CSV.',
    },
    form11: {
      role: 'Act as an Irish Personal Tax Adviser drafting a clear client query list ahead of the mid-November ROS Form 11 Pay & File deadline.',
      task: 'Review the scrubbed prior-year Form 11 summary and current-year intake checklist. Draft a concise, plain-language client email listing missing Revenue EDS details, Case V rental invoices, s.128 share-option dates, and AVC / PRSA contribution cut-offs before 18/11/2026.',
    },
  };
  const psState = {
    preset: 'deed',
    switches: { statute: true, quote: true, nomath: true, matrix: true, airlock: true },
  };
  function renderPromptStudio() {
    const p = PS_PRESETS[psState.preset] || PS_PRESETS.deed;
    const sw = psState.switches;
    const lines = [p.role, '', 'TASK:', p.task, '', 'MANDATORY GUARDRAILS:'];
    if (sw.statute) lines.push('- JURISDICTION LOCK: Apply Irish primary legislation (TCA 1997, VATCA 2010, SDCA 1999) and Revenue TDMs ONLY. Reject any non-Irish tax rates, forms, or foreign guidance. Use DD/MM/YYYY dates.');
    if (sw.quote) lines.push('- EVIDENCE BINDING: Pin every finding to a verbatim <=20-word source quote and exact clause/page reference. If a date or fact is absent, output UNKNOWN — never guess.');
    if (sw.nomath) lines.push('- 0% LLM MATH WALL: Do NOT perform arithmetic sums, VAT3 totals, or capital allowance calculations in prose — output structured inputs for Python/Excel verification.');
    if (sw.matrix) lines.push('- OUTPUT FORMAT: Return a crisp 5-column table: Ref | Issue / Shift | RAG (Green/Amber/Red) | Irish Statutory Basis | Concrete Action (<=40 words).');
    if (sw.airlock) lines.push('- AIRLOCK TOKEN MODE: Preserve all local M1 Airlock tokens ({{CLIENT_01}}, {{PPSN_01}}, {{VAT_01}}, {{IBAN_01}}) verbatim so the draft re-hydrates cleanly offline.');
    const promptTxt = lines.join('\n');
    $('psOutput').textContent = promptTxt;
    const tokens = Math.ceil(promptTxt.length / 4);
    $('psTokenCount').textContent = `~${tokens} tokens · ${promptTxt.length} chars`;
  }
  function openPromptStudio() {
    $('quickModal').classList.remove('open');
    renderPromptStudio();
    $('promptModal').classList.add('open');
  }
  $('btnClosePrompt').onclick = () => $('promptModal').classList.remove('open');
  $('promptModal').onclick = e => { if (e.target === $('promptModal')) $('promptModal').classList.remove('open'); };
  $('psPresets').querySelectorAll('[data-ps]').forEach(btn => {
    btn.onclick = () => {
      psState.preset = btn.dataset.ps || 'deed';
      $('psPresets').querySelectorAll('.m3w-ps-preset').forEach(b => b.classList.toggle('active', b === btn));
      renderPromptStudio();
    };
  });
  $('psSwitches').querySelectorAll('[data-sw]').forEach(btn => {
    btn.onclick = () => {
      const k = btn.dataset.sw;
      psState.switches[k] = !psState.switches[k];
      btn.classList.toggle('on', psState.switches[k]);
      btn.textContent = (psState.switches[k] ? '✓ ' : '○ ') + btn.textContent.replace(/^[✓○]\s*/, '');
      renderPromptStudio();
    };
  });
  $('btnPsCopy').onclick = async () => {
    const txt = $('psOutput').textContent || '';
    try { await navigator.clipboard.writeText(txt); toast('✓ Copied guarded prompt for Harvey / LLM'); }
    catch { toast('✓ Guarded prompt ready'); }
  };

  // 5. 1-CLICK EXPORT CURATED PACK PDF ('Print Pack' & 'Print Saved')
  function preparePrintPack(nums, triggerPrint = true) {
    const unique = [1];
    nums.forEach(n => { if (n >= 1 && n <= PAGES.length && !unique.includes(n)) unique.push(n); });
    const pr = $('m3w-print-root');
    pr.innerHTML = unique.map(n => pageHtmlMap.get(n) || '').join('');
    pr.querySelectorAll('.page').forEach(p => p.classList.add('print-pack-include'));
    document.body.classList.add('printing-pack');
    const cleanup = () => {
      document.body.classList.remove('printing-pack');
      pr.innerHTML = '';
      window.removeEventListener('afterprint', cleanup);
    };
    window.addEventListener('afterprint', cleanup);
    if (triggerPrint) {
      toast(`Preparing ${unique.length}-page Pack PDF (Cover + ${unique.length - 1} spreads)`);
      setTimeout(() => window.print(), 80);
      setTimeout(cleanup, 4000);
    }
    return unique.length;
  }
  window.__preparePrintPack = preparePrintPack;
  $('btnPackPrint').onclick = () => {
    if (!state.pack) return;
    preparePrintPack(state.pack.nums, true);
  };
  $('btnPrintSaved').onclick = () => {
    const nums = [...state.bookmarks].sort((a, b) => a - b);
    if (!nums.length) return;
    preparePrintPack(nums, true);
  };

  // 6. HANDS-FREE AUDIO EXECUTIVE BRIEFING MODE (A)
  const BRIEF_SPEEDS = [1.0, 1.25, 1.5];
  const audioState = { open: false, speaking: false, paused: false, speedIdx: 0, autoNext: false };

  function buildSpreadNarration(pageNum) {
    const meta = PAGES.find(p => p.num === pageNum);
    const pageEl = $('stageMount')?.querySelector('.page');
    const parts = [];
    if (meta) parts.push(`Spread ${meta.code}. ${meta.title}.`);
    if (pageEl) {
      const deck = pageEl.querySelector('.deck');
      if (deck) parts.push(deck.textContent.replace(/\s+/g, ' ').trim());
      const headings = [];
      pageEl.querySelectorAll('.m3-bento strong, h2, h3').forEach(el => {
        if (el.closest('code, pre, .copy-snippet, .m3w-web-only')) return;
        const t = el.textContent.replace(/\s+/g, ' ').trim();
        if (t.length >= 6 && t.length <= 72 && !headings.includes(t) && headings.length < 4) headings.push(t);
      });
      if (headings.length) parts.push('Key takeaways: ' + headings.join('. ') + '.');
    }
    return parts.join(' ').replace(/[→✓✕•·|]/g, ' ').replace(/\s+/g, ' ').trim();
  }

  function syncAudioUi() {
    const bar = $('audioBar');
    bar.classList.toggle('open', audioState.open);
    bar.classList.toggle('speaking', audioState.speaking && !audioState.paused);
    $('audioPlayIcon').textContent = (audioState.speaking && !audioState.paused) ? 'pause' : 'play_arrow';
    $('audioPlayTxt').textContent = (audioState.speaking && !audioState.paused) ? 'Pause' : 'Play';
    $('btnAudioSpeed').textContent = BRIEF_SPEEDS[audioState.speedIdx].toFixed(2).replace(/\.00$/, '.0') + '×';
    $('btnAudioAuto').classList.toggle('active', audioState.autoNext);
    $('btnAudio').classList.toggle('tonal-active', audioState.open);
    const meta = PAGES.find(p => p.num === state.currentNum);
    $('audioLbl').textContent = meta ? `${meta.code} · ${meta.title}` : 'Audio Briefing';
  }

  function stopAudioSpeech() {
    try { window.speechSynthesis?.cancel(); } catch (_e) {}
    audioState.speaking = false;
    audioState.paused = false;
    syncAudioUi();
  }

  function speakCurrentSpread() {
    if (!('speechSynthesis' in window) || typeof SpeechSynthesisUtterance === 'undefined') {
      toast('Audio narration is not supported in this browser');
      syncAudioUi();
      return;
    }
    try { window.speechSynthesis.cancel(); } catch (_e) {}
    const txt = buildSpreadNarration(state.currentNum);
    if (!txt) return;
    const utt = new SpeechSynthesisUtterance(txt);
    utt.lang = 'en-IE';
    utt.rate = BRIEF_SPEEDS[audioState.speedIdx];
    utt.onstart = () => { audioState.speaking = true; audioState.paused = false; syncAudioUi(); };
    utt.onend = () => {
      audioState.speaking = false;
      audioState.paused = false;
      syncAudioUi();
      if (audioState.open && audioState.autoNext && state.view === 'reader') {
        const idx = state.filtered.findIndex(p => p.num === state.currentNum);
        if (idx >= 0 && idx < state.filtered.length - 1) {
          stepPage(1);
          setTimeout(() => { if (audioState.open) speakCurrentSpread(); }, 420);
        }
      }
    };
    utt.onerror = () => { audioState.speaking = false; audioState.paused = false; syncAudioUi(); };
    audioState.speaking = true;
    audioState.paused = false;
    syncAudioUi();
    try { window.speechSynthesis.speak(utt); } catch (_e) { audioState.speaking = false; syncAudioUi(); }
  }

  function toggleAudioBar() {
    audioState.open = !audioState.open;
    if (audioState.open) {
      if (state.view !== 'reader') setView('reader');
      syncAudioUi();
      speakCurrentSpread();
    } else {
      stopAudioSpeech();
    }
  }
  $('btnAudio').onclick = toggleAudioBar;
  $('btnPresAudio').onclick = toggleAudioBar;
  $('btnAudioPlay').onclick = () => {
    if (!audioState.speaking) {
      speakCurrentSpread();
    } else if (!audioState.paused) {
      try { window.speechSynthesis?.pause(); } catch (_e) {}
      audioState.paused = true;
      syncAudioUi();
    } else {
      try { window.speechSynthesis?.resume(); } catch (_e) {}
      audioState.paused = false;
      syncAudioUi();
    }
  };
  $('btnAudioSpeed').onclick = () => {
    audioState.speedIdx = (audioState.speedIdx + 1) % BRIEF_SPEEDS.length;
    syncAudioUi();
    if (audioState.speaking && !audioState.paused) speakCurrentSpread();
  };
  $('btnAudioAuto').onclick = () => {
    audioState.autoNext = !audioState.autoNext;
    syncAudioUi();
    toast(audioState.autoNext ? 'Audio Auto-Next enabled' : 'Audio Auto-Next off');
  };
  $('btnAudioClose').onclick = () => {
    audioState.open = false;
    stopAudioSpeech();
  };

  // Mobile Pocket Controls + Slide-Over Drawer Toggle
  $('btnMobTools').onclick = () => $('quickModal').classList.add('open');
  $('btnMobPrev').onclick = () => stepPage(-1);
  $('btnMobNext').onclick = () => stepPage(1);
  $('btnOpenSandboxFromQuick').onclick = openSandboxModal;
  $('btnOpenPromptFromQuick').onclick = openPromptStudio;
"""
