#!/usr/bin/env python3
"""Build the two free printable pro PDFs (Pre-Drywall Wiring Checklist and Client Handoff Sheet)
in the site's light card style with line-art SVG icons.

Usage: python3 scripts/build-pro-pdfs.py
"""
import base64, io, pathlib, re, subprocess, sys

try:
    import qrcode
except ImportError:
    qrcode = None

ROOT = pathlib.Path(__file__).resolve().parent.parent
WIRING_URL = "https://www.homeautomationcookbook.com/articles/what-to-wire-before-walls-close.html"
PRE_URL = "https://www.homeautomationcookbook.com/pro/pre-drywall-checklist/"
HANDOFF_URL = "https://www.homeautomationcookbook.com/pro/client-handoff-sheet/"

def qr_img(url: str, alt: str) -> str:
    if not qrcode:
        return ""
    img = qrcode.make(url, box_size=5, border=1)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f'<img src="data:image/png;base64,{b64}" alt="{alt}">'

WIRE_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="52" height="52" viewBox="0 0 64 64" fill="none" stroke="#2c3e50" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
  <rect x="4" y="4" width="56" height="56" rx="14" fill="#eef2f3" stroke="#d5dfe2" stroke-width="1.5"/>
  <rect x="15" y="16" width="34" height="32" rx="4" fill="#ffffff"/>
  <path d="M15 26h34M26 26v22M38 16v10" stroke="#6f8f96"/>
  <circle cx="21" cy="21" r="2" fill="#2c3e50" stroke="none"/>
  <circle cx="43" cy="40" r="2.5" fill="#6f8f96" stroke="none"/>
</svg>"""

CLIPBOARD_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="52" height="52" viewBox="0 0 64 64" fill="none" stroke="#2c3e50" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
  <rect x="4" y="4" width="56" height="56" rx="14" fill="#eef2f3" stroke="#d5dfe2" stroke-width="1.5"/>
  <rect x="18" y="16" width="28" height="34" rx="4" fill="#ffffff"/>
  <rect x="25" y="12" width="14" height="7" rx="2" fill="#eef2f3"/>
  <path d="M24 27h16M24 34h16M24 41h10" stroke="#6f8f96"/>
</svg>"""

CSS = """
@page { size: letter; margin: 0.42in; }
:root { --ink: #2c3e50; --muted: #5d6d75; --soft: #f4f7f8; --line: #d8e1e4; --accent: #6f8f96; }
* { box-sizing: border-box; }
body { margin: 0; font: 9.2pt/1.4 "Segoe UI", Arial, sans-serif; color: var(--ink); background: #fff; }
.page { page-break-after: always; display: flex; flex-direction: column; min-height: 10.1in; }
.page:last-child { page-break-after: auto; }
.hero { display: flex; gap: 14px; align-items: center; background: var(--soft); border: 1px solid var(--line); border-radius: 12px; padding: 12px 15px; margin-bottom: 12px; }
.pill { display: inline-block; background: #fff; border: 1px solid var(--line); color: var(--ink); font-size: 7.2pt; font-weight: 700; letter-spacing: 0.8px; text-transform: uppercase; padding: 2px 8px; border-radius: 99px; margin-bottom: 3px; }
h1 { margin: 0 0 3px; font-size: 16.5pt; line-height: 1.15; }
.sub { margin: 0; color: var(--muted); font-size: 8.8pt; }
h2 { font-size: 9.8pt; text-transform: uppercase; letter-spacing: 0.7px; color: var(--accent); margin: 11px 0 5px; border-bottom: 1px solid var(--line); padding-bottom: 2px; }
.meta-grid { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 8px; margin-bottom: 10px; }
.meta-box { border: 1px solid var(--line); border-radius: 6px; padding: 5px 8px; font-size: 8.2pt; color: var(--muted); min-height: 30px; }
.checks { list-style: none; padding: 0; margin: 4px 0 0; }
.checks li { display: flex; gap: 8px; align-items: flex-start; padding: 4.5px 0; border-bottom: 1px solid #eef2f3; }
.checks li:last-child { border-bottom: 0; }
.box { flex: 0 0 12px; height: 12px; border: 1.5px solid var(--ink); border-radius: 3px; margin-top: 2px; background: #fff; }
table { width: 100%; border-collapse: collapse; margin: 5px 0 8px; font-size: 8.5pt; }
th, td { text-align: left; padding: 5px 7px; border: 1px solid var(--line); vertical-align: top; }
th { background: var(--soft); font-weight: 700; }
.fill td { height: 26px; }
.tip { background: var(--soft); border-left: 3px solid var(--accent); border-radius: 6px; padding: 7px 11px; margin-top: 8px; font-size: 8.5pt; color: var(--muted); }
.qr-row { display: flex; gap: 12px; align-items: center; background: var(--soft); border: 1px solid var(--line); border-radius: 10px; padding: 8px 12px; margin-top: 10px; font-size: 8.6pt; }
.qr-row img { width: 68px; height: 68px; display: block; background: #fff; padding: 3px; border-radius: 6px; border: 1px solid var(--line); }
.footer { margin-top: auto; padding-top: 8px; border-top: 1px solid var(--line); display: flex; justify-content: space-between; font-size: 7.8pt; color: var(--muted); }
"""

def build_pre_drywall() -> str:
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Pre-Drywall Smart Home Wiring Checklist</title><style>{CSS}</style></head><body>
<section class="page">
  <div class="hero">
    <div>{WIRE_SVG}</div>
    <div>
      <span class="pill">Free Trade &amp; Client Checklist</span>
      <h1>Pre-Drywall Smart Home Wiring Checklist</h1>
      <p class="sub">A platform-neutral walk-through for electricians, low-voltage installers, builders, and homeowners before insulation and drywall go up.</p>
    </div>
  </div>

  <div class="meta-grid">
    <div class="meta-box">Project / Address:</div>
    <div class="meta-box">Walk-through date:</div>
    <div class="meta-box">Lead installer / GC:</div>
  </div>

  <h2>1. Electrical rough-in (licensed electrician)</h2>
  <ul class="checks">
    <li><span class="box"></span><div><b>Neutral in every switch box:</b> Include a neutral conductor at switch locations where code and circuit design allow, preserving smart-switch and dimmer choices later.</div></li>
    <li><span class="box"></span><div><b>Deep switch boxes:</b> Size boxes generously for smart dimmers, wire connectors, and multi-way conductors rather than forcing tight box fill.</div></li>
    <li><span class="box"></span><div><b>Multi-way lighting planned:</b> Confirm 3-way and 4-way traveler paths and load/line boxes so smart dimmers and companion switches fit cleanly.</div></li>
    <li><span class="box"></span><div><b>Power where devices live:</b> Plan outlets or power feeds for doorbells, cameras, motorized shades, wall tablets, attic/closet hubs, and under-cabinet drivers (keep drivers accessible).</div></li>
    <li><span class="box"></span><div><b>Manual fallback kept intact:</b> Every light and fan must remain controllable from ordinary wall switches even if a hub or internet connection is down.</div></li>
  </ul>

  <h2>2. Low-voltage and network rough-in</h2>
  <ul class="checks">
    <li><span class="box"></span><div><b>Ethernet to fixed spots:</b> Run Cat6/Cat6A back to the central enclosure for ceiling Wi-Fi access points, PoE cameras, video doorbell, TVs, desks, and smart home hubs.</div></li>
    <li><span class="box"></span><div><b>Spare runs and pull-string conduit:</b> Add empty conduit with pull strings from the central cabinet to the attic, crawlspace, and exterior entry points for future upgrades.</div></li>
    <li><span class="box"></span><div><b>Power and low-voltage separation:</b> Keep line-voltage and low-voltage cables separated per local code and cross at right angles where needed.</div></li>
    <li><span class="box"></span><div><b>Central cabinet sized with power and airflow:</b> Confirm dedicated outlet capacity, ventilation, and room for router, PoE switch, and local smart home hubs (avoid fully sealed metal boxes that block Zigbee/Z-Wave radios).</div></li>
  </ul>

  <div class="tip"><b>Scope note:</b> This checklist is for planning and documentation. Licensed trades must design and install all mains wiring, box fill, grounding, and HVAC controls to local code.</div>

  <div class="footer">
    <span>Home Automation Cookbook</span>
    <span>homeautomationcookbook.com/pro/pre-drywall-checklist/</span>
    <span>Page 1 of 2</span>
  </div>
</section>

<section class="page">
  <h2>3. Sensors, shades, HVAC, and exterior</h2>
  <ul class="checks">
    <li><span class="box"></span><div><b>Doors and windows:</b> Note whether exterior doors and garage doors will use wired contacts or wireless Zigbee/Z-Wave sensors later.</div></li>
    <li><span class="box"></span><div><b>Shades and blinds:</b> Confirm which side of each window gets power or low-voltage control wire before trim is ordered.</div></li>
    <li><span class="box"></span><div><b>HVAC and bath fans:</b> Confirm thermostat common (C-wire) and manufacturer-approved wiring for dampers, fresh-air systems, and humidity-controlled bath fans.</div></li>
    <li><span class="box"></span><div><b>Garages and outbuildings:</b> Plan conduit or wired Ethernet to detached garages and sheds so access points and sensors stay reliable.</div></li>
  </ul>

  <h2>4. Label, photograph, and test before drywall</h2>
  <ul class="checks">
    <li><span class="box"></span><div><b>Label both ends of every cable</b> with permanent room and drop IDs before insulation goes in.</div></li>
    <li><span class="box"></span><div><b>Photograph every open wall</b> straight-on with a tape measure or framing reference visible, plus close-ups of the central cabinet and conduit ends.</div></li>
    <li><span class="box"></span><div><b>Test low-voltage runs</b> for continuity and wire-map before closing walls; fix pinched or damaged cables while framing is open.</div></li>
    <li><span class="box"></span><div><b>Save a shared copy off-site</b> (client cloud folder + installer archive) so documentation survives long after move-in.</div></li>
  </ul>

  <h2>5. Room-by-room rough-in notes</h2>
  <table class="fill">
    <thead><tr><th style="width:20%">Room / Zone</th><th style="width:22%">Switch boxes (neutral/depth)</th><th style="width:24%">Ethernet / PoE / Conduit</th><th style="width:34%">Shades, sensors, or special notes</th></tr></thead>
    <tbody>
      <tr><td></td><td></td><td></td><td></td></tr>
      <tr><td></td><td></td><td></td><td></td></tr>
      <tr><td></td><td></td><td></td><td></td></tr>
      <tr><td></td><td></td><td></td><td></td></tr>
      <tr><td></td><td></td><td></td><td></td></tr>
      <tr><td></td><td></td><td></td><td></td></tr>
    </tbody>
  </table>

  <div class="qr-row">
    {qr_img(WIRING_URL, "QR code to full pre-drywall wiring guide")}
    <div>
      <b>Full pre-drywall planning guide</b><br>
      Share the full room-by-room explanation with clients:<br>
      <span style="color:#5d6d75">homeautomationcookbook.com/articles/what-to-wire-before-walls-close.html</span>
    </div>
  </div>

  <div class="footer">
    <span>Home Automation Cookbook</span>
    <span>homeautomationcookbook.com/pro/pre-drywall-checklist/</span>
    <span>Page 2 of 2</span>
  </div>
</section>
</body></html>"""

def build_client_handoff() -> str:
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Smart Home Client Handoff Sheet</title><style>{CSS}</style></head><body>
<section class="page">
  <div class="hero">
    <div>{CLIPBOARD_SVG}</div>
    <div>
      <span class="pill">Free Client Handoff Sheet</span>
      <h1>Smart Home Client Handoff Sheet</h1>
      <p class="sub">Leave this completed sheet in the homeowner's binder or network cabinet so they know what was installed, how manual controls work, and who to call.</p>
    </div>
  </div>

  <div class="meta-grid">
    <div class="meta-box">Homeowner / Address:</div>
    <div class="meta-box">Completion date:</div>
    <div class="meta-box">Installer &amp; phone/email:</div>
  </div>

  <h2>1. Core system and network locations</h2>
  <table class="fill">
    <thead><tr><th style="width:32%">Item</th><th style="width:34%">Location / Model</th><th style="width:34%">Notes / Account owner</th></tr></thead>
    <tbody>
      <tr><td>Main network cabinet / patch panel</td><td></td><td></td></tr>
      <tr><td>Router &amp; PoE switch</td><td></td><td></td></tr>
      <tr><td>Smart home hub(s) (Zigbee/Z-Wave/Thread)</td><td></td><td></td></tr>
      <tr><td>Pre-drywall photos &amp; backup folder</td><td></td><td></td></tr>
    </tbody>
  </table>

  <h2>2. Low-voltage cable and conduit map</h2>
  <table class="fill">
    <thead><tr><th style="width:16%">Label ID</th><th style="width:24%">Room / Location</th><th style="width:24%">Cable type / Conduit</th><th style="width:36%">Connected device or spare</th></tr></thead>
    <tbody>
      <tr><td></td><td></td><td></td><td></td></tr>
      <tr><td></td><td></td><td></td><td></td></tr>
      <tr><td></td><td></td><td></td><td></td></tr>
      <tr><td></td><td></td><td></td><td></td></tr>
      <tr><td></td><td></td><td></td><td></td></tr>
      <tr><td></td><td></td><td></td><td></td></tr>
      <tr><td></td><td></td><td></td><td></td></tr>
    </tbody>
  </table>

  <div class="tip"><b>Tip for homeowners:</b> Do not write passwords directly on a sheet left in an unlocked closet. Note which password manager or account holds them instead.</div>

  <div class="footer">
    <span>Home Automation Cookbook</span>
    <span>homeautomationcookbook.com/pro/client-handoff-sheet/</span>
    <span>Page 1 of 2</span>
  </div>
</section>

<section class="page">
  <h2>3. Installed smart switches, sensors, and automations</h2>
  <table class="fill">
    <thead><tr><th style="width:18%">Room</th><th style="width:24%">Device &amp; radio (Zigbee/Z-Wave/etc.)</th><th style="width:28%">What it does automatically</th><th style="width:30%">Manual override / breaker note</th></tr></thead>
    <tbody>
      <tr><td></td><td></td><td></td><td></td></tr>
      <tr><td></td><td></td><td></td><td></td></tr>
      <tr><td></td><td></td><td></td><td></td></tr>
      <tr><td></td><td></td><td></td><td></td></tr>
      <tr><td></td><td></td><td></td><td></td></tr>
      <tr><td></td><td></td><td></td><td></td></tr>
    </tbody>
  </table>

  <h2>4. Quick homeowner troubleshooting (before calling for service)</h2>
  <ul class="checks">
    <li><span class="box"></span><div><b>Manual wall switches still work:</b> If the internet or hub goes down, use normal wall switches and thermostat controls until power or network returns.</div></li>
    <li><span class="box"></span><div><b>After a power outage:</b> Wait 3 to 5 minutes for the router, switch, and smart home hub to finish booting before restarting anything.</div></li>
    <li><span class="box"></span><div><b>Battery sensors:</b> Replace batteries when the hub sends a low-battery warning. Keep spare coin or AAA cells near the hub.</div></li>
    <li><span class="box"></span><div><b>Adding new devices later:</b> Check which radio your hub uses (Zigbee, Z-Wave, or Matter over Thread) and keep one system in charge of each room's lights.</div></li>
  </ul>

  <h2>5. Sign-off and contacts</h2>
  <table class="fill">
    <thead><tr><th style="width:33%">Electrician</th><th style="width:33%">Low-voltage / Integrator</th><th style="width:34%">HVAC / Builder</th></tr></thead>
    <tbody><tr><td></td><td></td><td></td></tr></tbody>
  </table>

  <div class="qr-row">
    {qr_img(HANDOFF_URL, "QR code to client handoff sheet page")}
    <div>
      <b>Free recipes and plain-English guides for homeowners</b><br>
      Download fresh copies of this sheet or browse platform-neutral automations:<br>
      <span style="color:#5d6d75">homeautomationcookbook.com/pro/client-handoff-sheet/</span>
    </div>
  </div>

  <div class="footer">
    <span>Home Automation Cookbook</span>
    <span>homeautomationcookbook.com/pro/client-handoff-sheet/</span>
    <span>Page 2 of 2</span>
  </div>
</section>
</body></html>"""

def render(html: str, out: pathlib.Path, expected_pages: int):
    assert "\u2014" not in html and "—" not in html, f"em dash found in {out.name}"
    tmp = pathlib.Path(f"/tmp/{out.stem}.html")
    tmp.write_text(html, encoding="utf-8")
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([
        "google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
        "--no-pdf-header-footer", f"--print-to-pdf={out.resolve()}", tmp.as_uri()
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    tmp.unlink(missing_ok=True)
    info = subprocess.run(["pdfinfo", str(out)], capture_output=True, text=True, check=True).stdout
    pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    print(f"PDF -> {out}: {pages} pages ({out.stat().st_size} bytes)")
    if pages != expected_pages:
        sys.exit(f"{out.name}: expected {expected_pages} pages, got {pages}")

def main():
    render(build_pre_drywall(), ROOT / "docs/pro/pre-drywall-checklist/hac-pre-drywall-wiring-checklist.pdf", 2)
    render(build_client_handoff(), ROOT / "docs/pro/client-handoff-sheet/hac-client-handoff-sheet.pdf", 2)

if __name__ == "__main__":
    main()
