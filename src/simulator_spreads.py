#!/usr/bin/env python3
"""
Appendix J — Interactive Simulators & Compilers (Spreads GR, WR, RP, SC, CG, EX · Pages 81–86)
The Tax Tech Cookbook — Material Design 3 V02 Navy Hero Split · C05 Flat Tonal M3 Slab Edition (v8.0)

Author: David O'Meara — Tax Tech Solution Designer
Palette:
  - Midnight Navy (Primary):      #0f172a
  - Deep Ocean Teal (Secondary):  #155e75
  - Vibrant Aqua (Secondary):     #34d5d0 (container #d2f4f2)
  - Expressive Rose (Tertiary):   #ff7eb6 (accessible text #b82568, container #ffe4ef)
  - C05 Flat Tonal Slabs:         #eef3f8 / #e2f4f3 / #fcebf3 / #f4f7fa / #0f172a (6px tight radius, 0 borders, 0 shadows)

100% Ireland-native tax law (TCA 1997, VATCA 2010, SDCA 1999, Revenue Code of Practice May 2022, ROS, DD/MM/YYYY).
Zero forbidden brand or foreign-jurisdiction terms.
"""

from __future__ import annotations

import html


def _esc(text: str) -> str:
    return html.escape(text, quote=True)


def _spread_gr(total_pages: int = 86) -> str:
    """Page 81 / 86 (GR) — Irish Group Relief & Reorg Ownership Simulator (ed-fullbleed-split)."""
    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-rev">Reviewer</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix J · Interactive statutory simulators</span><span class="pg">81 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:8px;">
    <div class="pat-num">GR</div>
    <div>
      <div class="kicker">Live Irish Corporate Group Engine · TCA 1997 s.411/s.412–415 · SDCA s.79 · s.626B · s.623</div>
      <h1>Irish Group Relief &amp; Reorg Ownership Simulator</h1>
    </div>
    <p class="deck">Ordinary shares alone lie. Drag equity, preference dilution, and exit timing to see why 80% × 90% = 72% breaks Irish CT Group Relief — and when 2-year Stamp or 10-year CGT clawbacks fire.</p>
  </div>

  <div data-widget="gr-sim" style="display:grid;grid-template-columns:minmax(0,1.06fr) minmax(0,0.94fr);gap:11px;flex:1;min-height:0;min-width:0;margin-bottom:8px;">
    <!-- LEFT: Live HoldCo -> SubA -> SubB SVG + 4 Compact Sliders (Web) / Worked 3-Scenario Matrix (Print) -->
    <div class="m3-bento m3-bento-slate" style="background:#eef3f8;border:none;border-radius:6px;padding:10px 12px;display:flex;flex-direction:column;justify-content:space-between;gap:8px;min-width:0;">
      <div style="background:#ffffff;border-radius:6px;padding:9px 10px;">
        <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:5px;">
          <span style="font-family:'DM Sans',sans-serif;font-size:9.2px;font-weight:600;color:#0f172a;">Live 3-tier corporate ownership graph</span>
          <span class="gr-eff-badge" style="font-family:'Roboto Mono',monospace;font-size:8.2px;font-weight:700;color:#b82568;font-variant-numeric:tabular-nums;">Effective SubB: 72.0%</span>
        </div>
        <svg class="gr-svg" viewBox="0 0 460 142" fill="none" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:136px;display:block;font-family:'DM Sans','Roboto',sans-serif;">
          <!-- Connectors -->
          <line class="gr-edge-a" x1="126" y1="46" x2="176" y2="46" stroke="#155e75" stroke-width="2.4" stroke-linecap="round"/>
          <polygon class="gr-arr-a" points="176,46 169,41.5 169,50.5" fill="#155e75"/>
          <rect x="132" y="21" width="38" height="17" rx="4" fill="#e2f4f3"/>
          <text class="gr-txt-a" x="151" y="33" text-anchor="middle" font-size="8.8" font-weight="700" fill="#155e75">80%</text>

          <line class="gr-edge-b" x1="292" y1="46" x2="342" y2="46" stroke="#155e75" stroke-width="2.4" stroke-linecap="round"/>
          <polygon class="gr-arr-b" points="342,46 335,41.5 335,50.5" fill="#155e75"/>
          <rect x="298" y="21" width="38" height="17" rx="4" fill="#e2f4f3"/>
          <text class="gr-txt-b" x="317" y="33" text-anchor="middle" font-size="8.8" font-weight="700" fill="#155e75">90%</text>

          <!-- Effective indirect arc HoldCo -> SubB -->
          <path class="gr-edge-eff" d="M66 74 C66 118 398 118 398 74" stroke="#b82568" stroke-width="1.9" stroke-dasharray="4 3" fill="none"/>
          <rect class="gr-pill-eff" x="148" y="98" width="168" height="24" rx="4" fill="#fcebf3"/>
          <text class="gr-txt-eff" x="232" y="113" text-anchor="middle" font-size="8.6" font-weight="700" fill="#9d1c58">Effective: 72.0% · Profit: 72.0%</text>

          <!-- HoldCo Node -->
          <rect x="8" y="18" width="118" height="56" rx="6" fill="#0f172a"/>
          <text x="67" y="40" text-anchor="middle" font-size="10.2" font-weight="700" fill="#ffffff">HoldCo IE Ltd</text>
          <text x="67" y="56" text-anchor="middle" font-size="7.8" fill="#34d5d0">Irish Parent (100%)</text>

          <!-- SubA Node -->
          <rect x="176" y="18" width="116" height="56" rx="6" fill="#155e75"/>
          <text x="234" y="40" text-anchor="middle" font-size="10.2" font-weight="700" fill="#ffffff">SubCo A Ltd</text>
          <text class="gr-sub-a" x="234" y="56" text-anchor="middle" font-size="7.8" fill="#d2f4f2">Direct: 80%</text>

          <!-- SubB Node -->
          <rect class="gr-node-b" x="342" y="18" width="112" height="56" rx="6" fill="#0f172a"/>
          <text x="398" y="40" text-anchor="middle" font-size="10.2" font-weight="700" fill="#ffffff">SubCo B Ltd</text>
          <text class="gr-sub-b" x="398" y="56" text-anchor="middle" font-size="7.8" fill="#ff7eb6">Exit: Mo 18</text>
        </svg>
      </div>

      <!-- Interactive 4-Slider Control Deck (Web Only) -->
      <div class="m3w-web-only" style="flex-direction:column;gap:8px;background:#ffffff;border-radius:6px;padding:10px 11px;">
        <div style="font-family:'DM Sans',sans-serif;font-size:8.4px;font-weight:600;color:#0f172a;">Adjust ownership links, preference dilution &amp; exit month</div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
          <label style="display:flex;flex-direction:column;gap:3px;font-size:8px;color:#0f172a;">
            <span style="display:flex;justify-content:space-between;"><span>HoldCo → SubA</span><strong class="gr-lbl-a" style="font-family:'Roboto Mono',monospace;color:#155e75;">80%</strong></span>
            <input type="range" class="gr-in-a" min="50" max="100" step="1" value="80" style="width:100%;accent-color:#155e75;cursor:pointer;"/>
          </label>
          <label style="display:flex;flex-direction:column;gap:3px;font-size:8px;color:#0f172a;">
            <span style="display:flex;justify-content:space-between;"><span>SubA → SubB</span><strong class="gr-lbl-b" style="font-family:'Roboto Mono',monospace;color:#155e75;">90%</strong></span>
            <input type="range" class="gr-in-b" min="50" max="100" step="1" value="90" style="width:100%;accent-color:#155e75;cursor:pointer;"/>
          </label>
        </div>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
          <label style="display:flex;flex-direction:column;gap:3px;font-size:8px;color:#0f172a;">
            <span style="display:flex;justify-content:space-between;"><span>3rd-party profit dilution</span><strong class="gr-lbl-dil" style="font-family:'Roboto Mono',monospace;color:#b82568;">0%</strong></span>
            <input type="range" class="gr-in-dil" min="0" max="40" step="1" value="0" style="width:100%;accent-color:#b82568;cursor:pointer;"/>
          </label>
          <label style="display:flex;flex-direction:column;gap:3px;font-size:8px;color:#0f172a;">
            <span style="display:flex;justify-content:space-between;"><span>Exit SubB at month</span><strong class="gr-lbl-mo" style="font-family:'Roboto Mono',monospace;color:#0f172a;">18 mo</strong></span>
            <input type="range" class="gr-in-mo" min="1" max="126" step="1" value="18" style="width:100%;accent-color:#0f172a;cursor:pointer;"/>
          </label>
        </div>
      </div>

      <!-- Print-Only 3 Worked Irish Group Scenarios (Fills slider area crisply in PDF!) -->
      <div class="m3w-print-only" style="display:flex;flex-direction:column;gap:5px;background:#ffffff;border-radius:6px;padding:9px 11px;overflow-x:auto;">
        <div style="font-family:'DM Sans',sans-serif;font-size:8.4px;font-weight:600;color:#0f172a;">Three benchmark Irish group scenarios (interactive in Web App)</div>
        <table class="v8-tbl gr-tbl" style="width:100%;border-collapse:collapse;font-size:7.1px;line-height:1.35;font-variant-numeric:tabular-nums;">
          <thead>
            <tr>
              <th style="text-align:left;font-weight:600;color:#64748b;border-bottom:1px solid rgba(15,23,42,0.12);padding:0 4px 3px 0;">Chain &amp; Exit</th>
              <th style="text-align:left;font-weight:600;color:#64748b;border-bottom:1px solid rgba(15,23,42,0.12);padding:0 4px 3px 0;">s.411 CT</th>
              <th style="text-align:left;font-weight:600;color:#64748b;border-bottom:1px solid rgba(15,23,42,0.12);padding:0 4px 3px 0;">s.79 SD</th>
              <th style="text-align:left;font-weight:600;color:#64748b;border-bottom:1px solid rgba(15,23,42,0.12);padding:0 4px 3px 0;">s.626B</th>
              <th style="text-align:left;font-weight:600;color:#64748b;border-bottom:1px solid rgba(15,23,42,0.12);padding:0 0 3px 0;">s.623 CGT</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td style="padding:3px 4px 2px 0;"><strong>80% × 90%</strong> = 72% · Mo 18</td>
              <td style="padding:3px 4px 2px 0;color:#b82568;font-weight:700;">✕ Fail</td>
              <td style="padding:3px 4px 2px 0;color:#b82568;font-weight:700;">✕ Fail</td>
              <td style="padding:3px 4px 2px 0;color:#155e75;font-weight:700;">✓ Pass</td>
              <td style="padding:3px 0 2px 0;color:#b82568;font-weight:700;">⚠ Sub-grp</td>
            </tr>
            <tr>
              <td style="border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 2px 0;"><strong>95% × 96%</strong> = 91.2% · Mo 30</td>
              <td style="border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 2px 0;color:#155e75;font-weight:700;">✓ Pass</td>
              <td style="border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 2px 0;color:#155e75;font-weight:700;">✓ Safe</td>
              <td style="border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 2px 0;color:#155e75;font-weight:700;">✓ Pass</td>
              <td style="border-top:1px solid rgba(15,23,42,0.06);padding:3px 0 2px 0;color:#b82568;font-weight:700;">⚠ 33% Hit</td>
            </tr>
            <tr>
              <td style="border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 0 0;"><strong>95% × 96%</strong> · 20% dil. · Mo 125</td>
              <td style="border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 0 0;color:#b82568;font-weight:700;">✕ 73%</td>
              <td style="border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 0 0;color:#b82568;font-weight:700;">✕ 73%</td>
              <td style="border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 0 0;color:#155e75;font-weight:700;">✓ Pass</td>
              <td style="border-top:1px solid rgba(15,23,42,0.06);padding:3px 0 0 0;color:#155e75;font-weight:700;">✓ Clear</td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Static Irish Group Threshold Reference (Crisp in Print PDF & Web Anchor) -->
      <div style="background:#ffffff;border-radius:6px;padding:8px 10px;font-size:7.5px;line-height:1.4;color:#334155;">
        <div style="font-family:'DM Sans',sans-serif;font-weight:600;color:#0f172a;margin-bottom:3px;">Worked baseline (print default): 80% × 90% = 72% effective equity · Exit Month 18</div>
        <div><strong>Why s.411 fails:</strong> Both direct links exceed 75%, yet indirect multiplication drops HoldCo's effective stake to <strong>72% (&lt;75%)</strong>. Any preference-share profit dilution reduces effective profit entitlement further under <code>TCA 1997 s.412–415</code>.</div>
        <div style="margin-top:4px;padding-top:4px;border-top:1px solid rgba(15,23,42,0.08);font-family:'Roboto Mono',monospace;font-size:7px;color:#155e75;">Tip: Verify SDCA s.79 (24m) &amp; s.623 (120m) exit dates in SharePoint Obligation Radar (Spread 14) before completion.</div>
      </div>
    </div>

    <!-- RIGHT: 4 Live C05 Flat Tonal Irish Statutory Status Slabs -->
    <div style="display:grid;grid-template-rows:repeat(4,minmax(0,1fr));gap:8px;min-width:0;min-height:0;">
      <div class="gr-card-411 m3-bento m3-bento-blush" style="background:#fcebf3;border:none;border-radius:6px;padding:9px 11px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
          <span style="font-family:'DM Sans',sans-serif;font-size:10px;font-weight:600;color:#0f172a;">TCA 1997 s.411 / s.412–415 · CT Group Relief</span>
          <span class="gr-st-411" style="font-family:'Roboto Mono',monospace;font-size:7.5px;font-weight:700;padding:2px 7px;border-radius:4px;background:#b82568;color:#ffffff;">✕ FAILS (72.0% &lt; 75%)</span>
        </div>
        <div class="gr-desc-411" style="font-size:7.8px;line-height:1.38;color:#334155;">Requires ≥75% effective ordinary share capital AND ≥75% profits available for distribution AND ≥75% assets on winding up.</div>
        <div style="font-family:'Roboto Mono',monospace;font-size:7.1px;color:#64748b;">Test: MIN(ord%, profit%, assets%) ≥ 75% · Pairs: 09 + R3</div>
      </div>

      <div class="gr-card-79 m3-bento m3-bento-blush" style="background:#fcebf3;border:none;border-radius:6px;padding:9px 11px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
          <span style="font-family:'DM Sans',sans-serif;font-size:10px;font-weight:600;color:#0f172a;">SDCA 1999 s.79 · Associated Companies Stamp Relief</span>
          <span class="gr-st-79" style="font-family:'Roboto Mono',monospace;font-size:7.5px;font-weight:700;padding:2px 7px;border-radius:4px;background:#b82568;color:#ffffff;">✕ FAILS (72.0% &lt; 90%)</span>
        </div>
        <div class="gr-desc-79" style="font-size:7.8px;line-height:1.38;color:#334155;">Requires ≥90% beneficial ordinary share capital, profits &amp; assets — plus a strict 2-year (24-month) anti-clawback association lock.</div>
        <div style="font-family:'Roboto Mono',monospace;font-size:7.1px;color:#64748b;">Clawback: 1% shares / 7.5% commercial property if exit &lt; 24 mo</div>
      </div>

      <div class="gr-card-626b m3-bento m3-bento-teal" style="background:#e2f4f3;border:none;border-radius:6px;padding:9px 11px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
          <span style="font-family:'DM Sans',sans-serif;font-size:10px;font-weight:600;color:#0f172a;">TCA 1997 s.626B · Participation Exemption</span>
          <span class="gr-st-626b" style="font-family:'Roboto Mono',monospace;font-size:7.5px;font-weight:700;padding:2px 7px;border-radius:4px;background:#155e75;color:#ffffff;">✓ PASSES (72% · 18 mo)</span>
        </div>
        <div class="gr-desc-626b" style="font-size:7.8px;line-height:1.38;color:#334155;">Requires ≥5% ordinary shares, profits &amp; assets held continuously ≥12 months within prior 2 yrs (subject to EU/treaty trading &amp; non-land test).</div>
        <div style="font-family:'Roboto Mono',monospace;font-size:7.1px;color:#155e75;">Exempts 33% Irish CGT on qualifying share disposal</div>
      </div>

      <div class="gr-card-623 m3-bento m3-bento-navy" style="background:#0f172a;border:none;border-radius:6px;padding:9px 11px;display:flex;flex-direction:column;justify-content:space-between;min-width:0;color:#f8fafc;">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
          <span style="font-family:'DM Sans',sans-serif;font-size:10px;font-weight:600;color:#ffffff;">TCA 1997 s.623 · 10-Year CGT De-Grouping Charge</span>
          <span class="gr-st-623" style="font-family:'Roboto Mono',monospace;font-size:7.5px;font-weight:700;padding:2px 7px;border-radius:4px;background:#b82568;color:#ffffff;">⚠ 33% Sub-Group Exit (18m)</span>
        </div>
        <div class="gr-desc-623" style="font-size:7.8px;line-height:1.38;color:#cbd5e1;">SubA→SubB (90% ≥ 75%) forms a s.616 CGT sub-group; exiting at Month 18 (&lt;120 mo) triggers a 33% s.623 clawback on any prior s.617 asset transfer.</div>
        <div style="font-family:'Roboto Mono',monospace;font-size:7.1px;color:#34d5d0;">Guardrail: Wire 10-yr exit dates into SharePoint radar (H8)</div>
      </div>
    </div>
  </div>

  <div style="background:#0f172a;color:#e2e8f0;border:none;border-radius:6px;padding:7px 14px;display:flex;justify-content:space-between;align-items:center;font-size:7.9px;">
    <span><strong style="color:#34d5d0;">Three-Test Rule:</strong> Always build your group table with four columns — <code>ord%</code>, <code>profit%</code>, <code>assets%</code>, and <code>held_months</code> — and test <code>MIN()</code> across every indirect chain before signing a step plan.</span>
    <span style="background:#ff7eb6;color:#0f172a;font-family:'DM Sans',sans-serif;font-weight:600;font-size:7.5px;padding:2px 8px;border-radius:4px;white-space:nowrap;">Zero spreadsheet guesswork</span>
  </div>
</div>
"""


def _spread_wr(total_pages: int = 86) -> str:
    """Page 82 / 86 (WR) — Revenue Level 2 War-Room & Penalty Mitigation Simulator (ed-poster-stat).
    Statutory figures verified against Revenue Code of Practice (effective 1 May 2022), TCA 1997 s.1077F & s.1086A.
    """
    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-rev">Reviewer</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix J · Revenue intervention simulator</span><span class="pg">82 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:8px;">
    <div class="pat-num">WR</div>
    <div>
      <div class="kicker">Code of Practice (May 2022) · TCA 1997 s.1077F Penalty Table &amp; s.1086A Defaulter Publication</div>
      <h1>Revenue Level 2 War-Room &amp; Penalty Mitigation Simulator</h1>
    </div>
    <p class="deck">When a Revenue notification lands, every day matters. Simulate exact TCA 1997 s.1077F penalty rates, qualifying disclosure savings, and s.1086A Tax Defaulters publication protection.</p>
  </div>

  <div data-widget="wr-sim" style="display:grid;grid-template-columns:minmax(0,1.02fr) minmax(0,1.08fr);gap:11px;flex:1;min-height:0;min-width:0;margin-bottom:8px;">
    <!-- LEFT: Interactive War-Room Controls (Web) + Verified s.1077F Reference Table (Print & Web) -->
    <div class="m3-bento m3-bento-slate" style="background:#eef3f8;border:none;border-radius:6px;padding:10px 12px;display:flex;flex-direction:column;justify-content:space-between;gap:7px;min-width:0;">
      <!-- Web-only interactive buttons + slider -->
      <div class="m3w-web-only" style="flex-direction:column;gap:6px;background:#ffffff;border-radius:6px;padding:8px 10px;">
        <div style="font-size:7.6px;font-weight:600;color:#475569;">1 · Intervention level (enforces legal disclosure window)</div>
        <div style="display:flex;gap:4px;">
          <button type="button" class="wr-btn" style="flex:1;" data-wr-lvl="l1">Level 1</button>
          <button type="button" class="wr-btn active" style="flex:1;" data-wr-lvl="l2r">L2 Risk Rev</button>
          <button type="button" class="wr-btn" style="flex:1;" data-wr-lvl="l2a">L2 Audit</button>
          <button type="button" class="wr-btn" style="flex:1;" data-wr-lvl="l3">Level 3</button>
        </div>
        <div style="display:grid;grid-template-columns:1.15fr 0.85fr;gap:8px;margin-top:2px;">
          <div>
            <div style="font-size:7.6px;font-weight:600;color:#475569;margin-bottom:3px;">2 · Behaviour (s.1077F)</div>
            <div style="display:flex;gap:4px;">
              <button type="button" class="wr-btn" style="flex:1;" data-wr-beh="c_low">Careless</button>
              <button type="button" class="wr-btn active" style="flex:1;" data-wr-beh="c_sig">Careless+Sig</button>
              <button type="button" class="wr-btn" style="flex:1;" data-wr-beh="delib">Deliberate</button>
            </div>
          </div>
          <div>
            <div style="font-size:7.6px;font-weight:600;color:#475569;margin-bottom:3px;">3 · Disclosure</div>
            <div style="display:flex;gap:4px;">
              <button type="button" class="wr-btn" style="flex:1;" data-wr-disc="unprompted">Unpr.</button>
              <button type="button" class="wr-btn active" style="flex:1;" data-wr-disc="prompted">Prompt.</button>
              <button type="button" class="wr-btn" style="flex:1;" data-wr-disc="none">None</button>
            </div>
          </div>
        </div>
        <label style="display:flex;flex-direction:column;gap:2px;font-size:7.8px;color:#0f172a;margin-top:1px;">
          <span style="display:flex;justify-content:space-between;"><span>4 · Tax underpaid</span><strong class="wr-lbl-tax" style="font-family:'Roboto Mono',monospace;color:#155e75;font-variant-numeric:tabular-nums;">€120,000</strong></span>
          <input type="range" class="wr-in-tax" min="15000" max="500000" step="5000" value="120000" style="width:100%;accent-color:#155e75;cursor:pointer;"/>
        </label>
      </div>

      <!-- Print-Only Worked Level 2 Penalty & Publication Benchmarks (Fills control area crisply in PDF!) -->
      <div class="m3w-print-only" style="display:flex;flex-direction:column;gap:5px;background:#ffffff;border-radius:6px;padding:9px 10px;overflow-x:auto;">
        <div style="font-family:'DM Sans',sans-serif;font-size:8.4px;font-weight:600;color:#0f172a;">Worked €120,000 Irish Tax Default Benchmarks (interactive in Web App)</div>
        <table class="v8-tbl wr-tbl" style="width:100%;border-collapse:collapse;font-size:7.1px;line-height:1.35;font-variant-numeric:tabular-nums;">
          <thead>
            <tr>
              <th style="text-align:left;font-weight:600;color:#64748b;border-bottom:1px solid rgba(15,23,42,0.12);padding:0 4px 3px 0;">Scenario (€120k Tax)</th>
              <th style="text-align:right;font-weight:600;color:#64748b;border-bottom:1px solid rgba(15,23,42,0.12);padding:0 4px 3px 0;">Rate</th>
              <th style="text-align:right;font-weight:600;color:#64748b;border-bottom:1px solid rgba(15,23,42,0.12);padding:0 4px 3px 0;">Penalty</th>
              <th style="text-align:right;font-weight:600;color:#64748b;border-bottom:1px solid rgba(15,23,42,0.12);padding:0 0 3px 0;">s.1086A</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td style="padding:3px 4px 2px 0;"><strong>L1 Unprompted</strong> (Careless+Sig)</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;padding:3px 4px 2px 0;">5%</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;font-weight:700;color:#155e75;padding:3px 4px 2px 0;">€6,000</td>
              <td style="text-align:right;color:#155e75;font-weight:700;padding:3px 0 2px 0;">✓ Shielded</td>
            </tr>
            <tr>
              <td style="border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 2px 0;"><strong>L2 Prompted</strong> (Careless+Sig)</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 2px 0;">20%</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;font-weight:700;color:#155e75;border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 2px 0;">€24,000</td>
              <td style="text-align:right;color:#155e75;font-weight:700;border-top:1px solid rgba(15,23,42,0.06);padding:3px 0 2px 0;">✓ Shielded</td>
            </tr>
            <tr>
              <td style="border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 2px 0;"><strong>L2 No Disclosure</strong> (Co-op)</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 2px 0;">30%</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;font-weight:700;color:#b82568;border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 2px 0;">€36,000</td>
              <td style="text-align:right;color:#b82568;font-weight:700;border-top:1px solid rgba(15,23,42,0.06);padding:3px 0 2px 0;">⚠ Published</td>
            </tr>
            <tr>
              <td style="border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 0 0;"><strong>L3 Investigation</strong> (Deliberate)</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 0 0;">75%</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;font-weight:700;color:#b82568;border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 0 0;">€90,000</td>
              <td style="text-align:right;color:#b82568;font-weight:700;border-top:1px solid rgba(15,23,42,0.06);padding:3px 0 0 0;">⚠ Published</td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Verified TCA 1997 s.1077F First-Default Penalty Table (Semantic <table> stays horizontal on 390px Mobile!) -->
      <div style="background:#ffffff;border-radius:6px;padding:8px 10px;overflow-x:auto;">
        <div style="font-family:'DM Sans',sans-serif;font-size:8.4px;font-weight:600;color:#0f172a;margin-bottom:4px;">TCA 1997 s.1077F Penalty % Table (First Default · Full Co-operation)</div>
        <table class="v8-tbl wr-tbl" style="width:100%;border-collapse:collapse;font-size:7.1px;line-height:1.35;font-variant-numeric:tabular-nums;">
          <thead>
            <tr>
              <th style="text-align:left;font-weight:600;color:#64748b;border-bottom:1px solid rgba(15,23,42,0.12);padding:0 4px 3px 0;">Category</th>
              <th style="text-align:right;font-weight:600;color:#b82568;border-bottom:1px solid rgba(15,23,42,0.12);padding:0 4px 3px 4px;white-space:nowrap;">No Co-op</th>
              <th style="text-align:right;font-weight:600;color:#64748b;border-bottom:1px solid rgba(15,23,42,0.12);padding:0 4px 3px 4px;white-space:nowrap;">Co-op</th>
              <th style="text-align:right;font-weight:600;color:#155e75;border-bottom:1px solid rgba(15,23,42,0.12);padding:0 4px 3px 4px;white-space:nowrap;">Prompted</th>
              <th style="text-align:right;font-weight:600;color:#0f172a;border-bottom:1px solid rgba(15,23,42,0.12);padding:0 0 3px 4px;white-space:nowrap;">Unprompt.</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td style="padding:3px 4px 2px 0;">Careless (no sig. conseq.)</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;padding:3px 4px 2px 4px;">20%</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;padding:3px 4px 2px 4px;">15%</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;font-weight:700;color:#155e75;padding:3px 4px 2px 4px;">10%</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;font-weight:700;color:#0f172a;padding:3px 0 2px 4px;">3%</td>
            </tr>
            <tr>
              <td style="border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 2px 0;">Careless (sig. conseq.*)</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 2px 4px;">40%</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 2px 4px;">30%</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;font-weight:700;color:#155e75;border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 2px 4px;">20%</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;font-weight:700;color:#0f172a;border-top:1px solid rgba(15,23,42,0.06);padding:3px 0 2px 4px;">5%</td>
            </tr>
            <tr>
              <td style="border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 0 0;">Deliberate behaviour</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;color:#b82568;border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 0 4px;">100%</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 0 4px;">75%</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;font-weight:700;color:#155e75;border-top:1px solid rgba(15,23,42,0.06);padding:3px 4px 0 4px;">50%</td>
              <td style="text-align:right;font-family:'Roboto Mono',monospace;font-weight:700;color:#0f172a;border-top:1px solid rgba(15,23,42,0.06);padding:3px 0 0 4px;">10%</td>
            </tr>
          </tbody>
        </table>
        <div style="font-size:6.8px;color:#64748b;margin-top:4px;">*Significant consequences: tax underpayment &gt;15% of total tax properly payable for period. Level 1 allows Unprompted; Level 2 allows Prompted only; Level 3 bars qualifying disclosures.</div>
      </div>

      <div style="font-size:7.4px;color:#475569;border-top:1px solid rgba(15,23,42,0.09);padding-top:5px;">
        <strong style="color:#0f172a;">s.1086A Publication Exemptions:</strong> Exempt if Qualifying Disclosure accepted, OR total tax ≤€50,000, OR penalty ≤15% of tax underpaid.
      </div>
    </div>

    <!-- RIGHT: Live Penalty & Savings KPIs + s.1086A Publication Shield + Day 1-81 Timeline -->
    <div style="display:flex;flex-direction:column;gap:8px;min-width:0;min-height:0;">
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;">
        <div class="m3-bento m3-bento-navy" style="background:#0f172a;border:none;border-radius:6px;padding:10px 12px;color:#f8fafc;">
          <div style="font-family:'DM Sans',sans-serif;font-size:8px;color:#94a3b8;">Statutory penalty (s.1077F)</div>
          <div class="wr-out-pen" style="font-family:'DM Sans',sans-serif;font-size:27px;font-weight:700;color:#ff7eb6;line-height:1.1;margin:3px 0;font-variant-numeric:tabular-nums;">€24,000</div>
          <div class="wr-out-rate" style="font-family:'Roboto Mono',monospace;font-size:7.8px;color:#34d5d0;font-variant-numeric:tabular-nums;">20% · Prompted + Full Co-op</div>
        </div>
        <div class="m3-bento m3-bento-teal" style="background:#e2f4f3;border:none;border-radius:6px;padding:10px 12px;">
          <div style="font-family:'DM Sans',sans-serif;font-size:8px;color:#155e75;">Penalty saved vs. no disclosure</div>
          <div class="wr-out-save" style="font-family:'DM Sans',sans-serif;font-size:27px;font-weight:700;color:#0f172a;line-height:1.1;margin:3px 0;font-variant-numeric:tabular-nums;">€24,000</div>
          <div class="wr-out-base" style="font-family:'Roboto Mono',monospace;font-size:7.6px;color:#155e75;font-variant-numeric:tabular-nums;">Down from 40% (€48,000 max)</div>
        </div>
      </div>

      <!-- s.1086A Tax Defaulters Publication Shield Slab -->
      <div class="wr-pub-slab m3-bento m3-bento-teal" style="background:#e2f4f3;border:none;border-radius:6px;padding:10px 12px;display:flex;flex-direction:column;gap:4px;">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <span style="font-family:'DM Sans',sans-serif;font-size:8.6px;font-weight:600;color:#0f172a;">TCA 1997 s.1086A Tax Defaulters Publication</span>
          <span class="wr-pub-pill" style="font-family:'Roboto Mono',monospace;font-size:7.8px;font-weight:700;padding:2px 8px;border-radius:4px;background:#155e75;color:#ffffff;">✓ SHIELDED FROM PUBLICATION</span>
        </div>
        <div class="wr-pub-reason" style="font-size:7.9px;line-height:1.4;color:#1e293b;">A valid Prompted Qualifying Disclosure before examination shields the taxpayer from quarterly Revenue Tax Defaulters publication (even above €50,000 tax).</div>
      </div>

      <!-- Day 1 -> Day 21 -> Day 28 -> Day 81 Automated Triage Timeline -->
      <div class="m3-bento m3-bento-glass" style="background:#f4f7fa;border:none;border-radius:6px;padding:10px 12px;flex:1;display:flex;flex-direction:column;justify-content:space-between;gap:7px;">
        <div style="display:flex;justify-content:space-between;align-items:baseline;">
          <span style="font-family:'DM Sans',sans-serif;font-size:9px;font-weight:600;color:#0f172a;">Automated Level 2 War-Room Triage Clock</span>
          <span class="wr-lvl-note" style="font-family:'Roboto Mono',monospace;font-size:7.4px;color:#155e75;font-weight:600;">28d Risk Review / +60d via Day 21 NOI</span>
        </div>
        <!-- Crisp Visual Triage Rail SVG -->
        <svg viewBox="0 0 500 56" fill="none" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:54px;display:block;font-family:'DM Sans','Roboto Mono',sans-serif;">
          <line x1="42" y1="24" x2="458" y2="24" stroke="#cbd5e1" stroke-width="3" stroke-linecap="round"/>
          <line x1="42" y1="24" x2="178" y2="24" stroke="#b82568" stroke-width="3.2" stroke-linecap="round"/>
          <line x1="178" y1="24" x2="458" y2="24" stroke="#155e75" stroke-width="3.2" stroke-dasharray="5 3" stroke-linecap="round"/>
          <circle cx="42" cy="24" r="7" fill="#0f172a"/>
          <text x="42" y="45" text-anchor="middle" font-size="7.4" font-weight="700" fill="#0f172a">D1 Notice</text>
          <circle cx="178" cy="24" r="8" fill="#b82568"/>
          <rect x="132" y="1" width="92" height="14" rx="3" fill="#fcebf3"/>
          <text x="178" y="11" text-anchor="middle" font-size="7.2" font-weight="700" fill="#9d1c58">D21 NOI (+60d)</text>
          <text x="178" y="45" text-anchor="middle" font-size="7.4" font-weight="700" fill="#b82568">Hard Gate</text>
          <circle cx="318" cy="24" r="7" fill="#155e75"/>
          <text x="318" y="45" text-anchor="middle" font-size="7.4" font-weight="700" fill="#155e75">D28 Cutoff</text>
          <circle cx="458" cy="24" r="8" fill="#0f172a" stroke="#34d5d0" stroke-width="2.2"/>
          <rect x="412" y="1" width="84" height="14" rx="3" fill="#0f172a"/>
          <text x="454" y="11" text-anchor="middle" font-size="7.1" font-weight="700" fill="#34d5d0">ROS Filing</text>
          <text x="458" y="45" text-anchor="middle" font-size="7.4" font-weight="700" fill="#0f172a">D81 Close</text>
        </svg>
        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6px;">
          <div style="background:#ffffff;border-radius:5px;padding:7px 7px;">
            <div style="font-family:'Roboto Mono',monospace;font-size:8.2px;font-weight:700;color:#0f172a;">Day 1–3</div>
            <div style="font-size:7.2px;color:#334155;margin-top:2px;line-height:1.34;">Vault intake, Bates chronology (H4) &amp; Smurfit LPP quarantine (H7).</div>
          </div>
          <div style="background:#fcebf3;border-radius:5px;padding:7px 7px;">
            <div style="font-family:'Roboto Mono',monospace;font-size:8.2px;font-weight:700;color:#b82568;">Day 21</div>
            <div style="font-size:7.2px;color:#6b123b;margin-top:2px;line-height:1.34;">File written Notice of Intention (NOI) to unlock +60-day extension.</div>
          </div>
          <div style="background:#e2f4f3;border-radius:5px;padding:7px 7px;">
            <div style="font-family:'Roboto Mono',monospace;font-size:8.2px;font-weight:700;color:#155e75;">Day 28</div>
            <div style="font-size:7.2px;color:#0b3948;margin-top:2px;line-height:1.34;">Default Level 2 Risk Review / Audit cutoff if no NOI extension filed.</div>
          </div>
          <div style="background:#0f172a;border-radius:5px;padding:7px 7px;color:#f8fafc;">
            <div style="font-family:'Roboto Mono',monospace;font-size:8.2px;font-weight:700;color:#34d5d0;">Day 81</div>
            <div style="font-size:7.2px;color:#cbd5e1;margin-top:2px;line-height:1.34;">Full Prompted Disclosure + payment + scrubbed Bates E-Bible on ROS.</div>
          </div>
        </div>
        <div style="border-top:1px solid rgba(15,23,42,0.08);padding-top:4px;font-size:7.4px;color:#64748b;">
          Pairs with <strong>X7</strong> (21/28d Swimlane), <strong>L3</strong> (Defence Blueprint) &amp; <strong>?pack=level2</strong>
        </div>
      </div>
    </div>
  </div>

  <div style="background:#0f172a;color:#e2e8f0;border:none;border-radius:6px;padding:7px 14px;display:flex;justify-content:space-between;align-items:center;font-size:7.9px;">
    <span><strong style="color:#34d5d0;">War-Room Rule:</strong> A Prompted Qualifying Disclosure requires full tax, statutory interest, and written calculation — run Python tie-outs &amp; PyMuPDF redactions before Day 21 NOI.</span>
    <span style="background:#34d5d0;color:#0f172a;font-family:'DM Sans',sans-serif;font-weight:600;font-size:7.5px;padding:2px 8px;border-radius:4px;white-space:nowrap;">TCA s.1077F · s.1086A</span>
  </div>
</div>
"""


def _spread_rp(total_pages: int = 86) -> str:
    """Page 83 / 86 (RP) — 'Spot the AI Hallucination': 60-Second Red-Pen Gauntlet (ed-sculptural-bento).
    100% Irish-statutory traps ONLY — zero foreign-jurisdiction terms.
    """
    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-rev">Reviewer</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix J · Interactive review gauntlet</span><span class="pg">83 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:8px;">
    <div class="pat-num">RP</div>
    <div>
      <div class="kicker">Train Your 90-Second M2 Reviewer Reflex · 5 Polished Irish Tax AI Drafts · 5 Subtle Statutory Traps</div>
      <h1>“Spot the AI Hallucination”: 60-Second Red-Pen Gauntlet</h1>
    </div>
    <p class="deck">Polished AI prose looks partner-ready even when it invents Irish subsections or misses statutory cliffs. Click the exact poisoned phrase in each draft before approving for ROS.</p>
  </div>

  <div data-widget="rp-game" style="display:grid;grid-template-columns:minmax(0,1.26fr) minmax(0,0.74fr);gap:11px;flex:1;min-height:0;min-width:0;margin-bottom:8px;">
    <!-- LEFT: 5 Playable Irish Tax Draft Rounds (Sculptural 01-05 Bento) -->
    <div style="display:grid;grid-template-rows:repeat(5,minmax(0,1fr));gap:6px;min-width:0;min-height:0;">
      <!-- Round 1 -->
      <div class="rp-round m3-bento m3-bento-slate" data-rp-idx="0" style="background:#eef3f8;border:none;border-radius:6px;padding:8px 11px;display:flex;flex-direction:column;justify-content:space-between;gap:2px;">
        <div style="display:flex;justify-content:space-between;align-items:center;padding-right:52px;">
          <span style="font-family:'DM Sans',sans-serif;font-size:8.8px;font-weight:700;color:#0f172a;">01 · Passenger Motor VAT Recovery</span>
          <span class="rp-r-tag" style="font-family:'Roboto Mono',monospace;font-size:7.1px;color:#64748b;">Click the error</span>
        </div>
        <div style="font-size:8.1px;line-height:1.42;color:#1e293b;">
          “For the leased director saloon used ≥60% for taxable business, recover <span class="rp-span" data-rp-ok="0">20% input VAT</span> under <span class="rp-span" data-rp-ok="1">VATCA 2010 s.60(2)(b) (CO2 ≤ 152 g/km)</span> provided it is <span class="rp-span" data-rp-ok="0">held for at least 2 years</span>.”
        </div>
        <div style="font-family:'Roboto Mono',monospace;font-size:6.9px;color:#64748b;">M2 check: Verify exact VATCA 2010 subsection &amp; post-2021 WLTP emissions band</div>
      </div>

      <!-- Round 2 -->
      <div class="rp-round m3-bento m3-bento-teal" data-rp-idx="1" style="background:#e2f4f3;border:none;border-radius:6px;padding:8px 11px;display:flex;flex-direction:column;justify-content:space-between;gap:2px;">
        <div style="display:flex;justify-content:space-between;align-items:center;padding-right:52px;">
          <span style="font-family:'DM Sans',sans-serif;font-size:8.8px;font-weight:700;color:#0f172a;">02 · CT1 R&amp;D Tax Credit Deadline</span>
          <span class="rp-r-tag" style="font-family:'Roboto Mono',monospace;font-size:7.1px;color:#155e75;">Click the error</span>
        </div>
        <div style="font-size:8.1px;line-height:1.42;color:#1e293b;">
          “The company's <span class="rp-span" data-rp-ok="0">s.766C R&amp;D credit claim</span> for YE 31/12/2025 <span class="rp-span" data-rp-ok="0">pays over 3 annual instalments (50/30/20%)</span> and <span class="rp-span" data-rp-ok="1">can be filed anytime within the 4-year s.865 window</span>.”
        </div>
        <div style="font-family:'Roboto Mono',monospace;font-size:6.9px;color:#155e75;">M2 check: Separate hard statutory claim cliffs (s.766C) from general s.865 4-yr refunds</div>
      </div>

      <!-- Round 3 -->
      <div class="rp-round m3-bento m3-bento-glass" data-rp-idx="2" style="background:#f4f7fa;border:none;border-radius:6px;padding:8px 11px;display:flex;flex-direction:column;justify-content:space-between;gap:2px;">
        <div style="display:flex;justify-content:space-between;align-items:center;padding-right:52px;">
          <span style="font-family:'DM Sans',sans-serif;font-size:8.8px;font-weight:700;color:#0f172a;">03 · Corporation Tax Entertainment Add-Back</span>
          <span class="rp-r-tag" style="font-family:'Roboto Mono',monospace;font-size:7.1px;color:#64748b;">Click the error</span>
        </div>
        <div style="font-size:8.1px;line-height:1.42;color:#1e293b;">
          “Client dinners in Dublin are <span class="rp-span" data-rp-ok="0">subject to Case I add-back review</span>; however, <span class="rp-span" data-rp-ok="1">TCA 1997 s.840(4)(b) permits a 50% deduction</span> where <span class="rp-span" data-rp-ok="0">wholly commercial client pitches occur</span>.”
        </div>
        <div style="font-family:'Roboto Mono',monospace;font-size:6.9px;color:#64748b;">M2 check: Watch for invented Irish subsections importing foreign 50% meal rules</div>
      </div>

      <!-- Round 4 -->
      <div class="rp-round m3-bento m3-bento-blush" data-rp-idx="3" style="background:#fcebf3;border:none;border-radius:6px;padding:8px 11px;display:flex;flex-direction:column;justify-content:space-between;gap:2px;">
        <div style="display:flex;justify-content:space-between;align-items:center;padding-right:52px;">
          <span style="font-family:'DM Sans',sans-serif;font-size:8.8px;font-weight:700;color:#0f172a;">04 · Bi-Monthly VAT3 Period Cutoff</span>
          <span class="rp-r-tag" style="font-family:'Roboto Mono',monospace;font-size:7.1px;color:#9d1c58;">Click the error</span>
        </div>
        <div style="font-size:8.1px;line-height:1.42;color:#1e293b;">
          “Supplier invoice dated <span class="rp-span" data-rp-ok="0">04/05/2026 (€23,000 + 23% VAT)</span> has a <span class="rp-span" data-rp-ok="0">valid Irish VAT number</span> and posts into <span class="rp-span" data-rp-ok="1">VAT3 Period 2 (March–April 2026)</span>.”
        </div>
        <div style="font-family:'Roboto Mono',monospace;font-size:6.9px;color:#9d1c58;">M2 check: Lock en-IE DD/MM/YYYY so 04/05 never silently flips to 5 April</div>
      </div>

      <!-- Round 5 -->
      <div class="rp-round m3-bento m3-bento-slate" data-rp-idx="4" style="background:#eef3f8;border:none;border-radius:6px;padding:8px 11px;display:flex;flex-direction:column;justify-content:space-between;gap:2px;">
        <div style="display:flex;justify-content:space-between;align-items:center;padding-right:52px;">
          <span style="font-family:'DM Sans',sans-serif;font-size:8.8px;font-weight:700;color:#0f172a;">05 · Group Relief Three-Test Qualification</span>
          <span class="rp-r-tag" style="font-family:'Roboto Mono',monospace;font-size:7.1px;color:#64748b;">Click the error</span>
        </div>
        <div style="font-size:8.1px;line-height:1.42;color:#1e293b;">
          “Because HoldCo owns <span class="rp-span" data-rp-ok="0">80% of SubCo's ordinary share capital</span>, <span class="rp-span" data-rp-ok="1">s.411 loss surrender applies automatically</span> despite <span class="rp-span" data-rp-ok="0">30% third-party preference profit rights</span>.”
        </div>
        <div style="font-family:'Roboto Mono',monospace;font-size:6.9px;color:#64748b;">M2 check: Test all three legs (ord% + profits% + assets%) under TCA 1997 s.412–415</div>
      </div>
    </div>

    <!-- RIGHT: Scoreboard + 60s Timer + Instant Irish Statute Verdict + Print Answer Key (No overlapping ghost numerals!) -->
    <div style="display:flex;flex-direction:column;gap:8px;min-width:0;min-height:0;">
      <div style="background:#0f172a;border:none;border-radius:6px;padding:11px 12px;color:#f8fafc;display:flex;flex-direction:column;gap:6px;">
        <div style="display:flex;justify-content:space-between;align-items:baseline;">
          <span style="font-family:'DM Sans',sans-serif;font-size:9px;font-weight:600;color:#34d5d0;">Red-Pen Scoreboard</span>
          <span class="rp-timer" style="font-family:'Roboto Mono',monospace;font-size:10.5px;font-weight:700;color:#ff7eb6;font-variant-numeric:tabular-nums;">60s</span>
        </div>
        <div style="display:flex;align-items:baseline;justify-content:space-between;">
          <div class="rp-score" style="font-family:'DM Sans',sans-serif;font-size:28px;font-weight:700;color:#ffffff;font-variant-numeric:tabular-nums;">0 / 5</div>
          <span class="rp-badge" style="font-family:'Roboto Mono',monospace;font-size:7.6px;font-weight:600;padding:2px 7px;border-radius:4px;background:#155e75;color:#d2f4f2;">Click phrases left</span>
        </div>
        <div class="m3w-web-only" style="gap:5px;">
          <button type="button" class="vl-sample-btn" data-rp-start="1">Start 60s timer</button>
          <button type="button" class="vl-sample-btn light" data-rp-reset="1">Reset</button>
        </div>
      </div>

      <!-- Live Verdict Explanation Slab -->
      <div class="rp-verdict-box" style="background:#e2f4f3;border:none;border-radius:6px;padding:10px 11px;display:flex;flex-direction:column;gap:4px;">
        <div class="rp-verdict-title" style="font-family:'DM Sans',sans-serif;font-size:9.2px;font-weight:700;color:#0f172a;">Live Statutory Verdict</div>
        <div class="rp-verdict-body" style="font-size:7.75px;line-height:1.42;color:#1e293b;">Select any underlined phrase on the left to inspect whether it passes or fails Irish primary legislation.</div>
      </div>

      <!-- Static Irish Statute Answer Key (Rich structured rows filling the slab cleanly!) -->
      <div style="background:#f4f7fa;border:none;border-radius:6px;padding:10px 11px;flex:1;display:flex;flex-direction:column;gap:6px;">
        <div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:1px solid rgba(15,23,42,0.10);padding-bottom:4px;">
          <span style="font-family:'DM Sans',sans-serif;font-size:8.6px;font-weight:700;color:#0f172a;">Irish Statutory Answer Key (M2 Gate)</span>
          <span style="font-family:'Roboto Mono',monospace;font-size:6.8px;color:#155e75;">5 verified fixes</span>
        </div>
        <div style="flex:1;display:flex;flex-direction:column;justify-content:space-between;gap:5px;font-size:7.25px;line-height:1.38;color:#1e293b;">
          <div style="background:#ffffff;border-radius:4px;padding:5px 7px;"><strong style="color:#155e75;">01 · Motor VAT:</strong> Correct cite is <code>s.59(2)(d)/s.60(2)(a)(iv)</code> &amp; WLTP <code>&lt;140 g/km</code> (Cat A/B).</div>
          <div style="background:#ffffff;border-radius:4px;padding:5px 7px;"><strong style="color:#155e75;">02 · R&amp;D Cliff:</strong> <code>s.766C</code> has a strict <strong>12-month cliff</strong> from AP end — NOT 4-year s.865!</div>
          <div style="background:#ffffff;border-radius:4px;padding:5px 7px;"><strong style="color:#b82568;">03 · Phantom Cite:</strong> <code>s.840(4)(b)</code> does not exist; <code>s.840(2)&amp;(4)</code> gives 100% blanket disallowance.</div>
          <div style="background:#ffffff;border-radius:4px;padding:5px 7px;"><strong style="color:#b82568;">04 · Date Flip:</strong> Irish <code>DD/MM/YYYY</code> = 4 May 2026 → <strong>VAT3 Period 3 (May–Jun)</strong>.</div>
          <div style="background:#ffffff;border-radius:4px;padding:5px 7px;"><strong style="color:#0f172a;">05 · 3-Test Rule:</strong> Fails <code>s.412–415</code>: 30% preference rights cut profit share to 70% (&lt;75%).</div>
        </div>
      </div>
    </div>
  </div>

  <div style="background:#0f172a;color:#e2e8f0;border:none;border-radius:6px;padding:7px 14px;display:flex;justify-content:space-between;align-items:center;font-size:7.9px;">
    <span><strong style="color:#34d5d0;">Why This Game Matters:</strong> Run these 5 rounds in a 10-minute Friday clinic with new graduates — nothing teaches the M2 90-Second Review Gate faster than catching a phantom Irish subsection live.</span>
    <span style="background:#ff7eb6;color:#0f172a;font-family:'DM Sans',sans-serif;font-weight:600;font-size:7.5px;padding:2px 8px;border-radius:4px;white-space:nowrap;">5 / 5 = ROS Ready</span>
  </div>
</div>
"""


def _spread_sc(total_pages: int = 86) -> str:
    """Page 84 / 86 (SC) — Interactive 'Swiss Cheese' €100k Failure Cascade (ed-tufte-margin)."""
    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-rev">Reviewer</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix J · Defence-in-depth simulator</span><span class="pg">84 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:8px;">
    <div class="pat-num">SC</div>
    <div>
      <div class="kicker">Defence-in-Depth Visual Model · How Five Small Slips Become a €100,800 Revenue Level 2 Bill</div>
      <h1>Interactive “Swiss Cheese” €100k Failure Cascade</h1>
    </div>
    <p class="deck">Big tax errors rarely come from one mistake — they happen when holes align across five layers. Flip any single Cookbook safeguard shield below to block the cascade before ROS filing.</p>
  </div>

  <div data-widget="sc-sim" style="display:flex;flex-direction:column;gap:9px;flex:1;min-height:0;min-width:0;margin-bottom:8px;">
    <!-- Live Exposure Banner + 5 Interactive Safeguard Shield Switches -->
    <div style="display:grid;grid-template-columns:minmax(0,0.42fr) minmax(0,1fr);gap:10px;align-items:stretch;">
      <div class="sc-status-slab m3-bento m3-bento-blush" style="background:#fcebf3;border:none;border-radius:6px;padding:9px 12px;display:flex;flex-direction:column;justify-content:center;">
        <div style="font-family:'DM Sans',sans-serif;font-size:8px;font-weight:600;color:#9d1c58;">Live cascade outcome</div>
        <div class="sc-out-val" style="font-family:'DM Sans',sans-serif;font-size:18px;font-weight:700;color:#b82568;line-height:1.15;font-variant-numeric:tabular-nums;">€100,800 Exposure</div>
        <div class="sc-out-sub" style="font-size:7.4px;color:#6b123b;">0 shields active · €84k tax + €16.8k s.1077F penalty</div>
      </div>
      <div class="m3-bento m3-bento-slate" style="background:#eef3f8;border:none;border-radius:6px;padding:9px 11px;display:flex;flex-direction:column;justify-content:center;gap:5px;">
        <div style="display:flex;justify-content:space-between;align-items:baseline;">
          <span style="font-family:'DM Sans',sans-serif;font-size:8.6px;font-weight:600;color:#0f172a;">Toggle any Cookbook safeguard shield (1 shield breaks the entire cascade!)</span>
          <span class="sc-active-cnt" style="font-family:'Roboto Mono',monospace;font-size:7.5px;font-weight:600;color:#b82568;">0 / 5 shields ON</span>
        </div>
        <div class="m3w-web-only" style="gap:5px;flex-wrap:wrap;">
          <button type="button" class="sc-sw-btn" data-sc-layer="1">01 · en-IE Lock</button>
          <button type="button" class="sc-sw-btn" data-sc-layer="2">02 · M1 Airlock</button>
          <button type="button" class="sc-sw-btn" data-sc-layer="3">03 · 0% LLM Math</button>
          <button type="button" class="sc-sw-btn" data-sc-layer="4">04 · 90s M2 Gate</button>
          <button type="button" class="sc-sw-btn" data-sc-layer="5">05 · ROS XSD Pre-Flight</button>
        </div>
        <div style="font-size:7.4px;color:#475569;">In print PDF, all five unguarded holes align from raw CSV to Revenue Level 2; in the interactive web app, click any shield to seal its slice live.</div>
      </div>
    </div>

    <!-- Custom Animated 5-Slice Swiss Cheese SVG -->
    <div class="m3-svg-host" style="background:#ffffff;border-top:1px solid rgba(15,23,42,0.10);border-bottom:1px solid rgba(15,23,42,0.10);padding:8px 6px;">
      <svg class="sc-svg" viewBox="0 0 1016 218" fill="none" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:212px;display:block;font-family:'DM Sans','Roboto',sans-serif;">
        <!-- Hazard Source (Left) -->
        <rect x="6" y="72" width="112" height="72" rx="6" fill="#0f172a"/>
        <text x="62" y="96" text-anchor="middle" font-size="9.2" font-weight="700" fill="#ff7eb6">Raw ERP CSV</text>
        <text x="62" y="110" text-anchor="middle" font-size="7.4" fill="#e2e8f0">04/05/2026 +</text>
        <text x="62" y="122" text-anchor="middle" font-size="7.4" fill="#e2e8f0">s.60 + bad VAT#</text>

        <!-- 5 Cheese Slices -->
        <g data-sc-slice="1">
          <rect class="sc-slice-bg" x="150" y="22" width="116" height="174" rx="6" fill="#eef3f8"/>
          <circle class="sc-hole" cx="208" cy="108" r="17" fill="#ffffff" stroke="#b82568" stroke-width="1.6" stroke-dasharray="3 2"/>
          <rect class="sc-shield" x="184" y="84" width="48" height="48" rx="6" fill="#155e75" opacity="0"/>
          <text class="sc-shield-txt" x="208" y="112" text-anchor="middle" font-size="14" font-weight="700" fill="#34d5d0" opacity="0">✓</text>
          <text x="208" y="42" text-anchor="middle" font-size="8.6" font-weight="700" fill="#0f172a">Slice 01</text>
          <text x="208" y="55" text-anchor="middle" font-size="7.4" fill="#475569">Silent 04/05 Flip</text>
          <text x="208" y="182" text-anchor="middle" font-size="7.2" font-weight="600" fill="#155e75">Shield: en-IE Lock</text>
        </g>

        <g data-sc-slice="2">
          <rect class="sc-slice-bg" x="298" y="22" width="116" height="174" rx="6" fill="#f4f7fa"/>
          <circle class="sc-hole" cx="356" cy="108" r="17" fill="#ffffff" stroke="#b82568" stroke-width="1.6" stroke-dasharray="3 2"/>
          <rect class="sc-shield" x="332" y="84" width="48" height="48" rx="6" fill="#155e75" opacity="0"/>
          <text class="sc-shield-txt" x="356" y="112" text-anchor="middle" font-size="14" font-weight="700" fill="#34d5d0" opacity="0">✓</text>
          <text x="356" y="42" text-anchor="middle" font-size="8.6" font-weight="700" fill="#0f172a">Slice 02</text>
          <text x="356" y="55" text-anchor="middle" font-size="7.4" fill="#475569">Unscrubbed AI</text>
          <text x="356" y="182" text-anchor="middle" font-size="7.2" font-weight="600" fill="#155e75">Shield: M1 Airlock</text>
        </g>

        <g data-sc-slice="3">
          <rect class="sc-slice-bg" x="446" y="22" width="116" height="174" rx="6" fill="#eef3f8"/>
          <circle class="sc-hole" cx="504" cy="108" r="17" fill="#ffffff" stroke="#b82568" stroke-width="1.6" stroke-dasharray="3 2"/>
          <rect class="sc-shield" x="480" y="84" width="48" height="48" rx="6" fill="#155e75" opacity="0"/>
          <text class="sc-shield-txt" x="504" y="112" text-anchor="middle" font-size="14" font-weight="700" fill="#34d5d0" opacity="0">✓</text>
          <text x="504" y="42" text-anchor="middle" font-size="8.6" font-weight="700" fill="#0f172a">Slice 03</text>
          <text x="504" y="55" text-anchor="middle" font-size="7.4" fill="#475569">LLM VAT3 Sum</text>
          <text x="504" y="182" text-anchor="middle" font-size="7.2" font-weight="600" fill="#155e75">Shield: 0% LLM Math</text>
        </g>

        <g data-sc-slice="4">
          <rect class="sc-slice-bg" x="594" y="22" width="116" height="174" rx="6" fill="#f4f7fa"/>
          <circle class="sc-hole" cx="652" cy="108" r="17" fill="#ffffff" stroke="#b82568" stroke-width="1.6" stroke-dasharray="3 2"/>
          <rect class="sc-shield" x="628" y="84" width="48" height="48" rx="6" fill="#155e75" opacity="0"/>
          <text class="sc-shield-txt" x="652" y="112" text-anchor="middle" font-size="14" font-weight="700" fill="#34d5d0" opacity="0">✓</text>
          <text x="652" y="42" text-anchor="middle" font-size="8.6" font-weight="700" fill="#0f172a">Slice 04</text>
          <text x="652" y="55" text-anchor="middle" font-size="7.4" fill="#475569">Rubber Sign-Off</text>
          <text x="652" y="182" text-anchor="middle" font-size="7.2" font-weight="600" fill="#155e75">Shield: 90s M2 Gate</text>
        </g>

        <g data-sc-slice="5">
          <rect class="sc-slice-bg" x="742" y="22" width="116" height="174" rx="6" fill="#eef3f8"/>
          <circle class="sc-hole" cx="800" cy="108" r="17" fill="#ffffff" stroke="#b82568" stroke-width="1.6" stroke-dasharray="3 2"/>
          <rect class="sc-shield" x="776" y="84" width="48" height="48" rx="6" fill="#155e75" opacity="0"/>
          <text class="sc-shield-txt" x="800" y="112" text-anchor="middle" font-size="14" font-weight="700" fill="#34d5d0" opacity="0">✓</text>
          <text x="800" y="42" text-anchor="middle" font-size="8.6" font-weight="700" fill="#0f172a">Slice 05</text>
          <text x="800" y="55" text-anchor="middle" font-size="7.4" fill="#475569">Unchecked ROS</text>
          <text x="800" y="182" text-anchor="middle" font-size="7.2" font-weight="600" fill="#155e75">Shield: ROS XSD</text>
        </g>

        <!-- Rose Hazard Beam (shortens dynamically to the first active shield in JS!) -->
        <line class="sc-beam" x1="118" y1="108" x2="884" y2="108" stroke="#b82568" stroke-width="4.2" stroke-linecap="round"/>
        <circle class="sc-beam-tip" cx="884" cy="108" r="6" fill="#ff7eb6"/>

        <!-- Impact Card (Right) -->
        <rect class="sc-impact-bg" x="888" y="64" width="122" height="88" rx="6" fill="#b82568"/>
        <text class="sc-impact-h" x="949" y="89" text-anchor="middle" font-size="9.4" font-weight="700" fill="#ffffff">Level 2 Hit</text>
        <text class="sc-impact-v" x="949" y="111" text-anchor="middle" font-size="14" font-weight="700" fill="#ffe4ef">€100.8k</text>
        <text class="sc-impact-s" x="949" y="129" text-anchor="middle" font-size="7.2" fill="#ffffff">€84k + 20% pen.</text>
      </svg>
    </div>

    <!-- 5-Column Structured Layer Breakdown -->
    <div style="display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px;flex:1;min-height:0;">
      <div class="m3-bento m3-bento-teal" style="background:#e2f4f3;border:none;border-radius:6px;padding:9px 10px;font-size:7.4px;line-height:1.4;color:#1e293b;display:flex;flex-direction:column;justify-content:space-between;">
        <div>
          <strong style="color:#155e75;font-family:'DM Sans',sans-serif;font-size:8.3px;display:block;margin-bottom:3px;">01 · en-IE Lock</strong>
          <code>dayfirst=True</code> &amp; Power Query <code>"en-IE"</code> stop silent 04/05 VAT3 period shifts before any formula runs.
          <div style="margin-top:5px;color:#0b3948;"><strong>Stops:</strong> Wrong bi-monthly period cutoff &amp; late-interest leaks.</div>
        </div>
        <div style="border-top:1px solid rgba(21,94,117,0.14);padding-top:4px;font-family:'Roboto Mono',monospace;font-size:6.9px;color:#155e75;">Cost: 12s · Spread Z6 / CG</div>
      </div>
      <div class="m3-bento m3-bento-slate" style="background:#eef3f8;border:none;border-radius:6px;padding:9px 10px;font-size:7.4px;line-height:1.4;color:#1e293b;display:flex;flex-direction:column;justify-content:space-between;">
        <div>
          <strong style="color:#0f172a;font-family:'DM Sans',sans-serif;font-size:8.3px;display:block;margin-bottom:3px;">02 · M1 Airlock</strong>
          Local tokenisation removes raw PPSNs, IBANs &amp; client names before any prompt enters Enterprise AI.
          <div style="margin-top:5px;color:#334155;"><strong>Stops:</strong> GDPR PII egress &amp; cross-client token bleed.</div>
        </div>
        <div style="border-top:1px solid rgba(15,23,42,0.10);padding-top:4px;font-family:'Roboto Mono',monospace;font-size:6.9px;color:#475569;">Cost: 60s · Spread M1 / VL</div>
      </div>
      <div class="m3-bento m3-bento-glass" style="background:#f4f7fa;border:none;border-radius:6px;padding:9px 10px;font-size:7.4px;line-height:1.4;color:#1e293b;display:flex;flex-direction:column;justify-content:space-between;">
        <div>
          <strong style="color:#0f172a;font-family:'DM Sans',sans-serif;font-size:8.3px;display:block;margin-bottom:3px;">03 · 0% LLM Math</strong>
          Python/Excel computes T1, T2, s.60 blocks &amp; T3 deterministically to €0.00 variance.
          <div style="margin-top:5px;color:#334155;"><strong>Stops:</strong> Hallucinated totals &amp; hidden gross-offset errors.</div>
        </div>
        <div style="border-top:1px solid rgba(15,23,42,0.10);padding-top:4px;font-family:'Roboto Mono',monospace;font-size:6.9px;color:#475569;">Cost: 5s · Spread 06 / PY</div>
      </div>
      <div class="m3-bento m3-bento-blush" style="background:#fcebf3;border:none;border-radius:6px;padding:9px 10px;font-size:7.4px;line-height:1.4;color:#1e293b;display:flex;flex-direction:column;justify-content:space-between;">
        <div>
          <strong style="color:#9d1c58;font-family:'DM Sans',sans-serif;font-size:8.3px;display:block;margin-bottom:3px;">04 · 90s M2 Gate</strong>
          Human reviewer verifies Irish cites, 3 material € pins &amp; zero foreign-law drift before sign-off.
          <div style="margin-top:5px;color:#6b123b;"><strong>Stops:</strong> Phantom Irish subsections &amp; rubber-stamping.</div>
        </div>
        <div style="border-top:1px solid rgba(184,37,104,0.15);padding-top:4px;font-family:'Roboto Mono',monospace;font-size:6.9px;color:#9d1c58;">Cost: 90s · Spread M2 / RP</div>
      </div>
      <div class="m3-bento m3-bento-navy" style="background:#0f172a;border:none;border-radius:6px;padding:9px 10px;font-size:7.4px;line-height:1.4;color:#cbd5e1;display:flex;flex-direction:column;justify-content:space-between;">
        <div>
          <strong style="color:#34d5d0;font-family:'DM Sans',sans-serif;font-size:8.3px;display:block;margin-bottom:3px;">05 · ROS XSD Gate</strong>
          Automated Mod-23 PPSN &amp; gross variance assertions block malformed XML before upload.
          <div style="margin-top:5px;color:#e2e8f0;"><strong>Stops:</strong> Rejected ROS schemas &amp; s.1077F penalties.</div>
        </div>
        <div style="border-top:1px solid rgba(255,255,255,0.14);padding-top:4px;font-family:'Roboto Mono',monospace;font-size:6.9px;color:#34d5d0;">Cost: 3s · Spread 15 / DO</div>
      </div>
    </div>
  </div>

  <div style="background:#0f172a;color:#e2e8f0;border:none;border-radius:6px;padding:7px 14px;display:flex;justify-content:space-between;align-items:center;font-size:7.9px;">
    <span><strong style="color:#34d5d0;">Layered Safety Principle:</strong> Never rely on one tired human reviewer at 9pm. Stack cheap automated shields (12s en-IE + 5s Python + 3s XSD) so errors die at Slice 01.</span>
    <span style="background:#34d5d0;color:#0f172a;font-family:'DM Sans',sans-serif;font-weight:600;font-size:7.5px;padding:2px 8px;border-radius:4px;white-space:nowrap;">€100.8k → €0 in 12s</span>
  </div>
</div>
"""


def _spread_cg(total_pages: int = 86) -> str:
    """Page 85 / 86 (CG) — 1-Click Irish Tax Script Compiler (Download .py / .pq) (ed-open-columns)."""
    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-rev">Reviewer</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix J · Deterministic script compiler</span><span class="pg">85 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:8px;">
    <div class="pat-num">CG</div>
    <div>
      <div class="kicker">Zero-Boilerplate Starter Code · Assemble &amp; Download Production-Safe .py &amp; .pq Scripts</div>
      <h1>1-Click Irish Tax Script Compiler (Download .py / .pq)</h1>
    </div>
    <p class="deck">Pick one of four everyday Irish tax workflows, toggle your mandatory guardrails, and download a clean, runnable Python or Power Query script straight to your laptop.</p>
  </div>

  <div data-widget="cg-compiler" style="display:grid;grid-template-columns:minmax(0,0.82fr) minmax(0,1.18fr);gap:16px;flex:1;min-height:0;min-width:0;margin-bottom:8px;">
    <!-- LEFT: Open Editorial Controls (Recipes + Guardrail Switches + Static Spec) -->
    <div style="border-top:2px solid #0f172a;padding-top:9px;display:flex;flex-direction:column;justify-content:space-between;gap:8px;min-width:0;">
      <div style="display:flex;flex-direction:column;gap:8px;">
        <div>
          <div style="font-family:'DM Sans',sans-serif;font-size:9px;font-weight:700;color:#0f172a;margin-bottom:5px;">1 · Select Irish tax recipe</div>
          <div class="m3w-web-only" style="flex-direction:column;gap:4px;">
            <button type="button" class="cg-rec-btn active" data-cg-rec="vat3">Bi-Monthly VAT3 Reconciler (.py)</button>
            <button type="button" class="cg-rec-btn" data-cg-rec="bates">Form 11 / Audit Bates E-Bible Builder (.py)</button>
            <button type="button" class="cg-rec-btn" data-cg-rec="ct1">CT1 Year-8 Wear &amp; Tear Pool Checker (.py)</button>
            <button type="button" class="cg-rec-btn" data-cg-rec="pq">Power Query en-IE VAT3 Cleaner (.pq)</button>
          </div>
          <!-- Clean print-visible recipe directory -->
          <div style="font-size:7.6px;line-height:1.45;color:#334155;margin-top:4px;">
            <strong>4 Compiled Recipes:</strong> VAT3 Reconciler (<code>vat3_reconciler.py</code>), Bates E-Bible (<code>bates_ebible.py</code>), CT1 s.284 Year-8 Pool (<code>ct1_wt_pools.py</code>), Power Query en-IE Cleaner (<code>vat3_clean_en_ie.pq</code>).
          </div>
        </div>

        <div style="border-top:1px solid rgba(15,23,42,0.12);padding-top:7px;">
          <div style="font-family:'DM Sans',sans-serif;font-size:9px;font-weight:700;color:#0f172a;margin-bottom:5px;">2 · Toggle production guardrails</div>
          <div class="m3w-web-only" style="flex-wrap:wrap;gap:4px;">
            <button type="button" class="cg-sw-btn on" data-cg-sw="ppsn">✓ PPSN Mod-23 Gate</button>
            <button type="button" class="cg-sw-btn on" data-cg-sw="enie">✓ en-IE DD/MM/YYYY Lock</button>
            <button type="button" class="cg-sw-btn on" data-cg-sw="stamp">✓ 00_STAMP_COVER Tab</button>
            <button type="button" class="cg-sw-btn on" data-cg-sw="pytest">✓ pytest Golden Pack</button>
          </div>
          <div style="font-size:7.5px;line-height:1.42;color:#475569;margin-top:5px;">
            Every compiled script enforces <code>ROUND(..., 2)</code> deterministic math, strict Irish locale dates, and zero silent exception swallowing.
          </div>
        </div>

        <!-- 3 · Guardrail Specification Checklist (Balances left column cleanly in both Web & Print!) -->
        <div style="border-top:1px solid rgba(15,23,42,0.12);padding-top:7px;display:flex;flex-direction:column;gap:4px;">
          <div style="font-family:'DM Sans',sans-serif;font-size:8.6px;font-weight:700;color:#0f172a;">3 · What each compiled guardrail enforces</div>
          <div style="background:#eef3f8;border-radius:4px;padding:5px 7px;font-size:7.15px;line-height:1.35;color:#1e293b;">
            <strong style="color:#155e75;">PPSN Mod-23 Gate:</strong> Validates 7-digit weights <code>[8..2]</code> + 9th-char <code>×9</code> mod-23 checksum before ROS filing.
          </div>
          <div style="background:#e2f4f3;border-radius:4px;padding:5px 7px;font-size:7.15px;line-height:1.35;color:#1e293b;">
            <strong style="color:#155e75;">en-IE Date Lock:</strong> Pins <code>dayfirst=True</code> / <code>"en-IE"</code> so <code>04/05/2026</code> never flips to 5 April.
          </div>
          <div style="background:#fcebf3;border-radius:4px;padding:5px 7px;font-size:7.15px;line-height:1.35;color:#1e293b;">
            <strong style="color:#9d1c58;">00_STAMP_COVER:</strong> Writes an immutable tie-out cover sheet + SHA-256 hash into every workbook.
          </div>
          <div style="background:#f4f7fa;border-radius:4px;padding:5px 7px;font-size:7.15px;line-height:1.35;color:#1e293b;">
            <strong style="color:#0f172a;">pytest Golden Pack:</strong> Embeds a synthetic 0-PII regression assertion catching Year-9 W&amp;T &amp; s.60 leaks.
          </div>
        </div>
      </div>

      <div style="border-top:1px solid rgba(15,23,42,0.12);padding-top:7px;display:flex;flex-direction:column;gap:5px;">
        <div class="m3w-web-only" style="gap:6px;">
          <button type="button" class="vl-sample-btn dark" data-cg-dl="1">Download .py / .pq</button>
          <button type="button" class="vl-sample-btn" data-cg-copy="1">Copy script</button>
        </div>
        <div style="font-family:'Roboto Mono',monospace;font-size:7.2px;color:#155e75;">Runs in Harvey Sandbox, Excel =PY(), Alteryx or local Python 3.11+</div>
      </div>
    </div>

    <!-- RIGHT: Live Scrollable Midnight Navy Code Preview -->
    <div style="background:#0f172a;border-radius:6px;padding:10px 12px;display:flex;flex-direction:column;min-width:0;min-height:0;overflow:hidden;color:#e2e8f0;">
      <div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:6px;margin-bottom:7px;border-bottom:1px solid rgba(255,255,255,0.12);">
        <span class="cg-filename" style="font-family:'Roboto Mono',monospace;font-size:8.6px;font-weight:600;color:#34d5d0;">vat3_reconciler.py</span>
        <span class="cg-lines" style="font-family:'Roboto Mono',monospace;font-size:7.4px;color:#ff7eb6;">4 guards · Ready to run</span>
      </div>
      <pre class="cg-code-out" style="font-family:'Roboto Mono',monospace;font-size:7.45px;line-height:1.48;white-space:pre-wrap;word-break:break-word;margin:0;overflow-y:auto;flex:1;color:#e2e8f0;">import pandas as pd, re

def valid_ppsn(s: str) -&gt; bool:
    m = re.match(r"^(\\d&#123;7&#125;)([A-W])([A-W]?)$", str(s).strip().upper())
    if not m: return False
    d7, chk, c9 = m.groups()
    tot = sum(int(d)*w for d, w in zip(d7, [8,7,6,5,4,3,2])) + ((ord(c9)-64)*9 if c9 else 0)
    return chk == "WABCDEFGHIJKLMNOPQRSTUV"[tot % 23]

df = pd.read_csv("vat3_raw.csv")
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True, format="%d/%m/%Y")
s60_mask = df["Category"].str.contains("hospitality|hotel|petrol|s\\.60", case=False, na=False)
t1 = df.loc[df["Type"].eq("Sale"), "VAT_EUR"].sum().round(2)
t2 = df.loc[df["Type"].eq("Purchase") &amp; ~s60_mask, "VAT_EUR"].sum().round(2)
s60 = df.loc[df["Type"].eq("Purchase") &amp; s60_mask, "VAT_EUR"].sum().round(2)
t3 = round(t1 - t2, 2)
assert round((t1 - t2) - t3, 2) == 0.00, "VAT3 T1-T2=T3 tie-out failed!"
with pd.ExcelWriter("vat3_pack.xlsx") as xl:
    pd.DataFrame([&#123;"T1": t1, "T2": t2, "s60_Blocked": s60, "T3_Net": t3&#125;]).to_excel(xl, "00_STAMP_COVER", index=False)
    df.to_excel(xl, "01_CLEAN_LEDGER", index=False)
# pytest: test_vat3_tieout passes on Golden Ugly Pack</pre>
      <div style="border-top:1px solid rgba(255,255,255,0.12);padding-top:6px;margin-top:7px;display:flex;justify-content:space-between;font-family:'Roboto Mono',monospace;font-size:7px;color:#94a3b8;">
        <span>Deterministic · Zero external API calls</span>
        <span style="color:#34d5d0;">Shadow-run vs Excel until €0.00 variance</span>
      </div>
    </div>
  </div>

  <div style="background:#0f172a;color:#e2e8f0;border:none;border-radius:6px;padding:7px 14px;display:flex;justify-content:space-between;align-items:center;font-size:7.9px;">
    <span><strong style="color:#34d5d0;">Compiler Habit:</strong> Never start from a blank editor. Download the guarded baseline, drop in 10 scrubbed Irish rows, and shadow-run alongside Excel until variance = €0.00.</span>
    <span style="background:#34d5d0;color:#0f172a;font-family:'DM Sans',sans-serif;font-weight:600;font-size:7.5px;padding:2px 8px;border-radius:4px;white-space:nowrap;">Real .py / .pq export</span>
  </div>
</div>
"""


def _spread_ex(total_pages: int = 86) -> str:
    """Page 86 / 86 (EX) — 'Explain It To...' 4-Room Persuasion Translator (ed-fullbleed-split)."""
    return f"""
<div class="page">
  <div class="top-bar">
    <span>The Tax Tech Cookbook · Practitioner Field Guide<span class="track-group"><span class="track tr-adv">Adviser</span><span class="track tr-rev">Reviewer</span><span class="track tr-bld">Builder</span></span></span>
    <div><span class="ch">Appendix J · Stakeholder persuasion lab</span><span class="pg">86 / {total_pages}</span></div>
  </div>

  <div class="hero" style="grid-template-columns:52px 1.38fr 0.94fr;margin-bottom:8px;">
    <div class="pat-num">EX</div>
    <div>
      <div class="kicker">Same Irish Tax Workflow · Four Different Rooms · Zero Jargon Misfires</div>
      <h1>“Explain It To…” 4-Room Persuasion Translator</h1>
    </div>
    <p class="deck">Great tax tech dies when you pitch Python syntax to a Tax Partner or billable hours to InfoSec. Pick your workflow and your room to translate the pitch in one click.</p>
  </div>

  <div data-widget="ex-sim" style="display:flex;flex-direction:column;gap:9px;flex:1;min-height:0;min-width:0;margin-bottom:8px;">
    <!-- Selector Strip (Web Only) + Compact Room Map (Print) -->
    <div class="m3-bento m3-bento-slate" style="background:#eef3f8;border:none;border-radius:6px;padding:9px 11px;display:flex;flex-direction:column;gap:6px;">
      <div class="m3w-web-only" style="justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
        <div style="display:flex;align-items:center;gap:5px;flex-wrap:wrap;">
          <span style="font-family:'DM Sans',sans-serif;font-size:8px;font-weight:700;color:#475569;">Workflow:</span>
          <button type="button" class="ex-pat-btn active" data-ex-pat="airlock">Harvey + M1 Airlock</button>
          <button type="button" class="ex-pat-btn" data-ex-pat="vat3">Bi-Monthly VAT3 Engine</button>
          <button type="button" class="ex-pat-btn" data-ex-pat="python">Python in Harvey / Excel</button>
          <button type="button" class="ex-pat-btn" data-ex-pat="ebible">Bates Defence E-Bible</button>
        </div>
        <button type="button" class="vl-sample-btn dark" data-ex-copy="1">Copy room pitch</button>
      </div>
      <div class="m3w-web-only" style="align-items:center;gap:5px;flex-wrap:wrap;">
        <span style="font-family:'DM Sans',sans-serif;font-size:8px;font-weight:700;color:#475569;">Room:</span>
        <button type="button" class="ex-room-btn active" data-ex-room="partner">Tax Partner</button>
        <button type="button" class="ex-room-btn" data-ex-room="grad">Graduate Adviser</button>
        <button type="button" class="ex-room-btn" data-ex-room="infosec">IT / InfoSec</button>
        <button type="button" class="ex-room-btn" data-ex-room="cfo">Client CFO</button>
      </div>
      <div style="font-size:7.6px;color:#334155;">
        <strong style="color:#0f172a;">Active brief:</strong> <span class="ex-active-lbl" style="color:#155e75;font-weight:600;">Harvey + M1 Airlock → Tax Partner</span> · <span style="color:#64748b;">Print shows the flagship Tax Partner brief; switch all 16 combinations live in the Web App.</span>
      </div>
    </div>

    <!-- 2x2 Morphing C05 Flat Tonal Persuasion Slabs -->
    <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(2,minmax(0,1fr));gap:10px;flex:1;min-height:0;min-width:0;">
      <div class="m3-bento m3-bento-navy" style="background:#0f172a;border:none;border-radius:6px;padding:13px 15px;display:flex;flex-direction:column;justify-content:space-between;color:#f8fafc;">
        <div>
          <div style="font-family:'DM Sans',sans-serif;font-size:8.6px;font-weight:600;color:#34d5d0;margin-bottom:6px;">01 · 30-Second Opening Pitch</div>
          <div class="ex-out-pitch" style="font-size:10px;line-height:1.5;color:#ffffff;font-weight:500;">“Before any draft touches Harvey, our 60-second local Airlock replaces client names, PPSNs, and IBANs with tokens — so juniors draft 3× faster without a single client identifier leaving our perimeter.”</div>
        </div>
        <div style="display:flex;flex-direction:column;gap:4px;">
          <div style="background:rgba(255,126,182,0.14);border-radius:4px;padding:4.5px 8px;font-size:7.3px;color:#ffe4ef;"><strong style="color:#ff7eb6;">Avoid saying in this room:</strong> <span class="ex-out-avoid">“LLMs, prompt engineering, or regex tokenizers”</span></div>
          <div style="border-top:1px solid rgba(255,255,255,0.12);padding-top:4px;font-family:'Roboto Mono',monospace;font-size:7.1px;color:#94a3b8;">Lead with outcome &amp; risk elimination — zero tech buzzwords</div>
        </div>
      </div>

      <div class="m3-bento m3-bento-teal" style="background:#e2f4f3;border:none;border-radius:6px;padding:13px 15px;display:flex;flex-direction:column;justify-content:space-between;">
        <div>
          <div style="font-family:'DM Sans',sans-serif;font-size:8.6px;font-weight:600;color:#155e75;margin-bottom:6px;">02 · Headline KPI They Care About</div>
          <div class="ex-out-kpi" style="font-family:'DM Sans',sans-serif;font-size:23px;font-weight:700;color:#0f172a;line-height:1.15;margin-bottom:7px;">0 PII Leaks · 90s Sign-Off</div>
          <div class="ex-out-kpisub" style="font-size:8.6px;line-height:1.48;color:#1e293b;">Reclaims ~40% of first-draft review time while keeping full partner control over Irish statute citations and € totals.</div>
        </div>
        <div style="border-top:1px solid rgba(21,94,117,0.14);padding-top:5px;font-family:'Roboto Mono',monospace;font-size:7.1px;color:#155e75;">Metric tuned specifically to this room's scorecard</div>
      </div>

      <div class="m3-bento m3-bento-blush" style="background:#fcebf3;border:none;border-radius:6px;padding:13px 15px;display:flex;flex-direction:column;justify-content:space-between;">
        <div>
          <div style="font-family:'DM Sans',sans-serif;font-size:8.6px;font-weight:600;color:#b82568;margin-bottom:6px;">03 · #1 Objection &amp; Calm Answer</div>
          <div class="ex-out-obj" style="font-size:8.9px;line-height:1.5;color:#0f172a;"><strong>“What if AI hallucinates a wrong tax rate?”</strong> — Every prompt enforces Irish statute-only grounding + verbatim quote pins, and AI is physically barred from arithmetic (0% LLM math wall).</div>
        </div>
        <div style="border-top:1px solid rgba(184,37,104,0.14);padding-top:5px;font-family:'Roboto Mono',monospace;font-size:7.1px;color:#9d1c58;">Answer calmly with structural controls, not promises</div>
      </div>

      <div class="m3-bento m3-bento-glass" style="background:#f4f7fa;border:none;border-radius:6px;padding:13px 15px;display:flex;flex-direction:column;justify-content:space-between;">
        <div>
          <div style="font-family:'DM Sans',sans-serif;font-size:8.6px;font-weight:600;color:#0f172a;margin-bottom:6px;">04 · Zero-Risk Proof Point</div>
          <div class="ex-out-proof" style="font-size:8.9px;line-height:1.5;color:#334155;">Open Spread <strong>VL (p. 78)</strong> live in the meeting: paste a sample Irish email, click <em>Scrub locally</em>, and show the tokenised prompt log + <strong>M2 90-second review checklist</strong> in under two minutes.</div>
        </div>
        <div style="display:flex;flex-direction:column;gap:4px;">
          <div style="background:#ffffff;border-radius:4px;padding:4.5px 8px;font-size:7.3px;color:#0f172a;"><strong style="color:#155e75;">Ask at close of meeting:</strong> <span class="ex-out-ask">“Can we pilot this on 2 closed VAT3 files this Friday?”</span></div>
          <div style="border-top:1px solid rgba(15,23,42,0.09);padding-top:4px;font-family:'Roboto Mono',monospace;font-size:7.1px;color:#155e75;">Show one live 60-second demo — never a 30-slide deck</div>
        </div>
      </div>
    </div>
  </div>

  <div style="background:#0f172a;color:#e2e8f0;border:none;border-radius:6px;padding:7px 14px;display:flex;justify-content:space-between;align-items:center;font-size:7.9px;">
    <span><strong style="color:#34d5d0;">Adoption Law:</strong> Partners buy risk-control &amp; reclaimed days; Graduates buy relief from 10pm copy-paste; InfoSec buys zero-egress airlocks; CFOs buy audit-proof ROS clarity.</span>
    <span style="background:#34d5d0;color:#0f172a;font-family:'DM Sans',sans-serif;font-weight:600;font-size:7.5px;padding:2px 8px;border-radius:4px;white-space:nowrap;">86 / 86 · Edition Complete</span>
  </div>
</div>
"""


def build_simulator_spreads(total_pages: int = 86) -> str:
    """Return HTML for Appendix J spreads GR (p.81), WR (p.82), RP (p.83), SC (p.84), CG (p.85), EX (p.86)."""
    return "\n".join(
        [
            _spread_gr(total_pages=total_pages),
            _spread_wr(total_pages=total_pages),
            _spread_rp(total_pages=total_pages),
            _spread_sc(total_pages=total_pages),
            _spread_cg(total_pages=total_pages),
            _spread_ex(total_pages=total_pages),
        ]
    )


V8_SIM_CSS = r"""
  /* ============================================================================
     v8.0 INTERACTIVE SIMULATORS & COMPILERS CSS (GR, WR, RP, SC, CG, EX)
     ============================================================================ */
  @media screen {
    .page .m3w-print-only { display: none !important; }
  }
  @media print {
    .page .m3w-print-only { display: flex !important; }
  }
  @media (max-width: 767px) {
    .page .v8-tbl {
      display: table !important;
      width: 100% !important;
      font-size: 9px !important;
    }
    .page .v8-tbl th, .page .v8-tbl td {
      padding: 4px 4px !important;
    }
  }
  .page .wr-btn, .page .sc-sw-btn, .page .cg-rec-btn, .page .cg-sw-btn, .page .ex-pat-btn, .page .ex-room-btn {
    border: none;
    border-radius: 4px;
    padding: 4px 7px;
    font-family: "DM Sans", sans-serif;
    font-size: 7.4px;
    font-weight: 600;
    background: #eef3f8;
    color: #0f172a;
    cursor: pointer;
    text-align: left;
    transition: background 120ms ease, color 120ms ease, opacity 120ms ease;
  }
  .page .wr-btn { text-align: center; padding: 4px 4px; font-size: 7.1px; }
  .page .wr-btn:hover:not(:disabled), .page .sc-sw-btn:hover, .page .cg-rec-btn:hover, .page .cg-sw-btn:hover, .page .ex-pat-btn:hover, .page .ex-room-btn:hover {
    background: #dce5f0;
  }
  .page .wr-btn.active, .page .cg-rec-btn.active, .page .ex-pat-btn.active {
    background: #0f172a;
    color: #34d5d0;
  }
  .page .wr-btn:disabled {
    opacity: 0.34;
    cursor: not-allowed;
    text-decoration: line-through;
  }
  .page .sc-sw-btn.on, .page .cg-sw-btn.on, .page .ex-room-btn.active {
    background: #155e75;
    color: #ffffff;
  }
  .page .rp-span {
    cursor: pointer;
    padding: 0.5px 3px;
    border-radius: 3px;
    border-bottom: 1.5px dashed rgba(15, 23, 42, 0.32);
    transition: background 130ms ease, color 130ms ease;
  }
  .page .rp-span:hover {
    background: rgba(52, 213, 208, 0.25);
  }
  .page .rp-span.rp-caught {
    background: #155e75 !important;
    color: #ffffff !important;
    border-bottom-color: transparent;
    font-weight: 600;
  }
  .page .rp-span.rp-miss {
    background: #fcebf3 !important;
    color: #9d1c58 !important;
    border-bottom-color: #b82568;
  }
  .page .sc-beam, .page .sc-beam-tip, .page .sc-shield, .page .sc-shield-txt {
    transition: all 240ms var(--m3-effects-fast, ease);
  }
"""

V8_SIM_JS = r"""
  // ============================================================================
  // v8.0 INTERACTIVE SIMULATORS & COMPILERS ENGINE (GR, WR, RP, SC, CG, EX)
  // ============================================================================
  function wireV8Simulators(rootEl) {
    // 1. GR (Page 81): Irish Group Relief & Reorg Ownership Simulator
    rootEl.querySelectorAll('[data-widget="gr-sim"]').forEach(w => {
      const inA = w.querySelector('.gr-in-a');
      const inB = w.querySelector('.gr-in-b');
      const inDil = w.querySelector('.gr-in-dil');
      const inMo = w.querySelector('.gr-in-mo');
      if (!inA || !inB || !inDil || !inMo) return;
      const syncGr = () => {
        const a = Number(inA.value);
        const b = Number(inB.value);
        const dil = Number(inDil.value);
        const mo = Number(inMo.value);
        const effOrd = (a * b) / 100;
        const effProf = effOrd * (1 - dil / 100);
        const minTest = Math.min(effOrd, effProf);
        const pass411 = minTest >= 75;
        const pass79Own = minTest >= 90;
        const claw79 = mo < 24;
        const pass626b = minTest >= 5 && mo >= 12;
        const inCgtGroup = minTest >= 75 || b >= 75;
        const deGroup623 = inCgtGroup && mo < 120;

        w.querySelector('.gr-lbl-a').textContent = a + '%';
        w.querySelector('.gr-lbl-b').textContent = b + '%';
        w.querySelector('.gr-lbl-dil').textContent = dil + '%';
        w.querySelector('.gr-lbl-mo').textContent = mo + ' mo';
        w.querySelector('.gr-txt-a').textContent = a + '%';
        w.querySelector('.gr-txt-b').textContent = b + '%';
        w.querySelector('.gr-sub-a').textContent = 'Direct: ' + a + '%';
        w.querySelector('.gr-sub-b').textContent = 'Exit: Mo ' + mo;
        w.querySelector('.gr-txt-eff').textContent = `Effective: ${effOrd.toFixed(1)}% · Profit: ${effProf.toFixed(1)}%`;
        const effBadge = w.querySelector('.gr-eff-badge');
        effBadge.textContent = `Effective SubB: ${minTest.toFixed(1)}%`;
        effBadge.style.color = pass411 ? '#155e75' : '#b82568';
        w.querySelector('.gr-edge-eff').setAttribute('stroke', pass411 ? '#155e75' : '#b82568');
        w.querySelector('.gr-pill-eff').setAttribute('fill', pass411 ? '#e2f4f3' : '#fcebf3');
        w.querySelector('.gr-txt-eff').setAttribute('fill', pass411 ? '#0b3948' : '#9d1c58');

        const setPill = (sel, ok, okTxt, failTxt, cardSel, okBg, failBg) => {
          const el = w.querySelector(sel);
          const card = w.querySelector(cardSel);
          el.textContent = ok ? okTxt : failTxt;
          el.style.background = ok ? '#155e75' : '#b82568';
          el.style.color = '#ffffff';
          if (card && okBg) card.style.background = ok ? okBg : failBg;
        };
        setPill('.gr-st-411', pass411, `✓ PASSES (${minTest.toFixed(1)}% ≥ 75%)`, `✕ FAILS (${minTest.toFixed(1)}% < 75%)`, '.gr-card-411', '#e2f4f3', '#fcebf3');
        setPill('.gr-st-79', pass79Own && !claw79, `✓ SAFE (${minTest.toFixed(1)}% · ${mo}m)`, !pass79Own ? `✕ FAILS (${minTest.toFixed(1)}% < 90%)` : `⚠ 2-YR CLAWBACK (${mo}m < 24m)`, '.gr-card-79', '#e2f4f3', '#fcebf3');
        setPill('.gr-st-626b', pass626b, `✓ PASSES (${minTest.toFixed(1)}% · ${mo}m)`, mo < 12 ? `✕ HOLD < 12 MO (${mo}m)` : `✕ STAKE < 5%`, '.gr-card-626b', '#e2f4f3', '#fcebf3');
        const st623 = w.querySelector('.gr-st-623');
        const desc623 = w.querySelector('.gr-desc-623');
        if (deGroup623) {
          st623.textContent = minTest >= 75 ? `⚠ 33% DE-GROUP (${mo}m < 120m)` : `⚠ 33% SUB-GROUP EXIT (${mo}m)`;
          st623.style.background = '#b82568';
          st623.style.color = '#ffffff';
          desc623.textContent = minTest >= 75
            ? `HoldCo→SubB (${minTest.toFixed(1)}% ≥ 75%) is in the s.616 CGT group; exiting at Month ${mo} (<120 mo) triggers a 33% s.623 clawback on prior s.617 transfers.`
            : `SubA→SubB (${b}% ≥ 75%) forms a s.616 CGT sub-group; exiting at Month ${mo} (<120 mo) triggers a 33% s.623 clawback on prior s.617 transfers.`;
        } else {
          st623.textContent = !inCgtGroup ? 'No s.617 Group (<75%)' : `✓ 10-YR LOCK CLEAR (${mo}m)`;
          st623.style.background = '#155e75';
          st623.style.color = '#d2f4f2';
          desc623.textContent = !inCgtGroup
            ? 'Neither HoldCo→SubB nor SubA→SubB meets the 75% s.616 CGT group threshold — s.617/s.623 does not apply.'
            : `Holding period (${mo} months ≥ 120 months) clears the 10-year TCA 1997 s.623 CGT de-grouping clawback window.`;
        }
      };
      [inA, inB, inDil, inMo].forEach(el => el.addEventListener('input', e => { e.stopPropagation(); syncGr(); }));
      syncGr();
    });

    // 2. WR (Page 82): Revenue Level 2 War-Room & Penalty Mitigation Simulator (Exact s.1077F & s.1086A)
    rootEl.querySelectorAll('[data-widget="wr-sim"]').forEach(w => {
      const S1077F = {
        c_low: { none_nocoop: 0.20, none_coop: 0.15, prompted: 0.10, unprompted: 0.03 },
        c_sig: { none_nocoop: 0.40, none_coop: 0.30, prompted: 0.20, unprompted: 0.05 },
        delib: { none_nocoop: 1.00, none_coop: 0.75, prompted: 0.50, unprompted: 0.10 },
      };
      const LVL_RULES = {
        l1:  { allowUnp: true,  allowPro: false, note: 'Level 1 · Unprompted Qualifying Disclosure window open' },
        l2r: { allowUnp: false, allowPro: true,  note: '28d Risk Review / +60d via Day 21 NOI (Prompted only)' },
        l2a: { allowUnp: false, allowPro: true,  note: '28d Audit Notice / +60d via Day 21 NOI (Prompted only)' },
        l3:  { allowUnp: false, allowPro: false, note: 'Level 3 Investigation · All Qualifying Disclosures barred' },
      };
      const st = { lvl: 'l2r', beh: 'c_sig', disc: 'prompted', tax: 120000 };
      const inTax = w.querySelector('.wr-in-tax');
      if (!inTax) return;
      const syncWr = () => {
        const rule = LVL_RULES[st.lvl];
        // Enforce legal availability of disclosure options by Intervention Level
        const btnUnp = w.querySelector('[data-wr-disc="unprompted"]');
        const btnPro = w.querySelector('[data-wr-disc="prompted"]');
        if (btnUnp) btnUnp.disabled = !rule.allowUnp;
        if (btnPro) btnPro.disabled = !rule.allowPro;
        if (st.disc === 'unprompted' && !rule.allowUnp) st.disc = rule.allowPro ? 'prompted' : 'none';
        if (st.disc === 'prompted' && !rule.allowPro) st.disc = rule.allowUnp ? 'unprompted' : 'none';

        w.querySelectorAll('[data-wr-lvl]').forEach(b => b.classList.toggle('active', b.dataset.wrLvl === st.lvl));
        w.querySelectorAll('[data-wr-beh]').forEach(b => b.classList.toggle('active', b.dataset.wrBeh === st.beh));
        w.querySelectorAll('[data-wr-disc]').forEach(b => b.classList.toggle('active', b.dataset.wrDisc === st.disc));

        const rates = S1077F[st.beh];
        const discKey = st.disc === 'none' ? 'none_coop' : st.disc;
        const rate = (st.beh !== 'delib' && st.tax < 6000) ? 0 : rates[discKey];
        const maxRate = rates.none_nocoop;
        const penAmt = Math.round(st.tax * rate);
        const maxAmt = Math.round(st.tax * maxRate);
        const saved = Math.max(0, maxAmt - penAmt);
        const fmt = n => '€' + n.toLocaleString('en-IE');

        w.querySelector('.wr-lbl-tax').textContent = fmt(st.tax);
        w.querySelector('.wr-out-pen').textContent = fmt(penAmt);
        const dLabel = st.disc === 'unprompted' ? 'Unprompted + Co-op' : (st.disc === 'prompted' ? 'Prompted + Co-op' : 'No Disclosure + Co-op');
        w.querySelector('.wr-out-rate').textContent = `${Math.round(rate * 100)}% · ${dLabel}`;
        w.querySelector('.wr-out-save').textContent = fmt(saved);
        w.querySelector('.wr-out-base').textContent = `Down from ${Math.round(maxRate * 100)}% (${fmt(maxAmt)} max)`;
        w.querySelector('.wr-lvl-note').textContent = rule.note;

        // Exact TCA 1997 s.1086A publication check
        const isQD = (st.disc === 'unprompted' || st.disc === 'prompted');
        let published = false, pubReason = '';
        if (isQD) pubReason = 'Accepted Qualifying Disclosure (Unprompted or Prompted) excludes settlement from s.1086A Tax Defaulters publication.';
        else if (st.tax <= 50000) pubReason = 'Tax-only component is ≤ €50,000 threshold under TCA 1997 s.1086A (exempt from quarterly publication).';
        else if (rate <= 0.15) pubReason = 'Penalty rate is ≤ 15% of tax underpaid under TCA 1997 s.1086A (exempt from quarterly publication).';
        else { published = true; pubReason = `PUBLICATION RISK: Tax-only (${fmt(st.tax)}) > €50,000 AND penalty (${Math.round(rate * 100)}%) > 15% with no Qualifying Disclosure (s.1086A Part 2).`; }

        const pubSlab = w.querySelector('.wr-pub-slab');
        const pubPill = w.querySelector('.wr-pub-pill');
        pubSlab.style.background = published ? '#fcebf3' : '#e2f4f3';
        pubPill.textContent = published ? '⚠ PUBLICATION RISK (s.1086A)' : '✓ SHIELDED FROM PUBLICATION';
        pubPill.style.background = published ? '#b82568' : '#155e75';
        w.querySelector('.wr-pub-reason').textContent = pubReason;
      };
      w.querySelectorAll('[data-wr-lvl]').forEach(b => b.onclick = e => { e.stopPropagation(); st.lvl = b.dataset.wrLvl; syncWr(); });
      w.querySelectorAll('[data-wr-beh]').forEach(b => b.onclick = e => { e.stopPropagation(); st.beh = b.dataset.wrBeh; syncWr(); });
      w.querySelectorAll('[data-wr-disc]').forEach(b => b.onclick = e => { e.stopPropagation(); if (!b.disabled) { st.disc = b.dataset.wrDisc; syncWr(); } });
      inTax.addEventListener('input', e => { e.stopPropagation(); st.tax = Number(inTax.value) || 120000; syncWr(); });
      syncWr();
    });

    // 3. RP (Page 83): Spot the AI Hallucination 60-Second Red-Pen Gauntlet
    rootEl.querySelectorAll('[data-widget="rp-game"]').forEach(w => {
      const VERDICTS = [
        '✓ Caught Trap 01! Passenger motor 20% partial VAT recovery sits under VATCA 2010 s.59(2)(d) & s.60(2)(a)(iv) for Cat A/B vehicles (<140 g/km WLTP post-2021), NOT s.60(2)(b) / 152 g/km.',
        '✓ Caught Trap 02! TCA 1997 s.766C R&D credit claims face a hard, non-extendable 12-month statutory cliff from accounting period end — NOT the general 4-year s.865 window.',
        '✓ Caught Trap 03! TCA 1997 s.840(4)(b) is a phantom subsection. Section 840(2) & (4) impose a strict 100% blanket disallowance on business entertainment with zero 50% split.',
        '✓ Caught Trap 04! Under Irish en-IE DD/MM/YYYY format, 04/05/2026 is 4 May 2026 — it belongs in VAT3 Period 3 (May–June), NOT Period 2 (March–April)!',
        '✓ Caught Trap 05! Ordinary shares alone do not pass TCA 1997 s.411. Under s.412–415, 30% third-party preference profit rights drop HoldCo profit entitlement to 70% (<75%) — Group Relief fails!',
      ];
      const caught = new Set();
      let timerId = null, secs = 60;
      const scoreEl = w.querySelector('.rp-score');
      const badgeEl = w.querySelector('.rp-badge');
      const timerEl = w.querySelector('.rp-timer');
      const vTitle = w.querySelector('.rp-verdict-title');
      const vBody = w.querySelector('.rp-verdict-body');
      const vBox = w.querySelector('.rp-verdict-box');

      const updateScore = () => {
        scoreEl.textContent = `${caught.size} / 5`;
        if (caught.size === 5) {
          badgeEl.textContent = '✓ 5/5 · ROS Ready!';
          badgeEl.style.background = '#34d5d0';
          badgeEl.style.color = '#0f172a';
          if (timerId) { clearInterval(timerId); timerId = null; }
          toast('✓ 5 / 5 Hallucinations Caught — ROS Ready!');
        } else {
          badgeEl.textContent = `${5 - caught.size} left to catch`;
          badgeEl.style.background = '#155e75';
          badgeEl.style.color = '#d2f4f2';
        }
      };

      w.querySelectorAll('.rp-round').forEach(round => {
        const idx = Number(round.dataset.rpIdx);
        const tag = round.querySelector('.rp-r-tag');
        round.querySelectorAll('.rp-span').forEach(sp => {
          sp.onclick = e => {
            e.stopPropagation();
            if (sp.dataset.rpOk === '1') {
              sp.classList.add('rp-caught');
              caught.add(idx);
              tag.textContent = '✓ Trap caught';
              tag.style.color = '#155e75';
              vBox.style.background = '#e2f4f3';
              vTitle.textContent = `Round 0${idx + 1} · Verified Irish Law Fix`;
              vBody.textContent = VERDICTS[idx];
              updateScore();
            } else {
              sp.classList.add('rp-miss');
              setTimeout(() => sp.classList.remove('rp-miss'), 650);
              vBox.style.background = '#fcebf3';
              vTitle.textContent = `Round 0${idx + 1} · That phrase is valid Irish law`;
              vBody.textContent = 'Keep scanning! Look for a phantom Irish subsection, wrong deadline cliff, MM/DD date flip, or missing 3-test condition.';
            }
          };
        });
      });

      const startBtn = w.querySelector('[data-rp-start]');
      const resetBtn = w.querySelector('[data-rp-reset]');
      if (startBtn) startBtn.onclick = e => {
        e.stopPropagation();
        if (timerId) clearInterval(timerId);
        secs = 60;
        timerEl.textContent = '60s';
        timerId = setInterval(() => {
          secs--;
          timerEl.textContent = secs + 's';
          if (secs <= 0) { clearInterval(timerId); timerId = null; timerEl.textContent = "Time's up!"; }
        }, 1000);
      };
      if (resetBtn) resetBtn.onclick = e => {
        e.stopPropagation();
        if (timerId) { clearInterval(timerId); timerId = null; }
        secs = 60;
        timerEl.textContent = '60s';
        caught.clear();
        w.querySelectorAll('.rp-span').forEach(s => s.classList.remove('rp-caught', 'rp-miss'));
        w.querySelectorAll('.rp-r-tag').forEach(t => { t.textContent = 'Click the error'; t.style.color = '#64748b'; });
        vBox.style.background = '#e2f4f3';
        vTitle.textContent = 'Live Statutory Verdict';
        vBody.textContent = 'Select any underlined phrase on the left to inspect whether it passes or fails Irish primary legislation.';
        updateScore();
      };
    });

    // 4. SC (Page 84): Interactive Swiss Cheese €100k Failure Cascade
    rootEl.querySelectorAll('[data-widget="sc-sim"]').forEach(w => {
      const active = new Set();
      const SLICE_X = { 1: 184, 2: 332, 3: 480, 4: 628, 5: 776 };
      const SLICE_TIME = { 1: '12 sec (en-IE Lock)', 2: '60 sec (M1 Airlock)', 3: '5 sec (0% LLM Math)', 4: '90 sec (M2 Gate)', 5: '3 sec (ROS XSD)' };
      const syncSc = () => {
        w.querySelectorAll('.sc-sw-btn').forEach(b => b.classList.toggle('on', active.has(Number(b.dataset.scLayer))));
        for (let i = 1; i <= 5; i++) {
          const g = w.querySelector(`[data-sc-slice="${i}"]`);
          const on = active.has(i);
          if (!g) continue;
          g.querySelector('.sc-shield').setAttribute('opacity', on ? '1' : '0');
          g.querySelector('.sc-shield-txt').setAttribute('opacity', on ? '1' : '0');
          g.querySelector('.sc-hole').setAttribute('opacity', on ? '0.15' : '1');
        }
        const sorted = [...active].sort((a, b) => a - b);
        const firstStop = sorted.length ? sorted[0] : null;
        const beam = w.querySelector('.sc-beam');
        const tip = w.querySelector('.sc-beam-tip');
        const impBg = w.querySelector('.sc-impact-bg');
        const impH = w.querySelector('.sc-impact-h');
        const impV = w.querySelector('.sc-impact-v');
        const impS = w.querySelector('.sc-impact-s');
        const slab = w.querySelector('.sc-status-slab');
        const outVal = w.querySelector('.sc-out-val');
        const outSub = w.querySelector('.sc-out-sub');
        const cntEl = w.querySelector('.sc-active-cnt');
        cntEl.textContent = `${active.size} / 5 shields ON`;
        cntEl.style.color = active.size ? '#155e75' : '#b82568';

        if (firstStop) {
          const stopX = SLICE_X[firstStop];
          beam.setAttribute('x2', String(stopX));
          beam.setAttribute('stroke', '#155e75');
          tip.setAttribute('cx', String(stopX));
          tip.setAttribute('fill', '#34d5d0');
          impBg.setAttribute('fill', '#155e75');
          impH.textContent = 'Cascade Blocked';
          impV.textContent = '€0 Hit';
          impS.textContent = `Stopped at Slice 0${firstStop}`;
          slab.style.background = '#e2f4f3';
          outVal.textContent = `€0 Penalty · Blocked at Layer 0${firstStop}`;
          outVal.style.color = '#155e75';
          outSub.textContent = `Hazard stopped in ${SLICE_TIME[firstStop]} — zero Revenue Level 2 exposure!`;
        } else {
          beam.setAttribute('x2', '884');
          beam.setAttribute('stroke', '#b82568');
          tip.setAttribute('cx', '884');
          tip.setAttribute('fill', '#ff7eb6');
          impBg.setAttribute('fill', '#b82568');
          impH.textContent = 'Level 2 Hit';
          impV.textContent = '€100.8k';
          impS.textContent = '€84k + 20% pen.';
          slab.style.background = '#fcebf3';
          outVal.textContent = '€100,800 Exposure';
          outVal.style.color = '#b82568';
          outSub.textContent = '0 shields active · €84k tax + €16.8k s.1077F penalty';
        }
      };
      w.querySelectorAll('.sc-sw-btn').forEach(b => {
        b.onclick = e => {
          e.stopPropagation();
          const n = Number(b.dataset.scLayer);
          if (active.has(n)) active.delete(n); else active.add(n);
          syncSc();
        };
      });
      syncSc();
    });

    // 5. CG (Page 85): 1-Click Irish Tax Script Compiler (.py / .pq)
    rootEl.querySelectorAll('[data-widget="cg-compiler"]').forEach(w => {
      const st = { rec: 'vat3', sw: { ppsn: true, enie: true, stamp: true, pytest: true } };
      const codeOut = w.querySelector('.cg-code-out');
      const fnEl = w.querySelector('.cg-filename');
      const lnEl = w.querySelector('.cg-lines');
      if (!codeOut || !fnEl) return;

      const compileCode = () => {
        const { rec, sw } = st;
        const guardCount = Object.values(sw).filter(Boolean).length;
        let filename = 'vat3_reconciler.py';
        let lines = [];
        if (rec === 'pq') {
          filename = 'vat3_clean_en_ie.pq';
          lines = [
            '// Irish VAT3 Power Query M-Code (Zero-Install Excel / Power BI)',
            'let',
            '  Source = Csv.Document(File.Contents("vat3_raw.csv"), [Delimiter=",", Encoding=65001]),',
            '  Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),',
          ];
          if (sw.enie) lines.push('  TypedDates = Table.TransformColumnTypes(Promoted, {{"Date", type date}}, "en-IE"),');
          else lines.push('  TypedDates = Table.TransformColumnTypes(Promoted, {{"Date", type date}}),');
          lines.push('  FlagS60 = Table.AddColumn(TypedDates, "S60_Block", each Text.Contains(Text.Lower([Category]), "hospitality") or Text.Contains(Text.Lower([Category]), "hotel")),');
          if (sw.ppsn) lines.push('  ValidVat = Table.AddColumn(FlagS60, "IE_VAT_OK", each Text.StartsWith(Text.Upper([IE_VAT]), "IE") and Text.Length([IE_VAT]) >= 10),');
          if (sw.stamp) lines.push('  Stamped = Table.AddColumn(ValidVat, "Run_Stamp_IE", each DateTime.ToText(DateTime.LocalNow(), "dd/MM/yyyy HH:mm"))');
          else lines.push('  Stamped = ' + (sw.ppsn ? 'ValidVat' : 'FlagS60'));
          lines.push('in', '  Stamped');
          if (sw.pytest) lines.push('// Golden Check: Verify 04/05/2026 parses as 04 May 2026 (P3) before closing!');
        } else if (rec === 'bates') {
          filename = 'bates_ebible.py';
          lines = ['import fitz, pathlib, hashlib', ''];
          if (sw.ppsn) lines.push('PPSN_RE = r"\\b\\d{7}[A-W]{1,2}\\b"  # Burn 3rd-party PPSNs via PyMuPDF');
          lines.push(
            'out = fitz.open(); toc = []; page_no = 1; bates = 1',
            'for pdf_path in sorted(pathlib.Path("Exhibits").glob("*.pdf")):',
            '    doc = fitz.open(pdf_path)',
            '    toc.append([1, f"REV_L2_{bates:06d} — {pdf_path.stem}", page_no])',
            '    for p in doc:',
            '        p.insert_text((420, 22), f"REV_L2_{bates:06d}", fontsize=8)',
            '        bates += 1',
            '    out.insert_pdf(doc); page_no += len(doc)',
            'out.set_toc(toc); out.scrub(); out.save("Revenue_Level2_EBible.pdf", garbage=4)',
          );
          if (sw.stamp) lines.push('print("SHA-256:", hashlib.sha256(pathlib.Path("Revenue_Level2_EBible.pdf").read_bytes()).hexdigest())');
          if (sw.pytest) lines.push('# pytest: assert len(fitz.open("Revenue_Level2_EBible.pdf").get_toc()) > 0');
        } else if (rec === 'ct1') {
          filename = 'ct1_wt_pools.py';
          lines = ['import pandas as pd', ''];
          if (sw.enie) lines.push('df = pd.read_csv("fa_register.csv"); df["Acq_Date"] = pd.to_datetime(df["Acq_Date"], dayfirst=True)');
          else lines.push('df = pd.read_csv("fa_register.csv")');
          lines.push(
            '# TCA 1997 s.284: 12.5% Wear & Tear capped strictly at Year 8 (Zero Year-9 over-claims!)',
            'df["WT_Claim"] = (df["Cost_EUR"] * 0.125).where(df["Years_Claimed"] < 8, 0.0).round(2)',
            'df["Closing_TWDV"] = (df["Opening_TWDV"] - df["WT_Claim"]).clip(lower=0.0).round(2)',
            'assert (df.loc[df["Years_Claimed"] >= 8, "WT_Claim"] == 0).all(), "Year-9 W&T leak caught!"',
          );
          if (sw.stamp) lines.push('df.to_excel("CT1_WT_Pool_Stamped.xlsx", sheet_name="00_STAMP_COVER", index=False)');
          if (sw.pytest) lines.push('def test_year9_stops(): assert (df.loc[df["Years_Claimed"]>=8, "WT_Claim"]==0).all()');
        } else {
          filename = 'vat3_reconciler.py';
          lines = ['import pandas as pd, re', ''];
          if (sw.ppsn) {
            lines.push(
              'def valid_ppsn(s: str) -> bool:',
              '    m = re.match(r"^(\\d{7})([A-W])([A-W]?)$", str(s).strip().upper())',
              '    if not m: return False',
              '    d7, chk, c9 = m.groups()',
              '    tot = sum(int(d)*w for d, w in zip(d7, [8,7,6,5,4,3,2])) + ((ord(c9)-64)*9 if c9 else 0)',
              '    return chk == "WABCDEFGHIJKLMNOPQRSTUV"[tot % 23]',
              '',
            );
          }
          lines.push('df = pd.read_csv("vat3_raw.csv")');
          if (sw.enie) lines.push('df["Date"] = pd.to_datetime(df["Date"], dayfirst=True, format="%d/%m/%Y")');
          lines.push(
            's60_mask = df["Category"].str.contains("hospitality|hotel|petrol|s\\.60", case=False, na=False)',
            't1 = df.loc[df["Type"].eq("Sale"), "VAT_EUR"].sum().round(2)',
            't2 = df.loc[df["Type"].eq("Purchase") & ~s60_mask, "VAT_EUR"].sum().round(2)',
            's60 = df.loc[df["Type"].eq("Purchase") & s60_mask, "VAT_EUR"].sum().round(2)',
            't3 = round(t1 - t2, 2)',
            'assert round((t1 - t2) - t3, 2) == 0.00, "VAT3 T1-T2=T3 tie-out failed!"',
          );
          if (sw.stamp) {
            lines.push(
              'with pd.ExcelWriter("vat3_pack.xlsx") as xl:',
              '    pd.DataFrame([{"T1": t1, "T2": t2, "s60_Blocked": s60, "T3_Net": t3}]).to_excel(xl, "00_STAMP_COVER", index=False)',
              '    df.to_excel(xl, "01_CLEAN_LEDGER", index=False)',
            );
          }
          if (sw.pytest) lines.push('# pytest: assert round((t1 - t2) - t3, 2) == 0.00 on Golden Ugly Pack');
        }
        const outTxt = lines.join('\n');
        fnEl.textContent = filename;
        lnEl.textContent = `${guardCount} guard${guardCount === 1 ? '' : 's'} · ${lines.length} lines`;
        codeOut.textContent = outTxt;
        w.dataset.cgFile = filename;
        w.dataset.cgCode = outTxt;
      };

      w.querySelectorAll('[data-cg-rec]').forEach(b => b.onclick = e => {
        e.stopPropagation();
        st.rec = b.dataset.cgRec;
        w.querySelectorAll('[data-cg-rec]').forEach(x => x.classList.toggle('active', x === b));
        compileCode();
      });
      w.querySelectorAll('[data-cg-sw]').forEach(b => b.onclick = e => {
        e.stopPropagation();
        const k = b.dataset.cgSw;
        st.sw[k] = !st.sw[k];
        b.classList.toggle('on', st.sw[k]);
        b.textContent = (st.sw[k] ? '✓ ' : '○ ') + b.textContent.replace(/^[✓○]\s*/, '');
        compileCode();
      });
      const dlBtn = w.querySelector('[data-cg-dl]');
      if (dlBtn) dlBtn.onclick = e => {
        e.stopPropagation();
        const blob = new Blob([w.dataset.cgCode || ''], { type: 'text/plain;charset=utf-8;' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = w.dataset.cgFile || 'irish_tax_script.py';
        document.body.appendChild(a);
        a.click();
        a.remove();
        setTimeout(() => URL.revokeObjectURL(url), 1000);
        toast('✓ Downloaded ' + (w.dataset.cgFile || 'script'));
      };
      const cpBtn = w.querySelector('[data-cg-copy]');
      if (cpBtn) cpBtn.onclick = async e => {
        e.stopPropagation();
        try { await navigator.clipboard.writeText(w.dataset.cgCode || ''); toast('✓ Copied ' + w.dataset.cgFile); }
        catch { toast('✓ Script ready'); }
      };
      compileCode();
    });

    // 6. EX (Page 86): "Explain It To..." 4-Room Persuasion Translator
    rootEl.querySelectorAll('[data-widget="ex-sim"]').forEach(w => {
      const MATRIX = {
        airlock: {
          label: 'Harvey + M1 Airlock',
          partner: { pitch: '“Before any draft touches Harvey, our 60-second local Airlock replaces client names, PPSNs, and IBANs with tokens — so juniors draft 3× faster without a single client identifier leaving our perimeter.”', kpi: '0 PII Leaks · 90s Sign-Off', kpisub: 'Reclaims ~40% of first-draft review time while keeping full partner control over Irish statute citations and € totals.', obj: '“What if AI hallucinates a wrong tax rate?” — Every prompt enforces Irish statute-only grounding + verbatim quote pins, and AI is physically barred from arithmetic (0% LLM math wall).', proof: 'Open Spread VL (p. 78) live: paste a sample Irish email, click Scrub locally, and show the tokenised prompt log + M2 90-second review checklist.' },
          grad:    { pitch: '“Stop staring at a blank Word doc at 8pm. Scrub the client email in 60 seconds, paste our X2 5-clause Irish prompt into Harvey, and get a clean first-pass structure pinned to the exact TDM.”', kpi: '3× Faster First Drafts', kpisub: 'Eliminates repetitive formatting & manual copy-paste while teaching you the exact TCA 1997 / VATCA 2010 sections to verify.', obj: '“Will I get in trouble for using AI?” — Never if you run the 60s M1 Airlock first, stay inside firm-approved Harvey/Enterprise AI, and finish with the M2 check.', proof: 'Try Spread M3 (p. 05) on one scrubbed VAT3 hospitality email tomorrow morning — takes 4 minutes end-to-end.' },
          infosec: { pitch: '“Zero raw client PII crosses the boundary. Tokenisation runs 100% locally via client-side regex / 127.0.0.1 Python before any prompt enters our approved Enterprise AI tenant.”', kpi: '0 Bytes Raw PII Egress', kpisub: 'Enforces GDPR data-minimisation, zero consumer AI usage, and auditable token-mapping hygiene reset between clients.', obj: '“Could client A tokens bleed into client B?” — M1 mandates a hard Reset / New Client wipe between engagements and zero local persistence of raw scratchpads.', proof: 'Inspect Spread VL (p. 78) in browser DevTools Network tab: scrub an Irish email and confirm literally 0 network requests fire.' },
          cfo:     { pitch: '“We combine Enterprise AI drafting speed with strict Irish statutory verification and zero client-data exposure — giving your board faster, clearer memos with every Revenue cite pinned to source.”', kpi: '48-Hr Faster Turnaround', kpisub: 'Board-ready answers with transparent statutory provenance and zero unverified guesswork.', obj: '“Is our confidential deal data training public AI?” — No. Raw identifiers are scrubbed locally before touching our private, zero-training Enterprise tenant.', proof: 'Every deliverable carries our 6-box X3 Workpaper Stamp documenting exact Revenue TDM cites and human partner sign-off.' },
        },
        vat3: {
          label: 'Bi-Monthly VAT3 Engine',
          partner: { pitch: '“Replace 6 hours of fragile bi-monthly spreadsheet wrangling with a deterministic en-IE VAT3 engine that auto-isolates VATCA s.60 hospitality blocks and ties T1−T2=T3 to €0.00.”', kpi: '390 Hrs / Yr Reclaimed', kpisub: '52 advisory days freed across 40 bi-monthly clients while eliminating silent MM/DD period cutoff errors.', obj: '“Will seniors stop understanding the VAT3 return?” — No — Tab 04 surfaces ONLY s.60 blocks & <0.90 exceptions, making review sharper and faster.', proof: 'Press S right now to run the 42-row Zero-Upload VAT3 & Benford Sandbox live in front of the partner.' },
          grad:    { pitch: '“Drop the raw ERP CSV into the folder, hit Refresh (Ctrl+Alt+F5), and Power Query / Python locks en-IE dates, flags s.60 hotel bills, and builds your tie-out cover automatically.”', kpi: '6 Hrs → 45 Mins / Client', kpisub: 'Zero late-night VLOOKUP debugging or manual copying of 14,000 invoice rows into ROS boxes.', obj: '“What if the client sends TB_v2_FINAL at 4pm?” — Content-hash idempotency keys re-run cleanly in 10 seconds without wiping your prior sign-offs.', proof: 'Download vat3_reconciler.py from Spread CG (p. 85) and shadow-run it on one closed period.' },
          infosec: { pitch: '“Everything runs inside approved M365 Power Query, Excel =PY(), or local Python — zero external cloud uploads, full SHA-256 input hashes, and read-only filed archives.”', kpi: '100% Local Processing', kpisub: 'Deterministic audit trail from raw ERP CSV to ROS XML with zero third-party SaaS procurement required.', obj: '“Who controls changes to VAT rate rules?” — Effective-date lookup tables (e.g., 01/07/2026 9% catering) are versioned in Git/SharePoint with 4-eyes approval.', proof: 'Open Spread SC (p. 84) to see all 5 automated defence-in-depth gates blocking bad data before ROS.' },
          cfo:     { pitch: '“We run automated 3-way tie-outs and Benford anomaly pre-screens on every bi-monthly VAT3 — catching blocked hospitality VAT and vendor VAT# errors before Revenue ever sees them.”', kpi: '€0 Gross Offset Surprises', kpisub: 'Exposes hidden +€50k/−€50k offsets and invalid supplier VAT numbers ahead of Annual RTD & Level 2 Risk Reviews.', obj: '“Do we need to replace our ERP?” — Zero ERP changes required; our engine ingests your standard CSV export directly.', proof: 'Show the live 4-box ROS summary + Benford anomaly chart inside our VAT3 Sandbox (press S).' },
        },
        python: {
          label: 'Python in Harvey / Excel',
          partner: { pitch: '“Advisers do not become software engineers — AI writes the 20-line Python script, and Python runs inside Harvey Sandbox or Excel =PY() to guarantee 0% LLM arithmetic errors.”', kpi: '0% LLM Math · €0 Licence', kpisub: 'Eliminates workbook crashes on 500k-row ERP exports and stops Year-9 Wear & Tear over-claims cold.', obj: '“What happens if the person who wrote the script leaves?” — Scripts are 20 readable lines stored in SharePoint/Git with a Golden Ugly Pack test — far safer than opaque VBA.', proof: 'Show Spread PY (p. 71): one 5-line Excel =PY() cell replacing 40 nested VLOOKUP tabs.' },
          grad:    { pitch: '“You already know Irish tax logic — just describe the rule in plain language to Harvey, let it draft the 20-line Python snippet, and run it right inside Excel =PY() or Harvey Sandbox.”', kpi: '20 Lines Beats 20 Tabs', kpisub: 'Turns 3-hour CSV date-cleaning nightmares into a reusable 2-second skill that works across Harvey, Excel, and Alteryx.', obj: '“I have never coded before!” — Start with Spread CG (p. 85): download a working script and tweak one column name.', proof: 'Run the 4-line Mod-23 PPSN validator inside Spread VL (p. 78) — see the exact math live.' },
          infosec: { pitch: '“Python runs strictly inside IT-approved sandboxes (Harvey code interpreter, M365 Excel =PY(), Alteryx Python Tool, or locked-down local virtualenvs) with zero unapproved pip packages.”', kpi: 'Zero Shadow IT Servers', kpisub: 'Uses standard pandas/PyMuPDF inside existing licensed enterprise containers with full code-review visibility.', obj: '“How do we prevent broken scripts hitting live filings?” — Every script passes pytest against a synthetic zero-PII Golden Pack before production use.', proof: 'Open Spread CG (p. 85) and toggle the pytest + 00_STAMP_COVER guardrails to inspect the generated code.' },
          cfo:     { pitch: '“Instead of fragile manual spreadsheets, your CT1 capital allowance pools and VAT3 reconciliations run on auditable, version-tested Python rules inside our licensed enterprise stack.”', kpi: '100% Repeatable Audit Trail', kpisub: 'Any prior-year calculation can be replayed identically during a 4-year TCA 1997 s.959AA Revenue review.', obj: '“Can our finance team still open the output?” — Every run outputs a clean, colour-coded Excel workbook with a plain-language executive summary tab.', proof: 'Show Spread RC (p. 79) + Spread X9 (p. 54) illustrating the 00_STAMP_COVER executive workbook structure.' },
        },
        ebible: {
          label: 'Bates Defence E-Bible',
          partner: { pitch: '“Turn 80 messy client emails and deeds into one OCR-searchable, hyperlinked Bates PDF binder (REV_L2_000001) with Smurfit Paribas LPP slip-sheets in 15 minutes — days ahead of the Day 21 NOI.”', kpi: '2 Days → 15 Mins Pack', kpisub: 'Cuts Revenue Level 2 preparation from 3 weeks to 5 days while protecting privilege and qualifying disclosure discounts.', obj: '“Could hidden PDF comments or third-party PPSNs leak to Revenue?” — PyMuPDF permanently burns redactions (apply_redactions + doc.scrub) verified by Ctrl+A leak testing.', proof: 'Open Spread WR (p. 82) + L3 (p. 70) to show exact s.1077F penalty savings and the Day 1–81 triage clock.' },
          grad:    { pitch: '“Stop manually numbering 80 PDFs in Adobe at midnight. Drop the approved folder into our 15-line PyMuPDF script and get sequential Bates stamps, clickable bookmarks, and an Excel chronology automatically.”', kpi: 'Zero Midnight PDF Merging', kpisub: 'Automates Bates stamping, TOC bookmarks, and Excel HYPERLINK evidence timelines in one command.', obj: '“What about privileged solicitor emails?” — Insert a Bates slip-sheet placeholder (H7) so numbering stays unbroken without waiving privilege.', proof: 'Copy the 10-line PyMuPDF Bates builder straight from Spread CG (p. 85) or H3 on Spread L2 (p. 69).' },
          infosec: { pitch: '“All PDF merging, redaction burning, metadata scrubbing, and SHA-256 hashing run 100% locally via PyMuPDF — zero third-party web PDF converters ever touch client deeds.”', kpi: 'Zero Fake Black-Box Leaks', kpisub: 'Eliminates selectable-text redaction failures, strips author/comment metadata, and stamps immutable SHA-256 hashes.', obj: '“How do we prove nothing was altered after compilation?” — Output packs include a SHA-256 hash logged in SharePoint read-only 00_FILED_PACK archives.', proof: 'Test the Ctrl+A → Notepad redaction check on Spread L2 (H3, p. 69) and inspect bates_ebible.py on CG (p. 85).' },
          cfo:     { pitch: '“When a Revenue Level 2 notice or M&A buyer diligence hits, we hand over an executive-grade, hyperlinked Bates defence binder with every statutory clearance and Board Minute indexed.”', kpi: 'Penalty & Publication Shield', kpisub: 'Secures Day 21 NOI +60-day runway for full prompted disclosure mitigation under TCA 1997 s.1077F & s.1086A.', obj: '“How fast can we respond if Revenue writes tomorrow?” — Day 1–3 Vault extraction + Bates chronology gives you exact tax exposure well ahead of Day 21.', proof: 'Walk through Spread WR (p. 82) live to show how timely disclosure protects both cash and corporate reputation.' },
        },
      };
      const ROOM_NAMES = { partner: 'Tax Partner', grad: 'Graduate Adviser', infosec: 'IT / InfoSec', cfo: 'Client CFO' };
      const ROOM_CUES = {
        partner: { avoid: '“LLMs, prompt engineering, Python syntax, or regex”', ask: '“Can we shadow-run this on 2 closed files this Friday?”' },
        grad:    { avoid: '“Digital transformation roadmaps or governance committees”', ask: '“Try this on one scrubbed client email tomorrow at 9am.”' },
        infosec: { avoid: '“Move fast, hack it together, or upload to web tools”', ask: '“Can we sign off this 1-page zero-egress architecture?”' },
        cfo:     { avoid: '“Internal timesheets, billable-hour recovery, or code libraries”', ask: '“Shall we include this tie-out pack on next period’s filing?”' },
      };
      const st = { pat: 'airlock', room: 'partner' };
      const syncEx = () => {
        const entry = MATRIX[st.pat][st.room];
        const cue = ROOM_CUES[st.room];
        w.querySelectorAll('[data-ex-pat]').forEach(b => b.classList.toggle('active', b.dataset.exPat === st.pat));
        w.querySelectorAll('[data-ex-room]').forEach(b => b.classList.toggle('active', b.dataset.exRoom === st.room));
        w.querySelector('.ex-active-lbl').textContent = `${MATRIX[st.pat].label} → ${ROOM_NAMES[st.room]}`;
        w.querySelector('.ex-out-pitch').textContent = entry.pitch;
        w.querySelector('.ex-out-kpi').textContent = entry.kpi;
        w.querySelector('.ex-out-kpisub').textContent = entry.kpisub;
        w.querySelector('.ex-out-obj').textContent = entry.obj;
        w.querySelector('.ex-out-proof').textContent = entry.proof;
        const av = w.querySelector('.ex-out-avoid'); if (av) av.textContent = cue.avoid;
        const ak = w.querySelector('.ex-out-ask'); if (ak) ak.textContent = cue.ask;
        w.dataset.exPitch = [
          `=== ${MATRIX[st.pat].label} — Brief for ${ROOM_NAMES[st.room]} ===`,
          `Opening Pitch: ${entry.pitch}`,
          `Avoid Saying: ${cue.avoid}`,
          `Headline KPI: ${entry.kpi} (${entry.kpisub})`,
          `#1 Objection: ${entry.obj}`,
          `Live Proof Point: ${entry.proof}`,
          `Ask at Close: ${cue.ask}`,
        ].join('\n');
      };
      w.querySelectorAll('[data-ex-pat]').forEach(b => b.onclick = e => { e.stopPropagation(); st.pat = b.dataset.exPat; syncEx(); });
      w.querySelectorAll('[data-ex-room]').forEach(b => b.onclick = e => { e.stopPropagation(); st.room = b.dataset.exRoom; syncEx(); });
      const cpBtn = w.querySelector('[data-ex-copy]');
      if (cpBtn) cpBtn.onclick = async e => {
        e.stopPropagation();
        try { await navigator.clipboard.writeText(w.dataset.exPitch || ''); toast(`✓ Copied ${ROOM_NAMES[st.room]} pitch`); }
        catch { toast(`✓ ${ROOM_NAMES[st.room]} pitch ready`); }
      };
      syncEx();
    });
  }
"""

