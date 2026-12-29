#!/usr/bin/env python3
"""
Appendix H — Legal Tech Cross-Over, Micro-Tricks & Why Python (Spreads L1, L2, L3, PY · Pages 68–71)
The Tax Tech Cookbook — Material Design 3 V02 Navy Hero Split · Multi-Archetype Bento Glass Edition (v4.6)

Author: David O'Meara — Tax Tech Solution Designer
Palette:
  - Midnight Navy (Primary):      #0f172a
  - Deep Ocean Teal (Secondary):  #155e75
  - Vibrant Aqua (Secondary):     #34d5d0 (container #d2f4f2)
  - Expressive Rose (Tertiary):   #ff7eb6 (accessible text #b82568, container #ffe4ef)
  - Cool Slate Canvas:            #f8fafc / #f1f5f9 / #e2e8f0 / #cbd5e1

Typography: DM Sans (600 headings / 500 labels) + Roboto (400 body) + Roboto Mono (code)
Style: Authentic Google Material Design 3 Tonal Bento + Refined Glassmorphism, Sentence Case,
100% Irish tax technical specificity.
"""

from __future__ import annotations

import html


def _esc(text: str) -> str:
    return html.escape(text, quote=True)


def _spread_l1(total_pages: int = 70) -> str:
    cards = [
        {
            "num": "01",
            "tone": "navy",
            "title": "Bulk tabular review grids",
            "origin": "Harvey Vault · Legora",
            "legal": "Ingests 50–1,000+ contracts into a live matrix — one row per file, one column per legal question, every cell pinned to the exact source clause.",
            "irish": "Bulk-check TCA 1997 s.130 interest recharacterisation, s.247 relief, s.172B/D DWT, s.291A IP amortisation, or VATCA 2010 s.97 Option to Tax & CGS intervals across 40+ group agreements.",
            "move": "Drop 20 intercompany loans into Vault Review Tables (or PyMuPDF → Excel HYPERLINK grid) to replace manual PDF skimming.",
            "stack": "Harvey Vault · PyMuPDF + Excel",
            "pairs": "02 + 12",
        },
        {
            "num": "02",
            "tone": "teal",
            "title": "3-tier RAG playbooks",
            "origin": "Spellbook · CoCounsel",
            "legal": "Encodes Green (preferred), Amber (pre-approved senior fallback), and Red (walk-away escalation) positions directly into Microsoft Word redlines.",
            "irish": "Pre-encode Irish Buyer/Seller Tax Deed positions: de minimis & basket, 5-year claim window (4 yrs + 1 yr over s.959AA), Revenue dispute conduct, voluntary-act carve-outs & s.79/s.80 indemnities.",
            "move": "Store approved fallback clauses in SharePoint + Word Quick Parts so managers finish first-pass Tax Deed reviews in 45 mins.",
            "stack": "Harvey Workflows · SharePoint",
            "pairs": "M2 + 13",
        },
        {
            "num": "03",
            "tone": "glass",
            "title": "Baseline v5-vs-v1 blacklines",
            "origin": "Litera Compare · Word",
            "legal": "Runs one-to-many comparisons (Draft v5 vs. v1 Baseline, not just v5 vs. v4) to catch silent reintroduced risk and broken defined terms.",
            "irish": "Diff v1–v6 of a s.615 / s.626B reorganisation step plan or Tax Deed so late edits to cash boot, voting rights, or DD/MM/YYYY dates never silently invalidate CGT or Stamp Duty relief.",
            "move": "Uncheck Formatting in Word Compare and diff the final pre-signing turn directly against your approved v1 baseline.",
            "stack": "Litera Compare · Word Compare",
            "pairs": "04 Diffing",
        },
        {
            "num": "04",
            "tone": "glass",
            "title": "Hyperlinked Bates closing E-Bibles",
            "origin": "Litera Transact · FitZ",
            "legal": "Auto-merges executed agreements, board resolutions, and filings into one OCR'd, bookmarked PDF with sequential Bates IDs (DEAL_000001) and live TOC.",
            "irish": "Compile hive-out deeds, bona fide commercial rationale Board Minutes (s.586/s.615), CRO filings, ROS Stamp certificates & Revenue clearances into one REV_L2_000001 defence pack.",
            "move": "Trigger a 20-line PyMuPDF script on a SharePoint Document Set to assemble a Revenue-ready binder in 15 minutes.",
            "stack": "PyMuPDF (set_toc) · SharePoint",
            "pairs": "16 Packs",
        },
        {
            "num": "05",
            "tone": "blush",
            "title": "LPP logs & forensic PDF scrub",
            "origin": "Relativity · Purview",
            "legal": "Withholds privileged files behind Bates placeholder slip-sheets, outputs metadata-only Privilege Logs, and scrubs hidden layers before production.",
            "irish": "Enforce Irish LPP on Revenue s.900 / s.902 notices (Smurfit Paribas Bank Ltd v AAB Export Finance Ltd [1990] 1 IR 469): non-lawyer compliance work is producible; protect solicitor/counsel advice & Part 40A TAC litigation files.",
            "move": "Pair Bates slip-sheets with PyMuPDF apply_redactions() + doc.scrub() so zero PPSNs or hidden comments ever leak.",
            "stack": "Purview · PyMuPDF scrub()",
            "pairs": "M1 Airlock",
        },
        {
            "num": "06",
            "tone": "teal",
            "title": "Citation & clawback radar",
            "origin": "Clearbrief · Evisort",
            "legal": "Verifies every statutory citation against underlying exhibits in Word, then parses executed contracts post-signing for date-bound obligations.",
            "irish": "Audit TCA 1997, VATCA 2010, Revenue TDMs, eBriefs & TAC Determinations (s.949AO), and extract 2-yr SDCA s.79/80, 12-mo s.626B & 10-yr s.623 clocks into live M365 alerts.",
            "move": "Run the closing-day CSV extraction prompt (H8) on every signed deed and wire 90/30-day Teams alerts in Power Automate.",
            "stack": "Harvey Audit · Power Automate",
            "pairs": "11 + 14",
        },
    ]

    card_html = []
    for c in cards:
        tone = c["tone"]
        if tone == "navy":
            cls = "m3-bento m3-bento-navy"
            card_st = (
                "background:linear-gradient(155deg,#0f172a 0%,#16243d 100%);"
                "border:1px solid rgba(52,213,208,0.24);"
                "box-shadow:0 2px 6px rgba(15,23,42,0.12),0 14px 30px -12px rgba(15,23,42,0.34),inset 0 1px 0 rgba(255,255,255,0.14);"
                "border-radius:16px;padding:10.5px 12px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-width:0;min-height:0;overflow:hidden;color:#f8fafc;"
            )
            badge_st = "background:#34d5d0;color:#0f172a;"
            title_col = "#ffffff"
            origin_st = "color:#d2f4f2;background:rgba(255,255,255,0.09);border:1px solid rgba(255,255,255,0.14);"
            legal_col = "#cbd5e1"
            legal_lbl = "#ffffff"
            irish_col = "#f1f5f9"
            irish_lbl = "#34d5d0"
            move_st = "background:rgba(255,255,255,0.08);border:1px solid rgba(52,213,208,0.22);border-radius:10px;padding:5px 8px;font-size:7.8px;line-height:1.38;color:#e2e8f0;"
            move_lbl = "#34d5d0"
            foot_st = "background:rgba(255,255,255,0.07);border:1px solid rgba(255,255,255,0.10);border-radius:10px;padding:4.5px 8px;display:flex;align-items:center;justify-content:space-between;gap:6px;min-width:0;"
            stack_col = "#cbd5e1"
            pairs_st = "color:#0f172a;background:#ff7eb6;"
        elif tone == "teal":
            cls = "m3-bento m3-bento-teal"
            card_st = (
                "background:linear-gradient(155deg,rgba(210,244,242,0.56) 0%,rgba(255,255,255,0.88) 66%);"
                "border:1px solid rgba(21,94,117,0.16);"
                "box-shadow:0 1px 2px rgba(15,23,42,0.04),0 10px 24px -12px rgba(21,94,117,0.16),inset 0 1px 0 rgba(255,255,255,0.92);"
                "border-radius:16px;padding:10.5px 12px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-width:0;min-height:0;overflow:hidden;"
            )
            badge_st = "background:#155e75;color:#ffffff;"
            title_col = "#0f172a"
            origin_st = "color:#0b3948;background:rgba(255,255,255,0.78);border:1px solid rgba(21,94,117,0.16);"
            legal_col = "#475569"
            legal_lbl = "#0f172a"
            irish_col = "#0f172a"
            irish_lbl = "#155e75"
            move_st = "background:rgba(255,255,255,0.78);border:1px solid rgba(21,94,117,0.14);border-radius:10px;padding:5px 8px;font-size:7.8px;line-height:1.38;color:#334155;"
            move_lbl = "#155e75"
            foot_st = "background:rgba(255,255,255,0.76);border:1px solid rgba(21,94,117,0.12);border-radius:10px;padding:4.5px 8px;display:flex;align-items:center;justify-content:space-between;gap:6px;min-width:0;"
            stack_col = "#334155"
            pairs_st = "color:#0b3948;background:#d2f4f2;"
        elif tone == "blush":
            cls = "m3-bento m3-bento-blush"
            card_st = (
                "background:linear-gradient(155deg,rgba(255,228,239,0.58) 0%,rgba(255,255,255,0.88) 66%);"
                "border:1px solid rgba(184,37,104,0.18);"
                "box-shadow:0 1px 2px rgba(15,23,42,0.04),0 10px 24px -12px rgba(184,37,104,0.14),inset 0 1px 0 rgba(255,255,255,0.92);"
                "border-radius:16px;padding:10.5px 12px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-width:0;min-height:0;overflow:hidden;"
            )
            badge_st = "background:#ffe4ef;color:#6b123b;border:1px solid rgba(184,37,104,0.28);"
            title_col = "#0f172a"
            origin_st = "color:#6b123b;background:rgba(255,255,255,0.78);border:1px solid rgba(184,37,104,0.16);"
            legal_col = "#475569"
            legal_lbl = "#0f172a"
            irish_col = "#0f172a"
            irish_lbl = "#b82568"
            move_st = "background:rgba(255,255,255,0.78);border:1px solid rgba(184,37,104,0.15);border-radius:10px;padding:5px 8px;font-size:7.8px;line-height:1.38;color:#334155;"
            move_lbl = "#9d1c58"
            foot_st = "background:rgba(255,255,255,0.76);border:1px solid rgba(184,37,104,0.12);border-radius:10px;padding:4.5px 8px;display:flex;align-items:center;justify-content:space-between;gap:6px;min-width:0;"
            stack_col = "#334155"
            pairs_st = "color:#6b123b;background:#ffe4ef;"
        else:
            cls = "m3-bento m3-bento-glass"
            card_st = (
                "background:rgba(255,255,255,0.86);"
                "border:1px solid rgba(15,23,42,0.09);"
                "box-shadow:0 1px 2px rgba(15,23,42,0.04),0 10px 24px -12px rgba(15,23,42,0.11),inset 0 1px 0 rgba(255,255,255,0.94);"
                "border-radius:16px;padding:10.5px 12px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-width:0;min-height:0;overflow:hidden;"
            )
            badge_st = "background:#0f172a;color:#34d5d0;"
            title_col = "#0f172a"
            origin_st = "color:#475569;background:rgba(241,245,249,0.9);border:1px solid rgba(15,23,42,0.08);"
            legal_col = "#475569"
            legal_lbl = "#0f172a"
            irish_col = "#0f172a"
            irish_lbl = "#155e75"
            move_st = "background:rgba(241,245,249,0.78);border:1px solid rgba(15,23,42,0.07);border-radius:10px;padding:5px 8px;font-size:7.8px;line-height:1.38;color:#334155;"
            move_lbl = "#0f172a"
            foot_st = "background:rgba(241,245,249,0.86);border:1px solid rgba(15,23,42,0.06);border-radius:10px;padding:4.5px 8px;display:flex;align-items:center;justify-content:space-between;gap:6px;min-width:0;"
            stack_col = "#334155"
            pairs_st = "color:#0b3948;background:#d2f4f2;"

        card_html.append(
            f"""
    <div class="{cls}" style="{card_st}">
      <div style="min-width:0;display:flex;flex-direction:column;gap:5px;">
        <div style="display:flex;align-items:center;justify-content:space-between;gap:5px;min-width:0;">
          <div style="display:flex;align-items:center;gap:7px;min-width:0;flex:1;">
            <span style="width:24px;height:24px;border-radius:9px;{badge_st}display:inline-flex;align-items:center;justify-content:center;font-family:'DM Sans',sans-serif;font-size:10px;font-weight:600;flex-shrink:0;">{c['num']}</span>
            <span style="font-family:'DM Sans',sans-serif;font-size:10.9px;font-weight:600;color:{title_col};line-height:1.18;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">{_esc(c['title'])}</span>
          </div>
          <span style="font-family:'DM Sans',sans-serif;font-size:7.1px;font-weight:500;{origin_st}border-radius:8px;padding:2px 6px;white-space:nowrap;flex-shrink:0;">{_esc(c['origin'])}</span>
        </div>
        <div style="font-size:8.2px;line-height:1.4;color:{legal_col};">
          <span style="font-family:'DM Sans',sans-serif;font-weight:600;color:{legal_lbl};">Legal pattern:</span> {_esc(c['legal'])}
        </div>
        <div style="font-size:8.2px;line-height:1.4;color:{irish_col};">
          <span style="font-family:'DM Sans',sans-serif;font-weight:600;color:{irish_lbl};">Tax practice:</span> {_esc(c['irish'])}
        </div>
        <div style="{move_st}">
          <span style="font-family:'DM Sans',sans-serif;font-weight:600;color:{move_lbl};">Monday move:</span> {_esc(c['move'])}
        </div>
      </div>
      <div style="{foot_st}">
        <span style="font-family:'Roboto Mono',monospace;font-size:7.2px;color:{stack_col};min-width:0;flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">{_esc(c['stack'])}</span>
        <span style="font-family:'DM Sans',sans-serif;font-size:7.2px;font-weight:600;{pairs_st}border-radius:7px;padding:1.5px 6.5px;white-space:nowrap;flex-shrink:0;">Pairs: {_esc(c['pairs'])}</span>
      </div>
    </div>"""
        )

    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-rev">Reviewer</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix H · Legal tech cross-over</span><span class="pg">68 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:9px;">
    <div class="pat-num">L1</div>
    <div>
      <div class="kicker">Appendix H · Borrowed from Contract Intelligence, Legal Ops &amp; eDiscovery</div>
      <h1>Six Legal Tech Solutions Tax Teams Can Steal</h1>
    </div>
    <p class="deck">Legal teams solved bulk clause extraction, multi-round redline control, and privilege defence years ago. Adapt these six proven workflows straight to everyday tax work.</p>
  </div>

  <!-- Frosted Glass Material 3 Bento Workflow Strip -->
  <div class="m3-bento m3-bento-glass" style="background:rgba(255,255,255,0.72);border:1px solid rgba(15,23,42,0.08);box-shadow:0 1px 2px rgba(15,23,42,0.04),0 8px 20px -10px rgba(15,23,42,0.09),inset 0 1px 0 rgba(255,255,255,0.92);border-radius:16px;padding:7px 10px;margin-bottom:10px;">
    <svg viewBox="0 0 1016 82" fill="none" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:78px;display:block;font-family:'DM Sans','Roboto',sans-serif;">
      <!-- Connector arrows -->
      <line x1="234" y1="41" x2="260" y2="41" stroke="#155e75" stroke-width="2" stroke-linecap="round"/>
      <polygon points="260,41 253,36.5 253,45.5" fill="#155e75"/>
      <line x1="486" y1="41" x2="512" y2="41" stroke="#155e75" stroke-width="2" stroke-linecap="round"/>
      <polygon points="512,41 505,36.5 505,45.5" fill="#155e75"/>
      <line x1="738" y1="41" x2="764" y2="41" stroke="#b82568" stroke-width="2" stroke-linecap="round"/>
      <polygon points="764,41 757,36.5 757,45.5" fill="#b82568"/>

      <!-- Step 1 -->
      <rect x="4" y="6" width="230" height="70" rx="14" fill="#ffffff" stroke="#dbe4ee" stroke-width="1.1"/>
      <rect x="14" y="16" width="32" height="32" rx="10" fill="#0f172a"/>
      <text x="30" y="36" text-anchor="middle" font-size="10.5" font-weight="600" fill="#34d5d0">01</text>
      <text x="55" y="28" font-size="10.4" font-weight="600" fill="#0f172a">Bulk tabular extract</text>
      <text x="55" y="42" font-size="8.3" fill="#475569">50+ loans, leases &amp; CT1s</text>
      <rect x="14" y="55" width="210" height="14" rx="7" fill="#eef2f7"/>
      <text x="119" y="64.5" text-anchor="middle" font-size="7.7" font-weight="500" fill="#0f172a">Vault matrix · Cell-to-page pins</text>

      <!-- Step 2 -->
      <rect x="260" y="6" width="226" height="70" rx="14" fill="#ffffff" stroke="#dbe4ee" stroke-width="1.1"/>
      <rect x="270" y="16" width="32" height="32" rx="10" fill="#155e75"/>
      <text x="286" y="36" text-anchor="middle" font-size="10.5" font-weight="600" fill="#ffffff">02</text>
      <text x="311" y="28" font-size="10.4" font-weight="600" fill="#0f172a">Playbook &amp; baseline diff</text>
      <text x="311" y="42" font-size="8.3" fill="#475569">3-tier RAG + v5 vs. v1 redline</text>
      <rect x="270" y="55" width="206" height="14" rx="7" fill="#d2f4f2"/>
      <text x="373" y="64.5" text-anchor="middle" font-size="7.7" font-weight="500" fill="#0b3948">Zero silent reintroduced carve-outs</text>

      <!-- Step 3 -->
      <rect x="512" y="6" width="226" height="70" rx="14" fill="#ffffff" stroke="#dbe4ee" stroke-width="1.1"/>
      <rect x="522" y="16" width="32" height="32" rx="10" fill="#ffe4ef"/>
      <text x="538" y="36" text-anchor="middle" font-size="10.5" font-weight="600" fill="#6b123b">03</text>
      <text x="563" y="28" font-size="10.4" font-weight="600" fill="#0f172a">LPP, scrub &amp; Bates Bible</text>
      <text x="563" y="42" font-size="8.3" fill="#475569">Slip-sheets + true PDF burn</text>
      <rect x="522" y="55" width="206" height="14" rx="7" fill="#ffe4ef"/>
      <text x="625" y="64.5" text-anchor="middle" font-size="7.7" font-weight="500" fill="#6b123b">Revenue s.900 / s.902 privilege safe</text>

      <!-- Step 4 -->
      <rect x="764" y="6" width="248" height="70" rx="14" fill="#0f172a"/>
      <rect x="774" y="16" width="32" height="32" rx="10" fill="#1e293b" stroke="#34d5d0" stroke-width="1"/>
      <text x="790" y="36" text-anchor="middle" font-size="10.5" font-weight="600" fill="#34d5d0">04</text>
      <text x="815" y="28" font-size="10.4" font-weight="600" fill="#ffffff">Cite audit &amp; clawback radar</text>
      <text x="815" y="42" font-size="8.3" fill="#cbd5e1">TDM / TAC check + s.79 / s.623 clocks</text>
      <rect x="774" y="55" width="228" height="14" rx="7" fill="#155e75"/>
      <text x="888" y="64.5" text-anchor="middle" font-size="7.7" font-weight="500" fill="#d2f4f2">Live M365 alerts · 21d / 2yr / 5yr / 10yr</text>
    </svg>
  </div>

  <!-- Asymmetric 3x2 Material 3 Tonal Bento Showcase (Navy Hero Col 1 + Tonal Glass Cols 2-3) -->
  <div style="display:grid;grid-template-columns:minmax(0,1.12fr) minmax(0,0.94fr) minmax(0,0.94fr);grid-template-rows:repeat(2,minmax(0,1fr));gap:10px;flex:1;min-height:0;min-width:0;">
    {"".join(card_html)}
  </div>
</div>
"""


def _spread_l2(total_pages: int = 70) -> str:
    hacks = [
        {
            "code": "H1",
            "tone": "glass",
            "tag": "Word · 15 sec",
            "title": "Mute ghost formatting & v5-vs-v1 diff",
            "why": "Hiding Formatting removes ~60% of redline clutter; comparing Draft v5 to v1 Baseline exposes deleted clauses quietly slipped back in.",
            "use_case": "Tax Deed turns & s.615 step-plan sign-off",
            "label": "Word workflow (click to copy)",
            "snippet": "Review > Show Markup > uncheck Formatting\nReview > Compare:\n  Original: v1_Baseline.docx\n  Revised:  v5_Counterparty.docx\n  Uncheck:  Formatting & White space",
            "dark_code": True,
        },
        {
            "code": "H2",
            "tone": "teal",
            "tag": "Word Regex",
            "title": "Wildcard audit for defined terms & refs",
            "why": "Catches uncapitalised defined terms (\"Tax Event\" vs tax event), double spaces, and stale cross-references before issuing a Tax Opinion.",
            "use_case": "Pre-partner review of s.626B / s.615 opinions",
            "label": "Ctrl+H -> Use wildcards (click to copy)",
            "snippet": "Quoted terms: “([A-Z]{1}[A-Za-z0-9 \\-]{2,})”\nDouble space: [ ]{2,}  ->  (single space)\nRefresh TOC & cross-refs before PDF:\n  Ctrl + A   then   F9",
            "dark_code": False,
        },
        {
            "code": "H3",
            "tone": "blush",
            "tag": "Python · Security",
            "title": "10-sec fake redaction test + true burn",
            "why": "Black boxes leave PPSNs selectable underneath. Always test Ctrl+A -> Ctrl+C -> Notepad, then permanently burn & scrub layers via PyMuPDF.",
            "use_case": "Third-party PPSN scrubbing in Revenue packs",
            "label": "PyMuPDF true redaction burn (click to copy)",
            "snippet": "import fitz; doc = fitz.open('in.pdf')\nfor p in doc:\n  for r in p.search_for('1234567FA'):\n    p.add_redact_annot(r, fill=(0,0,0))\n  p.apply_redactions()\ndoc.scrub(); doc.save('clean.pdf', garbage=4)",
            "dark_code": True,
        },
        {
            "code": "H4",
            "tone": "teal",
            "tag": "Excel · Bates",
            "title": "One-click Bates evidence chronology",
            "why": "Turns an 80-file Revenue audit or M&A data room folder into a sortable fact timeline where every row opens the exact Bates exhibit.",
            "use_case": "Level 2 Revenue audit & M&A diligence log",
            "label": "Excel formula + columns (click to copy)",
            "snippet": "=HYPERLINK(\".\\Exhibits\\\"&A2&\".pdf\",\n  \"Open \"&A2&\" (\"&TEXT(B2,\"DD/MM/YYYY\")&\")\")\n\nCols: Bates_ID | Date (DD/MM/YYYY) |\n  Custodian | Tax_Issue | LPP_Flag | Fact",
            "dark_code": False,
        },
        {
            "code": "H5",
            "tone": "navy",
            "tag": "Harvey Prompt",
            "title": "60-second Redline Issues Matrix",
            "why": "Replaces meandering review emails with a partner-ready 5-column Green/Amber/Red negotiation table anchored to Irish statute.",
            "use_case": "Buyer/Seller SPA Tax Deed negotiation turns",
            "label": "Mini-prompt (click to copy)",
            "snippet": "Compare [Counterparty Clause] vs [Irish Tax Deed Playbook]. Output 5 cols: Clause Ref | Shift | RAG (Green/Amber/Red) | Irish Tax Risk (TCA 1997 / SDCA 1999) | Fallback (<=45 words). Flag any cap, de minimis, or 4-yr s.959AA mismatch.",
            "dark_code": True,
        },
        {
            "code": "H6",
            "tone": "slate",
            "tag": "M365 · Hygiene",
            "title": "Lock Track Changes & scrub metadata",
            "why": "Stops counterparties silently toggling off Track Changes on draft Tax Deeds and strips hidden reviewer comments before Revenue filing.",
            "use_case": "Every outbound Tax Deed & ROS / MyEnquiries PDF",
            "label": "M365 2-step checklist (click to copy)",
            "snippet": "Outbound draft:\n  Review > Restrict Editing > Tracked changes\n  > Yes, Start Enforcing Protection\nFinal Revenue PDF / clean filing:\n  File > Info > Check for Issues >\n  Inspect Document > Remove All",
            "dark_code": False,
        },
        {
            "code": "H7",
            "tone": "blush",
            "tag": "LPP · eDiscovery",
            "title": "Bates slip-sheets & non-waiving log",
            "why": "Deleting a privileged solicitor email breaks Bates numbering; over-describing it waives LPP. Insert a slip-sheet and log metadata only.",
            "use_case": "Revenue s.900 / s.902 & Part 40A TAC appeals",
            "label": "Slip-sheet & log schema (click to copy)",
            "snippet": "REV_000042 — Withheld: Legal Advice Privilege (Confidential solicitor/counsel communication re statutory interpretation).\n\nLog: Bates | Date (DD/MM/YYYY) | From Role |\n  To Role | Basis (LAP/Litigation) | Safe Desc",
            "dark_code": True,
        },
        {
            "code": "H8",
            "tone": "glass",
            "tag": "Harvey → M365",
            "title": "Closing-day clawback clock extractor",
            "why": "Extracts hidden 2-yr SDCA s.79/80, 10-yr TCA s.623 & 21-day Revenue clocks into CSV for automatic SharePoint Teams alerts.",
            "use_case": "Post-signing SharePoint obligation tracker",
            "label": "Extraction prompt → CSV (click to copy)",
            "snippet": "Extract every date-bound obligation, notice window, election deadline & statutory clawback trigger. Output CSV: Obligation | Clause | Trigger_Date (DD/MM/YYYY) | Deadline (DD/MM/YYYY) | Statute (TCA/SDCA/VATCA) | Owner | Risk. Quote source.",
            "dark_code": False,
        },
    ]

    cards_html = []
    for h in hacks:
        tone = h["tone"]
        if tone == "navy":
            cls = "m3-bento m3-bento-navy"
            card_st = (
                "background:linear-gradient(155deg,#0f172a 0%,#16243d 100%);"
                "border:1px solid rgba(52,213,208,0.24);"
                "box-shadow:0 2px 6px rgba(15,23,42,0.12),0 14px 28px -12px rgba(15,23,42,0.34),inset 0 1px 0 rgba(255,255,255,0.14);"
                "border-radius:16px;padding:9.5px 10.5px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-width:0;min-height:0;overflow:hidden;color:#f8fafc;"
            )
            badge_st = "background:#34d5d0;color:#0f172a;"
            tag_st = "color:#d2f4f2;background:rgba(255,255,255,0.09);border:1px solid rgba(255,255,255,0.14);"
            title_col = "#ffffff"
            why_col = "#cbd5e1"
            use_st = "background:rgba(255,255,255,0.08);border:1px solid rgba(52,213,208,0.20);border-radius:8px;padding:3.5px 7px;font-size:7.4px;color:#e2e8f0;line-height:1.34;"
            use_lbl = "#34d5d0"
            box_style = "background:rgba(255,255,255,0.08);color:#f1f5f9;border:1px solid rgba(255,255,255,0.14);"
            lbl_color = "#ff7eb6"
        elif tone == "teal":
            cls = "m3-bento m3-bento-teal"
            card_st = (
                "background:linear-gradient(155deg,rgba(210,244,242,0.56) 0%,rgba(255,255,255,0.88) 65%);"
                "border:1px solid rgba(21,94,117,0.16);"
                "box-shadow:0 1px 2px rgba(15,23,42,0.04),0 10px 22px -12px rgba(21,94,117,0.16),inset 0 1px 0 rgba(255,255,255,0.92);"
                "border-radius:16px;padding:9.5px 10.5px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-width:0;min-height:0;overflow:hidden;"
            )
            badge_st = "background:#155e75;color:#ffffff;"
            tag_st = "color:#0b3948;background:rgba(255,255,255,0.80);border:1px solid rgba(21,94,117,0.15);"
            title_col = "#0f172a"
            why_col = "#334155"
            use_st = "background:rgba(255,255,255,0.78);border:1px solid rgba(21,94,117,0.14);border-radius:8px;padding:3.5px 7px;font-size:7.4px;color:#334155;line-height:1.34;"
            use_lbl = "#155e75"
            box_style = "background:rgba(255,255,255,0.82);color:#0f172a;border:1px solid rgba(21,94,117,0.16);"
            lbl_color = "#155e75"
        elif tone == "blush":
            cls = "m3-bento m3-bento-blush"
            card_st = (
                "background:linear-gradient(155deg,rgba(255,228,239,0.58) 0%,rgba(255,255,255,0.88) 65%);"
                "border:1px solid rgba(184,37,104,0.18);"
                "box-shadow:0 1px 2px rgba(15,23,42,0.04),0 10px 22px -12px rgba(184,37,104,0.14),inset 0 1px 0 rgba(255,255,255,0.92);"
                "border-radius:16px;padding:9.5px 10.5px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-width:0;min-height:0;overflow:hidden;"
            )
            badge_st = "background:#ffe4ef;color:#6b123b;border:1px solid rgba(184,37,104,0.28);"
            tag_st = "color:#6b123b;background:rgba(255,255,255,0.80);border:1px solid rgba(184,37,104,0.16);"
            title_col = "#0f172a"
            why_col = "#334155"
            use_st = "background:rgba(255,255,255,0.78);border:1px solid rgba(184,37,104,0.14);border-radius:8px;padding:3.5px 7px;font-size:7.4px;color:#334155;line-height:1.34;"
            use_lbl = "#9d1c58"
            box_style = "background:#0f172a;color:#e2e8f0;border:1px solid #1e293b;"
            lbl_color = "#ff7eb6"
        elif tone == "slate":
            cls = "m3-bento m3-bento-slate"
            card_st = (
                "background:linear-gradient(155deg,rgba(241,245,249,0.92) 0%,rgba(255,255,255,0.86) 100%);"
                "border:1px solid rgba(15,23,42,0.09);"
                "box-shadow:0 1px 2px rgba(15,23,42,0.04),0 10px 22px -12px rgba(15,23,42,0.10),inset 0 1px 0 rgba(255,255,255,0.92);"
                "border-radius:16px;padding:9.5px 10.5px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-width:0;min-height:0;overflow:hidden;"
            )
            badge_st = "background:#0f172a;color:#34d5d0;"
            tag_st = "color:#334155;background:rgba(255,255,255,0.84);border:1px solid rgba(15,23,42,0.08);"
            title_col = "#0f172a"
            why_col = "#475569"
            use_st = "background:rgba(255,255,255,0.82);border:1px solid rgba(15,23,42,0.07);border-radius:8px;padding:3.5px 7px;font-size:7.4px;color:#334155;line-height:1.34;"
            use_lbl = "#0f172a"
            box_style = "background:rgba(255,255,255,0.88);color:#0f172a;border:1px solid rgba(15,23,42,0.10);"
            lbl_color = "#155e75"
        else:
            cls = "m3-bento m3-bento-glass"
            card_st = (
                "background:rgba(255,255,255,0.86);"
                "border:1px solid rgba(15,23,42,0.09);"
                "box-shadow:0 1px 2px rgba(15,23,42,0.04),0 10px 22px -12px rgba(15,23,42,0.11),inset 0 1px 0 rgba(255,255,255,0.94);"
                "border-radius:16px;padding:9.5px 10.5px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-width:0;min-height:0;overflow:hidden;"
            )
            badge_st = "background:#0f172a;color:#34d5d0;"
            tag_st = "color:#475569;background:rgba(241,245,249,0.9);border:1px solid rgba(15,23,42,0.08);"
            title_col = "#0f172a"
            why_col = "#475569"
            use_st = "background:rgba(241,245,249,0.80);border:1px solid rgba(15,23,42,0.07);border-radius:8px;padding:3.5px 7px;font-size:7.4px;color:#334155;line-height:1.34;"
            use_lbl = "#0f172a"
            box_style = "background:#0f172a;color:#e2e8f0;border:1px solid #1e293b;" if h["dark_code"] else "background:rgba(241,245,249,0.86);color:#0f172a;border:1px solid rgba(15,23,42,0.09);"
            lbl_color = "#34d5d0" if h["dark_code"] else "#155e75"

        cards_html.append(
            f"""
    <div class="{cls}" style="{card_st}">
      <div style="display:flex;flex-direction:column;gap:4.5px;min-width:0;">
        <div style="display:flex;align-items:center;justify-content:space-between;gap:5px;">
          <span style="{badge_st}font-family:'DM Sans',sans-serif;font-size:9px;font-weight:600;padding:2px 7.5px;border-radius:8px;">{h['code']}</span>
          <span style="font-family:'DM Sans',sans-serif;font-size:7.4px;font-weight:500;{tag_st}border-radius:7px;padding:1.5px 6px;">{_esc(h['tag'])}</span>
        </div>
        <div style="font-family:'DM Sans',sans-serif;font-size:10.6px;font-weight:600;color:{title_col};line-height:1.22;">{_esc(h['title'])}</div>
        <div style="font-size:8.1px;line-height:1.4;color:{why_col};">{_esc(h['why'])}</div>
        <div style="{use_st}">
          <strong style="color:{use_lbl};">Best for:</strong> {_esc(h['use_case'])}
        </div>
      </div>
      <div class="copy-snippet" data-copy="{_esc(h['snippet'])}" style="{box_style}border-radius:11px;padding:7px 8.5px;display:flex;flex-direction:column;gap:3px;">
        <div style="font-family:'DM Sans',sans-serif;font-size:7.3px;font-weight:600;color:{lbl_color};">{_esc(h['label'])}</div>
        <pre style="font-family:'Roboto Mono',monospace;font-size:7.2px;line-height:1.4;white-space:pre-wrap;word-break:break-word;margin:0;color:inherit;">{_esc(h['snippet'])}</pre>
      </div>
    </div>"""
        )

    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix H · Legal-ops micro-tricks &amp; everyday hacks</span><span class="pg">69 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:9px;">
    <div class="pat-num">L2</div>
    <div>
      <div class="kicker">Zero-Licence Desk Craft · Word, Excel, PyMuPDF, M365 &amp; Enterprise AI</div>
      <h1>Eight Legal-Ops Micro-Tricks &amp; Desk Hacks</h1>
    </div>
    <p class="deck">Copy-ready habits that eliminate redline noise, fake PDF redactions, and hidden statutory traps — click any snippet box in the interactive web app to copy instantly.</p>
  </div>

  <!-- 4x2 Rhythmic Material 3 Tonal Bento Matrix -->
  <div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));grid-template-rows:repeat(2,minmax(0,1fr));gap:10px;flex:1;min-height:0;min-width:0;">
    {"".join(cards_html)}
  </div>

  <!-- Frosted Navy Utility Pill Dock -->
  <div style="margin-top:9px;background:linear-gradient(90deg,#0f172a 0%,#16243d 100%);color:#e2e8f0;border:1px solid rgba(52,213,208,0.22);box-shadow:0 6px 18px -8px rgba(15,23,42,0.28),inset 0 1px 0 rgba(255,255,255,0.12);border-radius:14px;padding:7px 14px;display:flex;justify-content:space-between;align-items:center;font-size:8.2px;">
    <span><strong style="color:#34d5d0;">Rule of thumb:</strong> Run <strong style="color:#ffffff;">H1 + H2</strong> before every Partner sign-off, <strong style="color:#ffffff;">H3 + H6 + H7</strong> before every Revenue Commissioners submission, and <strong style="color:#ffffff;">H8</strong> on every closing day.</span>
    <span style="background:#ff7eb6;color:#0f172a;font-family:'DM Sans',sans-serif;font-weight:600;font-size:7.8px;padding:2px 9px;border-radius:999px;white-space:nowrap;">Click any snippet to copy</span>
  </div>
</div>
"""


def _spread_l3(total_pages: int = 70) -> str:
    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-rev">Reviewer</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix H · Applied Irish tax blueprint</span><span class="pg">70 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:8px;">
    <div class="pat-num">L3</div>
    <div>
      <div class="kicker">End-to-End Execution · Snapping L1 Patterns &amp; L2 Hacks Into Live Tax Work</div>
      <h1>Applied Blueprint: Tax Deeds, SPAs &amp; Audits</h1>
    </div>
    <p class="deck">Three production Irish tax workflows — M&amp;A share sales, group reorganisations, and Revenue Level 2/3 interventions — wired to five automated statutory clocks.</p>
  </div>

  <!-- Frosted Glass 4-Stage Swimlane Matrix -->
  <div class="m3-bento m3-bento-glass" style="background:rgba(255,255,255,0.74);border:1px solid rgba(15,23,42,0.08);box-shadow:0 1px 2px rgba(15,23,42,0.04),0 8px 20px -10px rgba(15,23,42,0.09),inset 0 1px 0 rgba(255,255,255,0.92);border-radius:16px;padding:7px 10px;margin-bottom:9px;">
    <svg viewBox="0 0 1016 146" fill="none" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:142px;display:block;font-family:'DM Sans','Roboto',sans-serif;">
      <!-- Stage Column Headers -->
      <rect x="176" y="2" width="198" height="22" rx="9" fill="#0f172a"/>
      <text x="275" y="16" text-anchor="middle" font-size="8.6" font-weight="600" fill="#34d5d0">1 · Ingest &amp; extract</text>
      <rect x="386" y="2" width="198" height="22" rx="9" fill="#155e75"/>
      <text x="485" y="16" text-anchor="middle" font-size="8.6" font-weight="600" fill="#ffffff">2 · Playbook, diff &amp; LPP</text>
      <rect x="596" y="2" width="198" height="22" rx="9" fill="#0f172a"/>
      <text x="695" y="16" text-anchor="middle" font-size="8.6" font-weight="600" fill="#ff7eb6">3 · Scrub, redact &amp; pack</text>
      <rect x="806" y="2" width="206" height="22" rx="9" fill="#155e75"/>
      <text x="909" y="16" text-anchor="middle" font-size="8.6" font-weight="600" fill="#d2f4f2">4 · Verify &amp; monitor</text>

      <!-- Lane A: M&A Tax Deed & SPA -->
      <rect x="2" y="30" width="164" height="34" rx="11" fill="#d2f4f2" stroke="#155e75" stroke-width="1"/>
      <text x="12" y="45" font-size="9.2" font-weight="600" fill="#0b3948">A · M&amp;A Tax Deed &amp; SPA</text>
      <text x="12" y="57.5" font-size="7.6" fill="#155e75">Share sale · s.959AA · 1% Stamp</text>
      <rect x="176" y="30" width="198" height="34" rx="11" fill="#ffffff" stroke="#dbe4ee" stroke-width="1"/>
      <text x="186" y="45" font-size="8.4" font-weight="600" fill="#0f172a">Vault CT1 / VAT3 / R&amp;D matrix</text>
      <text x="186" y="57" font-size="7.4" fill="#475569">L1-01 · Loss pools (s.396A/B)</text>
      <path d="M374 47 L386 47" stroke="#155e75" stroke-width="1.6"/>
      <rect x="386" y="30" width="198" height="34" rx="11" fill="#ffffff" stroke="#dbe4ee" stroke-width="1"/>
      <text x="396" y="45" font-size="8.4" font-weight="600" fill="#0f172a">3-tier Buyer playbook + H5</text>
      <text x="396" y="57" font-size="7.4" fill="#475569">L1-02 · Caps, basket &amp; 5-yr window</text>
      <path d="M584 47 L596 47" stroke="#155e75" stroke-width="1.6"/>
      <rect x="596" y="30" width="198" height="34" rx="11" fill="#ffffff" stroke="#dbe4ee" stroke-width="1"/>
      <text x="606" y="45" font-size="8.4" font-weight="600" fill="#0f172a">v5 vs. v1 blackline + H6 lock</text>
      <text x="606" y="57" font-size="7.4" fill="#475569">L1-03 + H1/H2 · Defined terms</text>
      <path d="M794 47 L806 47" stroke="#155e75" stroke-width="1.6"/>
      <rect x="806" y="30" width="206" height="34" rx="11" fill="#ffffff" stroke="#155e75" stroke-width="1"/>
      <text x="816" y="45" font-size="8.4" font-weight="600" fill="#155e75">Post-closing claim radar (H8)</text>
      <text x="816" y="57" font-size="7.4" fill="#475569">L1-06 · 60/30d notice alerts</text>

      <!-- Lane B: Group Reorganisation -->
      <rect x="2" y="70" width="164" height="34" rx="11" fill="#0f172a"/>
      <text x="12" y="85" font-size="9.2" font-weight="600" fill="#34d5d0">B · Group Reorganisation</text>
      <text x="12" y="97.5" font-size="7.6" fill="#cbd5e1">s.615 / s.626B · SDCA s.79/80</text>
      <rect x="176" y="70" width="198" height="34" rx="11" fill="#ffffff" stroke="#dbe4ee" stroke-width="1"/>
      <text x="186" y="85" font-size="8.4" font-weight="600" fill="#0f172a">Step-plan vs. draft deeds diff</text>
      <text x="186" y="97" font-size="7.4" fill="#475569">L1-03 · Sequence, cash boot, dates</text>
      <path d="M374 87 L386 87" stroke="#0f172a" stroke-width="1.6"/>
      <rect x="386" y="70" width="198" height="34" rx="11" fill="#ffffff" stroke="#dbe4ee" stroke-width="1"/>
      <text x="396" y="85" font-size="8.4" font-weight="600" fill="#0f172a">TDM &amp; bona fide cite audit</text>
      <text x="396" y="97" font-size="7.4" fill="#475569">L1-06 · VATCA TOGC &amp; clearances</text>
      <path d="M584 87 L596 87" stroke="#0f172a" stroke-width="1.6"/>
      <rect x="596" y="70" width="198" height="34" rx="11" fill="#ffffff" stroke="#dbe4ee" stroke-width="1"/>
      <text x="606" y="85" font-size="8.4" font-weight="600" fill="#0f172a">Bates closing defence E-Bible</text>
      <text x="606" y="97" font-size="7.4" fill="#475569">L1-04 · REORG_000001 + CRO/ROS</text>
      <path d="M794 87 L806 87" stroke="#0f172a" stroke-width="1.6"/>
      <rect x="806" y="70" width="206" height="34" rx="11" fill="#ffffff" stroke="#0f172a" stroke-width="1"/>
      <text x="816" y="85" font-size="8.4" font-weight="600" fill="#0f172a">Clawback guardrail locks (H8)</text>
      <text x="816" y="97" font-size="7.4" fill="#475569">2-yr s.79/80 · 12-mo s.626B · 10-yr s.623</text>

      <!-- Lane C: Revenue Level 2 / 3 Intervention -->
      <rect x="2" y="110" width="164" height="34" rx="11" fill="#ffe4ef" stroke="#ff7eb6" stroke-width="1"/>
      <text x="12" y="125" font-size="9.2" font-weight="600" fill="#6b123b">C · Revenue Level 2 / 3</text>
      <text x="12" y="137.5" font-size="7.6" fill="#9d1c58">Code of Practice · s.900 / s.902</text>
      <rect x="176" y="110" width="198" height="34" rx="11" fill="#ffffff" stroke="#dbe4ee" stroke-width="1"/>
      <text x="186" y="125" font-size="8.4" font-weight="600" fill="#0f172a">Day 1–3 Bates chronology</text>
      <text x="186" y="137" font-size="7.4" fill="#475569">L1-01 + H4 · Quantify ahead of Day 21</text>
      <path d="M374 127 L386 127" stroke="#b82568" stroke-width="1.6"/>
      <rect x="386" y="110" width="198" height="34" rx="11" fill="#ffffff" stroke="#dbe4ee" stroke-width="1"/>
      <text x="396" y="125" font-size="8.4" font-weight="600" fill="#0f172a">LPP slip-sheets &amp; safe log</text>
      <text x="396" y="137" font-size="7.4" fill="#475569">L1-05 + H7 · Separate TAC appeal files</text>
      <path d="M584 127 L596 127" stroke="#b82568" stroke-width="1.6"/>
      <rect x="596" y="110" width="198" height="34" rx="11" fill="#ffffff" stroke="#dbe4ee" stroke-width="1"/>
      <text x="606" y="125" font-size="8.4" font-weight="600" fill="#0f172a">True PDF burn + metadata scrub</text>
      <text x="606" y="137" font-size="7.4" fill="#475569">H3 + H6 · Zero fake redactions / PPSNs</text>
      <path d="M794 127 L806 127" stroke="#b82568" stroke-width="1.6"/>
      <rect x="806" y="110" width="206" height="34" rx="11" fill="#ffffff" stroke="#b82568" stroke-width="1"/>
      <text x="816" y="125" font-size="8.4" font-weight="600" fill="#9d1c58">Day 21/28 disclosure binder</text>
      <text x="816" y="137" font-size="7.4" fill="#475569">L1-04/06 · ROS / MyEnquiries pack</text>
    </svg>
  </div>

  <!-- Asymmetric 3-Column Tonal Bento Execution Track Cards -->
  <div style="display:grid;grid-template-columns:minmax(0,1.02fr) minmax(0,1.02fr) minmax(0,1.08fr);gap:11px;flex:1;min-height:0;min-width:0;margin-bottom:9px;">
    <!-- Track A: Teal-Mist Frosted Glass Bento -->
    <div class="m3-bento m3-bento-teal" style="background:linear-gradient(155deg,rgba(210,244,242,0.56) 0%,rgba(255,255,255,0.88) 65%);border:1px solid rgba(21,94,117,0.16);box-shadow:0 1px 2px rgba(15,23,42,0.04),0 10px 24px -12px rgba(21,94,117,0.16),inset 0 1px 0 rgba(255,255,255,0.92);border-radius:16px;padding:10px 11.5px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;">
      <div style="display:flex;flex-direction:column;gap:5.5px;">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <span style="font-family:'DM Sans',sans-serif;font-size:10.8px;font-weight:600;color:#0f172a;">A · M&amp;A Tax Deed &amp; SPA</span>
          <span style="background:#155e75;color:#ffffff;font-family:'DM Sans',sans-serif;font-size:7.3px;font-weight:600;padding:2px 7.5px;border-radius:8px;">Share sale</span>
        </div>
        <div style="background:rgba(255,255,255,0.80);border:1px solid rgba(21,94,117,0.14);border-radius:10px;padding:5.5px 8px;font-size:7.8px;line-height:1.4;color:#334155;">
          <strong style="color:#155e75;">Irish stakes:</strong> Buyer inherits open 4-year Revenue windows (TCA 1997 s.959AA), historic CT1/VAT3/PAYE liabilities &amp; 1% Share Stamp Duty.
        </div>
        <div style="font-size:8.3px;line-height:1.44;color:#1e293b;display:flex;flex-direction:column;gap:5px;">
          <div><strong style="color:#155e75;">✓</strong> Load 4 yrs CT1, VAT3, PAYE &amp; s.766/s.766C R&amp;D files into Vault Review Table (<code>L1-01</code>).</div>
          <div><strong style="color:#155e75;">✓</strong> Score Seller Tax Deed vs. 3-tier Buyer playbook (<code>L1-02</code> + <code>H5</code>) for 5-yr s.959AA claim window &amp; dispute conduct.</div>
          <div><strong style="color:#155e75;">✓</strong> Run v5-vs-v1 blackline (<code>H1</code>), wildcard defined-term audit (<code>H2</code>) &amp; lock Track Changes outbound (<code>H6</code>).</div>
          <div><strong style="color:#155e75;">✓</strong> Extract Completion Date (DD/MM/YYYY) claim notice cut-offs into SharePoint alerts (<code>H8</code>).</div>
        </div>
      </div>
      <div style="background:rgba(255,255,255,0.82);border:1px solid rgba(21,94,117,0.14);border-radius:10px;padding:5.5px 9px;display:flex;justify-content:space-between;align-items:center;font-size:7.9px;">
        <span style="color:#475569;">First-pass Tax Deed review</span>
        <strong style="color:#155e75;font-family:'DM Sans',sans-serif;">~6 hrs → ~45 mins</strong>
      </div>
    </div>

    <!-- Track B: Frosted Elevated White Bento -->
    <div class="m3-bento m3-bento-glass" style="background:rgba(255,255,255,0.88);border:1px solid rgba(15,23,42,0.09);box-shadow:0 1px 2px rgba(15,23,42,0.04),0 10px 24px -12px rgba(15,23,42,0.11),inset 0 1px 0 rgba(255,255,255,0.95);border-radius:16px;padding:10px 11.5px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;">
      <div style="display:flex;flex-direction:column;gap:5.5px;">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <span style="font-family:'DM Sans',sans-serif;font-size:10.8px;font-weight:600;color:#0f172a;">B · Group Reorganisation</span>
          <span style="background:#0f172a;color:#34d5d0;font-family:'DM Sans',sans-serif;font-size:7.3px;font-weight:600;padding:2px 7.5px;border-radius:8px;">s.615 / s.79</span>
        </div>
        <div style="background:rgba(241,245,249,0.82);border:1px solid rgba(15,23,42,0.07);border-radius:10px;padding:5.5px 8px;font-size:7.8px;line-height:1.4;color:#334155;">
          <strong style="color:#0f172a;">Irish stakes:</strong> One drafting slip or early exit triggers 2-yr Stamp Duty clawbacks (1%–7.5%) or 10-yr s.623 CGT de-grouping charges (33%).
        </div>
        <div style="font-size:8.3px;line-height:1.44;color:#1e293b;display:flex;flex-direction:column;gap:5px;">
          <div><strong style="color:#0f172a;">✓</strong> Diff Asset Transfer Deed, Share-for-Share &amp; Board Minutes vs. Step Plan (<code>L1-03</code>) — zero accidental cash boot.</div>
          <div><strong style="color:#0f172a;">✓</strong> Verify TCA s.586/s.615/s.626B, SDCA s.79/80, VATCA TOGC (s.20(2)(c) &amp; s.26(2)) &amp; Revenue TDMs (<code>L1-06</code>).</div>
          <div><strong style="color:#0f172a;">✓</strong> Compile metadata-scrubbed, Bates-stamped Defence E-Bible (<code>REORG_000001</code>) with CRO &amp; ROS certs (<code>L1-04</code>).</div>
          <div><strong style="color:#0f172a;">✓</strong> Wire 2-yr Stamp Duty, 12-mo s.626B &amp; 10-yr s.623 de-grouping guardrails (<code>H8</code>).</div>
        </div>
      </div>
      <div style="background:rgba(241,245,249,0.88);border:1px solid rgba(15,23,42,0.07);border-radius:10px;padding:5.5px 9px;display:flex;justify-content:space-between;align-items:center;font-size:7.9px;">
        <span style="color:#475569;">Audit-ready defence E-Bible</span>
        <strong style="color:#0f172a;font-family:'DM Sans',sans-serif;">2 days → 15 mins</strong>
      </div>
    </div>

    <!-- Track C: Rose-Blush Risk Glass Bento -->
    <div class="m3-bento m3-bento-blush" style="background:linear-gradient(155deg,rgba(255,228,239,0.58) 0%,rgba(255,255,255,0.88) 65%);border:1px solid rgba(184,37,104,0.18);box-shadow:0 1px 2px rgba(15,23,42,0.04),0 10px 24px -12px rgba(184,37,104,0.14),inset 0 1px 0 rgba(255,255,255,0.92);border-radius:16px;padding:10px 11.5px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;">
      <div style="display:flex;flex-direction:column;gap:5.5px;">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <span style="font-family:'DM Sans',sans-serif;font-size:10.8px;font-weight:600;color:#0f172a;">C · Revenue Level 2 / 3 Audit</span>
          <span style="background:#ffe4ef;color:#6b123b;border:1px solid rgba(184,37,104,0.28);font-family:'DM Sans',sans-serif;font-size:7.3px;font-weight:600;padding:1.5px 7.5px;border-radius:8px;">Intervention</span>
        </div>
        <div style="background:rgba(255,255,255,0.82);border:1px solid rgba(184,37,104,0.15);border-radius:10px;padding:5.5px 8px;font-size:7.8px;line-height:1.4;color:#6b123b;">
          <strong style="color:#9d1c58;">Irish stakes:</strong> Level 2 starts a hard 28-day clock (21-day Notice of Intention for +60d) to secure penalty mitigation &amp; non-publication.
        </div>
        <div style="font-size:8.3px;line-height:1.44;color:#1e293b;display:flex;flex-direction:column;gap:5px;">
          <div><strong style="color:#b82568;">✓</strong> Build Day 1–3 Vault matrix + clickable Bates chronology (<code>H4</code>) ahead of the Day 21 Notice of Intention.</div>
          <div><strong style="color:#b82568;">✓</strong> Separate producible compliance files from solicitor LPP &amp; Part 40A TAC appeal advice via slip-sheets (<code>H7</code>).</div>
          <div><strong style="color:#b82568;">✓</strong> Burn third-party PPSNs via PyMuPDF (<code>H3</code>), run Ctrl+A leak test &amp; scrub hidden comments (<code>H6</code>).</div>
          <div><strong style="color:#b82568;">✓</strong> Pinpoint-verify every TDM, eBrief &amp; TAC s.949AO cite before Day 28 (or +60d) ROS/MyEnquiries filing.</div>
        </div>
      </div>
      <div style="background:rgba(255,255,255,0.84);border:1px solid rgba(184,37,104,0.16);border-radius:10px;padding:5.5px 9px;display:flex;justify-content:space-between;align-items:center;font-size:7.9px;">
        <span style="color:#6b123b;">Forensic prep &amp; LPP control</span>
        <strong style="color:#9d1c58;font-family:'DM Sans',sans-serif;">3 weeks → 5 days</strong>
      </div>
    </div>
  </div>

  <!-- Frosted Midnight Navy 5-Clock Bento Dock -->
  <div style="background:linear-gradient(135deg,#0f172a 0%,#15233c 100%);border:1px solid rgba(52,213,208,0.22);box-shadow:0 8px 24px -10px rgba(15,23,42,0.34),inset 0 1px 0 rgba(255,255,255,0.12);border-radius:16px;padding:8px 12px;color:#f8fafc;">
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">
      <span style="font-family:'DM Sans',sans-serif;font-size:9px;font-weight:600;color:#34d5d0;">Five Irish statutory clocks to wire into SharePoint + Power Automate</span>
      <span style="font-size:7.8px;color:#94a3b8;">Extract on Completion / Notification day (DD/MM/YYYY) · Pair with Pattern 14 &amp; Z1</span>
    </div>
    <div style="display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px;">
      <div class="l3-clock-bento" style="background:rgba(255,255,255,0.07);border:1px solid rgba(255,255,255,0.12);box-shadow:inset 0 1px 0 rgba(255,255,255,0.14);border-radius:11px;padding:5.5px 8px;">
        <div style="font-family:'DM Sans',sans-serif;font-size:10px;font-weight:600;color:#ff7eb6;">21 / 28 days</div>
        <div style="font-size:7.5px;font-weight:500;color:#ffffff;margin:1px 0;">Revenue Level 2</div>
        <div style="font-size:7.1px;line-height:1.3;color:#cbd5e1;">Notice of Intention (+60d) &amp; Prompted Disclosure</div>
      </div>
      <div class="l3-clock-bento" style="background:rgba(255,255,255,0.07);border:1px solid rgba(255,255,255,0.12);box-shadow:inset 0 1px 0 rgba(255,255,255,0.14);border-radius:11px;padding:5.5px 8px;">
        <div style="font-family:'DM Sans',sans-serif;font-size:10px;font-weight:600;color:#34d5d0;">12 months</div>
        <div style="font-size:7.5px;font-weight:500;color:#ffffff;margin:1px 0;">TCA 1997 s.626B</div>
        <div style="font-size:7.1px;line-height:1.3;color:#cbd5e1;">≥5% holding &amp; trading test before exit</div>
      </div>
      <div class="l3-clock-bento" style="background:rgba(255,255,255,0.07);border:1px solid rgba(255,255,255,0.12);box-shadow:inset 0 1px 0 rgba(255,255,255,0.14);border-radius:11px;padding:5.5px 8px;">
        <div style="font-family:'DM Sans',sans-serif;font-size:10px;font-weight:600;color:#34d5d0;">2 years</div>
        <div style="font-size:7.5px;font-weight:500;color:#ffffff;margin:1px 0;">SDCA 1999 s.79/80</div>
        <div style="font-size:7.1px;line-height:1.3;color:#cbd5e1;">Stamp Duty association clawback guardrail</div>
      </div>
      <div class="l3-clock-bento" style="background:rgba(255,255,255,0.07);border:1px solid rgba(255,255,255,0.12);box-shadow:inset 0 1px 0 rgba(255,255,255,0.14);border-radius:11px;padding:5.5px 8px;">
        <div style="font-family:'DM Sans',sans-serif;font-size:10px;font-weight:600;color:#ff7eb6;">4 yrs (+1 yr)</div>
        <div style="font-size:7.5px;font-weight:500;color:#ffffff;margin:1px 0;">TCA 1997 s.959AA</div>
        <div style="font-size:7.1px;line-height:1.3;color:#cbd5e1;">Set SPA Tax Deed claim period to 5 years</div>
      </div>
      <div class="l3-clock-bento" style="background:rgba(255,255,255,0.07);border:1px solid rgba(255,255,255,0.12);box-shadow:inset 0 1px 0 rgba(255,255,255,0.14);border-radius:11px;padding:5.5px 8px;">
        <div style="font-family:'DM Sans',sans-serif;font-size:10px;font-weight:600;color:#34d5d0;">10 years</div>
        <div style="font-size:7.5px;font-weight:500;color:#ffffff;margin:1px 0;">TCA 1997 s.623</div>
        <div style="font-size:7.1px;line-height:1.3;color:#cbd5e1;">CGT de-grouping exit lock on asset sub</div>
      </div>
    </div>
  </div>
</div>
"""


def _spread_py(total_pages: int = 71) -> str:
    runtimes = [
        {
            "num": "01",
            "tone": "teal",
            "title": "Harvey (Built-in Python Sandbox)",
            "badge": "Zero IT install",
            "desc": "Harvey includes a secure Python sandbox that executes code directly on uploaded scrubbed CSVs, ledgers & PDFs — combining LLM legal/tax reasoning with deterministic Python math.",
            "label": "Harvey sandbox prompt (click to copy)",
            "snippet": "Run Python in your sandbox on this scrubbed VAT ledger: group by VATCA 2010 rate (23%/13.5%/9%/0%), isolate s.60 blocked hospitality, tie out T1/T2/T3 to €0.00, export Excel.",
        },
        {
            "num": "02",
            "tone": "glass",
            "title": "Microsoft Excel (=PY() in M365)",
            "badge": "Native .xlsx",
            "desc": "Run native Python (pandas, numpy, matplotlib) directly inside Excel cells with zero local install — your workpaper stays 100% inside the team's workbook for partner review.",
            "label": "Excel =PY() cell formula (click to copy)",
            "snippet": 'df = xl("tbl_VAT[#All]", headers=True)\ndf.groupby("Rate")["VAT_EUR"].sum().round(2)',
        },
        {
            "num": "03",
            "tone": "blush",
            "title": "Alteryx Designer (Python Tool)",
            "badge": "Canvas node",
            "desc": "Drop the native Python Tool into an Alteryx workflow whenever standard tools hit a ceiling — PDF Bates parsing, Irish Mod-23 PPSN validation, or custom ROS XML schema checks.",
            "label": "Alteryx Python node (click to copy)",
            "snippet": 'df = Alteryx.read("#1")\ndf["PPSN_OK"] = df["PPSN"].map(ppsn_mod23_ok)\nAlteryx.write(df, 1)',
        },
        {
            "num": "04",
            "tone": "slate",
            "title": "Local / Cloud Python (Batch & CI)",
            "badge": "Full scale",
            "desc": "Graduate repeatable monthly builds to local or cloud Python for 100+ PDF Bates closing E-Bibles (PyMuPDF), true redaction doc.scrub() burns, and automated pytest regression packs.",
            "label": "Batch & Golden Test CLI (click to copy)",
            "snippet": "pytest tests/golden_ugly_pack.py -v\npython3 -m tax_starter.bates_bible --scrub --in ./pack/",
        },
    ]

    runtime_cards = []
    for r in runtimes:
        tone = r["tone"]
        if tone == "teal":
            cls = "m3-bento m3-bento-teal"
            card_st = (
                "background:linear-gradient(155deg,rgba(210,244,242,0.56) 0%,rgba(255,255,255,0.88) 65%);"
                "border:1px solid rgba(21,94,117,0.16);"
                "box-shadow:0 1px 2px rgba(15,23,42,0.04),0 10px 22px -12px rgba(21,94,117,0.16),inset 0 1px 0 rgba(255,255,255,0.92);"
            )
            num_st = "background:#155e75;color:#ffffff;"
            badge_st = "background:rgba(255,255,255,0.82);color:#0b3948;border:1px solid rgba(21,94,117,0.16);"
            code_st = "background:#0f172a;color:#e2e8f0;border:1px solid #1e293b;"
            lbl_col = "#34d5d0"
        elif tone == "blush":
            cls = "m3-bento m3-bento-blush"
            card_st = (
                "background:linear-gradient(155deg,rgba(255,228,239,0.58) 0%,rgba(255,255,255,0.88) 65%);"
                "border:1px solid rgba(184,37,104,0.18);"
                "box-shadow:0 1px 2px rgba(15,23,42,0.04),0 10px 22px -12px rgba(184,37,104,0.14),inset 0 1px 0 rgba(255,255,255,0.92);"
            )
            num_st = "background:#ffe4ef;color:#6b123b;border:1px solid rgba(184,37,104,0.28);"
            badge_st = "background:rgba(255,255,255,0.82);color:#6b123b;border:1px solid rgba(184,37,104,0.16);"
            code_st = "background:#0f172a;color:#e2e8f0;border:1px solid #1e293b;"
            lbl_col = "#ff7eb6"
        elif tone == "slate":
            cls = "m3-bento m3-bento-slate"
            card_st = (
                "background:linear-gradient(155deg,rgba(241,245,249,0.92) 0%,rgba(255,255,255,0.86) 100%);"
                "border:1px solid rgba(15,23,42,0.09);"
                "box-shadow:0 1px 2px rgba(15,23,42,0.04),0 10px 22px -12px rgba(15,23,42,0.10),inset 0 1px 0 rgba(255,255,255,0.92);"
            )
            num_st = "background:#0f172a;color:#34d5d0;"
            badge_st = "background:rgba(255,255,255,0.86);color:#334155;border:1px solid rgba(15,23,42,0.09);"
            code_st = "background:rgba(255,255,255,0.88);color:#0f172a;border:1px solid rgba(15,23,42,0.10);"
            lbl_col = "#155e75"
        else:
            cls = "m3-bento m3-bento-glass"
            card_st = (
                "background:rgba(255,255,255,0.88);"
                "border:1px solid rgba(15,23,42,0.09);"
                "box-shadow:0 1px 2px rgba(15,23,42,0.04),0 10px 22px -12px rgba(15,23,42,0.11),inset 0 1px 0 rgba(255,255,255,0.94);"
            )
            num_st = "background:#0f172a;color:#34d5d0;"
            badge_st = "background:rgba(241,245,249,0.9);color:#334155;border:1px solid rgba(15,23,42,0.08);"
            code_st = "background:rgba(241,245,249,0.88);color:#0f172a;border:1px solid rgba(15,23,42,0.09);"
            lbl_col = "#155e75"

        runtime_cards.append(
            f"""
    <div class="{cls}" style="{card_st}border-radius:16px;padding:10px 11.5px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-width:0;min-height:0;overflow:hidden;">
      <div style="display:flex;flex-direction:column;gap:4.5px;min-width:0;">
        <div style="display:flex;align-items:center;justify-content:space-between;gap:5px;min-width:0;">
          <div style="display:flex;align-items:center;gap:6.5px;min-width:0;flex:1;">
            <span style="width:22px;height:22px;border-radius:8px;{num_st}display:inline-flex;align-items:center;justify-content:center;font-family:'DM Sans',sans-serif;font-size:9.4px;font-weight:600;flex-shrink:0;">{r['num']}</span>
            <span style="font-family:'DM Sans',sans-serif;font-size:10.5px;font-weight:600;color:#0f172a;line-height:1.18;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">{_esc(r['title'])}</span>
          </div>
          <span style="font-family:'DM Sans',sans-serif;font-size:7.2px;font-weight:600;{badge_st}border-radius:7px;padding:1.5px 6px;white-space:nowrap;flex-shrink:0;">{_esc(r['badge'])}</span>
        </div>
        <div style="font-size:8.1px;line-height:1.42;color:#334155;">{_esc(r['desc'])}</div>
      </div>
      <div class="copy-snippet" data-copy="{_esc(r['snippet'])}" style="{code_st}border-radius:11px;padding:7px 8.5px;display:flex;flex-direction:column;gap:3px;">
        <div style="font-family:'DM Sans',sans-serif;font-size:7.3px;font-weight:600;color:{lbl_col};">{_esc(r['label'])}</div>
        <pre style="font-family:'Roboto Mono',monospace;font-size:7.2px;line-height:1.4;white-space:pre-wrap;word-break:break-word;margin:0;color:inherit;">{_esc(r['snippet'])}</pre>
      </div>
    </div>"""
        )

    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-rev">Reviewer</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix H · Why Python in tax</span><span class="pg">71 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:8px;">
    <div class="pat-num">PY</div>
    <div>
      <div class="kicker">One 20-Line Skill · Runs Natively Inside Harvey Sandbox, Excel =PY(), Alteryx &amp; Local Python</div>
      <h1>Why Python for Irish Tax: Harvey, Alteryx &amp; Excel</h1>
    </div>
    <p class="deck">Advisers don't need to be engineers. LLMs draft the 20-line script, and Python runs Irish VAT3, CT1, and Form 11 math deterministically inside the tools your team already owns.</p>
  </div>

  <!-- Animated Frosted Glass Hub-and-Spokes SVG: One Python Skill -> 4 Tax Runtimes -->
  <div class="m3-bento m3-bento-glass" style="background:rgba(255,255,255,0.74);border:1px solid rgba(15,23,42,0.08);box-shadow:0 1px 2px rgba(15,23,42,0.04),0 8px 20px -10px rgba(15,23,42,0.09),inset 0 1px 0 rgba(255,255,255,0.92);border-radius:16px;padding:7px 10px;margin-bottom:9px;">
    <svg viewBox="0 0 1016 98" fill="none" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:94px;display:block;font-family:'DM Sans','Roboto',sans-serif;">
      <!-- Animated Branch Connectors (Hub -> 4 Runtimes) -->
      <path d="M236 34 C264 34 264 25 296 25" stroke="#155e75" stroke-width="2" stroke-linecap="round"/>
      <path d="M236 64 C264 64 264 73 296 73" stroke="#b82568" stroke-width="2" stroke-linecap="round"/>
      <path d="M626 25 L670 25" stroke="#155e75" stroke-width="2" stroke-linecap="round"/>
      <path d="M626 73 L670 73" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/>
      <polygon points="296,25 289,21 289,29" fill="#155e75"/>
      <polygon points="296,73 289,69 289,77" fill="#b82568"/>
      <polygon points="670,25 663,21 663,29" fill="#155e75"/>
      <polygon points="670,73 663,69 663,77" fill="#0f172a"/>

      <!-- Central Midnight Navy Python Hub -->
      <rect x="4" y="8" width="232" height="82" rx="15" fill="#0f172a"/>
      <rect x="16" y="20" width="36" height="36" rx="11" fill="#1e293b" stroke="#34d5d0" stroke-width="1.2"/>
      <text x="34" y="42" text-anchor="middle" font-size="11.5" font-weight="600" fill="#34d5d0">PY</text>
      <text x="62" y="33" font-size="10.8" font-weight="600" fill="#ffffff">One 20-line Python core</text>
      <text x="62" y="47.5" font-size="8.2" fill="#cbd5e1">pandas · PyMuPDF · pytest</text>
      <rect x="16" y="65" width="208" height="16" rx="7" fill="#155e75"/>
      <text x="120" y="75.8" text-anchor="middle" font-size="7.7" font-weight="600" fill="#d2f4f2">Deterministic €0.00 tax math anywhere</text>

      <!-- Runtime 1: Harvey Sandbox -->
      <rect x="298" y="6" width="328" height="38" rx="12" fill="#ffffff" stroke="#155e75" stroke-width="1.15"/>
      <rect x="308" y="13" width="24" height="24" rx="8" fill="#155e75"/>
      <text x="320" y="28.5" text-anchor="middle" font-size="9.2" font-weight="600" fill="#ffffff">01</text>
      <text x="341" y="22.5" font-size="9.6" font-weight="600" fill="#0f172a">Harvey Sandbox</text>
      <text x="341" y="35" font-size="7.8" fill="#475569">Built-in secure code execution · zero local install</text>
      <rect x="554" y="16" width="62" height="18" rx="7" fill="#d2f4f2"/>
      <text x="585" y="27.5" text-anchor="middle" font-size="7.5" font-weight="600" fill="#0b3948">Browser</text>

      <!-- Runtime 2: Excel =PY() -->
      <rect x="672" y="6" width="340" height="38" rx="12" fill="#ffffff" stroke="#dbe4ee" stroke-width="1.15"/>
      <rect x="682" y="13" width="24" height="24" rx="8" fill="#0f172a"/>
      <text x="694" y="28.5" text-anchor="middle" font-size="9.2" font-weight="600" fill="#34d5d0">02</text>
      <text x="715" y="22.5" font-size="9.6" font-weight="600" fill="#0f172a">Microsoft Excel =PY()</text>
      <text x="715" y="35" font-size="7.8" fill="#475569">Native M365 cells running pandas on live tables</text>
      <rect x="942" y="16" width="60" height="18" rx="7" fill="#eef2f7"/>
      <text x="972" y="27.5" text-anchor="middle" font-size="7.5" font-weight="600" fill="#0f172a">.xlsx</text>

      <!-- Runtime 3: Alteryx Python Tool -->
      <rect x="298" y="54" width="328" height="38" rx="12" fill="#ffffff" stroke="#ff7eb6" stroke-width="1.15"/>
      <rect x="308" y="61" width="24" height="24" rx="8" fill="#ffe4ef"/>
      <text x="320" y="76.5" text-anchor="middle" font-size="9.2" font-weight="600" fill="#6b123b">03</text>
      <text x="341" y="70.5" font-size="9.6" font-weight="600" fill="#0f172a">Alteryx Python Tool</text>
      <text x="341" y="83" font-size="7.8" fill="#475569">Drop-in node inside tax flows · Alteryx.read("#1")</text>
      <rect x="554" y="64" width="62" height="18" rx="7" fill="#ffe4ef"/>
      <text x="585" y="75.5" text-anchor="middle" font-size="7.5" font-weight="600" fill="#6b123b">Workflow</text>

      <!-- Runtime 4: Local / Cloud Python -->
      <rect x="672" y="54" width="340" height="38" rx="12" fill="#ffffff" stroke="#0f172a" stroke-width="1.15"/>
      <rect x="682" y="61" width="24" height="24" rx="8" fill="#d2f4f2"/>
      <text x="694" y="76.5" text-anchor="middle" font-size="9.2" font-weight="600" fill="#0b3948">04</text>
      <text x="715" y="70.5" font-size="9.6" font-weight="600" fill="#0f172a">Local / Cloud Python</text>
      <text x="715" y="83" font-size="7.8" fill="#475569">Batch Bates PDFs, ROS XML pre-flight &amp; pytest</text>
      <rect x="942" y="64" width="60" height="18" rx="7" fill="#0f172a"/>
      <text x="972" y="75.5" text-anchor="middle" font-size="7.5" font-weight="600" fill="#34d5d0">Batch</text>
    </svg>
  </div>

  <!-- Asymmetric Bento Grid: Left Full-Height Navy Anchor + Right 2x2 Tonal Runtime Cards -->
  <div style="display:grid;grid-template-columns:minmax(0,0.92fr) minmax(0,1.04fr) minmax(0,1.04fr);grid-template-rows:repeat(2,minmax(0,1fr));gap:10px;flex:1;min-height:0;min-width:0;">
    <!-- Midnight Navy Anchor Hero Bento (spans 2 rows) -->
    <div class="m3-bento m3-bento-navy" style="grid-row:span 2;background:linear-gradient(155deg,#0f172a 0%,#16243d 100%);border:1px solid rgba(52,213,208,0.24);box-shadow:0 2px 6px rgba(15,23,42,0.12),0 14px 30px -12px rgba(15,23,42,0.34),inset 0 1px 0 rgba(255,255,255,0.14);border-radius:16px;padding:11px 12px;display:flex;flex-direction:column;justify-content:space-between;gap:7px;color:#f8fafc;min-width:0;min-height:0;">
      <div>
        <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:6px;">
          <span style="font-family:'DM Sans',sans-serif;font-size:11.2px;font-weight:600;color:#ffffff;">Why Python beats manual Excel &amp; raw LLMs</span>
        </div>
        <div style="font-size:8px;line-height:1.4;color:#cbd5e1;margin-bottom:8px;">Four structural advantages for Irish VAT3, CT1, Form 11 &amp; Revenue compliance work:</div>

        <div style="display:flex;flex-direction:column;gap:6.5px;">
          <div style="background:rgba(255,255,255,0.07);border:1px solid rgba(52,213,208,0.20);border-radius:11px;padding:6.5px 8.5px;">
            <div style="font-family:'DM Sans',sans-serif;font-size:8.8px;font-weight:600;color:#34d5d0;margin-bottom:2px;">1 · Zero LLM arithmetic drift</div>
            <div style="font-size:7.9px;line-height:1.38;color:#e2e8f0;">Deterministic <code>ROUND(…,2)</code> math wall for VAT3 T1/T2/T3 tie-outs, s.284 Year-8 W&amp;T stops &amp; s.411 <code>MIN(75%)</code> group relief.</div>
          </div>

          <div style="background:rgba(255,255,255,0.07);border:1px solid rgba(255,255,255,0.12);border-radius:11px;padding:6.5px 8.5px;">
            <div style="font-family:'DM Sans',sans-serif;font-size:8.8px;font-weight:600;color:#ff7eb6;margin-bottom:2px;">2 · Breaks the Excel ceiling</div>
            <div style="font-size:7.9px;line-height:1.38;color:#e2e8f0;">Processes 500k+ ERP nominal lines or 300 Revenue PDFs in 2 seconds with zero workbook freezes, broken VLOOKUPs, or date flips.</div>
          </div>

          <div style="background:rgba(255,255,255,0.07);border:1px solid rgba(52,213,208,0.20);border-radius:11px;padding:6.5px 8.5px;">
            <div style="font-family:'DM Sans',sans-serif;font-size:8.8px;font-weight:600;color:#34d5d0;margin-bottom:2px;">3 · 100% auditable &amp; repeatable</div>
            <div style="font-size:7.9px;line-height:1.38;color:#e2e8f0;">Plain-text, Git-versioned logic paired with <code>pytest</code> Golden Ugly Packs — zero hidden hardcoded cell overrides at 11pm.</div>
          </div>

          <div style="background:rgba(255,255,255,0.07);border:1px solid rgba(255,255,255,0.12);border-radius:11px;padding:6.5px 8.5px;">
            <div style="font-family:'DM Sans',sans-serif;font-size:8.8px;font-weight:600;color:#ff7eb6;margin-bottom:2px;">4 · AI writes it, Python runs it</div>
            <div style="font-size:7.9px;line-height:1.38;color:#e2e8f0;">Tax advisers specify the Irish statute; Harvey or an LLM drafts the 20-line script; Python executes with 100% precision.</div>
          </div>
        </div>
      </div>

      <div style="background:rgba(52,213,208,0.12);border:1px solid rgba(52,213,208,0.26);border-radius:10px;padding:5.5px 8.5px;display:flex;justify-content:space-between;align-items:center;font-size:7.6px;">
        <span style="color:#d2f4f2;">Pairs with Pattern 06 (AI/Code Wall)</span>
        <strong style="color:#34d5d0;font-family:'DM Sans',sans-serif;">0% LLM math</strong>
      </div>
    </div>

    {"".join(runtime_cards)}
  </div>

  <!-- Bottom Midnight Navy Rule-of-Thumb Bento Dock -->
  <div style="margin-top:9px;background:linear-gradient(90deg,#0f172a 0%,#16243d 100%);color:#e2e8f0;border:1px solid rgba(52,213,208,0.22);box-shadow:0 6px 18px -8px rgba(15,23,42,0.28),inset 0 1px 0 rgba(255,255,255,0.12);border-radius:14px;padding:7px 14px;display:flex;justify-content:space-between;align-items:center;font-size:8.1px;">
    <span><strong style="color:#34d5d0;">No IT ticket needed to start:</strong> Test your first Python script inside <strong style="color:#ffffff;">Harvey's sandbox</strong> or an <strong style="color:#ffffff;">Excel =PY()</strong> cell today — graduate to <strong style="color:#ffffff;">Alteryx</strong> or <strong style="color:#ffffff;">Local Python</strong> once a team runs it every month.</span>
    <span style="background:#ff7eb6;color:#0f172a;font-family:'DM Sans',sans-serif;font-weight:600;font-size:7.8px;padding:2px 9px;border-radius:999px;white-space:nowrap;">Click any snippet to copy</span>
  </div>
</div>
"""


def build_legal_tech_spreads(total_pages: int = 71) -> str:
    """Return HTML for Appendix H spreads L1 (p.68), L2 (p.69), L3 (p.70), and PY (p.71)."""
    return "\n".join(
        [
            _spread_l1(total_pages=total_pages),
            _spread_l2(total_pages=total_pages),
            _spread_l3(total_pages=total_pages),
            _spread_py(total_pages=total_pages),
        ]
    )
