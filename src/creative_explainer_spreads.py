#!/usr/bin/env python3
"""
Appendix I — Creative Concept Explainers & Interactive Practitioner Labs (Spreads AG, GY, VL, RC, AN · Pages 76–80)
The Tax Tech Cookbook — Material Design 3 V02 Navy Hero Split · C05 Flat Tonal M3 Slab Edition (v6.0)

Author: David O'Meara — Tax Tech Solution Designer
Palette:
  - Midnight Navy (Primary):      #0f172a
  - Deep Ocean Teal (Secondary):  #155e75
  - Vibrant Aqua (Secondary):     #34d5d0 (container #d2f4f2)
  - Expressive Rose (Tertiary):   #ff7eb6 (accessible text #b82568, container #ffe4ef)
  - C05 Flat Tonal Slabs:         #eef3f8 / #e2f4f3 / #fcebf3 / #f4f7fa / #0f172a (6px tight radius, 0 borders, 0 shadows)

Typography: DM Sans (600 headings / 500 labels) + Roboto (400 body) + Roboto Mono (code & tabular metrics)
100% Ireland-native tax specificity (TCA 1997, VATCA 2010, SDCA 1999, CRO, ROS, DD/MM/YYYY); zero forbidden brand/jurisdiction terms.
"""

from __future__ import annotations

import html


def _esc(text: str) -> str:
    return html.escape(text, quote=True)


def _spread_ag(total_pages: int = 80) -> str:
    """Page 76 / 80 (AG) — Agentic Tax Workflows (ed-fullbleed-split)."""
    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-rev">Reviewer</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix I · Agentic tax architecture</span><span class="pg">76 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:8px;">
    <div class="pat-num">AG</div>
    <div>
      <div class="kicker">Chef + Digital Scale + Sous-Chef · Never Hand an Autonomous Intern the ROS Signing Key</div>
      <h1>Agentic Tax Workflows: Prompt → Chain → Tool Agent → Maker-Checker</h1>
    </div>
    <p class="deck">Most "AI agent" failures happen because teams jump straight to autonomy. Climb this four-tier ladder: let agents read, route, and call Python — while deterministic code and humans hold the ROS wall.</p>
  </div>

  <!-- Custom Animated 4-Tier Escalation Ladder SVG + Web-Only Autonomy Dial -->
  <div class="m3-svg-host" style="position:relative;background:#f4f7fa;border:none;border-radius:6px;padding:8px 10px 7px 10px;margin-bottom:9px;">
    <div class="m3-ag-chips m3w-web-only" data-widget="ag-dial">
      <button type="button" class="m3-ag-chip active" data-ag-tier="all">All 4 tiers</button>
      <button type="button" class="m3-ag-chip" data-ag-tier="t1">01 Prompt</button>
      <button type="button" class="m3-ag-chip" data-ag-tier="t2">02 Chain</button>
      <button type="button" class="m3-ag-chip" data-ag-tier="t3">03 Tool Agent</button>
      <button type="button" class="m3-ag-chip" data-ag-tier="t4">04 Maker-Checker</button>
    </div>
    <svg data-ag-svg="1" viewBox="0 0 1016 154" fill="none" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:148px;display:block;font-family:'DM Sans','Roboto',sans-serif;">
      <text x="6" y="12" font-size="8.2" font-weight="600" fill="#155e75">Escalation ladder: probabilistic speed on the left · deterministic code &amp; partner gate on the right</text>

      <!-- Connecting ink-draw arrows -->
      <path class="ink-draw" pathLength="1" style="--ink-d:60ms;" d="M222 86 L252 86" stroke="#155e75" stroke-width="2" stroke-linecap="round"/>
      <polygon points="252,86 245,82 245,90" fill="#155e75"/>
      <path class="ink-draw" pathLength="1" style="--ink-d:160ms;" d="M466 86 L496 86" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/>
      <polygon points="496,86 489,82 489,90" fill="#0f172a"/>
      <path class="ink-draw" pathLength="1" style="--ink-d:260ms;" d="M710 86 L740 86" stroke="#b82568" stroke-width="2" stroke-linecap="round"/>
      <polygon points="740,86 733,82 733,90" fill="#b82568"/>

      <!-- Hard Deterministic Wall vertical hairline between Tool Agent and ROS Filing -->
      <line x1="726" y1="24" x2="726" y2="148" stroke="#ff7eb6" stroke-width="1.5" stroke-dasharray="4 3"/>

      <!-- Tier 1: Single Prompt -->
      <g data-ag-tier="t1">
        <rect x="6" y="34" width="216" height="106" rx="6" fill="#ffffff"/>
        <rect x="16" y="44" width="28" height="22" rx="4" fill="#eef3f8"/>
        <text x="30" y="58.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#0f172a">01</text>
        <text x="52" y="54" font-size="9.8" font-weight="600" fill="#0f172a">Single Prompt</text>
        <text x="52" y="66" font-size="7.3" fill="#64748b">Copywriter · 1 turn</text>
        <text x="16" y="86" font-size="7.7" fill="#334155">1 scrubbed file → 1 structured answer</text>
        <text x="16" y="99" font-size="7.7" fill="#334155">or X2 5-clause Harvey draft.</text>
        <rect x="16" y="114" width="196" height="16" rx="4" fill="#eef3f8"/>
        <text x="114" y="125" text-anchor="middle" font-size="7.3" font-weight="600" fill="#0f172a">Risk: Low · Human reads every word</text>
      </g>

      <!-- Tier 2: Chained Workflow -->
      <g data-ag-tier="t2">
        <rect x="254" y="30" width="212" height="110" rx="6" fill="#e2f4f3"/>
        <rect x="264" y="40" width="28" height="22" rx="4" fill="#155e75"/>
        <text x="278" y="54.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#ffffff">02</text>
        <text x="300" y="50" font-size="9.8" font-weight="600" fill="#0f172a">Chained Workflow</text>
        <text x="300" y="62" font-size="7.3" fill="#155e75">Prep line · Fixed steps</text>
        <text x="264" y="83" font-size="7.7" fill="#1e293b">Extract → Tag s.60 → Compare v5 vs v1</text>
        <text x="264" y="96" font-size="7.7" fill="#1e293b">→ JSON table with PDF page pins.</text>
        <rect x="264" y="114" width="192" height="16" rx="4" fill="#ffffff"/>
        <text x="360" y="125" text-anchor="middle" font-size="7.3" font-weight="600" fill="#155e75">Predictable order · Zero free wandering</text>
      </g>

      <!-- Tier 3: Tool-Calling Agent -->
      <g data-ag-tier="t3">
        <rect x="498" y="26" width="212" height="114" rx="6" fill="#0f172a"/>
        <rect x="508" y="36" width="28" height="22" rx="4" fill="#34d5d0"/>
        <text x="522" y="50.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#0f172a">03</text>
        <text x="544" y="46" font-size="9.8" font-weight="600" fill="#ffffff">Tool-Calling Agent</text>
        <text x="544" y="58" font-size="7.3" fill="#34d5d0">Chef + Digital Scale (MCP/PY)</text>
        <text x="508" y="79" font-size="7.7" fill="#e2e8f0">LLM routes &amp; reads; delegates ALL math</text>
        <text x="508" y="92" font-size="7.7" fill="#e2e8f0">to Python, DuckDB &amp; TDM search tools.</text>
        <rect x="508" y="114" width="192" height="16" rx="4" fill="#155e75"/>
        <text x="604" y="125" text-anchor="middle" font-size="7.3" font-weight="600" fill="#d2f4f2">Tools hold €0.00 math &amp; schema locks</text>
      </g>

      <!-- Tier 4: Maker-Checker Swarm -->
      <g data-ag-tier="t4">
        <rect x="742" y="22" width="268" height="118" rx="6" fill="#fcebf3"/>
        <rect x="752" y="32" width="28" height="22" rx="4" fill="#b82568"/>
        <text x="766" y="46.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#ffffff">04</text>
        <text x="788" y="42" font-size="9.8" font-weight="600" fill="#0f172a">Maker-Checker Swarm</text>
        <text x="788" y="54" font-size="7.3" fill="#9d1c58">Drafter + Auditor + Human Sign-Off</text>
        <text x="752" y="75" font-size="7.7" fill="#334155">Agent A drafts; Agent B attacks cites &amp;</text>
        <text x="752" y="88" font-size="7.7" fill="#334155">checks s.959AA / s.60; Partner approves</text>
        <text x="752" y="101" font-size="7.7" fill="#334155">exceptions &gt;€1k before ROS unlock.</text>
        <rect x="752" y="114" width="248" height="16" rx="4" fill="#0f172a"/>
        <text x="876" y="125" text-anchor="middle" font-size="7.3" font-weight="600" fill="#ff7eb6">Human holds ROS key · Full audit trace</text>
      </g>
    </svg>
  </div>

  <!-- 4-Column Flat Tonal Tier Breakdown (Synced with Web-Only Autonomy Dial) -->
  <div data-ag-cards="1" style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;flex:1;min-height:0;min-width:0;margin-bottom:9px;">
    <div data-ag-tier="t1" class="m3-bento m3-bento-slate" style="background:#eef3f8;border:none;border-radius:6px;padding:10px 11px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;">
      <div style="display:flex;flex-direction:column;gap:5px;">
        <div style="display:flex;justify-content:space-between;align-items:baseline;">
          <span style="font-family:'DM Sans',sans-serif;font-size:10.4px;font-weight:600;color:#0f172a;">01 · Single Prompt</span>
          <span style="font-family:'Roboto Mono',monospace;font-size:7px;color:#475569;">5 mins</span>
        </div>
        <div style="border-top:1px solid rgba(15,23,42,0.09);padding-top:4.5px;font-size:7.9px;line-height:1.4;color:#334155;">
          <strong style="color:#0f172a;">Use for:</strong> Plain-language client emails, summarising a scrubbed Revenue letter, or drafting an s.60 query list.
        </div>
        <div style="font-size:7.9px;line-height:1.4;color:#0f172a;">
          <strong style="color:#155e75;">Guardrail:</strong> Always scrub via M1 Airlock first; never ask for totals or tax rates from memory.
        </div>
      </div>
      <div style="border-top:1px solid rgba(15,23,42,0.09);padding-top:4.5px;font-family:'Roboto Mono',monospace;font-size:7.1px;color:#155e75;">Pairs: M1 + X2 · Zero code</div>
    </div>

    <div data-ag-tier="t2" class="m3-bento m3-bento-teal" style="background:#e2f4f3;border:none;border-radius:6px;padding:10px 11px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;">
      <div style="display:flex;flex-direction:column;gap:5px;">
        <div style="display:flex;justify-content:space-between;align-items:baseline;">
          <span style="font-family:'DM Sans',sans-serif;font-size:10.4px;font-weight:600;color:#0f172a;">02 · Chained Workflow</span>
          <span style="font-family:'Roboto Mono',monospace;font-size:7px;color:#155e75;">Fixed DAG</span>
        </div>
        <div style="border-top:1px solid rgba(21,94,117,0.14);padding-top:4.5px;font-size:7.9px;line-height:1.4;color:#334155;">
          <strong style="color:#0f172a;">Use for:</strong> Intake triage of 60 Form 11 PDFs, Tax Deed redline scoring vs. 3-tier playbook, or Bates chronology indexing.
        </div>
        <div style="font-size:7.9px;line-height:1.4;color:#0f172a;">
          <strong style="color:#155e75;">Guardrail:</strong> Each step outputs strict JSON schema; low-confidence rows (&lt;0.90) pause for senior review.
        </div>
      </div>
      <div style="border-top:1px solid rgba(21,94,117,0.14);padding-top:4.5px;font-family:'Roboto Mono',monospace;font-size:7.1px;color:#155e75;">Pairs: 02 + L1 · Harvey Workflows</div>
    </div>

    <div data-ag-tier="t3" class="m3-bento m3-bento-navy" style="background:#0f172a;border:none;border-radius:6px;padding:10px 11px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;color:#f8fafc;">
      <div style="display:flex;flex-direction:column;gap:5px;">
        <div style="display:flex;justify-content:space-between;align-items:baseline;">
          <span style="font-family:'DM Sans',sans-serif;font-size:10.4px;font-weight:600;color:#ffffff;">03 · Tool-Calling Agent</span>
          <span style="font-family:'Roboto Mono',monospace;font-size:7px;color:#34d5d0;">LLM + PY/MCP</span>
        </div>
        <div style="border-top:1px solid rgba(255,255,255,0.14);padding-top:4.5px;font-size:7.9px;line-height:1.4;color:#cbd5e1;">
          <strong style="color:#34d5d0;">Use for:</strong> Reading messy ERP exports + invoking Harvey Python Sandbox / DuckDB to compute VAT3 T1/T2/T3 &amp; s.284 pools.
        </div>
        <div style="font-size:7.9px;line-height:1.4;color:#f1f5f9;">
          <strong style="color:#ff7eb6;">Guardrail:</strong> Read-only tools only; code computes every euro, Mod-23 PPSN &amp; ROS XSD check deterministically.
        </div>
      </div>
      <div style="border-top:1px solid rgba(255,255,255,0.14);padding-top:4.5px;font-family:'Roboto Mono',monospace;font-size:7.1px;color:#34d5d0;">Pairs: 06 + PY · Digital scale</div>
    </div>

    <div data-ag-tier="t4" class="m3-bento m3-bento-blush" style="background:#fcebf3;border:none;border-radius:6px;padding:10px 11px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;">
      <div style="display:flex;flex-direction:column;gap:5px;">
        <div style="display:flex;justify-content:space-between;align-items:baseline;">
          <span style="font-family:'DM Sans',sans-serif;font-size:10.4px;font-weight:600;color:#0f172a;">04 · Maker-Checker</span>
          <span style="font-family:'Roboto Mono',monospace;font-size:7px;color:#b82568;">4-Eyes Gate</span>
        </div>
        <div style="border-top:1px solid rgba(184,37,104,0.14);padding-top:4.5px;font-size:7.9px;line-height:1.4;color:#334155;">
          <strong style="color:#9d1c58;">Use for:</strong> High-stakes s.615/s.626B memos &amp; Revenue Level 2 packs — Critic agent tries to break every cite &amp; date before partner review.
        </div>
        <div style="font-size:7.9px;line-height:1.4;color:#0f172a;">
          <strong style="color:#b82568;">Guardrail:</strong> Hard human approval gate (M2 + FT06); zero autonomous filing or external client emailing.
        </div>
      </div>
      <div style="border-top:1px solid rgba(184,37,104,0.14);padding-top:4.5px;font-family:'Roboto Mono',monospace;font-size:7.1px;color:#b82568;">Pairs: M2 + FT06 · Partner wall</div>
    </div>
  </div>

  <!-- Bottom Two-Zone Decision Bar: Where Agents Win vs. Where Deterministic Code Holds the Wall -->
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
    <div style="background:#0f172a;color:#e2e8f0;border-radius:6px;padding:7px 12px;font-size:7.85px;line-height:1.38;">
      <strong style="color:#34d5d0;font-family:'DM Sans',sans-serif;">✓ Where Agents Win (Unstructured &amp; Language):</strong> Intake triage across 80 PDFs · Revenue TDM &amp; eBrief cite checks · Tax Deed 3-tier redlines · Bates chronology indexing · Plain-language client explanations.
    </div>
    <div style="background:#155e75;color:#f8fafc;border-radius:6px;padding:7px 12px;font-size:7.85px;line-height:1.38;">
      <strong style="color:#ffe4ef;font-family:'DM Sans',sans-serif;">■ Where Code &amp; Humans Hold the Wall (Exact &amp; Legal):</strong> VAT3 T1/T2/T3 math · s.284 8-yr W&amp;T &amp; s.411 75% pools · PPSN Mod-23 &amp; ROS XSD compilation · Signing &amp; uploading returns to ROS.
    </div>
  </div>
</div>
"""


def _spread_gy(total_pages: int = 80) -> str:
    """Page 77 / 80 (GY) — The Tax Tech Graveyard (ed-open-columns: ZERO card boxes!)."""
    obits = [
        {
            "rip": "RIP 01",
            "accent": "#b82568",
            "title": 'The 18-Month "Build Our Own Harvey"',
            "epitaph": "Spent €280k building a custom chat wrapper; superseded by native Enterprise AI two weeks before launch.",
            "cause": "Built bespoke infrastructure for a fast-commoditising AI layer instead of focusing on proprietary Irish tax rules.",
            "antidote": "B3 · Right-Size the Build (Buy core AI; build tiny 20-line tax scripts).",
        },
        {
            "rip": "RIP 02",
            "accent": "#0f172a",
            "title": "The LLM Running SUMIFS",
            "epitaph": "Confidently summed 412 VAT lines off by €4,820 — killed partner trust in AI across the entire practice overnight.",
            "cause": "Asked a probabilistic language model to perform deterministic accounting arithmetic instead of delegating to Python/Excel.",
            "antidote": "06 · Deterministic vs. Probabilistic Wall + PY (0% LLM arithmetic).",
        },
        {
            "rip": "RIP 03",
            "accent": "#155e75",
            "title": "The Demo Built on 1 Clean PDF",
            "epitaph": "Wowed the leadership meeting on a spotless sample invoice; crashed on Client #2's sideways scan and MM/DD/YYYY CSV.",
            "cause": "Never tested against real Irish edge cases: negative credit notes, reversed journals, multi-rate hotel bills & bad PPSNs.",
            "antidote": "F1 · Golden Ugly Pack (20 nasty scrubbed Irish files before rollout).",
        },
        {
            "rip": "RIP 04",
            "accent": "#b82568",
            "title": "The Macro Only One Senior Understands",
            "epitaph": "Worked brilliantly for two years until its author left for industry; nobody dared touch the 900-line VBA module.",
            "cause": "Zero documentation, hardcoded cell coordinates, and hidden state trapped inside one person's desktop workbook.",
            "antidote": "X5 · Excel Ladder + X9 Unbreakable Workbook (Power Query / Git Python).",
        },
        {
            "rip": "RIP 05",
            "accent": "#0f172a",
            "title": "The October Pay & File Launch",
            "epitaph": "Shipped a brand-new Form 11 automation on 19 October; stressed seniors immediately abandoned it and copied last year's Excel.",
            "cause": "Tried to change team muscle memory during peak ROS filing crunch instead of shadow-running in quiet summer months.",
            "antidote": "X4 · 12-Month Tax Season Calendar + DO03 May–August Shadow Mode.",
        },
        {
            "rip": "RIP 06",
            "accent": "#155e75",
            "title": "Automating a Broken Step",
            "epitaph": "Built a slick Power Automate flow that dutifully emailed clients three contradictory document requests twice as fast.",
            "cause": "Paved the cowpath without simplifying the underlying checklist, canonical data model, or client intake experience.",
            "antidote": "01 · Chase & Intake Killer + 03 Canonical Tax Model (simplify first).",
        },
        {
            "rip": "RIP 07",
            "accent": "#b82568",
            "title": "The SharePoint Graveyard Nobody Opens",
            "epitaph": "Forty-two beautifully tagged prompt PDFs uploaded to a nested intranet folder — total views after Week 2: zero.",
            "cause": "Required busy advisers to hunt through three clicks away from Word, Excel, and Outlook to find a tool.",
            "antidote": "Z2 · SharePoint Lists + Z5 1-Page Desk Cheat Card (meet people in M365).",
        },
        {
            "rip": "RIP 08",
            "accent": "#0f172a",
            "title": "Solving a Problem Partners Don't Hate",
            "epitaph": "Automated a 12-minute task once a year while ignoring the 6-hour bi-monthly VAT3 s.60 reconciliation everybody dreads.",
            "cause": "Chased shiny tech demos instead of logging real team friction hours during September CT1 and November Form 11 crunch.",
            "antidote": "X10 · Automation ROI Quadrant + RC Partner ROI Calculator.",
        },
    ]

    cols = []
    for idx, o in enumerate(obits):
        top_rule = "2px solid #0f172a" if idx < 2 else "1px solid rgba(15,23,42,0.13)"
        cols.append(
            f"""
    <div style="border-top:{top_rule};padding:9px 2px 6px 2px;display:grid;grid-template-columns:56px 1fr;gap:10px;align-items:start;min-width:0;min-height:0;overflow:hidden;">
      <div style="display:flex;flex-direction:column;gap:2px;">
        <span style="font-family:'Roboto Mono',monospace;font-size:8.4px;font-weight:700;color:{o['accent']};letter-spacing:0.02em;">{o['rip']}</span>
        <span style="width:24px;height:2px;background:{o['accent']};border-radius:1px;opacity:0.75;"></span>
      </div>
      <div style="min-width:0;display:flex;flex-direction:column;gap:3.5px;">
        <div style="font-family:'DM Sans',sans-serif;font-size:10.6px;font-weight:600;color:#0f172a;line-height:1.18;">{_esc(o['title'])}</div>
        <div style="font-size:7.9px;line-height:1.38;color:#64748b;font-style:italic;">“{_esc(o['epitaph'])}”</div>
        <div style="font-size:7.9px;line-height:1.38;color:#334155;"><strong style="color:#0f172a;font-family:'DM Sans',sans-serif;">Cause of death —</strong> {_esc(o['cause'])}</div>
        <div style="font-size:7.8px;line-height:1.36;color:#155e75;"><strong style="color:{o['accent']};font-family:'DM Sans',sans-serif;">Antidote —</strong> {_esc(o['antidote'])}</div>
      </div>
    </div>"""
        )

    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-rev">Reviewer</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix I · Honest post-mortems</span><span class="pg">77 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:9px;">
    <div class="pat-num">GY</div>
    <div>
      <div class="kicker">Anti-Pattern Field Guide · Learn From Eight Expensive Failures Without Repeating One</div>
      <h1>The Tax Tech Graveyard: 8 Projects That Look Smart &amp; Quietly Die</h1>
    </div>
    <p class="deck">Every tax practice has buried at least three of these. Spot the warning signs in week one — and pair each tombstone with the exact Cookbook spread that prevents it.</p>
  </div>

  <!-- Open Editorial 2x4 Obituary Columns (ZERO card boxes — crisp hairlines on clean white paper) -->
  <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(4,minmax(0,1fr));gap:6px 26px;flex:1;min-height:0;min-width:0;">
    {"".join(cols)}
  </div>

  <!-- Bottom Midnight Navy Epitaph Strip -->
  <div style="margin-top:9px;background:#0f172a;color:#e2e8f0;border:none;border-radius:6px;padding:7.5px 14px;display:flex;justify-content:space-between;align-items:center;gap:12px;font-size:8px;">
    <span><strong style="color:#ff7eb6;">The Graveyard Litmus Test:</strong> Before writing line 1, ask — <em>Does this pass 20 ugly Irish files? Does it run in May before October crunch? Can a colleague run it if I am on leave?</em></span>
    <span style="background:#34d5d0;color:#0f172a;font-family:'DM Sans',sans-serif;font-weight:600;font-size:7.6px;padding:2px 8px;border-radius:4px;white-space:nowrap;">3 Yeses → Ship it</span>
  </div>
</div>
"""


def _spread_vl(total_pages: int = 80) -> str:
    """Page 78 / 80 (VL) — Irish Tax Micro-Validator & Airlock Pocket Lab (ed-poster-stat)."""
    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-rev">Reviewer</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix I · Offline client-side sandbox</span><span class="pg">78 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:8px;">
    <div class="pat-num">VL</div>
    <div>
      <div class="kicker">Zero-Network Pocket Lab · Worked Irish Rules in Print · Live Playable Validators in Web App</div>
      <h1>Irish Tax Micro-Validator &amp; Airlock Pocket Lab</h1>
    </div>
    <p class="deck">Test Irish PPSN Mod-23 checksums, VAT/CRO formats, DD/MM/YYYY locale flips, and local PII scrubbing live in your browser — 100% client-side, zero data leaves your laptop.</p>
  </div>

  <!-- 2x2 Flat Tonal M3 Pocket Lab Slabs -->
  <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(2,minmax(0,1fr));gap:10px;flex:1;min-height:0;min-width:0;margin-bottom:8px;">

    <!-- Lab 01: Live PPSN Mod-23 Calculator -->
    <div data-widget="vl-ppsn" class="m3-bento m3-bento-navy" style="background:#0f172a;border:none;border-radius:6px;padding:11px 13px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;color:#f8fafc;min-width:0;overflow:hidden;">
      <div style="display:flex;flex-direction:column;gap:6px;">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
          <span style="font-family:'DM Sans',sans-serif;font-size:11px;font-weight:600;color:#ffffff;">01 · Irish PPSN Mod-23 Calculator</span>
          <span class="vl-ppsn-pill" style="font-family:'Roboto Mono',monospace;font-size:7.6px;font-weight:600;padding:2px 7px;border-radius:4px;background:#155e75;color:#d2f4f2;">✓ Valid · Rem 11 → K</span>
        </div>
        <div style="font-size:7.8px;color:#cbd5e1;line-height:1.38;">
          Weights <code>8,7,6,5,4,3,2</code> on digits 1–7 + <code>9 × (ord(c9)−64)</code> for post-2013 9th letter, then <code>sum mod 23</code> maps to <code>WABCDEFGHIJKLMNOPQRSTUV</code>.
        </div>
        <!-- Web-only interactive input + sample buttons -->
        <div class="m3w-web-only" style="align-items:center;gap:5px;flex-wrap:wrap;">
          <input type="text" class="vl-ppsn-input" value="4821904K" maxlength="9" aria-label="Enter Irish PPSN" style="width:118px;height:25px;padding:0 8px;border:none;border-radius:4px;background:#1e293b;color:#34d5d0;font-family:'Roboto Mono',monospace;font-size:9.5px;font-weight:600;letter-spacing:0.04em;"/>
          <button type="button" class="vl-sample-btn" data-ppsn-sample="4821904K">4821904K ✓</button>
          <button type="button" class="vl-sample-btn" data-ppsn-sample="1234567FA">1234567FA ✓</button>
          <button type="button" class="vl-sample-btn" data-ppsn-sample="4821904A">4821904A ✕</button>
        </div>
        <!-- Live math breakdown (also serves as crisp worked example in print PDF!) -->
        <div class="vl-ppsn-math" style="background:#18243d;border-radius:4px;padding:7px 9px;font-family:'Roboto Mono',monospace;font-size:7.5px;line-height:1.48;color:#e2e8f0;font-variant-numeric:tabular-nums;">
          8×4 + 7×8 + 6×2 + 5×1 + 4×9 + 3×0 + 2×4 = <strong style="color:#34d5d0;">149</strong><br/>
          149 mod 23 = <strong style="color:#34d5d0;">11</strong> → Check letter <strong style="color:#34d5d0;">K</strong> (Matches <code>4821904K</code>)
        </div>
      </div>
      <div style="border-top:1px solid rgba(255,255,255,0.12);padding-top:5px;display:flex;justify-content:space-between;font-size:7.4px;color:#94a3b8;">
        <span>Catches 95.6% of typos before ROS XML upload</span>
        <span style="color:#34d5d0;font-family:'Roboto Mono',monospace;">Pairs: 15 + PY</span>
      </div>
    </div>

    <!-- Lab 02: Live Irish VAT & CRO Format Validator -->
    <div data-widget="vl-vatcro" class="m3-bento m3-bento-teal" style="background:#e2f4f3;border:none;border-radius:6px;padding:11px 13px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-width:0;overflow:hidden;">
      <div style="display:flex;flex-direction:column;gap:6px;">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
          <span style="font-family:'DM Sans',sans-serif;font-size:11px;font-weight:600;color:#0f172a;">02 · Irish VAT &amp; CRO Format Validator</span>
          <span class="vl-vat-pill" style="font-family:'Roboto Mono',monospace;font-size:7.6px;font-weight:600;padding:2px 7px;border-radius:4px;background:#155e75;color:#ffffff;">✓ Valid IE VAT</span>
        </div>
        <div style="font-size:7.8px;color:#334155;line-height:1.38;">
          Validates Irish VAT (<code>IE</code> + 7 digits + 1–2 letters, or <code>IE</code> + 1 digit + letter/<code>+</code>/<code>*</code> + 5 digits + letter) and Companies Registration Office (<code>CRO</code> 4–6 digits).
        </div>
        <div class="m3w-web-only" style="align-items:center;gap:5px;flex-wrap:wrap;">
          <input type="text" class="vl-vat-input" value="IE6384219EW" maxlength="14" aria-label="Enter Irish VAT or CRO number" style="width:128px;height:25px;padding:0 8px;border:none;border-radius:4px;background:#ffffff;color:#0f172a;font-family:'Roboto Mono',monospace;font-size:9.2px;font-weight:600;"/>
          <button type="button" class="vl-sample-btn light" data-vat-sample="IE6384219EW">IE6384219EW</button>
          <button type="button" class="vl-sample-btn light" data-vat-sample="IE8Z49281K">IE8Z49281K</button>
          <button type="button" class="vl-sample-btn light" data-vat-sample="584210">CRO 584210</button>
          <button type="button" class="vl-sample-btn light" data-vat-sample="IE12345">Bad ✕</button>
        </div>
        <div class="vl-vat-detail" style="background:#ffffff;border-radius:4px;padding:7px 9px;font-family:'Roboto Mono',monospace;font-size:7.5px;line-height:1.48;color:#0f172a;">
          <div><strong style="color:#155e75;">IE VAT Modern:</strong> <code>^IE\\d&#123;7&#125;[A-W][A-W]?$</code> (Mod-23 valid ✓)</div>
          <div><strong style="color:#155e75;">IE VAT Legacy:</strong> <code>^IE\\d[A-Z+*]\\d&#123;5&#125;[A-W]$</code> · <strong style="color:#0f172a;">CRO:</strong> <code>^\\d&#123;4,6&#125;$</code></div>
        </div>
      </div>
      <div style="border-top:1px solid rgba(21,94,117,0.16);padding-top:5px;display:flex;justify-content:space-between;font-size:7.4px;color:#334155;">
        <span>Pre-validates VIES, Annual RTD &amp; CRO group tables</span>
        <span style="color:#155e75;font-family:'Roboto Mono',monospace;font-weight:600;">Pairs: 03 + DS06</span>
      </div>
    </div>

    <!-- Lab 03: Live 04/05/2026 Locale-Flip Visualizer -->
    <div data-widget="vl-locale" class="m3-bento m3-bento-blush" style="background:#fcebf3;border:none;border-radius:6px;padding:11px 13px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-width:0;overflow:hidden;">
      <div style="display:flex;flex-direction:column;gap:6px;">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
          <span style="font-family:'DM Sans',sans-serif;font-size:11px;font-weight:600;color:#0f172a;">03 · The 04/05/2026 Locale-Flip Visualizer</span>
          <button type="button" class="vl-sample-btn rose m3w-web-only" data-locale-toggle="ie">Flip locale</button>
        </div>
        <div style="font-size:7.8px;color:#475569;line-height:1.38;">
          Silent <code>MM/DD/YYYY</code> parsing shifts invoices across Irish bi-monthly VAT3 periods without raising a single Excel error.
        </div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;">
          <div class="vl-loc-ie" style="background:#ffffff;border-radius:4px;padding:7px 9px;border-left:3px solid #155e75;">
            <div style="font-family:'DM Sans',sans-serif;font-size:7.8px;font-weight:600;color:#155e75;">✓ Irish en-IE (DD/MM/YYYY)</div>
            <div style="font-family:'Roboto Mono',monospace;font-size:10.5px;font-weight:700;color:#0f172a;margin:3px 0;">04 May 2026</div>
            <div style="font-size:7.3px;color:#334155;">Maps to <strong>VAT3 P3 (May–Jun)</strong><br/>Power Query: <code>"en-IE"</code> · Python: <code>dayfirst=True</code></div>
          </div>
          <div class="vl-loc-bad" style="background:#ffffff;border-radius:4px;padding:7px 9px;border-left:3px solid #b82568;">
            <div style="font-family:'DM Sans',sans-serif;font-size:7.8px;font-weight:600;color:#b82568;">✕ Silent MM/DD Bug</div>
            <div style="font-family:'Roboto Mono',monospace;font-size:10.5px;font-weight:700;color:#9d1c58;margin:3px 0;">05 Apr 2026</div>
            <div style="font-size:7.3px;color:#6b123b;">Misfiled in <strong>VAT3 P2 (Mar–Apr)</strong><br/>Breaks T1/T2 cutoff · Triggers Level 2 query!</div>
          </div>
        </div>
      </div>
      <div style="border-top:1px solid rgba(184,37,104,0.16);padding-top:5px;display:flex;justify-content:space-between;font-size:7.4px;color:#6b123b;">
        <span>Every day ≤ 12 silently flips unless locale is locked</span>
        <span style="color:#b82568;font-family:'Roboto Mono',monospace;font-weight:600;">Pairs: X1 + Z6</span>
      </div>
    </div>

    <!-- Lab 04: Instant Local PII Scrubber -->
    <div data-widget="vl-scrub" class="m3-bento m3-bento-slate" style="background:#eef3f8;border:none;border-radius:6px;padding:11px 13px;display:flex;flex-direction:column;justify-content:space-between;gap:6px;min-width:0;overflow:hidden;">
      <div style="display:flex;flex-direction:column;gap:5px;">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
          <span style="font-family:'DM Sans',sans-serif;font-size:11px;font-weight:600;color:#0f172a;">04 · Instant Local PII Airlock Scrubber</span>
          <div class="m3w-web-only" style="gap:4px;">
            <button type="button" class="vl-sample-btn dark" data-scrub-run="1">Scrub locally</button>
            <button type="button" class="vl-sample-btn light" data-scrub-reset="1">Reset</button>
            <button type="button" class="vl-sample-btn light" data-scrub-copy="1">Copy</button>
          </div>
        </div>
        <!-- Static worked before/after visible in Print PDF -->
        <div class="vl-scrub-static" style="background:#ffffff;border-radius:4px;padding:6.5px 8.5px;font-family:'Roboto Mono',monospace;font-size:7.35px;line-height:1.42;color:#334155;">
          <div><strong style="color:#b82568;">Raw:</strong> Mark Murphy · PPSN 4821904K · IE29AIBK93115212345678 · mark@acme.ie</div>
          <div style="margin-top:3px;padding-top:3px;border-top:1px solid rgba(15,23,42,0.08);color:#0f172a;"><strong style="color:#155e75;">Safe:</strong> &#123;&#123;CLIENT_01&#125;&#125; · PPSN &#123;&#123;PPSN_01&#125;&#125; · &#123;&#123;IBAN_01&#125;&#125; · &#123;&#123;EMAIL_01&#125;&#125;</div>
        </div>
        <!-- Live client-side textarea shown only in Web App -->
        <textarea class="vl-scrub-ta m3w-web-only" rows="3" aria-label="Paste Irish tax text to scrub locally" style="width:100%;resize:none;border:none;border-radius:4px;background:#ffffff;color:#0f172a;padding:6px 8px;font-family:'Roboto Mono',monospace;font-size:7.8px;line-height:1.4;">Hi team, Mark Murphy (PPSN 4821904K, VAT IE6384219EW, IBAN IE29AIBK93115212345678, mark.murphy@acme.ie) asked about s.60 VAT recovery on €2,400 client dinner.</textarea>
      </div>
      <div style="border-top:1px solid rgba(15,23,42,0.10);padding-top:5px;display:flex;justify-content:space-between;font-size:7.4px;color:#475569;">
        <span class="vl-scrub-status">100% browser-local regex · zero network calls</span>
        <span style="color:#0f172a;font-family:'Roboto Mono',monospace;font-weight:600;">Pairs: M1 + H3</span>
      </div>
    </div>
  </div>

  <!-- Bottom Navy Trust Bar -->
  <div style="background:#0f172a;color:#e2e8f0;border:none;border-radius:6px;padding:7px 14px;display:flex;justify-content:space-between;align-items:center;font-size:7.9px;">
    <span><strong style="color:#34d5d0;">Zero-Cloud Guarantee:</strong> Every validator and scrubber on this spread runs purely in local JavaScript inside your browser tab — identical logic to <code>irish_validators.py</code> and Excel <code>=PY()</code>.</span>
    <span style="background:#34d5d0;color:#0f172a;font-family:'DM Sans',sans-serif;font-weight:600;font-size:7.5px;padding:2px 8px;border-radius:4px;white-space:nowrap;">Offline · 0 bytes sent</span>
  </div>
</div>
"""


def _spread_rc(total_pages: int = 80) -> str:
    """Page 79 / 80 (RC) — The Partner ROI & Build-Tier Calculator (ed-sculptural-bento)."""
    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-rev">Reviewer</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix I · Partner business case lab</span><span class="pg">79 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:9px;">
    <div class="pat-num">RC</div>
    <div>
      <div class="kicker">Right-Size Every Build Before Pitching · Live Estimator in Web App · Reference Table in Print</div>
      <h1>The Partner ROI &amp; Build-Tier Calculator</h1>
    </div>
    <p class="deck">Stop pitching €40k software for a 30-hour nuisance — and stop hand-cranking a 400-hour VAT3 bottleneck in Excel. Dial your numbers to get the build tier and a copy-ready business case.</p>
  </div>

  <!-- Asymmetric 2-Column Sculptural Bento: Left Inputs + Reference Matrix | Right Live KPI Slabs + Tier Gauge -->
  <div data-widget="rc-calc" style="display:grid;grid-template-columns:minmax(0,1.02fr) minmax(0,1.08fr);gap:12px;flex:1;min-height:0;min-width:0;margin-bottom:9px;">

    <!-- LEFT: Interactive Sliders (Web) + Static Benchmark Matrix (Print & Web) -->
    <div class="m3-bento m3-bento-slate" style="background:#eef3f8;border:none;border-radius:6px;padding:12px 13px;display:flex;flex-direction:column;justify-content:space-between;gap:9px;min-width:0;">
      <div style="display:flex;flex-direction:column;gap:8px;">
        <div style="display:flex;justify-content:space-between;align-items:baseline;">
          <span style="font-family:'DM Sans',sans-serif;font-size:11px;font-weight:600;color:#0f172a;">Workflow volume &amp; cadence</span>
          <span style="font-family:'Roboto Mono',monospace;font-size:7.5px;color:#155e75;font-weight:600;">65% conservative reclaim</span>
        </div>

        <!-- Interactive Slider Controls (Web Only; clean static summary shown in Print) -->
        <div class="m3w-web-only" style="flex-direction:column;gap:7px;background:#ffffff;border-radius:6px;padding:9px 11px;">
          <label style="display:flex;flex-direction:column;gap:3px;font-size:8.2px;color:#0f172a;">
            <span style="display:flex;justify-content:space-between;"><span>Clients / returns per cycle</span><strong class="rc-lbl-clients" style="font-family:'Roboto Mono',monospace;color:#155e75;font-variant-numeric:tabular-nums;">40</strong></span>
            <input type="range" class="rc-clients" min="5" max="250" step="5" value="40" style="width:100%;accent-color:#155e75;cursor:pointer;"/>
          </label>
          <label style="display:flex;flex-direction:column;gap:3px;font-size:8.2px;color:#0f172a;">
            <span style="display:flex;justify-content:space-between;"><span>Manual hours today per client</span><strong class="rc-lbl-hours" style="font-family:'Roboto Mono',monospace;color:#155e75;font-variant-numeric:tabular-nums;">2.5 h</strong></span>
            <input type="range" class="rc-hours" min="0.5" max="10" step="0.5" value="2.5" style="width:100%;accent-color:#155e75;cursor:pointer;"/>
          </label>
          <div style="display:flex;flex-direction:column;gap:4px;font-size:8.2px;color:#0f172a;">
            <span>Filing cadence</span>
            <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:5px;">
              <button type="button" class="rc-cad-btn active" data-cad="6">Bi-monthly VAT3 (6×)</button>
              <button type="button" class="rc-cad-btn" data-cad="4">Quarterly (4×)</button>
              <button type="button" class="rc-cad-btn" data-cad="1">Annual CT1/F11 (1×)</button>
            </div>
          </div>
        </div>

        <!-- Static Irish Practice Benchmark Table (Always visible — crisp in PDF & helpful anchor in Web) -->
        <div style="background:#ffffff;border-radius:6px;padding:9px 11px;">
          <div style="font-family:'DM Sans',sans-serif;font-size:8.6px;font-weight:600;color:#0f172a;margin-bottom:5px;">Irish tax practice build-tier thresholds (annualised hours reclaimed)</div>
          <div style="display:grid;grid-template-columns:1.1fr 0.72fr 1.25fr;gap:4px 8px;font-size:7.6px;line-height:1.38;">
            <div style="font-weight:600;color:#64748b;border-bottom:1px solid rgba(15,23,42,0.10);padding-bottom:3px;">Reclaimed / yr</div>
            <div style="font-weight:600;color:#64748b;border-bottom:1px solid rgba(15,23,42,0.10);padding-bottom:3px;">Build effort</div>
            <div style="font-weight:600;color:#64748b;border-bottom:1px solid rgba(15,23,42,0.10);padding-bottom:3px;">Recommended tier</div>

            <div style="font-family:'Roboto Mono',monospace;color:#0f172a;padding-top:3px;">&lt; 80 hrs</div>
            <div style="color:#475569;padding-top:3px;">2–4 hrs</div>
            <div style="color:#155e75;font-weight:600;padding-top:3px;">Stay in Excel / Power Query (#X5)</div>

            <div style="font-family:'Roboto Mono',monospace;color:#0f172a;border-top:1px solid rgba(15,23,42,0.06);padding-top:3px;">80 – 300 hrs</div>
            <div style="color:#475569;border-top:1px solid rgba(15,23,42,0.06);padding-top:3px;">1–2 days</div>
            <div style="color:#0f172a;font-weight:600;border-top:1px solid rgba(15,23,42,0.06);padding-top:3px;">Tier 1 · Weekend Script / Flow (#B3)</div>

            <div style="font-family:'Roboto Mono',monospace;color:#9d1c58;border-top:1px solid rgba(15,23,42,0.06);padding-top:3px;">&gt; 300 hrs</div>
            <div style="color:#475569;border-top:1px solid rgba(15,23,42,0.06);padding-top:3px;">1–2 weeks</div>
            <div style="color:#b82568;font-weight:600;border-top:1px solid rgba(15,23,42,0.06);padding-top:3px;">Tier 2 · Internal Micro-App (#B3)</div>
          </div>
        </div>
      </div>

      <div style="border-top:1px solid rgba(15,23,42,0.10);padding-top:6px;font-size:7.6px;color:#475569;">
        <strong style="color:#0f172a;">Baseline scenario (print default):</strong> 40 bi-monthly VAT3 clients × 2.5h × 6 cycles = 600h gross → <strong style="color:#155e75;">390 hrs reclaimed/yr</strong> (52 advisory days) at 65% net capture.
      </div>
    </div>

    <!-- RIGHT: Live Flat Tonal KPI Slabs + Recommended Build Tier + Copy Partner Business Case -->
    <div style="display:flex;flex-direction:column;gap:9px;min-width:0;min-height:0;">
      <!-- 2 Top KPI Slabs -->
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:9px;">
        <div class="m3-bento m3-bento-navy" style="background:#0f172a;border:none;border-radius:6px;padding:12px 13px;color:#f8fafc;">
          <div style="font-family:'DM Sans',sans-serif;font-size:8.4px;font-weight:500;color:#94a3b8;">Hours reclaimed / year</div>
          <div class="rc-out-hours" style="font-family:'DM Sans',sans-serif;font-size:32px;font-weight:700;color:#34d5d0;line-height:1.1;margin:4px 0;font-variant-numeric:tabular-nums;">390 h</div>
          <div class="rc-out-gross" style="font-size:7.6px;color:#cbd5e1;font-variant-numeric:tabular-nums;">65% of 600h annual manual workload</div>
        </div>
        <div class="m3-bento m3-bento-teal" style="background:#e2f4f3;border:none;border-radius:6px;padding:12px 13px;">
          <div style="font-family:'DM Sans',sans-serif;font-size:8.4px;font-weight:500;color:#155e75;">Advisory days freed</div>
          <div class="rc-out-days" style="font-family:'DM Sans',sans-serif;font-size:32px;font-weight:700;color:#0f172a;line-height:1.1;margin:4px 0;font-variant-numeric:tabular-nums;">52.0 d</div>
          <div style="font-size:7.6px;color:#155e75;">At 7.5 billable hours / Irish workday</div>
        </div>
      </div>

      <!-- Recommended Build Tier Slab -->
      <div class="m3-bento m3-bento-blush" style="background:#fcebf3;border:none;border-radius:6px;padding:11px 13px;display:flex;flex-direction:column;gap:5px;">
        <div style="display:flex;justify-content:space-between;align-items:baseline;">
          <span style="font-family:'DM Sans',sans-serif;font-size:8.4px;font-weight:600;color:#9d1c58;">Recommended build tier</span>
          <span class="rc-out-payback" style="font-family:'Roboto Mono',monospace;font-size:7.8px;font-weight:600;color:#6b123b;font-variant-numeric:tabular-nums;">Payback: ~1.2 cycles</span>
        </div>
        <div class="rc-out-tier" style="font-family:'DM Sans',sans-serif;font-size:15.5px;font-weight:700;color:#0f172a;line-height:1.2;">Tier 2 · Internal Micro-App (#B3)</div>
        <div class="rc-out-advice" style="font-size:8px;line-height:1.4;color:#334155;">High recurring volume justifies a tested local Python / Streamlit workbench with Golden Ugly Pack tests, M1 Airlock &amp; ROS XML pre-flight.</div>
        <!-- Tier Progress Bar -->
        <div style="height:6px;background:rgba(15,23,42,0.10);border-radius:999px;overflow:hidden;margin-top:2px;">
          <div class="rc-tier-bar" style="height:100%;width:82%;background:linear-gradient(90deg,#155e75,#b82568);border-radius:999px;transition:width 220ms ease;"></div>
        </div>
      </div>

      <!-- 5-Line Partner Business Case Preview + 1-Click Copy -->
      <div class="m3-bento m3-bento-glass" style="background:#f4f7fa;border:none;border-radius:6px;padding:10px 13px;flex:1;display:flex;flex-direction:column;justify-content:space-between;gap:6px;">
        <div>
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:5px;">
            <span style="font-family:'DM Sans',sans-serif;font-size:9px;font-weight:600;color:#0f172a;">5-line partner business case</span>
            <button type="button" class="vl-sample-btn dark m3w-web-only" data-rc-copy="1">Copy 5-line business case</button>
          </div>
          <pre class="rc-brief-preview" style="font-family:'Roboto Mono',monospace;font-size:7.3px;line-height:1.44;color:#334155;white-space:pre-wrap;margin:0;">1. Scope: 40 clients × 6 cycles/yr (Bi-monthly VAT3) = 600h manual prep.
2. Impact: Reclaims ~390h/yr (52.0 advisory days) at 65% conservative capture.
3. Build: Tier 2 Internal Micro-App (#B3) — local Python + Golden Ugly Pack.
4. Safety: 0% LLM math · M1 Airlock scrub · 90-sec M2 partner review gate.
5. Rollout: Shadow-run 10 files next month; require €0.00 variance before live.</pre>
        </div>
        <div style="border-top:1px solid rgba(15,23,42,0.08);padding-top:4px;font-size:7.4px;color:#64748b;">
          Pairs with <strong>Z4</strong> (6 Skeptical Partner Questions) &amp; <strong>X10</strong> (ROI Quadrant)
        </div>
      </div>
    </div>
  </div>

  <!-- Bottom Navy Partner Rule -->
  <div style="background:#0f172a;color:#e2e8f0;border:none;border-radius:6px;padding:7px 14px;display:flex;justify-content:space-between;align-items:center;font-size:7.9px;">
    <span><strong style="color:#34d5d0;">Partner Pitch Rule:</strong> Quote <em>reclaimed advisory days</em> and <em>error-elimination gates</em>, never lines of code — and cap any Tier 1 pilot at two quiet days before expanding.</span>
    <span style="background:#ff7eb6;color:#0f172a;font-family:'DM Sans',sans-serif;font-weight:600;font-size:7.5px;padding:2px 8px;border-radius:4px;white-space:nowrap;">65% net capture rule</span>
  </div>
</div>
"""


def _spread_an(total_pages: int = 80) -> str:
    """Page 80 (AN) — How AI & Code Actually Work: 6 Visual Analogies for Non-Coders (ed-tufte-margin)."""
    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-rev">Reviewer</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix I · Six visual explainers</span><span class="pg">80 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:8px;">
    <div class="pat-num">AN</div>
    <div>
      <div class="kicker">Zero-Jargon Visual Mental Models · Explain Any Tax Tech Concept to a Partner in 5 Seconds</div>
      <h1>How AI &amp; Code Actually Work: 6 Visual Analogies for Non-Coders</h1>
    </div>
    <p class="deck">Skip the computer science vocabulary. Six bespoke 3-tone visual metaphors that make context windows, RAG, JSON schemas, deterministic walls, webhooks, and idempotency click instantly.</p>
  </div>

  <!-- 3x2 Grid of 6 Bespoke 3-Tone Animated Mini-SVG Visual Explainers (C05 Flat Tonal) -->
  <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:repeat(2,minmax(0,1fr));gap:10px;flex:1;min-height:0;min-width:0;margin-bottom:8px;">

    <!-- 01 · Context Window = The Partner's Desk Surface -->
    <div class="m3-bento m3-bento-slate" style="background:#eef3f8;border:none;border-radius:6px;padding:9px 11px;display:flex;flex-direction:column;justify-content:space-between;gap:5px;min-width:0;">
      <div style="display:flex;justify-content:space-between;align-items:baseline;">
        <span style="font-family:'DM Sans',sans-serif;font-size:10px;font-weight:600;color:#0f172a;">01 · Context Window</span>
        <span style="font-family:'DM Sans',sans-serif;font-size:7.6px;font-weight:600;color:#155e75;">The Partner's Desk</span>
      </div>
      <svg viewBox="0 0 280 96" fill="none" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:94px;display:block;font-family:'DM Sans',sans-serif;">
        <rect x="0" y="0" width="280" height="96" rx="5" fill="#ffffff"/>
        <!-- Desk surface -->
        <rect x="14" y="64" width="182" height="10" rx="3" fill="#0f172a"/>
        <text x="105" y="86" text-anchor="middle" font-size="7.4" font-weight="600" fill="#475569">Fixed desk width = active memory</text>
        <!-- Crisp sheets on desk -->
        <rect x="24" y="22" width="44" height="38" rx="3" fill="#e2f4f3"/>
        <text x="46" y="44" text-anchor="middle" font-size="7.5" font-weight="600" fill="#155e75">Prompt</text>
        <rect x="74" y="22" width="48" height="38" rx="3" fill="#eef3f8"/>
        <text x="98" y="44" text-anchor="middle" font-size="7.5" font-weight="600" fill="#0f172a">TDM p.4</text>
        <rect x="128" y="22" width="56" height="38" rx="3" fill="#0f172a"/>
        <text x="156" y="44" text-anchor="middle" font-size="7.5" font-weight="600" fill="#34d5d0">Active file</text>
        <!-- Overflow sheet sliding off right edge -->
        <g class="an-slide-off">
          <rect x="206" y="34" width="56" height="32" rx="3" fill="#fcebf3" transform="rotate(14 234 50)"/>
          <text x="234" y="53" text-anchor="middle" font-size="7" font-weight="600" fill="#9d1c58" transform="rotate(14 234 50)">Dropped!</text>
        </g>
        <path class="ink-draw" pathLength="1" style="--ink-d:80ms;" d="M188 42 L206 46" stroke="#b82568" stroke-width="1.6" stroke-dasharray="3 2"/>
      </svg>
      <div style="font-size:7.65px;line-height:1.38;color:#334155;">
        <strong style="color:#0f172a;">Tax rule:</strong> Dump 200 raw pages on the desk and earlier facts slide off the edge. Feed only the exact clauses + TDM extract.
      </div>
    </div>

    <!-- 02 · RAG = Open-Book Exam with Sticky Tabs -->
    <div class="m3-bento m3-bento-teal" style="background:#e2f4f3;border:none;border-radius:6px;padding:9px 11px;display:flex;flex-direction:column;justify-content:space-between;gap:5px;min-width:0;">
      <div style="display:flex;justify-content:space-between;align-items:baseline;">
        <span style="font-family:'DM Sans',sans-serif;font-size:10px;font-weight:600;color:#0f172a;">02 · Grounded RAG</span>
        <span style="font-family:'DM Sans',sans-serif;font-size:7.6px;font-weight:600;color:#155e75;">Open-Book Sticky Tabs</span>
      </div>
      <svg viewBox="0 0 280 96" fill="none" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:94px;display:block;font-family:'DM Sans',sans-serif;">
        <rect x="0" y="0" width="280" height="96" rx="5" fill="#ffffff"/>
        <!-- Statute binder with sticky tabs -->
        <rect x="14" y="16" width="84" height="64" rx="4" fill="#0f172a"/>
        <text x="56" y="44" text-anchor="middle" font-size="8.4" font-weight="600" fill="#ffffff">Irish Tax</text>
        <text x="56" y="57" text-anchor="middle" font-size="7.4" fill="#34d5d0">TCA / VATCA</text>
        <!-- Sticky tabs -->
        <rect x="98" y="22" width="26" height="12" rx="2" fill="#cbd5e1"/>
        <text x="111" y="30.5" text-anchor="middle" font-size="6.4" font-weight="600" fill="#334155">s.284</text>
        <rect x="98" y="41" width="32" height="14" rx="2" fill="#34d5d0"/>
        <text x="114" y="50.5" text-anchor="middle" font-size="6.8" font-weight="700" fill="#0f172a">s.60 ★</text>
        <rect x="98" y="61" width="26" height="12" rx="2" fill="#fcebf3"/>
        <text x="111" y="69.5" text-anchor="middle" font-size="6.4" font-weight="600" fill="#9d1c58">s.615</text>
        <!-- Retrieval beam -->
        <path class="ink-draw" pathLength="1" style="--ink-d:120ms;" d="M132 48 L178 48" stroke="#155e75" stroke-width="2" stroke-linecap="round"/>
        <polygon points="178,48 171,44 171,52" fill="#155e75"/>
        <!-- Cited Answer card -->
        <rect x="182" y="20" width="86" height="56" rx="4" fill="#e2f4f3"/>
        <text x="225" y="38" text-anchor="middle" font-size="8" font-weight="600" fill="#0f172a">Cited Answer</text>
        <text x="225" y="52" text-anchor="middle" font-size="7" fill="#155e75">VATCA s.60(2)(a)</text>
        <text x="225" y="65" text-anchor="middle" font-size="6.8" font-weight="600" fill="#0b3948">Quote pinned ✓</text>
      </svg>
      <div style="font-size:7.65px;line-height:1.38;color:#334155;">
        <strong style="color:#155e75;">Tax rule:</strong> Never let AI answer from closed-book memory. RAG pulls the exact Irish TDM tab first, then writes strictly from it (<code>11</code>).
      </div>
    </div>

    <!-- 03 · Structured JSON = Locked ROS Filing Boxes -->
    <div class="m3-bento m3-bento-glass" style="background:#f4f7fa;border:none;border-radius:6px;padding:9px 11px;display:flex;flex-direction:column;justify-content:space-between;gap:5px;min-width:0;">
      <div style="display:flex;justify-content:space-between;align-items:baseline;">
        <span style="font-family:'DM Sans',sans-serif;font-size:10px;font-weight:600;color:#0f172a;">03 · Structured JSON</span>
        <span style="font-family:'DM Sans',sans-serif;font-size:7.6px;font-weight:600;color:#0f172a;">Locked ROS Boxes</span>
      </div>
      <svg viewBox="0 0 280 96" fill="none" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:94px;display:block;font-family:'DM Sans',sans-serif;">
        <rect x="0" y="0" width="280" height="96" rx="5" fill="#ffffff"/>
        <!-- Messy prose on left -->
        <rect x="12" y="18" width="84" height="60" rx="4" fill="#fcebf3"/>
        <text x="54" y="34" text-anchor="middle" font-size="7.4" font-weight="600" fill="#9d1c58">Messy Email</text>
        <line x1="22" y1="45" x2="86" y2="45" stroke="#b82568" stroke-width="2" opacity="0.45"/>
        <line x1="22" y1="54" x2="76" y2="54" stroke="#b82568" stroke-width="2" opacity="0.45"/>
        <line x1="22" y1="63" x2="82" y2="63" stroke="#b82568" stroke-width="2" opacity="0.45"/>
        <!-- Funnel arrow -->
        <path class="ink-draw" pathLength="1" style="--ink-d:150ms;" d="M98 48 L136 48" stroke="#0f172a" stroke-width="2" stroke-linecap="round"/>
        <polygon points="136,48 129,44 129,52" fill="#0f172a"/>
        <!-- Typed JSON / ROS slots -->
        <rect x="140" y="14" width="128" height="20" rx="3" fill="#0f172a"/>
        <text x="148" y="27" font-size="7.2" font-family="'Roboto Mono',monospace" fill="#34d5d0">"vat_rate": 0.23</text>
        <rect x="140" y="38" width="128" height="20" rx="3" fill="#e2f4f3"/>
        <text x="148" y="51" font-size="7.2" font-family="'Roboto Mono',monospace" fill="#0f172a">"date": "04/05/2026"</text>
        <rect x="140" y="62" width="128" height="20" rx="3" fill="#eef3f8"/>
        <text x="148" y="75" font-size="7.2" font-family="'Roboto Mono',monospace" fill="#155e75">"s60_block": true</text>
      </svg>
      <div style="font-size:7.65px;line-height:1.38;color:#334155;">
        <strong style="color:#0f172a;">Tax rule:</strong> Essays cannot tie out to Excel or ROS. Forcing typed JSON slots makes every AI output instantly sortable and testable (<code>03</code>).
      </div>
    </div>

    <!-- 04 · Deterministic vs Probabilistic = Calculator vs Copywriter -->
    <div class="m3-bento m3-bento-navy" style="background:#0f172a;border:none;border-radius:6px;padding:9px 11px;display:flex;flex-direction:column;justify-content:space-between;gap:5px;min-width:0;color:#f8fafc;">
      <div style="display:flex;justify-content:space-between;align-items:baseline;">
        <span style="font-family:'DM Sans',sans-serif;font-size:10px;font-weight:600;color:#ffffff;">04 · Code vs. AI Wall</span>
        <span style="font-family:'DM Sans',sans-serif;font-size:7.6px;font-weight:600;color:#34d5d0;">Calculator vs. Writer</span>
      </div>
      <svg viewBox="0 0 280 96" fill="none" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:94px;display:block;font-family:'DM Sans',sans-serif;">
        <rect x="0" y="0" width="280" height="96" rx="5" fill="#18243d"/>
        <!-- Left: Deterministic Calculator / Gear -->
        <rect x="14" y="16" width="110" height="64" rx="4" fill="#155e75"/>
        <circle cx="42" cy="48" r="14" stroke="#34d5d0" stroke-width="2.5" stroke-dasharray="5 3"/>
        <circle cx="42" cy="48" r="5" fill="#34d5d0"/>
        <text x="64" y="42" font-size="8.2" font-weight="700" fill="#ffffff">Code</text>
        <text x="64" y="54" font-size="7" fill="#d2f4f2">2+2 = 4.00</text>
        <text x="64" y="65" font-size="6.8" fill="#34d5d0">Every time</text>
        <!-- Hard Wall -->
        <line x1="140" y1="10" x2="140" y2="86" stroke="#ff7eb6" stroke-width="2.4"/>
        <!-- Right: Probabilistic Wave -->
        <rect x="156" y="16" width="110" height="64" rx="4" fill="#2a1d35"/>
        <path class="ink-draw" pathLength="1" style="--ink-d:180ms;" d="M168 56 Q180 34 192 50 T216 46 T240 52" stroke="#ff7eb6" stroke-width="2.2" fill="none" stroke-linecap="round"/>
        <text x="211" y="32" text-anchor="middle" font-size="8.2" font-weight="700" fill="#ffffff">LLM Writer</text>
        <text x="211" y="71" text-anchor="middle" font-size="6.8" fill="#ffe4ef">Reads &amp; explains</text>
      </svg>
      <div style="font-size:7.65px;line-height:1.38;color:#cbd5e1;">
        <strong style="color:#34d5d0;">Tax rule:</strong> Never cross the wall: Python/Excel owns every euro and pool (<code>06</code>); Harvey/LLMs own reading, classifying, and phrasing.
      </div>
    </div>

    <!-- 05 · API vs Webhook = Waiter vs Doorbell -->
    <div class="m3-bento m3-bento-blush" style="background:#fcebf3;border:none;border-radius:6px;padding:9px 11px;display:flex;flex-direction:column;justify-content:space-between;gap:5px;min-width:0;">
      <div style="display:flex;justify-content:space-between;align-items:baseline;">
        <span style="font-family:'DM Sans',sans-serif;font-size:10px;font-weight:600;color:#0f172a;">05 · API vs. Webhook</span>
        <span style="font-family:'DM Sans',sans-serif;font-size:7.6px;font-weight:600;color:#b82568;">Waiter vs. Doorbell</span>
      </div>
      <svg viewBox="0 0 280 96" fill="none" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:94px;display:block;font-family:'DM Sans',sans-serif;">
        <rect x="0" y="0" width="280" height="96" rx="5" fill="#ffffff"/>
        <!-- Top: Polling API (Waiter asking repeatedly) -->
        <rect x="12" y="12" width="256" height="32" rx="4" fill="#eef3f8"/>
        <text x="22" y="25" font-size="7.6" font-weight="600" fill="#475569">API Poll (Waiter): "Files ready yet?" × 40</text>
        <path d="M22 36 L254 36" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="4 4"/>
        <!-- Bottom: Webhook (Doorbell instant push) -->
        <rect x="12" y="52" width="256" height="34" rx="4" fill="#0f172a"/>
        <circle cx="30" cy="69" r="8" fill="#ff7eb6"/>
        <text x="30" y="72" text-anchor="middle" font-size="8" font-weight="700" fill="#0f172a">!</text>
        <text x="46" y="66" font-size="7.8" font-weight="600" fill="#34d5d0">Webhook (Doorbell): File hits SharePoint</text>
        <text x="46" y="78" font-size="7" fill="#e2e8f0">→ Instant PPSN check + 21d Level 2 clock!</text>
      </svg>
      <div style="font-size:7.65px;line-height:1.38;color:#334155;">
        <strong style="color:#b82568;">Tax rule:</strong> Stop manually refreshing folders. SharePoint + Power Automate webhooks ring the doorbell the second a client uploads (<code>FT08</code>).
      </div>
    </div>

    <!-- 06 · Idempotency & Diff = Safe Re-Run Stamp -->
    <div class="m3-bento m3-bento-slate" style="background:#eef3f8;border:none;border-radius:6px;padding:9px 11px;display:flex;flex-direction:column;justify-content:space-between;gap:5px;min-width:0;">
      <div style="display:flex;justify-content:space-between;align-items:baseline;">
        <span style="font-family:'DM Sans',sans-serif;font-size:10px;font-weight:600;color:#0f172a;">06 · Idempotency</span>
        <span style="font-family:'DM Sans',sans-serif;font-size:7.6px;font-weight:600;color:#155e75;">Safe Re-Run Stamp</span>
      </div>
      <svg viewBox="0 0 280 96" fill="none" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:94px;display:block;font-family:'DM Sans',sans-serif;">
        <rect x="0" y="0" width="280" height="96" rx="5" fill="#ffffff"/>
        <!-- Two identical TB_v2_FINAL uploads -->
        <rect x="12" y="16" width="84" height="24" rx="4" fill="#e2f4f3"/>
        <text x="54" y="31" text-anchor="middle" font-size="7.2" font-weight="600" fill="#155e75">TB_v2_FINAL #1</text>
        <rect x="12" y="54" width="84" height="24" rx="4" fill="#fcebf3"/>
        <text x="54" y="69" text-anchor="middle" font-size="7.2" font-weight="600" fill="#9d1c58">TB_v2_FINAL #2</text>
        <!-- Converging to SHA-256 stamp -->
        <path class="ink-draw" pathLength="1" style="--ink-d:200ms;" d="M96 28 C122 28 122 48 144 48" stroke="#155e75" stroke-width="1.8"/>
        <path class="ink-draw" pathLength="1" style="--ink-d:240ms;" d="M96 66 C122 66 122 48 144 48" stroke="#b82568" stroke-width="1.8" stroke-dasharray="3 2"/>
        <!-- Output: 1 Clean Row -->
        <rect x="146" y="24" width="122" height="48" rx="4" fill="#0f172a"/>
        <text x="207" y="42" text-anchor="middle" font-size="8" font-weight="600" fill="#34d5d0">SHA-256 Key Match</text>
        <text x="207" y="55" text-anchor="middle" font-size="7.4" fill="#ffffff">1 Clean VAT3 Row</text>
        <text x="207" y="66" text-anchor="middle" font-size="6.8" fill="#94a3b8">Sign-offs preserved ✓</text>
      </svg>
      <div style="font-size:7.65px;line-height:1.38;color:#334155;">
        <strong style="color:#0f172a;">Tax rule:</strong> Clients always send <code>TB_v2_FINAL_2</code> at 4pm. Content-hash keys ensure re-runs never double-post or wipe reviews (<code>F2</code> + <code>FT02</code>).
      </div>
    </div>
  </div>

  <!-- Bottom Midnight Navy Takeaway Strip -->
  <div style="background:#0f172a;color:#e2e8f0;border:none;border-radius:6px;padding:7px 14px;display:flex;justify-content:space-between;align-items:center;font-size:7.9px;">
    <span><strong style="color:#34d5d0;">Teach It in 60 Seconds:</strong> Print or present this spread (<strong style="color:#ffffff;">press P</strong>) at your next team kickoff — once advisers share these six pictures, every Cookbook recipe clicks immediately.</span>
    <span style="background:#34d5d0;color:#0f172a;font-family:'DM Sans',sans-serif;font-weight:600;font-size:7.5px;padding:2px 8px;border-radius:4px;white-space:nowrap;">80 / {total_pages} · App. I Complete</span>
  </div>
</div>
"""


def build_creative_explainer_spreads(total_pages: int = 80) -> str:
    """Return HTML for Appendix I spreads AG (p.76), GY (p.77), VL (p.78), RC (p.79), and AN (p.80)."""
    return "\n".join(
        [
            _spread_ag(total_pages=total_pages),
            _spread_gy(total_pages=total_pages),
            _spread_vl(total_pages=total_pages),
            _spread_rc(total_pages=total_pages),
            _spread_an(total_pages=total_pages),
        ]
    )
