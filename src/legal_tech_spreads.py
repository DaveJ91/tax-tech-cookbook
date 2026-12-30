#!/usr/bin/env python3
"""
Appendix H — Cross-Industry Steals (40 Patterns) & Why Python (Spreads L1–L3, PY, FT, DS, DO, CS · Pages 68–75)
The Tax Tech Cookbook — Material Design 3 V02 Navy Hero Split · C05 Flat Tonal M3 Slab Edition (v5.1)

Author: David O'Meara — Tax Tech Solution Designer
Palette:
  - Midnight Navy (Primary):      #0f172a
  - Deep Ocean Teal (Secondary):  #155e75
  - Vibrant Aqua (Secondary):     #34d5d0 (container #d2f4f2)
  - Expressive Rose (Tertiary):   #ff7eb6 (accessible text #b82568, container #ffe4ef)
  - C05 Flat Tonal Slabs:         #eef3f8 / #e2f4f3 / #fcebf3 / #f4f7fa / #0f172a (6px tight radius, 0 borders, 0 shadows)

Typography: DM Sans (600 headings / 500 labels) + Roboto (400 body) + Roboto Mono (code)
Style: Authentic Google Material Design 3 V02 Navy Hero Split + C05 Flat Tonal Slabs, Sentence Case,
100% Ireland-native tax specificity (TCA 1997, VATCA 2010, SDCA 1999, CRO, ROS, DD/MM/YYYY).
"""

from __future__ import annotations

import html


def _esc(text: str) -> str:
    return html.escape(text, quote=True)


def _render_10_card_slab(c: dict[str, str], lbl_a: str, lbl_b: str = "Irish tax", lbl_c: str = "Monday") -> str:
    """Render one ultra-crisp C05 Flat Tonal M3 Slab engineered for 2x5 (10-item) A4 landscape spreads."""
    tone = c["tone"]
    if tone == "navy":
        cls = "m3-bento m3-bento-navy"
        bg = "#0f172a"
        badge_st = "background:#34d5d0;color:#0f172a;"
        title_col = "#ffffff"
        origin_col = "#94a3b8"
        body_col = "#cbd5e1"
        body_strong = "#ffffff"
        tax_col = "#f1f5f9"
        tax_strong = "#34d5d0"
        move_col = "#e2e8f0"
        move_strong = "#ff7eb6"
        rule = "rgba(255,255,255,0.12)"
        pairs_col = "#34d5d0"
    elif tone == "teal":
        cls = "m3-bento m3-bento-teal"
        bg = "#e2f4f3"
        badge_st = "background:#155e75;color:#ffffff;"
        title_col = "#0f172a"
        origin_col = "#155e75"
        body_col = "#334155"
        body_strong = "#0f172a"
        tax_col = "#0f172a"
        tax_strong = "#155e75"
        move_col = "#1e293b"
        move_strong = "#155e75"
        rule = "rgba(21,94,117,0.15)"
        pairs_col = "#155e75"
    elif tone == "blush":
        cls = "m3-bento m3-bento-blush"
        bg = "#fcebf3"
        badge_st = "background:#b82568;color:#ffffff;"
        title_col = "#0f172a"
        origin_col = "#9d1c58"
        body_col = "#334155"
        body_strong = "#0f172a"
        tax_col = "#0f172a"
        tax_strong = "#b82568"
        move_col = "#1e293b"
        move_strong = "#9d1c58"
        rule = "rgba(184,37,104,0.15)"
        pairs_col = "#b82568"
    elif tone == "slate":
        cls = "m3-bento m3-bento-slate"
        bg = "#eef3f8"
        badge_st = "background:#0f172a;color:#34d5d0;"
        title_col = "#0f172a"
        origin_col = "#64748b"
        body_col = "#334155"
        body_strong = "#0f172a"
        tax_col = "#0f172a"
        tax_strong = "#155e75"
        move_col = "#334155"
        move_strong = "#0f172a"
        rule = "rgba(15,23,42,0.09)"
        pairs_col = "#155e75"
    else:
        cls = "m3-bento m3-bento-glass"
        bg = "#f4f7fa"
        badge_st = "background:#0f172a;color:#ffffff;"
        title_col = "#0f172a"
        origin_col = "#64748b"
        body_col = "#334155"
        body_strong = "#0f172a"
        tax_col = "#0f172a"
        tax_strong = "#155e75"
        move_col = "#334155"
        move_strong = "#0f172a"
        rule = "rgba(15,23,42,0.09)"
        pairs_col = "#155e75"

    return f"""
    <div class="{cls}" style="background:{bg};border:none;box-shadow:none;border-radius:6px;padding:7px 10px;display:flex;flex-direction:column;justify-content:space-between;gap:3.5px;min-width:0;min-height:0;overflow:hidden;">
      <div style="display:flex;align-items:center;justify-content:space-between;gap:6px;min-width:0;">
        <div style="display:flex;align-items:center;gap:6px;min-width:0;flex:1;">
          <span style="min-width:22px;height:18px;padding:0 4px;border-radius:4px;{badge_st}display:inline-flex;align-items:center;justify-content:center;font-family:'Roboto Mono',monospace;font-size:8.2px;font-weight:600;flex-shrink:0;">{_esc(c['num'])}</span>
          <span style="font-family:'DM Sans',sans-serif;font-size:9.8px;font-weight:600;color:{title_col};line-height:1.15;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">{_esc(c['title'])}</span>
        </div>
        <span style="font-family:'Roboto Mono',monospace;font-size:7px;font-weight:500;color:{origin_col};white-space:nowrap;flex-shrink:0;">{_esc(c['origin'])}</span>
      </div>
      <div style="display:flex;flex-direction:column;gap:2.5px;font-size:7.65px;line-height:1.33;">
        <div style="color:{body_col};"><strong style="font-family:'DM Sans',sans-serif;color:{body_strong};">{lbl_a} —</strong> {_esc(c['how'])}</div>
        <div style="color:{tax_col};"><strong style="font-family:'DM Sans',sans-serif;color:{tax_strong};">{lbl_b} —</strong> {_esc(c['irish'])}</div>
      </div>
      <div style="border-top:1px solid {rule};padding-top:3.5px;display:flex;align-items:baseline;justify-content:space-between;gap:8px;font-size:7.4px;line-height:1.28;min-width:0;">
        <span style="color:{move_col};min-width:0;flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;"><strong style="font-family:'DM Sans',sans-serif;color:{move_strong};">{lbl_c} —</strong> {_esc(c['move'])}</span>
        <span style="font-family:'Roboto Mono',monospace;font-size:7px;font-weight:600;color:{pairs_col};white-space:nowrap;flex-shrink:0;">{_esc(c['pairs'])}</span>
      </div>
    </div>"""


def _spread_l1(total_pages: int = 75) -> str:
    cards = [
        {
            "num": "01",
            "tone": "navy",
            "title": "Bulk tabular review grids",
            "origin": "Harvey Vault · Legora",
            "how": "Ingests 50–1,000+ contracts into one matrix — one row per file, every answer pinned to source text.",
            "irish": "Check s.130/s.247 interest, s.172B DWT, s.291A IP & VATCA s.97 Option to Tax across 40+ group agreements.",
            "move": "Drop 20 intercompany loans into Vault Review Tables or PyMuPDF → Excel HYPERLINK grid.",
            "pairs": "Pairs: 02 + 12",
        },
        {
            "num": "02",
            "tone": "teal",
            "title": "3-tier RAG playbooks",
            "origin": "Spellbook · CoCounsel",
            "how": "Encodes Green preferred, Amber pre-approved fallback, and Red escalation rules straight into Word redlines.",
            "irish": "Pre-encode Irish Tax Deed caps, 5-yr s.959AA claim windows, dispute conduct & SDCA s.79/80 indemnities.",
            "move": "Load Buyer/Seller fallbacks into Harvey Workflows so first-pass Tax Deed reviews take 45 mins.",
            "pairs": "Pairs: M2 + 13",
        },
        {
            "num": "03",
            "tone": "paper",
            "title": "Baseline v5-vs-v1 blacklines",
            "origin": "Litera Compare · Word",
            "how": "Diffs final Draft v5 against approved v1 Baseline — catching deleted risks quietly slipped back in.",
            "irish": "Diff s.615 / s.626B step plans so late edits to cash boot or DD/MM/YYYY dates never break reliefs.",
            "move": "Uncheck Formatting in Word Compare and diff pre-signing turns straight against v1 Baseline.",
            "pairs": "Pairs: 04 + L2",
        },
        {
            "num": "04",
            "tone": "slate",
            "title": "Hyperlinked Bates closing E-Bibles",
            "origin": "Litera Transact · FitZ",
            "how": "Auto-merges executed deeds and filings into one OCR'd, bookmarked PDF with sequential Bates IDs.",
            "irish": "Bundle s.586/s.615 Board Minutes, CRO filings & ROS Stamp certs into one REV_L2_000001 defence pack.",
            "move": "Run a 20-line PyMuPDF set_toc() script on a SharePoint Document Set in 15 minutes.",
            "pairs": "Pairs: 16 + PY",
        },
        {
            "num": "05",
            "tone": "blush",
            "title": "LPP logs & forensic PDF scrub",
            "origin": "Relativity · Purview",
            "how": "Withholds privileged files behind Bates slip-sheets, logs metadata only, and burns hidden PDF layers.",
            "irish": "Apply Smurfit Paribas LPP on Revenue s.900/s.902 notices; protect solicitor & Part 40A TAC advice.",
            "move": "Pair Bates slip-sheets with PyMuPDF apply_redactions() + doc.scrub() before Revenue upload.",
            "pairs": "Pairs: M1 + L2",
        },
        {
            "num": "06",
            "tone": "teal",
            "title": "Citation & clawback radar",
            "origin": "Clearbrief · Evisort",
            "how": "Verifies every statutory cite against exhibits, then extracts post-signing date obligations into trackers.",
            "irish": "Verify TCA/VATCA/TDM/TAC s.949AO cites and track 2-yr SDCA s.79/80, 12-mo s.626B & 10-yr s.623 clocks.",
            "move": "Run the closing-day CSV prompt (H8) and wire 90/30-day Teams alerts in Power Automate.",
            "pairs": "Pairs: 11 + 14",
        },
        {
            "num": "07",
            "tone": "slate",
            "title": "Tagged clause & precedent banks",
            "origin": "Ironclad · Litera Create",
            "how": "Stores pre-approved clause variants tagged by risk, jurisdiction, and fallback tier for instant Word insertion.",
            "irish": "Tag approved s.615 board rationale, s.959AA 5-yr covenants, and SDCA s.80 clauses for zero copy-paste drift.",
            "move": "Link a filtered SharePoint Clause Library to Word Quick Parts; retire old templates.",
            "pairs": "Pairs: 16 + L2",
        },
        {
            "num": "08",
            "tone": "blush",
            "title": "Front-door matter intake portals",
            "origin": "Checkbox · LawVu",
            "how": "Replaces ad-hoc emails with branching intake forms that auto-triage urgency, scope, and matter owner.",
            "irish": "Route Revenue Level 2 notices (28-day clock), s.626B queries, and M&A requests cleanly with SLA tags.",
            "move": "Wire Forms + Power Automate to create SharePoint matter folders and Teams alerts.",
            "pairs": "Pairs: 01 + Z1",
        },
        {
            "num": "09",
            "tone": "paper",
            "title": "Conditions-precedent closing trackers",
            "origin": "Litera Transact · HighQ",
            "how": "Tracks every pre-closing condition, signature packet, and statutory clearance live across deal parties before drawdown.",
            "irish": "Gate Irish completions on s.980 CG50A certificates, SDCA s.80 clearances, CRO filings, and signed Tax Deeds.",
            "move": "Replace static Word checklists with a live SharePoint CP List and owner sign-off.",
            "pairs": "Pairs: 14 + L3",
        },
        {
            "num": "10",
            "tone": "teal",
            "title": "Email threading & near-dupe dedup",
            "origin": "Relativity · Everlaw",
            "how": "Collapses 400 reply-all emails into inclusive threads and groups near-identical draft attachments to cut review 60%.",
            "irish": "De-duplicate messy .msg dumps before a Revenue s.900 notice or Level 2 Risk Review chronology build.",
            "move": "Run Python extract-msg + SHA-256 near-dupe grouping before loading files into Harvey.",
            "pairs": "Pairs: 02 + PY",
        },
    ]

    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-rev">Reviewer</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix H · Legal tech steals (10 of 40)</span><span class="pg">68 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:7px;">
    <div class="pat-num">L1</div>
    <div>
      <div class="kicker">Cross-Industry Steals (1/4) · Contract Intelligence, Legal Ops &amp; eDiscovery</div>
      <h1>Ten Legal Tech Solutions Tax Teams Can Steal</h1>
    </div>
    <p class="deck">Legal teams solved bulk clause extraction, intake triage, closing checklists, and privilege defence years ago. Adapt all ten workflows straight to Irish tax work.</p>
  </div>

  <!-- Compact Flat Tonal 4-Stage Legal->Tax Workflow Strip -->
  <div class="m3-bento m3-bento-slate" style="background:#f4f7fa;border:none;box-shadow:none;border-radius:6px;padding:5px 8px;margin-bottom:8px;">
    <svg viewBox="0 0 1016 56" fill="none" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:52px;display:block;font-family:'DM Sans','Roboto',sans-serif;">
      <path class="ink-draw" pathLength="1" style="--ink-d:60ms;" d="M236 28 L262 28" stroke="#155e75" stroke-width="2" stroke-linecap="round"/>
      <polygon points="262,28 255,24 255,32" fill="#155e75"/>
      <path class="ink-draw" pathLength="1" style="--ink-d:150ms;" d="M488 28 L514 28" stroke="#155e75" stroke-width="2" stroke-linecap="round"/>
      <polygon points="514,28 507,24 507,32" fill="#155e75"/>
      <path class="ink-draw" pathLength="1" style="--ink-d:240ms;" d="M740 28 L766 28" stroke="#b82568" stroke-width="2" stroke-linecap="round"/>
      <polygon points="766,28 759,24 759,32" fill="#b82568"/>

      <rect x="4" y="4" width="232" height="48" rx="6" fill="#ffffff"/>
      <rect x="12" y="12" width="26" height="26" rx="4" fill="#0f172a"/>
      <text x="25" y="29" text-anchor="middle" font-size="9.6" font-weight="600" fill="#34d5d0">01</text>
      <text x="46" y="24" font-size="9.6" font-weight="600" fill="#0f172a">Intake, dedup &amp; Vault grid</text>
      <text x="46" y="38" font-size="7.8" fill="#475569">08 Portal · 10 Threading · 01 Review matrix</text>

      <rect x="262" y="4" width="226" height="48" rx="6" fill="#ffffff"/>
      <rect x="270" y="12" width="26" height="26" rx="4" fill="#155e75"/>
      <text x="283" y="29" text-anchor="middle" font-size="9.6" font-weight="600" fill="#ffffff">02</text>
      <text x="304" y="24" font-size="9.6" font-weight="600" fill="#0f172a">Playbooks, clauses &amp; diffs</text>
      <text x="304" y="38" font-size="7.8" fill="#475569">02 RAG · 07 Clause bank · 03 v5-vs-v1</text>

      <rect x="514" y="4" width="226" height="48" rx="6" fill="#ffffff"/>
      <rect x="522" y="12" width="26" height="26" rx="4" fill="#ffe4ef"/>
      <text x="535" y="29" text-anchor="middle" font-size="9.6" font-weight="600" fill="#6b123b">03</text>
      <text x="556" y="24" font-size="9.6" font-weight="600" fill="#0f172a">LPP scrub &amp; CP sign-off</text>
      <text x="556" y="38" font-size="7.8" fill="#475569">05 Smurfit LPP · 09 CG50A / s.80 tracker</text>

      <rect x="766" y="4" width="246" height="48" rx="6" fill="#0f172a"/>
      <rect x="774" y="12" width="26" height="26" rx="4" fill="#1e293b"/>
      <text x="787" y="29" text-anchor="middle" font-size="9.6" font-weight="600" fill="#34d5d0">04</text>
      <text x="808" y="24" font-size="9.6" font-weight="600" fill="#ffffff">Bates Bible &amp; clawback radar</text>
      <text x="808" y="38" font-size="7.8" fill="#cbd5e1">04 E-Bible · 06 s.79 / s.626B / s.623 clocks</text>
    </svg>
  </div>

  <!-- Crisp 2x5 C05 Flat Tonal M3 Slab Grid (10 Legal Tech Steals) -->
  <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(5,minmax(0,1fr));gap:7px;flex:1;min-height:0;min-width:0;">
    {"".join(_render_10_card_slab(c, "Legal") for c in cards)}
  </div>
</div>
"""


def _spread_l2(total_pages: int = 75) -> str:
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
                "background:#0f172a;border:none;box-shadow:none;"
                "border-radius:6px;padding:10px 11px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-width:0;min-height:0;overflow:hidden;color:#f8fafc;"
            )
            badge_st = "color:#34d5d0;"
            tag_st = "color:#94a3b8;"
            title_col = "#ffffff"
            why_col = "#cbd5e1"
            use_st = "border-top:1px solid rgba(255,255,255,0.12);padding-top:4px;font-size:7.5px;color:#e2e8f0;line-height:1.35;"
            use_lbl = "#34d5d0"
            box_style = "background:#1a2742;color:#f1f5f9;border:none;"
            lbl_color = "#ff7eb6"
        elif tone == "teal":
            cls = "m3-bento m3-bento-teal"
            card_st = (
                "background:#e2f4f3;border:none;box-shadow:none;"
                "border-radius:6px;padding:10px 11px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-width:0;min-height:0;overflow:hidden;"
            )
            badge_st = "color:#155e75;"
            tag_st = "color:#155e75;"
            title_col = "#0f172a"
            why_col = "#334155"
            use_st = "border-top:1px solid rgba(21,94,117,0.14);padding-top:4px;font-size:7.5px;color:#334155;line-height:1.35;"
            use_lbl = "#155e75"
            box_style = "background:#ffffff;color:#0f172a;border:none;"
            lbl_color = "#155e75"
        elif tone == "blush":
            cls = "m3-bento m3-bento-blush"
            card_st = (
                "background:#fcebf3;border:none;box-shadow:none;"
                "border-radius:6px;padding:10px 11px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-width:0;min-height:0;overflow:hidden;"
            )
            badge_st = "color:#b82568;"
            tag_st = "color:#9d1c58;"
            title_col = "#0f172a"
            why_col = "#334155"
            use_st = "border-top:1px solid rgba(184,37,104,0.14);padding-top:4px;font-size:7.5px;color:#334155;line-height:1.35;"
            use_lbl = "#9d1c58"
            box_style = "background:#0f172a;color:#e2e8f0;border:none;"
            lbl_color = "#ff7eb6"
        elif tone == "slate":
            cls = "m3-bento m3-bento-slate"
            card_st = (
                "background:#eef3f8;border:none;box-shadow:none;"
                "border-radius:6px;padding:10px 11px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-width:0;min-height:0;overflow:hidden;"
            )
            badge_st = "color:#0f172a;"
            tag_st = "color:#64748b;"
            title_col = "#0f172a"
            why_col = "#475569"
            use_st = "border-top:1px solid rgba(15,23,42,0.08);padding-top:4px;font-size:7.5px;color:#334155;line-height:1.35;"
            use_lbl = "#0f172a"
            box_style = "background:#ffffff;color:#0f172a;border:none;"
            lbl_color = "#155e75"
        else:
            cls = "m3-bento m3-bento-glass"
            card_st = (
                "background:#f4f7fa;border:none;box-shadow:none;"
                "border-radius:6px;padding:10px 11px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-width:0;min-height:0;overflow:hidden;"
            )
            badge_st = "color:#0f172a;"
            tag_st = "color:#64748b;"
            title_col = "#0f172a"
            why_col = "#475569"
            use_st = "border-top:1px solid rgba(15,23,42,0.08);padding-top:4px;font-size:7.5px;color:#334155;line-height:1.35;"
            use_lbl = "#0f172a"
            box_style = "background:#0f172a;color:#e2e8f0;border:none;" if h["dark_code"] else "background:#ffffff;color:#0f172a;border:none;"
            lbl_color = "#34d5d0" if h["dark_code"] else "#155e75"

        cards_html.append(
            f"""
    <div class="{cls}" style="{card_st}">
      <div style="display:flex;flex-direction:column;gap:4.5px;min-width:0;">
        <div style="display:flex;align-items:baseline;justify-content:space-between;gap:5px;">
          <span style="{badge_st}font-family:'DM Sans',sans-serif;font-size:12px;font-weight:700;letter-spacing:-0.02em;">{h['code']}</span>
          <span style="font-family:'DM Sans',sans-serif;font-size:7.4px;font-weight:500;{tag_st}">{_esc(h['tag'])}</span>
        </div>
        <div style="font-family:'DM Sans',sans-serif;font-size:10.6px;font-weight:600;color:{title_col};line-height:1.22;">{_esc(h['title'])}</div>
        <div style="font-size:8.1px;line-height:1.4;color:{why_col};">{_esc(h['why'])}</div>
        <div style="{use_st}">
          <strong style="color:{use_lbl};">Best for —</strong> {_esc(h['use_case'])}
        </div>
      </div>
      <div class="copy-snippet" data-copy="{_esc(h['snippet'])}" style="{box_style}border-radius:4px;padding:6.5px 8.5px;display:flex;flex-direction:column;gap:2.5px;">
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

  <!-- Flat Navy Utility Dock -->
  <div style="margin-top:9px;background:#0f172a;color:#e2e8f0;border:none;box-shadow:none;border-radius:6px;padding:7px 14px;display:flex;justify-content:space-between;align-items:center;font-size:8.2px;">
    <span><strong style="color:#34d5d0;">Rule of thumb:</strong> Run <strong style="color:#ffffff;">H1 + H2</strong> before every Partner sign-off, <strong style="color:#ffffff;">H3 + H6 + H7</strong> before every Revenue Commissioners submission, and <strong style="color:#ffffff;">H8</strong> on every closing day.</span>
    <span style="background:#ff7eb6;color:#0f172a;font-family:'DM Sans',sans-serif;font-weight:600;font-size:7.8px;padding:2px 8px;border-radius:4px;white-space:nowrap;">Click any snippet to copy</span>
  </div>
</div>
"""


def _spread_l3(total_pages: int = 75) -> str:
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

  <!-- Flat Tonal M3 Slab 4-Stage Swimlane Matrix -->
  <div class="m3-bento m3-bento-slate" style="background:#f4f7fa;border:none;box-shadow:none;border-radius:6px;padding:7px 10px;margin-bottom:9px;">
    <svg viewBox="0 0 1016 146" fill="none" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:142px;display:block;font-family:'DM Sans','Roboto',sans-serif;">
      <!-- Stage Column Headers -->
      <rect x="176" y="2" width="198" height="22" rx="4" fill="#0f172a"/>
      <text x="275" y="16" text-anchor="middle" font-size="8.6" font-weight="600" fill="#34d5d0">1 · Ingest &amp; extract</text>
      <rect x="386" y="2" width="198" height="22" rx="4" fill="#155e75"/>
      <text x="485" y="16" text-anchor="middle" font-size="8.6" font-weight="600" fill="#ffffff">2 · Playbook, diff &amp; LPP</text>
      <rect x="596" y="2" width="198" height="22" rx="4" fill="#0f172a"/>
      <text x="695" y="16" text-anchor="middle" font-size="8.6" font-weight="600" fill="#ff7eb6">3 · Scrub, redact &amp; pack</text>
      <rect x="806" y="2" width="206" height="22" rx="4" fill="#155e75"/>
      <text x="909" y="16" text-anchor="middle" font-size="8.6" font-weight="600" fill="#d2f4f2">4 · Verify &amp; monitor</text>

      <!-- Lane A: M&A Tax Deed & SPA -->
      <rect x="2" y="30" width="164" height="34" rx="5" fill="#e2f4f3"/>
      <text x="12" y="45" font-size="9.2" font-weight="600" fill="#0b3948">A · M&amp;A Tax Deed &amp; SPA</text>
      <text x="12" y="57.5" font-size="7.6" fill="#155e75">Share sale · s.959AA · 1% Stamp</text>
      <rect x="176" y="30" width="198" height="34" rx="5" fill="#ffffff"/>
      <text x="186" y="45" font-size="8.4" font-weight="600" fill="#0f172a">Vault CT1 / VAT3 / R&amp;D matrix</text>
      <text x="186" y="57" font-size="7.4" fill="#475569">L1-01 · Loss pools (s.396A/B)</text>
      <path class="ink-draw" pathLength="1" style="--ink-d:60ms;" d="M374 47 L386 47" stroke="#155e75" stroke-width="1.8" stroke-linecap="round"/>
      <rect x="386" y="30" width="198" height="34" rx="5" fill="#ffffff"/>
      <text x="396" y="45" font-size="8.4" font-weight="600" fill="#0f172a">3-tier Buyer playbook + H5</text>
      <text x="396" y="57" font-size="7.4" fill="#475569">L1-02 · Caps, basket &amp; 5-yr window</text>
      <path class="ink-draw" pathLength="1" style="--ink-d:150ms;" d="M584 47 L596 47" stroke="#155e75" stroke-width="1.8" stroke-linecap="round"/>
      <rect x="596" y="30" width="198" height="34" rx="5" fill="#ffffff"/>
      <text x="606" y="45" font-size="8.4" font-weight="600" fill="#0f172a">v5 vs. v1 blackline + H6 lock</text>
      <text x="606" y="57" font-size="7.4" fill="#475569">L1-03 + H1/H2 · Defined terms</text>
      <path class="ink-draw" pathLength="1" style="--ink-d:240ms;" d="M794 47 L806 47" stroke="#155e75" stroke-width="1.8" stroke-linecap="round"/>
      <rect x="806" y="30" width="206" height="34" rx="5" fill="#e2f4f3"/>
      <text x="816" y="45" font-size="8.4" font-weight="600" fill="#155e75">Post-closing claim radar (H8)</text>
      <text x="816" y="57" font-size="7.4" fill="#334155">L1-06 · 60/30d notice alerts</text>

      <!-- Lane B: Group Reorganisation -->
      <rect x="2" y="70" width="164" height="34" rx="5" fill="#0f172a"/>
      <text x="12" y="85" font-size="9.2" font-weight="600" fill="#34d5d0">B · Group Reorganisation</text>
      <text x="12" y="97.5" font-size="7.6" fill="#cbd5e1">s.615 / s.626B · SDCA s.79/80</text>
      <rect x="176" y="70" width="198" height="34" rx="5" fill="#ffffff"/>
      <text x="186" y="85" font-size="8.4" font-weight="600" fill="#0f172a">Step-plan vs. draft deeds diff</text>
      <text x="186" y="97" font-size="7.4" fill="#475569">L1-03 · Sequence, cash boot, dates</text>
      <path class="ink-draw" pathLength="1" style="--ink-d:110ms;" d="M374 87 L386 87" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/>
      <rect x="386" y="70" width="198" height="34" rx="5" fill="#ffffff"/>
      <text x="396" y="85" font-size="8.4" font-weight="600" fill="#0f172a">TDM &amp; bona fide cite audit</text>
      <text x="396" y="97" font-size="7.4" fill="#475569">L1-06 · VATCA TOGC &amp; clearances</text>
      <path class="ink-draw" pathLength="1" style="--ink-d:200ms;" d="M584 87 L596 87" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/>
      <rect x="596" y="70" width="198" height="34" rx="5" fill="#ffffff"/>
      <text x="606" y="85" font-size="8.4" font-weight="600" fill="#0f172a">Bates closing defence E-Bible</text>
      <text x="606" y="97" font-size="7.4" fill="#475569">L1-04 · REORG_000001 + CRO/ROS</text>
      <path class="ink-draw" pathLength="1" style="--ink-d:290ms;" d="M794 87 L806 87" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/>
      <rect x="806" y="70" width="206" height="34" rx="5" fill="#eef3f8"/>
      <text x="816" y="85" font-size="8.4" font-weight="600" fill="#0f172a">Clawback guardrail locks (H8)</text>
      <text x="816" y="97" font-size="7.4" fill="#475569">2-yr s.79/80 · 12-mo s.626B · 10-yr s.623</text>

      <!-- Lane C: Revenue Level 2 / 3 Intervention -->
      <rect x="2" y="110" width="164" height="34" rx="5" fill="#fcebf3"/>
      <text x="12" y="125" font-size="9.2" font-weight="600" fill="#6b123b">C · Revenue Level 2 / 3</text>
      <text x="12" y="137.5" font-size="7.6" fill="#9d1c58">Code of Practice · s.900 / s.902</text>
      <rect x="176" y="110" width="198" height="34" rx="5" fill="#ffffff"/>
      <text x="186" y="125" font-size="8.4" font-weight="600" fill="#0f172a">Day 1–3 Bates chronology</text>
      <text x="186" y="137" font-size="7.4" fill="#475569">L1-01 + H4 · Quantify ahead of Day 21</text>
      <path class="ink-draw" pathLength="1" style="--ink-d:160ms;" d="M374 127 L386 127" stroke="#b82568" stroke-width="1.8" stroke-linecap="round"/>
      <rect x="386" y="110" width="198" height="34" rx="5" fill="#ffffff"/>
      <text x="396" y="125" font-size="8.4" font-weight="600" fill="#0f172a">LPP slip-sheets &amp; safe log</text>
      <text x="396" y="137" font-size="7.4" fill="#475569">L1-05 + H7 · Separate TAC appeal files</text>
      <path class="ink-draw" pathLength="1" style="--ink-d:250ms;" d="M584 127 L596 127" stroke="#b82568" stroke-width="1.8" stroke-linecap="round"/>
      <rect x="596" y="110" width="198" height="34" rx="5" fill="#ffffff"/>
      <text x="606" y="125" font-size="8.4" font-weight="600" fill="#0f172a">True PDF burn + metadata scrub</text>
      <text x="606" y="137" font-size="7.4" fill="#475569">H3 + H6 · Zero fake redactions / PPSNs</text>
      <path class="ink-draw" pathLength="1" style="--ink-d:340ms;" d="M794 127 L806 127" stroke="#b82568" stroke-width="1.8" stroke-linecap="round"/>
      <rect x="806" y="110" width="206" height="34" rx="5" fill="#fcebf3"/>
      <text x="816" y="125" font-size="8.4" font-weight="600" fill="#9d1c58">Day 21/28 disclosure binder</text>
      <text x="816" y="137" font-size="7.4" fill="#6b123b">L1-04/06 · ROS / MyEnquiries pack</text>
    </svg>
  </div>

  <!-- Clean 3-Column Flat Tonal M3 Slab Execution Tracks -->
  <div style="display:grid;grid-template-columns:minmax(0,1.02fr) minmax(0,1.02fr) minmax(0,1.08fr);gap:12px;flex:1;min-height:0;min-width:0;margin-bottom:9px;">
    <!-- Track A -->
    <div class="m3-bento m3-bento-teal" style="background:#e2f4f3;border:none;box-shadow:none;border-radius:6px;padding:10px 12px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;">
      <div style="display:flex;flex-direction:column;gap:6px;">
        <div style="display:flex;justify-content:space-between;align-items:baseline;">
          <span style="font-family:'DM Sans',sans-serif;font-size:11px;font-weight:600;color:#0f172a;">A · M&amp;A Tax Deed &amp; SPA</span>
          <span style="color:#155e75;font-family:'DM Sans',sans-serif;font-size:7.5px;font-weight:600;">Share sale</span>
        </div>
        <div style="border-top:1px solid rgba(21,94,117,0.14);padding-top:5px;font-size:7.9px;line-height:1.42;color:#334155;">
          <strong style="color:#155e75;">Irish stakes —</strong> Buyer inherits open 4-year Revenue windows (TCA 1997 s.959AA), historic CT1/VAT3/PAYE liabilities &amp; 1% Share Stamp Duty.
        </div>
        <div style="font-size:8.3px;line-height:1.44;color:#1e293b;display:flex;flex-direction:column;gap:5px;">
          <div><strong style="color:#155e75;">✓</strong> Load 4 yrs CT1, VAT3, PAYE &amp; s.766/s.766C R&amp;D files into Vault Review Table (<code>L1-01</code>).</div>
          <div><strong style="color:#155e75;">✓</strong> Score Seller Tax Deed vs. 3-tier Buyer playbook (<code>L1-02</code> + <code>H5</code>) for 5-yr s.959AA claim window &amp; dispute conduct.</div>
          <div><strong style="color:#155e75;">✓</strong> Run v5-vs-v1 blackline (<code>H1</code>), wildcard defined-term audit (<code>H2</code>) &amp; lock Track Changes outbound (<code>H6</code>).</div>
          <div><strong style="color:#155e75;">✓</strong> Extract Completion Date (DD/MM/YYYY) claim notice cut-offs into SharePoint alerts (<code>H8</code>).</div>
        </div>
      </div>
      <div style="border-top:1px solid rgba(21,94,117,0.14);padding-top:5.5px;display:flex;justify-content:space-between;align-items:baseline;font-size:8px;">
        <span style="color:#475569;">First-pass Tax Deed review</span>
        <strong style="color:#155e75;font-family:'DM Sans',sans-serif;font-size:9px;">~6 hrs → ~45 mins</strong>
      </div>
    </div>

    <!-- Track B -->
    <div class="m3-bento m3-bento-slate" style="background:#eef3f8;border:none;box-shadow:none;border-radius:6px;padding:10px 12px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;">
      <div style="display:flex;flex-direction:column;gap:6px;">
        <div style="display:flex;justify-content:space-between;align-items:baseline;">
          <span style="font-family:'DM Sans',sans-serif;font-size:11px;font-weight:600;color:#0f172a;">B · Group Reorganisation</span>
          <span style="color:#475569;font-family:'DM Sans',sans-serif;font-size:7.5px;font-weight:600;">s.615 / s.79</span>
        </div>
        <div style="border-top:1px solid rgba(15,23,42,0.08);padding-top:5px;font-size:7.9px;line-height:1.42;color:#334155;">
          <strong style="color:#0f172a;">Irish stakes —</strong> One drafting slip or early exit triggers 2-yr Stamp Duty clawbacks (1%–7.5%) or 10-yr s.623 CGT de-grouping charges (33%).
        </div>
        <div style="font-size:8.3px;line-height:1.44;color:#1e293b;display:flex;flex-direction:column;gap:5px;">
          <div><strong style="color:#0f172a;">✓</strong> Diff Asset Transfer Deed, Share-for-Share &amp; Board Minutes vs. Step Plan (<code>L1-03</code>) — zero accidental cash boot.</div>
          <div><strong style="color:#0f172a;">✓</strong> Verify TCA s.586/s.615/s.626B, SDCA s.79/80, VATCA TOGC (s.20(2)(c) &amp; s.26(2)) &amp; Revenue TDMs (<code>L1-06</code>).</div>
          <div><strong style="color:#0f172a;">✓</strong> Compile metadata-scrubbed, Bates-stamped Defence E-Bible (<code>REORG_000001</code>) with CRO &amp; ROS certs (<code>L1-04</code>).</div>
          <div><strong style="color:#0f172a;">✓</strong> Wire 2-yr Stamp Duty, 12-mo s.626B &amp; 10-yr s.623 de-grouping guardrails (<code>H8</code>).</div>
        </div>
      </div>
      <div style="border-top:1px solid rgba(15,23,42,0.08);padding-top:5.5px;display:flex;justify-content:space-between;align-items:baseline;font-size:8px;">
        <span style="color:#475569;">Audit-ready defence E-Bible</span>
        <strong style="color:#0f172a;font-family:'DM Sans',sans-serif;font-size:9px;">2 days → 15 mins</strong>
      </div>
    </div>

    <!-- Track C -->
    <div class="m3-bento m3-bento-blush" style="background:#fcebf3;border:none;box-shadow:none;border-radius:6px;padding:10px 12px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;">
      <div style="display:flex;flex-direction:column;gap:6px;">
        <div style="display:flex;justify-content:space-between;align-items:baseline;">
          <span style="font-family:'DM Sans',sans-serif;font-size:11px;font-weight:600;color:#0f172a;">C · Revenue Level 2 / 3 Audit</span>
          <span style="color:#b82568;font-family:'DM Sans',sans-serif;font-size:7.5px;font-weight:600;">Intervention</span>
        </div>
        <div style="border-top:1px solid rgba(184,37,104,0.14);padding-top:5px;font-size:7.9px;line-height:1.42;color:#6b123b;">
          <strong style="color:#9d1c58;">Irish stakes —</strong> Level 2 starts a hard 28-day clock (21-day Notice of Intention for +60d) to secure penalty mitigation &amp; non-publication.
        </div>
        <div style="font-size:8.3px;line-height:1.44;color:#1e293b;display:flex;flex-direction:column;gap:5px;">
          <div><strong style="color:#b82568;">✓</strong> Build Day 1–3 Vault matrix + clickable Bates chronology (<code>H4</code>) ahead of the Day 21 Notice of Intention.</div>
          <div><strong style="color:#b82568;">✓</strong> Separate producible compliance files from solicitor LPP &amp; Part 40A TAC appeal advice via slip-sheets (<code>H7</code>).</div>
          <div><strong style="color:#b82568;">✓</strong> Burn third-party PPSNs via PyMuPDF (<code>H3</code>), run Ctrl+A leak test &amp; scrub hidden comments (<code>H6</code>).</div>
          <div><strong style="color:#b82568;">✓</strong> Pinpoint-verify every TDM, eBrief &amp; TAC s.949AO cite before Day 28 (or +60d) ROS/MyEnquiries filing.</div>
        </div>
      </div>
      <div style="border-top:1px solid rgba(184,37,104,0.14);padding-top:5.5px;display:flex;justify-content:space-between;align-items:baseline;font-size:8px;">
        <span style="color:#6b123b;">Forensic prep &amp; LPP control</span>
        <strong style="color:#9d1c58;font-family:'DM Sans',sans-serif;font-size:9px;">3 weeks → 5 days</strong>
      </div>
    </div>
  </div>

  <!-- Continuous Midnight Navy Flat Architectural 5-Clock Timeline Bar -->
  <div style="background:#0f172a;border:none;box-shadow:none;border-radius:6px;padding:8px 13px;color:#f8fafc;">
    <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:6px;padding-bottom:4px;border-bottom:1px solid rgba(255,255,255,0.12);">
      <span style="font-family:'DM Sans',sans-serif;font-size:9px;font-weight:600;color:#34d5d0;">Five Irish statutory clocks to wire into SharePoint + Power Automate</span>
      <span style="font-size:7.8px;color:#94a3b8;">Extract on Completion / Notification day (DD/MM/YYYY) · Pair with Pattern 14 &amp; Z1</span>
    </div>
    <div style="display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:0;">
      <div class="l3-clock-bento" style="padding:2px 10px 2px 0;border-right:1px solid rgba(255,255,255,0.14);">
        <div style="display:flex;align-items:center;gap:5px;font-family:'DM Sans',sans-serif;font-size:10.5px;font-weight:700;color:#ff7eb6;line-height:1.15;"><span class="l3-clock-dot" style="--clk-d:0ms;background:#ff7eb6;"></span>21 / 28 days</div>
        <div style="font-family:'DM Sans',sans-serif;font-size:7.6px;font-weight:600;color:#ffffff;margin-top:2px;">Revenue Level 2</div>
        <div style="font-size:7.1px;color:#cbd5e1;line-height:1.3;">Notice of Intention (+60d) &amp; Prompted Disclosure</div>
      </div>
      <div class="l3-clock-bento" style="padding:2px 10px;border-right:1px solid rgba(255,255,255,0.14);">
        <div style="display:flex;align-items:center;gap:5px;font-family:'DM Sans',sans-serif;font-size:10.5px;font-weight:700;color:#34d5d0;line-height:1.15;"><span class="l3-clock-dot" style="--clk-d:450ms;background:#34d5d0;"></span>12 months</div>
        <div style="font-family:'DM Sans',sans-serif;font-size:7.6px;font-weight:600;color:#ffffff;margin-top:2px;">TCA 1997 s.626B</div>
        <div style="font-size:7.1px;color:#cbd5e1;line-height:1.3;">≥5% holding &amp; trading test before exit</div>
      </div>
      <div class="l3-clock-bento" style="padding:2px 10px;border-right:1px solid rgba(255,255,255,0.14);">
        <div style="display:flex;align-items:center;gap:5px;font-family:'DM Sans',sans-serif;font-size:10.5px;font-weight:700;color:#34d5d0;line-height:1.15;"><span class="l3-clock-dot" style="--clk-d:900ms;background:#34d5d0;"></span>2 years</div>
        <div style="font-family:'DM Sans',sans-serif;font-size:7.6px;font-weight:600;color:#ffffff;margin-top:2px;">SDCA 1999 s.79/80</div>
        <div style="font-size:7.1px;color:#cbd5e1;line-height:1.3;">Stamp Duty association clawback guardrail</div>
      </div>
      <div class="l3-clock-bento" style="padding:2px 10px;border-right:1px solid rgba(255,255,255,0.14);">
        <div style="display:flex;align-items:center;gap:5px;font-family:'DM Sans',sans-serif;font-size:10.5px;font-weight:700;color:#ff7eb6;line-height:1.15;"><span class="l3-clock-dot" style="--clk-d:1350ms;background:#ff7eb6;"></span>4 yrs (+1 yr)</div>
        <div style="font-family:'DM Sans',sans-serif;font-size:7.6px;font-weight:600;color:#ffffff;margin-top:2px;">TCA 1997 s.959AA</div>
        <div style="font-size:7.1px;color:#cbd5e1;line-height:1.3;">Set SPA Tax Deed claim period to 5 years</div>
      </div>
      <div class="l3-clock-bento" style="padding:2px 0 2px 10px;">
        <div style="display:flex;align-items:center;gap:5px;font-family:'DM Sans',sans-serif;font-size:10.5px;font-weight:700;color:#34d5d0;line-height:1.15;"><span class="l3-clock-dot" style="--clk-d:1800ms;background:#34d5d0;"></span>10 years</div>
        <div style="font-family:'DM Sans',sans-serif;font-size:7.6px;font-weight:600;color:#ffffff;margin-top:2px;">TCA 1997 s.623</div>
        <div style="font-size:7.1px;color:#cbd5e1;line-height:1.3;">CGT de-grouping exit lock on asset sub</div>
      </div>
    </div>
  </div>
</div>
"""


def _spread_py(total_pages: int = 75) -> str:
    runtimes = [
        {
            "num": "01",
            "tone": "teal",
            "title": "Harvey Sandbox",
            "badge": "Zero install · Browser",
            "desc": "Paste a scrubbed CSV or PDF into Harvey and let its sandboxed Python runtime execute pandas tie-outs and s.60 checks with zero LLM arithmetic.",
            "label": "Harvey Sandbox prompt (click to copy)",
            "snippet": "Run Python in your sandbox on scrubbed_vat.csv.\nGroup by Rate (23%/13.5%/9%/0%), flag s.60 food/\nhotel lines, assert T1 - T2 == T3 to €0.00,\nand export clean_vat3_tieout.xlsx.",
        },
        {
            "num": "02",
            "tone": "slate",
            "title": "Excel =PY() Native",
            "badge": "Microsoft 365 · .xlsx",
            "desc": "Type =PY( in any M365 cell to run real pandas, Mod-23 PPSN validation, and en-IE DD/MM/YYYY date locks straight inside live client workbooks.",
            "label": "Inside an Excel cell (click to copy)",
            "snippet": "=PY(\n  df = xl(\"VAT_Tbl[#All]\", headers=True)\n  df[\"Dt\"] = pd.to_datetime(df[\"Date\"], dayfirst=True)\n  df.groupby(\"VAT_Code\")[\"VAT_EUR\"].sum().round(2)\n)",
        },
        {
            "num": "03",
            "tone": "blush",
            "title": "Alteryx Python Tool",
            "badge": "Multi-entity flows",
            "desc": "Drop a Python node straight into an Alteryx workflow whenever standard tiles struggle with messy Irish PDFs, ROS XML schema checks, or s.284 8-year W&T pools.",
            "label": "Alteryx node snippet (click to copy)",
            "snippet": "from ayx import Alteryx\ndf = Alteryx.read(\"#1\")  # ERP nominal feed\ndf[\"WT_Yr\"] = (df[\"Cost\"] * 0.125).where(\n  df[\"Years_Claimed\"] < 8, 0.0).round(2)\nAlteryx.write(df, 1)",
        },
        {
            "num": "04",
            "tone": "glass",
            "title": "Local / Cloud Python",
            "badge": "Batch · pytest · PDF",
            "desc": "Run 20-line scripts locally (127.0.0.1) for offline PII scrubbing, PyMuPDF Bates E-Bibles, ROS XSD pre-flight checks, and repeatable Golden Tests.",
            "label": "Local Irish PPSN Mod-23 guard (click to copy)",
            "snippet": "def valid_ppsn(s):\n  w = [8,7,6,5,4,3,2]\n  tot = sum(int(d)*k for d,k in zip(s[:7], w))\n  tot += (ord(s[8])-64)*9 if len(s)==9 else 0\n  return s[7] == \"WABCDEFGHIJKLMNOPQRSTUV\"[tot%23]",
        },
    ]

    runtime_cards = []
    for r in runtimes:
        tone = r["tone"]
        if tone == "teal":
            cls = "m3-bento m3-bento-teal"
            card_st = "background:#e2f4f3;border:none;box-shadow:none;"
            num_st = "color:#155e75;"
            badge_st = "color:#155e75;"
            code_st = "background:#ffffff;color:#0f172a;border:none;"
            lbl_col = "#155e75"
        elif tone == "blush":
            cls = "m3-bento m3-bento-blush"
            card_st = "background:#fcebf3;border:none;box-shadow:none;"
            num_st = "color:#b82568;"
            badge_st = "color:#9d1c58;"
            code_st = "background:#0f172a;color:#e2e8f0;border:none;"
            lbl_col = "#ff7eb6"
        elif tone == "slate":
            cls = "m3-bento m3-bento-slate"
            card_st = "background:#eef3f8;border:none;box-shadow:none;"
            num_st = "color:#0f172a;"
            badge_st = "color:#64748b;"
            code_st = "background:#ffffff;color:#0f172a;border:none;"
            lbl_col = "#155e75"
        else:
            cls = "m3-bento m3-bento-glass"
            card_st = "background:#f4f7fa;border:none;box-shadow:none;"
            num_st = "color:#0f172a;"
            badge_st = "color:#64748b;"
            code_st = "background:#ffffff;color:#0f172a;border:none;"
            lbl_col = "#155e75"

        runtime_cards.append(
            f"""
    <div class="{cls}" style="{card_st}border-radius:6px;padding:10px 12px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-width:0;min-height:0;overflow:hidden;">
      <div style="display:flex;flex-direction:column;gap:4.5px;min-width:0;">
        <div style="display:flex;align-items:baseline;justify-content:space-between;gap:5px;min-width:0;">
          <div style="display:flex;align-items:baseline;gap:6.5px;min-width:0;flex:1;">
            <span style="{num_st}font-family:'DM Sans',sans-serif;font-size:12px;font-weight:700;flex-shrink:0;">{r['num']}</span>
            <span style="font-family:'DM Sans',sans-serif;font-size:10.6px;font-weight:600;color:#0f172a;line-height:1.18;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">{_esc(r['title'])}</span>
          </div>
          <span style="font-family:'DM Sans',sans-serif;font-size:7.3px;font-weight:600;{badge_st}white-space:nowrap;flex-shrink:0;">{_esc(r['badge'])}</span>
        </div>
        <div style="font-size:8.1px;line-height:1.42;color:#334155;">{_esc(r['desc'])}</div>
      </div>
      <div class="copy-snippet" data-copy="{_esc(r['snippet'])}" style="{code_st}border-radius:4px;padding:6.5px 8.5px;display:flex;flex-direction:column;gap:2.5px;">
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

  <!-- Animated Flat Tonal M3 Slab Hub-and-Spokes SVG: One Python Skill -> 4 Tax Runtimes -->
  <div class="m3-bento m3-bento-slate" style="background:#f4f7fa;border:none;box-shadow:none;border-radius:6px;padding:7px 10px;margin-bottom:9px;">
    <svg viewBox="0 0 1016 98" fill="none" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:94px;display:block;font-family:'DM Sans','Roboto',sans-serif;">
      <path d="M236 34 C264 34 264 25 296 25" stroke="#155e75" stroke-width="2" stroke-linecap="round"/>
      <path d="M236 64 C264 64 264 73 296 73" stroke="#b82568" stroke-width="2" stroke-linecap="round"/>
      <path d="M626 25 L670 25" stroke="#155e75" stroke-width="2" stroke-linecap="round"/>
      <path d="M626 73 L670 73" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/>
      <polygon points="296,25 289,21 289,29" fill="#155e75"/>
      <polygon points="296,73 289,69 289,77" fill="#b82568"/>
      <polygon points="670,25 663,21 663,29" fill="#155e75"/>
      <polygon points="670,73 663,69 663,77" fill="#0f172a"/>

      <rect x="4" y="8" width="232" height="82" rx="6" fill="#0f172a"/>
      <rect x="16" y="20" width="36" height="36" rx="4" fill="#1e293b"/>
      <text x="34" y="42" text-anchor="middle" font-size="11.5" font-weight="600" fill="#34d5d0">PY</text>
      <text x="62" y="33" font-size="10.8" font-weight="600" fill="#ffffff">One 20-line Python core</text>
      <text x="62" y="47.5" font-size="8.2" fill="#cbd5e1">pandas · PyMuPDF · pytest</text>
      <rect x="16" y="65" width="208" height="16" rx="4" fill="#155e75"/>
      <text x="120" y="75.8" text-anchor="middle" font-size="7.7" font-weight="600" fill="#d2f4f2">Deterministic €0.00 tax math anywhere</text>

      <rect x="298" y="6" width="328" height="38" rx="6" fill="#ffffff"/>
      <rect x="308" y="13" width="24" height="24" rx="4" fill="#155e75"/>
      <text x="320" y="28.5" text-anchor="middle" font-size="9.2" font-weight="600" fill="#ffffff">01</text>
      <text x="341" y="22.5" font-size="9.6" font-weight="600" fill="#0f172a">Harvey Sandbox</text>
      <text x="341" y="35" font-size="7.8" fill="#475569">Built-in secure code execution · zero local install</text>
      <rect x="554" y="16" width="62" height="18" rx="4" fill="#e2f4f3"/>
      <text x="585" y="27.5" text-anchor="middle" font-size="7.5" font-weight="600" fill="#0b3948">Browser</text>

      <rect x="672" y="6" width="340" height="38" rx="6" fill="#ffffff"/>
      <rect x="682" y="13" width="24" height="24" rx="4" fill="#0f172a"/>
      <text x="694" y="28.5" text-anchor="middle" font-size="9.2" font-weight="600" fill="#34d5d0">02</text>
      <text x="715" y="22.5" font-size="9.6" font-weight="600" fill="#0f172a">Microsoft Excel =PY()</text>
      <text x="715" y="35" font-size="7.8" fill="#475569">Native M365 cells running pandas on live tables</text>
      <rect x="942" y="16" width="60" height="18" rx="4" fill="#eef3f8"/>
      <text x="972" y="27.5" text-anchor="middle" font-size="7.5" font-weight="600" fill="#0f172a">.xlsx</text>

      <rect x="298" y="54" width="328" height="38" rx="6" fill="#ffffff"/>
      <rect x="308" y="61" width="24" height="24" rx="4" fill="#fcebf3"/>
      <text x="320" y="76.5" text-anchor="middle" font-size="9.2" font-weight="600" fill="#6b123b">03</text>
      <text x="341" y="70.5" font-size="9.6" font-weight="600" fill="#0f172a">Alteryx Python Tool</text>
      <text x="341" y="83" font-size="7.8" fill="#475569">Drop-in node inside tax flows · Alteryx.read("#1")</text>
      <rect x="554" y="64" width="62" height="18" rx="4" fill="#fcebf3"/>
      <text x="585" y="75.5" text-anchor="middle" font-size="7.5" font-weight="600" fill="#6b123b">Workflow</text>

      <rect x="672" y="54" width="340" height="38" rx="6" fill="#ffffff"/>
      <rect x="682" y="61" width="24" height="24" rx="4" fill="#e2f4f3"/>
      <text x="694" y="76.5" text-anchor="middle" font-size="9.2" font-weight="600" fill="#0b3948">04</text>
      <text x="715" y="70.5" font-size="9.6" font-weight="600" fill="#0f172a">Local / Cloud Python</text>
      <text x="715" y="83" font-size="7.8" fill="#475569">Batch Bates PDFs, ROS XML pre-flight &amp; pytest</text>
      <rect x="942" y="64" width="60" height="18" rx="4" fill="#0f172a"/>
      <text x="972" y="75.5" text-anchor="middle" font-size="7.5" font-weight="600" fill="#34d5d0">Batch</text>
    </svg>
  </div>

  <!-- Asymmetric Bento Grid: Left Full-Height Flat Navy Slab + Right 2x2 Flat Tonal Runtime Slabs -->
  <div style="display:grid;grid-template-columns:minmax(0,0.92fr) minmax(0,1.04fr) minmax(0,1.04fr);grid-template-rows:repeat(2,minmax(0,1fr));gap:10px;flex:1;min-height:0;min-width:0;">
    <div class="m3-bento m3-bento-navy" style="grid-row:span 2;background:#0f172a;border:none;box-shadow:none;border-radius:6px;padding:12px 13px;display:flex;flex-direction:column;justify-content:space-between;gap:8px;color:#f8fafc;min-width:0;min-height:0;">
      <div>
        <div style="font-family:'DM Sans',sans-serif;font-size:11.6px;font-weight:600;color:#ffffff;margin-bottom:4px;">Why Python beats manual Excel &amp; raw LLMs</div>
        <div style="font-size:8px;line-height:1.42;color:#94a3b8;margin-bottom:10px;">Four structural advantages for Irish VAT3, CT1, Form 11 &amp; Revenue compliance:</div>

        <div style="display:flex;flex-direction:column;">
          <div style="border-top:1px solid rgba(255,255,255,0.14);padding:7px 0;display:grid;grid-template-columns:22px 1fr;gap:7px;align-items:start;">
            <span style="font-family:'DM Sans',sans-serif;font-size:11px;font-weight:700;color:#34d5d0;line-height:1.2;">01</span>
            <div>
              <div style="font-family:'DM Sans',sans-serif;font-size:8.9px;font-weight:600;color:#ffffff;margin-bottom:2px;">Zero LLM arithmetic drift</div>
              <div style="font-size:7.9px;line-height:1.4;color:#cbd5e1;">Deterministic <code>ROUND(…,2)</code> math wall for VAT3 T1/T2/T3 tie-outs, s.284 Year-8 W&amp;T stops &amp; s.411 <code>MIN(75%)</code> group relief.</div>
            </div>
          </div>

          <div style="border-top:1px solid rgba(255,255,255,0.14);padding:7px 0;display:grid;grid-template-columns:22px 1fr;gap:7px;align-items:start;">
            <span style="font-family:'DM Sans',sans-serif;font-size:11px;font-weight:700;color:#ff7eb6;line-height:1.2;">02</span>
            <div>
              <div style="font-family:'DM Sans',sans-serif;font-size:8.9px;font-weight:600;color:#ffffff;margin-bottom:2px;">Breaks the Excel ceiling</div>
              <div style="font-size:7.9px;line-height:1.4;color:#cbd5e1;">Processes 500k+ ERP nominal lines or 300 Revenue PDFs in 2 seconds with zero workbook freezes, broken VLOOKUPs, or date flips.</div>
            </div>
          </div>

          <div style="border-top:1px solid rgba(255,255,255,0.14);padding:7px 0;display:grid;grid-template-columns:22px 1fr;gap:7px;align-items:start;">
            <span style="font-family:'DM Sans',sans-serif;font-size:11px;font-weight:700;color:#34d5d0;line-height:1.2;">03</span>
            <div>
              <div style="font-family:'DM Sans',sans-serif;font-size:8.9px;font-weight:600;color:#ffffff;margin-bottom:2px;">100% auditable &amp; repeatable</div>
              <div style="font-size:7.9px;line-height:1.4;color:#cbd5e1;">Plain-text, Git-versioned logic paired with <code>pytest</code> Golden Ugly Packs — zero hidden hardcoded cell overrides at 11pm.</div>
            </div>
          </div>

          <div style="border-top:1px solid rgba(255,255,255,0.14);padding:7px 0;display:grid;grid-template-columns:22px 1fr;gap:7px;align-items:start;">
            <span style="font-family:'DM Sans',sans-serif;font-size:11px;font-weight:700;color:#ff7eb6;line-height:1.2;">04</span>
            <div>
              <div style="font-family:'DM Sans',sans-serif;font-size:8.9px;font-weight:600;color:#ffffff;margin-bottom:2px;">AI writes it, Python runs it</div>
              <div style="font-size:7.9px;line-height:1.4;color:#cbd5e1;">Tax advisers specify the Irish statute; Harvey or an LLM drafts the 20-line script; Python executes with 100% precision.</div>
            </div>
          </div>
        </div>
      </div>

      <div style="border-top:1px solid rgba(52,213,208,0.28);padding-top:6px;display:flex;justify-content:space-between;align-items:baseline;font-size:7.8px;">
        <span style="color:#94a3b8;">Pairs with Pattern 06 (AI/Code Wall)</span>
        <strong style="color:#34d5d0;font-family:'DM Sans',sans-serif;font-size:8.8px;">0% LLM math</strong>
      </div>
    </div>

    {"".join(runtime_cards)}
  </div>

  <!-- Bottom Flat Midnight Navy Dock -->
  <div style="margin-top:9px;background:#0f172a;color:#e2e8f0;border:none;box-shadow:none;border-radius:6px;padding:7px 14px;display:flex;justify-content:space-between;align-items:center;font-size:8.1px;">
    <span><strong style="color:#34d5d0;">No IT ticket needed to start:</strong> Test your first Python script inside <strong style="color:#ffffff;">Harvey's sandbox</strong> or an <strong style="color:#ffffff;">Excel =PY()</strong> cell today — graduate to <strong style="color:#ffffff;">Alteryx</strong> or <strong style="color:#ffffff;">Local Python</strong> once a team runs it every month.</span>
    <span style="background:#ff7eb6;color:#0f172a;font-family:'DM Sans',sans-serif;font-weight:600;font-size:7.8px;padding:2px 8px;border-radius:4px;white-space:nowrap;">Click any snippet to copy</span>
  </div>
</div>
"""


def _spread_ft(total_pages: int = 75) -> str:
    """Page 72 / 75 (FT) — Ten FinTech Solutions Tax Teams Can Steal (ed-fullbleed-split)."""
    cards = [
        {
            "num": "FT01",
            "tone": "navy",
            "title": "Double-entry immutable tax ledgers",
            "origin": "Stripe · Modern Treasury",
            "how": "Stores balances as append-only balanced debits and credits in minor units — never overwrites historical rows.",
            "irish": "Track CT1 s.284 Wear & Tear, s.396A/B losses, and s.766C R&D instalments as immutable pools.",
            "move": "Replace overwritten Excel roll-forwards with an append-only SQLite or =PY() pool ledger.",
            "pairs": "Pairs: 08 + PY",
        },
        {
            "num": "FT02",
            "tone": "teal",
            "title": "Idempotency keys for safe re-runs",
            "origin": "Stripe · Adyen",
            "how": "Tags every transaction with a unique key so retried API calls never double-charge or corrupt state.",
            "irish": "Hash entity+invoice+date+€ so late TB_v2_FINAL re-runs keep partner sign-offs without duplicating VAT3 rows.",
            "move": "Key every Power Query or Python ingestion row to a SHA-256 content hash.",
            "pairs": "Pairs: F2 + 13",
        },
        {
            "num": "FT03",
            "tone": "slate",
            "title": "Automated 3-way recon & breaks",
            "origin": "Modern Treasury · Plaid",
            "how": "Matches payment intents, bank feeds, and internal ledgers nightly, isolating unexplained breaks into structured queues.",
            "irish": "Tie VAT3 / Annual RTD subledgers to GL VAT Control and AIB feeds, exposing gross +€50k/-€50k offsets.",
            "move": "Run Excel =PY() or Alteryx 3-way joins with SUM(ABS(Breaks)) gross variance checks.",
            "pairs": "Pairs: 05 + R1",
        },
        {
            "num": "FT04",
            "tone": "blush",
            "title": "Real-time velocity & anomaly rules",
            "origin": "Stripe Radar · Adyen",
            "how": "Scores live transactions against velocity spikes and threshold rules to block suspicious outliers before settlement.",
            "irish": "Flag rolling 12-month turnover nearing €42.5k/€85k VAT caps, €200k CT prelim, or sudden s.60 spikes.",
            "move": "Add rolling 12-month rules in SharePoint Lists firing Teams alerts at 75% / 90%.",
            "pairs": "Pairs: 14 + Z1",
        },
        {
            "num": "FT05",
            "tone": "paper",
            "title": "Confidence-routed receipt OCR",
            "origin": "Ramp · Brex",
            "how": "Auto-clears >90% confidence receipts to card lines while routing blurry or split-tax items to exception queues.",
            "irish": "Auto-clear clean 23% invoices and route only <0.90 scans or VATCA s.60 hospitality/motor items to seniors.",
            "move": "Filter risky nominals in Excel, classify scrubbed lines in Harvey, review <0.90 only.",
            "pairs": "Pairs: 06 + 13",
        },
        {
            "num": "FT06",
            "tone": "navy",
            "title": "Maker-checker 4-eyes state machines",
            "origin": "Brex · Revolut Business",
            "how": "Enforces strict state transitions (Draft → Checked → Approved) so creators can never self-approve high-value payouts.",
            "irish": "Physically block ROS XML export (Form 11, CT1, VAT3) until a second reviewer signs off exceptions >€1k/€2.5k.",
            "move": "Wire Power Automate Approvals on SharePoint to lock Ready for ROS until sign-off.",
            "pairs": "Pairs: M2 + 13",
        },
        {
            "num": "FT07",
            "tone": "teal",
            "title": "Central Bank / ECB FX locking",
            "origin": "Wise · Revolut",
            "how": "Locks verified timestamped FX rates to each transaction at execution so cross-border settlements never drift.",
            "irish": "Bind VATCA 2010 s.37(4) Central Bank / ECB daily rates (DD/MM/YYYY) to USD/CHF invoices and TDM 04-06-12 averages.",
            "move": "Pull official ECB daily CSV in Power Query / Python, joining on DD/MM/YYYY.",
            "pairs": "Pairs: 07 + F2",
        },
        {
            "num": "FT08",
            "tone": "paper",
            "title": "Webhook event-driven pipelines",
            "origin": "Stripe · Modern Treasury",
            "how": "Triggers downstream verification and ledger writes the instant an event fires — eliminating manual polling.",
            "irish": "Auto-trigger document triage, PPSN Mod-23 checks, and 21-day Level 2 clocks the second files hit SharePoint.",
            "move": "Use a Power Automate file-created trigger to stamp DD/MM/YYYY, log metadata, ping owner.",
            "pairs": "Pairs: 01 + Z1",
        },
        {
            "num": "FT09",
            "tone": "blush",
            "title": "KYB & UBO entity graphs",
            "origin": "Alloy · Plaid",
            "how": "Queries official corporate registries and maps multi-tier beneficial ownership graphs automatically for compliance checks.",
            "irish": "Pull CRO filings into an ownership graph checking s.411/s.616 75% groups, s.430/440 Close Co, and s.626B.",
            "move": "Maintain a 4-column edge table (vote%, div%, windup%, since) with =MIN() / NetworkX.",
            "pairs": "Pairs: 09 + R3",
        },
        {
            "num": "FT10",
            "tone": "slate",
            "title": "Audit-grade event sourcing & replay",
            "origin": "Modern Treasury · Stripe",
            "how": "Records every state change as an immutable timestamped event log so historical balances replay deterministically.",
            "irish": "Replay prior-year Form 11 / CT1 calculations under frozen Finance Act rule packs during a 4-year s.959AA audit.",
            "move": "Archive dated YAML/Excel rule packs + SHA-256 ROS receipt hashes inside read-only 00_FILED_PACK folders.",
            "pairs": "Pairs: 07 + 12",
        },
    ]

    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-rev">Reviewer</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix H · FinTech steals (20 of 40)</span><span class="pg">72 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:7px;">
    <div class="pat-num">FT</div>
    <div>
      <div class="kicker">Cross-Industry Steals (2/4) · Borrowed from Payments, Treasury &amp; FinTech Risk Ops</div>
      <h1>Ten FinTech Solutions Tax Teams Can Steal</h1>
    </div>
    <p class="deck">FinTech platforms move billions with zero double-counting, nightly 3-way tie-outs, and strict 4-eyes gates. Steal these ten ledger habits for bulletproof Irish compliance.</p>
  </div>

  <!-- Compact 4-Stage FinTech -> Tax Ledger SVG Strip -->
  <div class="m3-bento m3-bento-slate" style="background:#f4f7fa;border:none;box-shadow:none;border-radius:6px;padding:5px 8px;margin-bottom:8px;">
    <svg viewBox="0 0 1016 52" fill="none" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:48px;display:block;font-family:'DM Sans','Roboto',sans-serif;">
      <path class="ink-draw" pathLength="1" style="--ink-d:60ms;" d="M236 26 L262 26" stroke="#155e75" stroke-width="2" stroke-linecap="round"/>
      <polygon points="262,26 255,22 255,30" fill="#155e75"/>
      <path class="ink-draw" pathLength="1" style="--ink-d:150ms;" d="M488 26 L514 26" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/>
      <polygon points="514,26 507,22 507,30" fill="#0f172a"/>
      <path class="ink-draw" pathLength="1" style="--ink-d:240ms;" d="M740 26 L766 26" stroke="#b82568" stroke-width="2" stroke-linecap="round"/>
      <polygon points="766,26 759,22 759,30" fill="#b82568"/>

      <rect x="4" y="4" width="232" height="44" rx="6" fill="#ffffff"/>
      <rect x="12" y="10" width="26" height="26" rx="4" fill="#155e75"/>
      <text x="25" y="27" text-anchor="middle" font-size="9.2" font-weight="600" fill="#ffffff">01</text>
      <text x="46" y="22" font-size="9.4" font-weight="600" fill="#0f172a">Event ingest &amp; FX lock</text>
      <text x="46" y="36" font-size="7.6" fill="#475569">FT05 OCR · FT07 ECB s.37(4) · FT08 Webhooks</text>

      <rect x="262" y="4" width="226" height="44" rx="6" fill="#ffffff"/>
      <rect x="270" y="10" width="26" height="26" rx="4" fill="#0f172a"/>
      <text x="283" y="27" text-anchor="middle" font-size="9.2" font-weight="600" fill="#34d5d0">02</text>
      <text x="304" y="22" font-size="9.4" font-weight="600" fill="#0f172a">Immutable pool ledgers</text>
      <text x="304" y="36" font-size="7.6" fill="#475569">FT01 Double-entry · FT02 Hash keys · FT09 CRO</text>

      <rect x="514" y="4" width="226" height="44" rx="6" fill="#ffffff"/>
      <rect x="522" y="10" width="26" height="26" rx="4" fill="#ffe4ef"/>
      <text x="535" y="27" text-anchor="middle" font-size="9.2" font-weight="600" fill="#6b123b">03</text>
      <text x="556" y="22" font-size="9.4" font-weight="600" fill="#0f172a">3-way tie-out &amp; 4-eyes</text>
      <text x="556" y="36" font-size="7.6" fill="#475569">FT03 Gross breaks · FT04 Caps · FT06 ROS lock</text>

      <rect x="766" y="4" width="246" height="44" rx="6" fill="#0f172a"/>
      <rect x="774" y="10" width="26" height="26" rx="4" fill="#1e293b"/>
      <text x="787" y="27" text-anchor="middle" font-size="9.2" font-weight="600" fill="#34d5d0">04</text>
      <text x="808" y="22" font-size="9.4" font-weight="600" fill="#ffffff">4-yr deterministic replay</text>
      <text x="808" y="36" font-size="7.6" fill="#cbd5e1">FT10 Frozen rule packs · SHA-256 ROS hashes</text>
    </svg>
  </div>

  <!-- Crisp 2x5 C05 Flat Tonal FinTech Ledger Slabs -->
  <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(5,minmax(0,1fr));gap:7px;flex:1;min-height:0;min-width:0;">
    {"".join(_render_10_card_slab(c, "FinTech") for c in cards)}
  </div>
</div>
"""


def _spread_ds(total_pages: int = 75) -> str:
    """Page 73 / 75 (DS) — Ten Data Science & ML Ops Solutions Tax Teams Can Steal (ed-poster-stat)."""
    cards = [
        {
            "num": "DS01",
            "tone": "teal",
            "title": "Data contracts & schema gates",
            "origin": "Great Expectations · Pydantic",
            "how": "Enforces strict column types, ranges, and null rules before raw data enters downstream pipelines.",
            "irish": "Block malformed ERP CSVs, MM/DD/YYYY flips, or invalid VAT rates before VAT3 or CT1 engines run.",
            "move": "Add a 15-line Pydantic or Power Query en-IE schema check on Tab 01.",
            "pairs": "Pairs: 03 + 15",
        },
        {
            "num": "DS02",
            "tone": "navy",
            "title": "Modular SQL lineage DAGs",
            "origin": "dbt · Dagster",
            "how": "Replaces opaque multi-tab spreadsheets with versioned stg → int → mart SQL transformations and column lineage.",
            "irish": "Trace every CT1 add-back (s.840), s.284 W&T pool, and VAT3 Box T1/T2 cell to source GL.",
            "move": "Refactor one recurring VAT3 workbook into clean staged Power Query or dbt-duckdb tables.",
            "pairs": "Pairs: 03 + 08",
        },
        {
            "num": "DS03",
            "tone": "paper",
            "title": "Golden LLM eval benchmarks",
            "origin": "Promptfoo · MLflow",
            "how": "Scores every prompt or model update against a fixed ground-truth test suite to block silent regressions.",
            "irish": "Regression-test Harvey prompts against 30 tricky Irish s.60, s.840, and s.411 cases before team rollout.",
            "move": "Maintain a 20-row scrubbed Excel Golden Pack and re-score prompts after model updates.",
            "pairs": "Pairs: X2 + F1",
        },
        {
            "num": "DS04",
            "tone": "teal",
            "title": "Uncertainty-routed active learning",
            "origin": "Label Studio · ModAL",
            "how": "Auto-accepts high-confidence predictions while routing uncertain <0.90 edge cases to experts to improve future rules.",
            "irish": "Auto-tag clear VATCA s.59 invoices; queue only <0.90 s.60 hotel/conference bills for senior sign-off.",
            "move": "Add =FILTER() on Tab 04 pulling only Conf<0.90 or >€1,000 rows for partners.",
            "pairs": "Pairs: 13 + X9",
        },
        {
            "num": "DS05",
            "tone": "blush",
            "title": "Benford & anomaly pre-screens",
            "origin": "Scikit-learn · PyOD",
            "how": "Runs Benford's Law digit tests and Isolation Forest scores to surface unusual entries before review.",
            "irish": "Pre-screen ledgers, s.897C ERR vouchers, and RCT payments before a Revenue Level 2 Risk Review.",
            "move": "Run a 20-line Excel =PY() Benford digit & duplicate-invoice check on quarterly GL exports.",
            "pairs": "Pairs: 05 + PY",
        },
        {
            "num": "DS06",
            "tone": "slate",
            "title": "Probabilistic entity resolution",
            "origin": "Splink · RapidFuzz",
            "how": "Links misspelled vendor names, branches, and tax IDs into one deduplicated master entity table.",
            "irish": "Merge messy ERP vendor strings and CRO entities for clean Annual RTD, VIES, and s.411 groups.",
            "move": "Run Power Query Fuzzy Merge or Python RapidFuzz against your master VAT-number register.",
            "pairs": "Pairs: 03 + 09",
        },
        {
            "num": "DS07",
            "tone": "navy",
            "title": "In-process columnar engines",
            "origin": "DuckDB · Polars",
            "how": "Queries multi-million-row CSV and Parquet files locally in sub-second memory without spinning up cloud servers.",
            "irish": "Chew 2M-row retail ERP ledgers for bi-monthly VAT3, Annual RTD, and Intrastat checks on laptops.",
            "move": "Query raw .csv exports directly via duckdb.sql() instead of crashing 1M-row Excel tabs.",
            "pairs": "Pairs: 05 + PY",
        },
        {
            "num": "DS08",
            "tone": "teal",
            "title": "Versioned statutory rule stores",
            "origin": "Feast · Python Modules",
            "how": "Centralises reusable, point-in-time feature logic so every team computes identical metrics across historical periods.",
            "irish": "Share one tested Finance Act rule module for s.766C (30%/35%), s.284, and s.597AA (€1.5m).",
            "move": "Store dated Irish tax rates in one SharePoint/CSV lookup table referenced by all workbooks.",
            "pairs": "Pairs: 07 + 08",
        },
        {
            "num": "DS09",
            "tone": "paper",
            "title": "Tax mix & drift monitors",
            "origin": "Evidently AI · Arize",
            "how": "Continuously compares live transaction distributions against prior baselines and alerts teams when patterns suddenly shift.",
            "irish": "Flag sudden VAT3 rate-band shifts, new non-EU suppliers, or 01/07/2026 9% catering splits early.",
            "move": "Add period-on-period VAT3 rate-mix variance alerts (>15% swing) to your Power Query cover.",
            "pairs": "Pairs: 04 + 14",
        },
        {
            "num": "DS10",
            "tone": "blush",
            "title": "Explainable attribution cards",
            "origin": "SHAP · LIME",
            "how": "Attaches transparent, feature-level reason codes showing exactly why a model scored or flagged each record.",
            "irish": "Stamp every s.60(2)(a) VAT block or s.840 CT add-back with statute cite, evidence quote, and score.",
            "move": "Require Statute | Quote | Confidence columns in every Harvey classification prompt (X2).",
            "pairs": "Pairs: 12 + X3",
        },
    ]

    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-rev">Reviewer</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix H · Data Science &amp; ML Ops steals (30 of 40)</span><span class="pg">73 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:7px;">
    <div class="pat-num">DS</div>
    <div>
      <div class="kicker">Cross-Industry Steals (3/4) · Borrowed from Modern Data Engineering, Analytics &amp; ML Ops</div>
      <h1>Ten Data Science Solutions Tax Teams Can Steal</h1>
    </div>
    <p class="deck">Data teams tamed dirty feeds, black-box models, and silent drift years ago. Adapt these ten battle-tested data patterns directly to Irish tax compliance and advisory.</p>
  </div>

  <!-- Compact 4-Stage Data Science -> Tax Pipeline SVG Strip -->
  <div class="m3-bento m3-bento-slate" style="background:#f4f7fa;border:none;box-shadow:none;border-radius:6px;padding:5px 8px;margin-bottom:8px;">
    <svg viewBox="0 0 1016 52" fill="none" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:48px;display:block;font-family:'DM Sans','Roboto',sans-serif;">
      <path class="ink-draw" pathLength="1" style="--ink-d:60ms;" d="M236 26 L262 26" stroke="#155e75" stroke-width="2" stroke-linecap="round"/>
      <polygon points="262,26 255,22 255,30" fill="#155e75"/>
      <path class="ink-draw" pathLength="1" style="--ink-d:150ms;" d="M488 26 L514 26" stroke="#155e75" stroke-width="2" stroke-linecap="round"/>
      <polygon points="514,26 507,22 507,30" fill="#155e75"/>
      <path class="ink-draw" pathLength="1" style="--ink-d:240ms;" d="M740 26 L766 26" stroke="#b82568" stroke-width="2" stroke-linecap="round"/>
      <polygon points="766,26 759,22 759,30" fill="#b82568"/>

      <rect x="4" y="4" width="232" height="44" rx="6" fill="#ffffff"/>
      <rect x="12" y="10" width="26" height="26" rx="4" fill="#155e75"/>
      <text x="25" y="27" text-anchor="middle" font-size="9.2" font-weight="600" fill="#ffffff">01</text>
      <text x="46" y="22" font-size="9.4" font-weight="600" fill="#0f172a">Contract &amp; ingest</text>
      <text x="46" y="36" font-size="7.6" fill="#475569">DS01 Pydantic/GX · DS07 DuckDB 2M rows</text>

      <rect x="262" y="4" width="226" height="44" rx="6" fill="#0f172a"/>
      <rect x="270" y="10" width="26" height="26" rx="4" fill="#1e293b"/>
      <text x="283" y="27" text-anchor="middle" font-size="9.2" font-weight="600" fill="#34d5d0">02</text>
      <text x="304" y="22" font-size="9.4" font-weight="600" fill="#ffffff">Model &amp; resolve</text>
      <text x="304" y="36" font-size="7.6" fill="#cbd5e1">DS02 dbt DAGs · DS06 Splink · DS08 Rules</text>

      <rect x="514" y="4" width="226" height="44" rx="6" fill="#ffffff"/>
      <rect x="522" y="10" width="26" height="26" rx="4" fill="#ffe4ef"/>
      <text x="535" y="27" text-anchor="middle" font-size="9.2" font-weight="600" fill="#6b123b">03</text>
      <text x="556" y="22" font-size="9.4" font-weight="600" fill="#0f172a">Score &amp; explain</text>
      <text x="556" y="36" font-size="7.6" fill="#475569">DS03 Evals · DS04 Active HITL · DS10 SHAP</text>

      <rect x="766" y="4" width="246" height="44" rx="6" fill="#e2f4f3"/>
      <rect x="774" y="10" width="26" height="26" rx="4" fill="#155e75"/>
      <text x="787" y="27" text-anchor="middle" font-size="9.2" font-weight="600" fill="#d2f4f2">04</text>
      <text x="808" y="22" font-size="9.4" font-weight="600" fill="#0b3948">Monitor &amp; pre-screen</text>
      <text x="808" y="36" font-size="7.6" fill="#155e75">DS05 Benford/ERR · DS09 Rate-mix drift</text>
    </svg>
  </div>

  <!-- Crisp 2x5 C05 Flat Tonal Data Science Matrix (DS02 & DS07 Midnight Navy Anchors) -->
  <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(5,minmax(0,1fr));gap:7px;flex:1;min-height:0;min-width:0;">
    {"".join(_render_10_card_slab(c, "ML / Data") for c in cards)}
  </div>
</div>
"""


def _spread_do(total_pages: int = 75) -> str:
    """Page 74 / 75 (DO) — Ten DevOps & Design-Ops Solutions Tax Teams Can Steal (ed-open-columns: ZERO card boxes!)."""
    items = [
        {
            "num": "01",
            "accent": "#0f172a",
            "title": "Diff-first pull request reviews",
            "origin": "GitHub · GitLab",
            "how": "Reviewers inspect exact line-by-line diffs rather than re-reading unchanged files, leaving threaded sign-off comments.",
            "irish": "Review only changed CT1 schedules, Form 11 YoY deltas, or ROS XML tags before partner sign-off.",
            "move": "Diff PY vs CY Form 11 / CT1 exports and surface only >€1,000 swings.",
            "pairs": "04 + M2",
        },
        {
            "num": "02",
            "accent": "#155e75",
            "title": "Automated CI pre-flight gates",
            "origin": "GitHub Actions · pytest",
            "how": "Blocks merges automatically whenever unit tests, linters, or schema checks fail — zero manual memory required.",
            "irish": "Auto-block ROS XML builds on PPSN Mod-23 errors, s.284 Year-9 over-claims, or non-zero tie-outs.",
            "move": "Run pytest against your Golden Ugly Pack before exporting any ROS filing.",
            "pairs": "15 + F1",
        },
        {
            "num": "03",
            "accent": "#b82568",
            "title": "Shadow-mode & canary rollouts",
            "origin": "Argo Rollouts · Spinnaker",
            "how": "Runs new software silently alongside production systems to verify identical results before switching live traffic.",
            "irish": "Run new VAT3 or Form 11 scripts silently alongside Excel in May–August before peak deadlines.",
            "move": "Shadow-test new scripts on 10 real returns during quiet months and require €0.00 diff.",
            "pairs": "F1 + X4",
        },
        {
            "num": "04",
            "accent": "#155e75",
            "title": "Effective-date feature flags",
            "origin": "LaunchDarkly · Flagsmith",
            "how": "Toggles rule logic dynamically by date or cohort without rewriting core code or risking broken deploys.",
            "irish": "Switch 01/07/2026 9% catering VAT, 35% s.766C R&D, or €2.2m–€2.8m SFT by DD/MM/YYYY date.",
            "move": "Drive rates from an effective_from date table — never hardcode 0.135 inside formulas.",
            "pairs": "07 + Z6",
        },
        {
            "num": "05",
            "accent": "#0f172a",
            "title": "Synthetic zero-PII test packs",
            "origin": "Faker · SDV",
            "how": "Generates realistic, privacy-safe mock datasets mirroring production edge cases without exposing a single customer record.",
            "irish": "Generate realistic synthetic PPSN (Mod-23), CRO, and VAT3 CSVs to train staff and test prompts safely.",
            "move": "Build one reusable Acme IE Ltd synthetic pack for Friday clinics and prompt testing.",
            "pairs": "M1 + F2",
        },
        {
            "num": "06",
            "accent": "#b82568",
            "title": "Blameless post-mortems & backlogs",
            "origin": "Linear · PagerDuty",
            "how": "Reviews operational incidents without blame, capturing root causes into prioritised sprint backlogs to prevent repeats.",
            "irish": "Log September CT1 and 18/11/2026 Form 11 bottlenecks to drive February–April automation sprints cleanly.",
            "move": "Pin a SharePoint Friction Log in peak season; automate top 3 items in Feb.",
            "pairs": "X4 + X10",
        },
        {
            "num": "07",
            "accent": "#155e75",
            "title": "Deliverable design systems",
            "origin": "Figma · Storybook",
            "how": "Standardises reusable typography, colour tokens, and chart components so teams ship consistent visuals in minutes.",
            "irish": "Lock 3-KPI hero strips, Form 11 waterfalls, and s.615 Morph templates for partner-ready client decks.",
            "move": "Save 5 locked PowerPoint slide masters (S1–S4) in SharePoint so juniors stop redesigning charts.",
            "pairs": "S1 + S4",
        },
        {
            "num": "08",
            "accent": "#0f172a",
            "title": "Single-source document templating",
            "origin": "Jinja2 · docxtpl",
            "how": "Renders polished documents programmatically from one verified JSON data payload, eliminating manual copy-paste drift.",
            "irish": "Merge locked ROS XML totals directly into Form 11 cover letters, EIIS certs, and AVC packs.",
            "move": "Render Word cover letters via docxtpl with a Ctrl+F zero-bleed token check.",
            "pairs": "16 + M2",
        },
        {
            "num": "09",
            "accent": "#b82568",
            "title": "Immutable audit observability",
            "origin": "OpenTelemetry · Datadog",
            "how": "Captures structured timestamps, version hashes, and execution traces across every step of an automated run.",
            "irish": "Stamp every ROS / MyEnquiries pack with tool version, M1 scrub log, and X3 provenance hash.",
            "move": "Paste the X3 6-box stamp and SHA-256 input file hash on Tab 00 (X9).",
            "pairs": "12 + X3",
        },
        {
            "num": "10",
            "accent": "#155e75",
            "title": "Self-service validated intake portals",
            "origin": "Backstage · Power Apps",
            "how": "Replaces ad-hoc email threads with structured internal portals that validate required inputs upfront automatically.",
            "irish": "Replace messy Form 11 and s.128 share-option email chains with validated MS Forms + SharePoint intake.",
            "move": "Launch a 3-question MS Form auto-creating client SharePoint folders and Teams cards (Z3).",
            "pairs": "01 + Z3",
        },
    ]

    rows_html = []
    for idx, it in enumerate(items):
        top_border = "2px solid #0f172a" if idx < 2 else "1px solid rgba(15,23,42,0.12)"
        rows_html.append(
            f"""
    <div style="border-top:{top_border};padding:6.5px 2px 5px 2px;display:grid;grid-template-columns:28px 1fr;gap:8px;align-items:start;min-width:0;min-height:0;overflow:hidden;">
      <div style="font-family:'DM Sans',sans-serif;font-size:13.5px;font-weight:700;color:{it['accent']};line-height:1.05;font-variant-numeric:tabular-nums;">{it['num']}</div>
      <div style="min-width:0;display:flex;flex-direction:column;gap:2.5px;">
        <div style="display:flex;align-items:baseline;justify-content:space-between;gap:6px;min-width:0;">
          <span style="font-family:'DM Sans',sans-serif;font-size:10px;font-weight:600;color:#0f172a;line-height:1.15;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">{_esc(it['title'])}</span>
          <span style="font-family:'Roboto Mono',monospace;font-size:7px;color:#64748b;white-space:nowrap;flex-shrink:0;">{_esc(it['origin'])} · <strong style="color:{it['accent']};">{_esc(it['pairs'])}</strong></span>
        </div>
        <div style="font-size:7.7px;line-height:1.33;color:#475569;"><strong style="color:#0f172a;font-family:'DM Sans',sans-serif;">Eng —</strong> {_esc(it['how'])}</div>
        <div style="font-size:7.7px;line-height:1.33;color:#0f172a;"><strong style="color:#155e75;font-family:'DM Sans',sans-serif;">Irish tax —</strong> {_esc(it['irish'])}</div>
        <div style="font-size:7.45px;line-height:1.28;color:#334155;"><strong style="color:{it['accent']};font-family:'DM Sans',sans-serif;">Monday —</strong> {_esc(it['move'])}</div>
      </div>
    </div>"""
        )

    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-rev">Reviewer</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix H · DevOps &amp; Design-Ops steals (40 of 40)</span><span class="pg">74 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:8px;">
    <div class="pat-num">DO</div>
    <div>
      <div class="kicker">Cross-Industry Steals (4/4) · Borrowed from Software Engineering, DevOps &amp; Design-Ops</div>
      <h1>Ten DevOps &amp; Design-Ops Solutions Tax Teams Can Steal</h1>
    </div>
    <p class="deck">Engineering and product teams ship high-stakes changes safely every day using automated gates, flags, and design systems. Steal these ten habits for zero-drama Irish filing seasons.</p>
  </div>

  <!-- Open Editorial 2x5 Hairline Columns (ZERO card boxes — crisp rules directly on white paper) -->
  <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(5,minmax(0,1fr));gap:4px 22px;flex:1;min-height:0;min-width:0;">
    {"".join(rows_html)}
  </div>

  <!-- Midnight Navy Bottom Architectural Strip -->
  <div style="margin-top:8px;background:#0f172a;color:#e2e8f0;border:none;box-shadow:none;border-radius:6px;padding:7px 14px;display:flex;justify-content:space-between;align-items:center;gap:12px;font-size:8px;">
    <span><strong style="color:#34d5d0;">Peak-season shipping cadence:</strong> <strong style="color:#ffffff;">DO05</strong> Synthetic pack → <strong style="color:#ffffff;">DO03</strong> May–Aug shadow run → <strong style="color:#ffffff;">DO04</strong> Finance Act date flag → <strong style="color:#ffffff;">DO02</strong> pytest + ROS XSD gate → <strong style="color:#ffffff;">DO08/09</strong> zero-bleed pack + SHA-256 stamp.</span>
    <span style="background:#34d5d0;color:#0f172a;font-family:'DM Sans',sans-serif;font-weight:600;font-size:7.6px;padding:2px 8px;border-radius:4px;white-space:nowrap;">Zero October rewrites</span>
  </div>
</div>
"""


def _spread_cs(total_pages: int = 75) -> str:
    """Page 75 / 75 (CS) — Cross-Industry Steal Matrix: 40 Patterns -> 1 Irish Tax Stack (ed-tufte-margin)."""
    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-rev">Reviewer</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix H · 40-Steal Convergence Capstone</span><span class="pg">75 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:7px;">
    <div class="pat-num">CS</div>
    <div>
      <div class="kicker">Cross-Industry Convergence · 10 Legal Tech + 10 FinTech + 10 Data Science + 10 DevOps &amp; Design-Ops</div>
      <h1>Cross-Industry Matrix: 40 Steals → 1 Irish Tax Stack</h1>
    </div>
    <p class="deck">Great tax tech is never invented from scratch. Snap all 40 proven patterns across four disciplines into one repeatable Irish tax engine: Intake → Compute → Verify → Defend.</p>
  </div>

  <!-- Custom Animated Material 3 Convergence Blueprint SVG + Interactive Web-Only Discipline Filter -->
  <div class="m3-svg-host" style="position:relative;background:#ffffff;border-top:1px solid rgba(15,23,42,0.10);border-bottom:1px solid rgba(15,23,42,0.10);padding:6px 4px 4px 4px;margin-bottom:8px;">
    <div class="m3-cs-chips m3w-web-only" data-widget="cs-filter">
      <button type="button" class="m3-cs-chip active" data-cs-lane="all">All 40</button>
      <button type="button" class="m3-cs-chip" data-cs-lane="legal">Legal Tech (10)</button>
      <button type="button" class="m3-cs-chip" data-cs-lane="fintech">FinTech (10)</button>
      <button type="button" class="m3-cs-chip" data-cs-lane="ds">Data Science (10)</button>
      <button type="button" class="m3-cs-chip" data-cs-lane="devops">DevOps (10)</button>
    </div>
    <svg data-cs-svg="1" viewBox="0 0 1016 196" fill="none" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:190px;display:block;font-family:'DM Sans','Roboto',sans-serif;">
      <!-- Left-aligned blueprint caption (keeps right top band 100% clear for web-only discipline chips) -->
      <text x="8" y="13" font-size="8.2" font-weight="600" fill="#155e75">4 Disciplines (40 steals) → 4 Irish tax stages → 3 Flagship Irish recipes</text>

      <!-- CONVERGENCE CONNECTORS (Left 4 disciplines -> Center 4 stages) -->
      <!-- Legal Tech lane (Navy/Teal) -->
      <g data-cs-lane="legal">
        <path class="ink-draw" pathLength="1" style="--ink-d:50ms;" d="M214 40 C268 40 274 40 326 40" stroke="#0f172a" stroke-width="1.8" stroke-linecap="round"/>
        <path class="ink-draw" pathLength="1" style="--ink-d:110ms;" d="M214 44 C264 44 276 168 326 168" stroke="#0f172a" stroke-width="1.4" stroke-dasharray="4 3" stroke-linecap="round"/>
      </g>
      <!-- FinTech lane (Teal/Aqua) -->
      <g data-cs-lane="fintech">
        <path class="ink-draw" pathLength="1" style="--ink-d:90ms;" d="M214 82 C268 82 274 82 326 82" stroke="#155e75" stroke-width="1.8" stroke-linecap="round"/>
        <path class="ink-draw" pathLength="1" style="--ink-d:150ms;" d="M214 86 C264 86 276 126 326 126" stroke="#34d5d0" stroke-width="1.5" stroke-linecap="round"/>
      </g>
      <!-- Data Science lane (Aqua/Teal) -->
      <g data-cs-lane="ds">
        <path class="ink-draw" pathLength="1" style="--ink-d:130ms;" d="M214 126 C268 126 274 86 326 86" stroke="#155e75" stroke-width="1.6" stroke-linecap="round"/>
        <path class="ink-draw" pathLength="1" style="--ink-d:190ms;" d="M214 130 C268 130 274 130 326 130" stroke="#155e75" stroke-width="1.8" stroke-linecap="round"/>
      </g>
      <!-- DevOps & Design-Ops lane (Rose) -->
      <g data-cs-lane="devops">
        <path class="ink-draw" pathLength="1" style="--ink-d:170ms;" d="M214 168 C264 168 276 44 326 44" stroke="#b82568" stroke-width="1.4" stroke-dasharray="4 3" stroke-linecap="round"/>
        <path class="ink-draw" pathLength="1" style="--ink-d:230ms;" d="M214 172 C268 172 274 172 326 172" stroke="#b82568" stroke-width="1.8" stroke-linecap="round"/>
      </g>

      <!-- Stage -> Production Recipe connectors -->
      <path class="ink-draw" pathLength="1" style="--ink-d:270ms;" d="M652 42 C686 42 686 46 720 46" stroke="#155e75" stroke-width="1.6" stroke-linecap="round"/>
      <path class="ink-draw" pathLength="1" style="--ink-d:300ms;" d="M652 84 C686 84 686 104 720 104" stroke="#0f172a" stroke-width="1.6" stroke-linecap="round"/>
      <path class="ink-draw" pathLength="1" style="--ink-d:330ms;" d="M652 128 C686 128 686 108 720 108" stroke="#155e75" stroke-width="1.4" stroke-linecap="round"/>
      <path class="ink-draw" pathLength="1" style="--ink-d:360ms;" d="M652 170 C686 170 686 164 720 164" stroke="#b82568" stroke-width="1.6" stroke-linecap="round"/>

      <!-- LEFT: 4 DISCIPLINE NODES -->
      <g data-cs-lane="legal">
        <rect x="6" y="22" width="208" height="36" rx="5" fill="#0f172a"/>
        <rect x="14" y="29" width="24" height="22" rx="4" fill="#1e293b"/>
        <text x="26" y="43.5" text-anchor="middle" font-size="8.6" font-weight="600" fill="#34d5d0">L1</text>
        <text x="46" y="38" font-size="9.4" font-weight="600" fill="#ffffff">Legal Tech (10)</text>
        <text x="46" y="50" font-size="7.3" fill="#cbd5e1">Vault · Playbooks · LPP · Clocks</text>
      </g>
      <g data-cs-lane="fintech">
        <rect x="6" y="65" width="208" height="36" rx="5" fill="#e2f4f3"/>
        <rect x="14" y="72" width="24" height="22" rx="4" fill="#155e75"/>
        <text x="26" y="86.5" text-anchor="middle" font-size="8.6" font-weight="600" fill="#ffffff">FT</text>
        <text x="46" y="81" font-size="9.4" font-weight="600" fill="#0f172a">FinTech (10)</text>
        <text x="46" y="93" font-size="7.3" fill="#155e75">Ledgers · 3-Way · ECB FX · 4-Eyes</text>
      </g>
      <g data-cs-lane="ds">
        <rect x="6" y="108" width="208" height="36" rx="5" fill="#eef3f8"/>
        <rect x="14" y="115" width="24" height="22" rx="4" fill="#0f172a"/>
        <text x="26" y="129.5" text-anchor="middle" font-size="8.6" font-weight="600" fill="#34d5d0">DS</text>
        <text x="46" y="124" font-size="9.4" font-weight="600" fill="#0f172a">Data Science (10)</text>
        <text x="46" y="136" font-size="7.3" fill="#475569">dbt · DuckDB · Evals · Benford</text>
      </g>
      <g data-cs-lane="devops">
        <rect x="6" y="151" width="208" height="36" rx="5" fill="#fcebf3"/>
        <rect x="14" y="158" width="24" height="22" rx="4" fill="#b82568"/>
        <text x="26" y="172.5" text-anchor="middle" font-size="8.6" font-weight="600" fill="#ffffff">DO</text>
        <text x="46" y="167" font-size="9.4" font-weight="600" fill="#0f172a">DevOps &amp; Design (10)</text>
        <text x="46" y="179" font-size="7.3" fill="#9d1c58">CI Gates · Flags · docxtpl · OTel</text>
      </g>

      <!-- CENTER: 4 IRISH TAX DELIVERY STAGES -->
      <rect x="328" y="22" width="324" height="36" rx="5" fill="#e2f4f3"/>
      <text x="340" y="38" font-size="9.5" font-weight="600" fill="#0b3948">01 · Intake &amp; Cleanse</text>
      <text x="530" y="38" font-size="7.5" font-weight="600" fill="#155e75">en-IE · Zero PII</text>
      <text x="340" y="50" font-size="7.4" fill="#334155">Portals (L1-08/DO10) · Schema gates (DS01) · OCR/Webhooks (FT05/08)</text>

      <rect x="328" y="65" width="324" height="36" rx="5" fill="#0f172a"/>
      <text x="340" y="81" font-size="9.5" font-weight="600" fill="#34d5d0">02 · Compute &amp; Model</text>
      <text x="530" y="81" font-size="7.5" font-weight="600" fill="#ff7eb6">0% LLM math</text>
      <text x="340" y="93" font-size="7.4" fill="#cbd5e1">Immutable pools (FT01) · DuckDB/dbt (DS02/07) · Date flags (DO04)</text>

      <rect x="328" y="108" width="324" height="36" rx="5" fill="#eef3f8"/>
      <text x="340" y="124" font-size="9.5" font-weight="600" fill="#0f172a">03 · Verify &amp; Review</text>
      <text x="530" y="124" font-size="7.5" font-weight="600" fill="#155e75">M2 + CI Gates</text>
      <text x="340" y="136" font-size="7.4" fill="#334155">3-way recon &amp; 4-eyes (FT03/06) · Benford/Evals (DS03/05) · pytest (DO02)</text>

      <rect x="328" y="151" width="324" height="36" rx="5" fill="#fcebf3"/>
      <text x="340" y="167" font-size="9.5" font-weight="600" fill="#6b123b">04 · Deliver &amp; Defend</text>
      <text x="530" y="167" font-size="7.5" font-weight="600" fill="#b82568">ROS &amp; Level 2</text>
      <text x="340" y="179" font-size="7.4" fill="#6b123b">Bates E-Bibles &amp; LPP (L1-04/05) · Replay (FT10) · docxtpl &amp; OTel (DO08/09)</text>

      <!-- RIGHT: 3 FLAGSHIP IRISH CONVERGENCE RECIPES -->
      <rect x="722" y="22" width="288" height="49" rx="5" fill="#f4f7fa"/>
      <text x="732" y="36" font-size="8.8" font-weight="600" fill="#155e75">Recipe A · VAT3 &amp; Annual RTD Engine</text>
      <text x="732" y="48.5" font-size="7.2" fill="#334155">DO10 + DS01/07 + DO04 (9% Jul-26) + DS04/10 + DO02</text>
      <text x="732" y="61" font-size="7.2" font-weight="600" fill="#0f172a">→ 70% faster prep · 0 MM/DD flips · s.60 isolated</text>

      <rect x="722" y="79" width="288" height="49" rx="5" fill="#0f172a"/>
      <text x="732" y="93" font-size="8.8" font-weight="600" fill="#34d5d0">Recipe B · CT1, s.766C R&amp;D &amp; Form 11</text>
      <text x="732" y="105.5" font-size="7.2" fill="#cbd5e1">DO05 + DO03 shadow + DS02/08 + DO01/02 + DO08/07</text>
      <text x="732" y="118" font-size="7.2" font-weight="600" fill="#ff7eb6">→ 100% ROS XML ↔ PDF tie-out · zero Nov chaos</text>

      <rect x="722" y="136" width="288" height="51" rx="5" fill="#fcebf3"/>
      <text x="732" y="150" font-size="8.8" font-weight="600" fill="#9d1c58">Recipe C · M&amp;A &amp; Level 2 Risk Defence</text>
      <text x="732" y="162.5" font-size="7.2" fill="#6b123b">L1-01/03/05 + DS05 Benford + DO09 hash + L1-04/06</text>
      <text x="732" y="175" font-size="7.2" font-weight="600" fill="#0f172a">→ 3 weeks → 5 days ahead of Day 21 Notice</text>
    </svg>
  </div>

  <!-- 4-Column C05 Flat Tonal Stage Execution Matrix (Interactive Discipline Rows) -->
  <div data-cs-matrix="1" style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;flex:1;min-height:0;min-width:0;margin-bottom:8px;">
    <!-- Stage 1 -->
    <div class="m3-bento m3-bento-teal" style="background:#e2f4f3;border:none;box-shadow:none;border-radius:6px;padding:9px 10px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;">
      <div style="display:flex;flex-direction:column;gap:5px;">
        <div style="display:flex;justify-content:space-between;align-items:baseline;">
          <span style="font-family:'DM Sans',sans-serif;font-size:10.4px;font-weight:600;color:#0f172a;">01 · Intake &amp; Cleanse</span>
          <span style="font-family:'Roboto Mono',monospace;font-size:7px;font-weight:600;color:#155e75;">Raw → en-IE</span>
        </div>
        <div data-cs-lane="legal" style="border-top:1px solid rgba(21,94,117,0.16);padding-top:4px;font-size:7.65px;line-height:1.36;color:#1e293b;">
          <strong style="color:#0f172a;">Legal:</strong> Vault bulk grids (<code>01</code>), matter intake portals (<code>08</code>) &amp; <code>.msg</code> email dedup (<code>10</code>).
        </div>
        <div data-cs-lane="fintech" style="border-top:1px solid rgba(21,94,117,0.14);padding-top:4px;font-size:7.65px;line-height:1.36;color:#1e293b;">
          <strong style="color:#155e75;">FinTech:</strong> Confidence OCR (<code>FT05</code>), SharePoint webhooks (<code>FT08</code>) &amp; CRO UBO graphs (<code>FT09</code>).
        </div>
        <div data-cs-lane="ds" style="border-top:1px solid rgba(21,94,117,0.14);padding-top:4px;font-size:7.65px;line-height:1.36;color:#1e293b;">
          <strong style="color:#155e75;">Data Sci:</strong> Pydantic/PQ schema gates (<code>DS01</code>) &amp; Splink/RapidFuzz vendor match (<code>DS06</code>).
        </div>
        <div data-cs-lane="devops" style="border-top:1px solid rgba(21,94,117,0.14);padding-top:4px;font-size:7.65px;line-height:1.36;color:#1e293b;">
          <strong style="color:#b82568;">DevOps:</strong> Self-service validated intake (<code>DO10</code>) &amp; zero-PII <code>Acme IE</code> test packs (<code>DO05</code>).
        </div>
      </div>
      <div style="border-top:1px solid rgba(21,94,117,0.16);padding-top:4px;font-family:'Roboto Mono',monospace;font-size:7px;color:#155e75;">Gate: 0 MM/DD flips · 0 raw PII</div>
    </div>

    <!-- Stage 2 -->
    <div class="m3-bento m3-bento-navy" style="background:#0f172a;border:none;box-shadow:none;border-radius:6px;padding:9px 10px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;color:#f8fafc;">
      <div style="display:flex;flex-direction:column;gap:5px;">
        <div style="display:flex;justify-content:space-between;align-items:baseline;">
          <span style="font-family:'DM Sans',sans-serif;font-size:10.4px;font-weight:600;color:#ffffff;">02 · Compute &amp; Model</span>
          <span style="font-family:'Roboto Mono',monospace;font-size:7px;font-weight:600;color:#34d5d0;">0% LLM math</span>
        </div>
        <div data-cs-lane="legal" style="border-top:1px solid rgba(255,255,255,0.14);padding-top:4px;font-size:7.65px;line-height:1.36;color:#e2e8f0;">
          <strong style="color:#34d5d0;">Legal:</strong> 3-tier RAG Tax Deed playbooks (<code>02</code>) &amp; tagged <code>s.615</code>/<code>s.80</code> clause banks (<code>07</code>).
        </div>
        <div data-cs-lane="fintech" style="border-top:1px solid rgba(255,255,255,0.12);padding-top:4px;font-size:7.65px;line-height:1.36;color:#e2e8f0;">
          <strong style="color:#34d5d0;">FinTech:</strong> Immutable pool ledgers (<code>FT01</code>), SHA-256 re-runs (<code>FT02</code>) &amp; ECB <code>s.37(4)</code> FX (<code>FT07</code>).
        </div>
        <div data-cs-lane="ds" style="border-top:1px solid rgba(255,255,255,0.12);padding-top:4px;font-size:7.65px;line-height:1.36;color:#e2e8f0;">
          <strong style="color:#34d5d0;">Data Sci:</strong> <code>dbt</code> lineage DAGs (<code>DS02</code>), DuckDB 2M rows (<code>DS07</code>) &amp; Finance Act rule stores (<code>DS08</code>).
        </div>
        <div data-cs-lane="devops" style="border-top:1px solid rgba(255,255,255,0.12);padding-top:4px;font-size:7.65px;line-height:1.36;color:#e2e8f0;">
          <strong style="color:#ff7eb6;">DevOps:</strong> Effective-date flags (<code>DO04</code>: 9% Jul-26, 35% R&amp;D) &amp; shadow canary runs (<code>DO03</code>).
        </div>
      </div>
      <div style="border-top:1px solid rgba(255,255,255,0.14);padding-top:4px;font-family:'Roboto Mono',monospace;font-size:7px;color:#34d5d0;">Gate: Deterministic €0.00 pools</div>
    </div>

    <!-- Stage 3 -->
    <div class="m3-bento m3-bento-slate" style="background:#eef3f8;border:none;box-shadow:none;border-radius:6px;padding:9px 10px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;">
      <div style="display:flex;flex-direction:column;gap:5px;">
        <div style="display:flex;justify-content:space-between;align-items:baseline;">
          <span style="font-family:'DM Sans',sans-serif;font-size:10.4px;font-weight:600;color:#0f172a;">03 · Verify &amp; Review</span>
          <span style="font-family:'Roboto Mono',monospace;font-size:7px;font-weight:600;color:#155e75;">Exception-first</span>
        </div>
        <div data-cs-lane="legal" style="border-top:1px solid rgba(15,23,42,0.10);padding-top:4px;font-size:7.65px;line-height:1.36;color:#1e293b;">
          <strong style="color:#0f172a;">Legal:</strong> v5-vs-v1 baseline blacklines (<code>03</code>) &amp; TDM / TAC <code>s.949AO</code> citation audit (<code>06</code>).
        </div>
        <div data-cs-lane="fintech" style="border-top:1px solid rgba(15,23,42,0.08);padding-top:4px;font-size:7.65px;line-height:1.36;color:#1e293b;">
          <strong style="color:#155e75;">FinTech:</strong> 3-way gross break queues (<code>FT03</code>), cap radar (<code>FT04</code>) &amp; 4-eyes ROS locks (<code>FT06</code>).
        </div>
        <div data-cs-lane="ds" style="border-top:1px solid rgba(15,23,42,0.08);padding-top:4px;font-size:7.65px;line-height:1.36;color:#1e293b;">
          <strong style="color:#155e75;">Data Sci:</strong> Golden evals (<code>DS03</code>), <code>&lt;0.90</code> HITL (<code>DS04</code>), Benford/ERR (<code>DS05</code>) &amp; drift alerts (<code>DS09</code>).
        </div>
        <div data-cs-lane="devops" style="border-top:1px solid rgba(15,23,42,0.08);padding-top:4px;font-size:7.65px;line-height:1.36;color:#1e293b;">
          <strong style="color:#b82568;">DevOps:</strong> YoY <code>&gt;€1k</code> PR diff review (<code>DO01</code>) &amp; automated <code>pytest</code> + ROS XSD CI gates (<code>DO02</code>).
        </div>
      </div>
      <div style="border-top:1px solid rgba(15,23,42,0.10);padding-top:4px;font-family:'Roboto Mono',monospace;font-size:7px;color:#475569;">Gate: 90-sec M2 + CI green</div>
    </div>

    <!-- Stage 4 -->
    <div class="m3-bento m3-bento-blush" style="background:#fcebf3;border:none;box-shadow:none;border-radius:6px;padding:9px 10px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;">
      <div style="display:flex;flex-direction:column;gap:5px;">
        <div style="display:flex;justify-content:space-between;align-items:baseline;">
          <span style="font-family:'DM Sans',sans-serif;font-size:10.4px;font-weight:600;color:#0f172a;">04 · Deliver &amp; Defend</span>
          <span style="font-family:'Roboto Mono',monospace;font-size:7px;font-weight:600;color:#b82568;">Audit-ready</span>
        </div>
        <div data-cs-lane="legal" style="border-top:1px solid rgba(184,37,104,0.16);padding-top:4px;font-size:7.65px;line-height:1.36;color:#1e293b;">
          <strong style="color:#0f172a;">Legal:</strong> Bates E-Bibles (<code>04</code>), Smurfit LPP scrub (<code>05</code>) &amp; <code>s.980</code> CG50A closing trackers (<code>09</code>).
        </div>
        <div data-cs-lane="fintech" style="border-top:1px solid rgba(184,37,104,0.14);padding-top:4px;font-size:7.65px;line-height:1.36;color:#1e293b;">
          <strong style="color:#155e75;">FinTech:</strong> Event-sourced 4-yr <code>s.959AA</code> replay packs &amp; SHA-256 ROS receipts (<code>FT10</code>).
        </div>
        <div data-cs-lane="ds" style="border-top:1px solid rgba(184,37,104,0.14);padding-top:4px;font-size:7.65px;line-height:1.36;color:#1e293b;">
          <strong style="color:#155e75;">Data Sci:</strong> SHAP-style attribution cards pinning statute, quote &amp; confidence (<code>DS10</code>).
        </div>
        <div data-cs-lane="devops" style="border-top:1px solid rgba(184,37,104,0.14);padding-top:4px;font-size:7.65px;line-height:1.36;color:#1e293b;">
          <strong style="color:#b82568;">DevOps:</strong> Slide design systems (<code>DO07</code>), <code>docxtpl</code> packs (<code>DO08</code>), OTel/X3 traces (<code>DO09</code>) &amp; backlogs (<code>DO06</code>).
        </div>
      </div>
      <div style="border-top:1px solid rgba(184,37,104,0.16);padding-top:4px;font-family:'Roboto Mono',monospace;font-size:7px;color:#9d1c58;">Gate: Day 21/28 Level 2 ready</div>
    </div>
  </div>

  <!-- Bottom Midnight Navy Capstone Rule Strip -->
  <div style="background:#0f172a;color:#e2e8f0;border:none;box-shadow:none;border-radius:6px;padding:7px 14px;display:flex;justify-content:space-between;align-items:center;gap:12px;font-size:7.9px;">
    <span><strong style="color:#34d5d0;">The 40-Steal Principle:</strong> Legal Tech protects privilege &amp; drafting; FinTech enforces ledgers &amp; tie-outs; Data Science kills dirty inputs &amp; silent drift; DevOps &amp; Design-Ops ship every Finance Act change safely.</span>
    <span style="background:#ff7eb6;color:#0f172a;font-family:'DM Sans',sans-serif;font-weight:600;font-size:7.5px;padding:2px 8px;border-radius:4px;white-space:nowrap;">Start Monday: steal 1 pattern zero-code</span>
  </div>
</div>
"""


def build_legal_tech_spreads(total_pages: int = 75) -> str:
    """Return HTML for Appendix H spreads L1–L3, PY, FT, DS, DO, CS (Pages 68–75)."""
    return "\n".join(
        [
            _spread_l1(total_pages=total_pages),
            _spread_l2(total_pages=total_pages),
            _spread_l3(total_pages=total_pages),
            _spread_py(total_pages=total_pages),
            _spread_ft(total_pages=total_pages),
            _spread_ds(total_pages=total_pages),
            _spread_do(total_pages=total_pages),
            _spread_cs(total_pages=total_pages),
        ]
    )
