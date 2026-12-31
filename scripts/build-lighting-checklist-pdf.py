#!/usr/bin/env python3
"""Build the free printable Lighting Troubleshooting Checklist PDF in the site's light card style.

Usage: python3 scripts/build-lighting-checklist-pdf.py --out docs/dl-9a4e7c2b1d8f3e5a6b0c4d2e/hac-lighting-troubleshooting-checklist.pdf
"""
import argparse, base64, io, pathlib, re, subprocess, sys

try:
    import qrcode
except ImportError:
    qrcode = None

PAGE_URL = "https://www.homeautomationcookbook.com/checklists/lighting-troubleshooting/"
GUIDE_URL = "https://www.homeautomationcookbook.com/articles/lights-turning-on-by-themselves.html"

def qr_data_uri(url: str) -> str:
    if not qrcode:
        return ""
    img = qrcode.make(url, box_size=6, border=1)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode("ascii")

BULB_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="54" height="54" viewBox="0 0 64 64" fill="none" stroke="#2c3e50" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">
  <rect x="4" y="4" width="56" height="56" rx="14" fill="#eef2f3" stroke="#d5dfe2" stroke-width="1.5"/>
  <path d="M24 38c0-4-4-6.5-4-12a12 12 0 1 1 24 0c0 5.5-4 8-4 12" fill="#ffffff"/>
  <path d="M25 43h14M27 48h10" stroke="#6f8f96"/>
  <path d="M32 10v3M16 17l2.2 2.2M48 17l-2.2 2.2" stroke="#6f8f96"/>
</svg>"""

HTML = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Lighting Troubleshooting Checklist</title>
<style>
@page { size: letter; margin: 0.45in; }
:root { --ink: #2c3e50; --muted: #5d6d75; --soft: #f4f7f8; --line: #d8e1e4; --accent: #6f8f96; }
* { box-sizing: border-box; }
body { margin: 0; font: 9.6pt/1.45 "Segoe UI", Arial, sans-serif; color: var(--ink); background: #fff; }
.page { page-break-after: always; display: flex; flex-direction: column; min-height: 10.05in; }
.page:last-child { page-break-after: auto; }
.card { border: 1.5px solid var(--line); border-radius: 14px; padding: 18px 20px; background: #fff; }
.hero { display: flex; gap: 14px; align-items: center; background: var(--soft); border: 1px solid var(--line); border-radius: 12px; padding: 14px 16px; margin-bottom: 14px; }
.pill { display: inline-block; background: #fff; border: 1px solid var(--line); color: var(--ink); font-size: 7.5pt; font-weight: 700; letter-spacing: 0.8px; text-transform: uppercase; padding: 2px 9px; border-radius: 99px; margin-bottom: 4px; }
h1 { margin: 0 0 4px; font-size: 18pt; line-height: 1.15; color: var(--ink); }
.sub { margin: 0; color: var(--muted); font-size: 9.2pt; }
h2 { font-size: 10.5pt; text-transform: uppercase; letter-spacing: 0.7px; color: var(--accent); margin: 14px 0 6px; border-bottom: 1px solid var(--line); padding-bottom: 3px; }
table { width: 100%; border-collapse: collapse; margin: 6px 0 10px; font-size: 8.9pt; }
th, td { text-align: left; padding: 6px 8px; border: 1px solid var(--line); vertical-align: top; }
th { background: var(--soft); font-weight: 700; color: var(--ink); }
.checks { list-style: none; padding: 0; margin: 6px 0 0; }
.checks li { display: flex; gap: 9px; align-items: flex-start; padding: 6px 0; border-bottom: 1px solid #eef2f3; }
.checks li:last-child { border-bottom: 0; }
.box { flex: 0 0 13px; height: 13px; border: 1.5px solid var(--ink); border-radius: 3px; margin-top: 2px; background: #fff; }
.checks b { color: var(--ink); }
.tip { background: var(--soft); border-left: 3px solid var(--accent); border-radius: 6px; padding: 8px 12px; margin-top: 10px; font-size: 8.8pt; color: var(--muted); }
.notes-table td { height: 34px; }
.footer { margin-top: auto; padding-top: 10px; border-top: 1px solid var(--line); display: flex; justify-content: space-between; align-items: center; font-size: 8pt; color: var(--muted); }
.qr-row { display: flex; gap: 14px; align-items: center; background: var(--soft); border: 1px solid var(--line); border-radius: 10px; padding: 10px 14px; margin-top: 12px; }
.qr-row img { width: 78px; height: 78px; display: block; background: #fff; padding: 4px; border-radius: 6px; border: 1px solid var(--line); }
</style></head><body>

<section class="page">
  <div class="hero">
    <div>__BULB_SVG__</div>
    <div>
      <span class="pill">Free Printable Checklist</span>
      <h1>Lighting Troubleshooting Checklist</h1>
      <p class="sub">Fix phantom lights, double rules, and motion lights that turn off while you are still in the room. Change one thing at a time, then watch a normal day.</p>
    </div>
  </div>

  <h2>1. Quick triage: match what you see</h2>
  <table>
    <thead><tr><th style="width:42%">What is happening</th><th>Check this first</th></tr></thead>
    <tbody>
      <tr><td>Turns on when nobody is in the room</td><td>Check raw sensor motion with the light rule paused. Look for hallways, sun, vents, or pets in view.</td></tr>
      <tr><td>Turns back on a minute after you turn it off</td><td>Look for sensor bounce, a second overlapping sensor, or a duplicate rule in another app.</td></tr>
      <tr><td>Turns on after a power blip or switch flip</td><td>Check the bulb or switch power-restore setting. A wall switch cutting power looks like an outage.</td></tr>
      <tr><td>Still runs even after you disable the hub rule</td><td>Look for direct sensor-to-light binding, Z-Wave association, or a routine in the vendor app.</td></tr>
      <tr><td>Turns off while you sit, read, or shower</td><td>Extend the off-delay timeout, aim the PIR at where you move, or switch to a presence sensor.</td></tr>
    </tbody>
  </table>

  <h2>2. Five-step fix order</h2>
  <ul class="checks">
    <li><span class="box"></span><div><b>Step 1: Pause all rules for this light.</b> Check your hub, Alexa or Google Home routines, Apple Home, and the bulb maker's app. Keep one single owner for each room's light.</div></li>
    <li><span class="box"></span><div><b>Step 2: Watch the raw sensor state.</b> Leave the rule paused and watch the sensor log for a few hours. If it trips in an empty room, adjust placement or angle before touching the rule.</div></li>
    <li><span class="box"></span><div><b>Step 3: Test power-restore behavior.</b> Note if the light is on or off, cut power briefly, and restore it. If a smart bulb sits behind a normal wall switch, people will keep flipping it and rebooting the bulb.</div></li>
    <li><span class="box"></span><div><b>Step 4: Check for direct links.</b> With the hub rule disabled (or hub unplugged), trip the sensor. If the light still reacts, remove the direct binding or second app routine only after confirming the wall switch still works.</div></li>
    <li><span class="box"></span><div><b>Step 5: Tune timeouts for stillness.</b> For desks, reading chairs, and bathrooms, start with a 10 to 15 minute off delay instead of 1 to 2 minutes. If it still shuts off on you, add a presence sensor (mmWave) or a door-closed check.</div></li>
  </ul>

  <div class="tip"><b>Golden rule:</b> Keep physical wall controls working at all times. Never pile extra conditions onto a broken sensor placement.</div>

  <div class="footer">
    <span>Home Automation Cookbook</span>
    <span>homeautomationcookbook.com/checklists/lighting-troubleshooting/</span>
    <span>Page 1 of 2</span>
  </div>
</section>

<section class="page">
  <div class="card">
    <span class="pill">Room-by-Room Worksheet</span>
    <h1 style="font-size:15pt;margin-bottom:4px">Track each room's lighting rules</h1>
    <p class="sub">Write down which app owns each light, where the sensor points, and what timeout works. Keep this sheet by your hub.</p>

    <h2>Room audit log</h2>
    <table class="notes-table">
      <thead>
        <tr>
          <th style="width:18%">Room</th>
          <th style="width:20%">Rule owner (hub/app)</th>
          <th style="width:20%">Sensor &amp; mount spot</th>
          <th style="width:14%">Off delay</th>
          <th style="width:28%">Notes / fix applied</th>
        </tr>
      </thead>
      <tbody>
        <tr><td></td><td></td><td></td><td></td><td></td></tr>
        <tr><td></td><td></td><td></td><td></td><td></td></tr>
        <tr><td></td><td></td><td></td><td></td><td></td></tr>
        <tr><td></td><td></td><td></td><td></td><td></td></tr>
        <tr><td></td><td></td><td></td><td></td><td></td></tr>
        <tr><td></td><td></td><td></td><td></td><td></td></tr>
        <tr><td></td><td></td><td></td><td></td><td></td></tr>
        <tr><td></td><td></td><td></td><td></td><td></td></tr>
      </tbody>
    </table>

    <h2>Before you buy replacement hardware</h2>
    <ul class="checks">
      <li><span class="box"></span><div><b>Keep local control:</b> Prefer Zigbee, Z-Wave, Matter over Thread, or HomeKit devices that work without the internet.</div></li>
      <li><span class="box"></span><div><b>Check your hub radio:</b> Alexa and Google Home hubs do not speak Z-Wave. Only certain Echo models have a built-in Zigbee hub.</div></li>
      <li><span class="box"></span><div><b>Check neutral wires:</b> Most in-wall smart switches and dimmers need a neutral wire in the switch box.</div></li>
    </ul>

    <div class="qr-row">
      __QR_IMG__
      <div>
        <b>Full guides and tested devices</b><br>
        Read the full troubleshooting guide and sensor placement tips online:<br>
        <span style="color:#5d6d75">homeautomationcookbook.com/articles/lights-turning-on-by-themselves.html</span>
      </div>
    </div>
  </div>

  <div class="footer">
    <span>Home Automation Cookbook</span>
    <span>homeautomationcookbook.com/checklists/lighting-troubleshooting/</span>
    <span>Page 2 of 2</span>
  </div>
</section>
</body></html>
"""

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    qr = qr_data_uri(GUIDE_URL)
    qr_html = f'<img src="{qr}" alt="QR code to lighting troubleshooting guide">' if qr else ""
    doc = HTML.replace("__BULB_SVG__", BULB_SVG).replace("__QR_IMG__", qr_html)
    assert "\u2014" not in doc and "—" not in doc, "em dash found"
    tmp = pathlib.Path("/tmp/hac-lighting-checklist.html")
    tmp.write_text(doc, encoding="utf-8")
    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([
        "google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
        "--no-pdf-header-footer", f"--print-to-pdf={out.resolve()}", tmp.as_uri()
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
    tmp.unlink(missing_ok=True)
    info = subprocess.run(["pdfinfo", str(out)], capture_output=True, text=True, check=True).stdout
    m = re.search(r"Pages:\s+(\d+)", info)
    pages = int(m.group(1)) if m else 0
    print(f"PDF -> {out}: {pages} pages ({out.stat().st_size} bytes)")
    if pages != 2:
        sys.exit(f"Expected 2 pages, got {pages}")

if __name__ == "__main__":
    main()
