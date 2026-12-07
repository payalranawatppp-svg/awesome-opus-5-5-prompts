"""Monthly cost sheet for ToothReferral outreach: cold calling + cold LinkedIn DMs.

Figures from the user (7 Dec 2026). Assumption: 22 working days a month. No red (amber instead).
Run: python3 build.py  ->  ToothReferral-Outreach-Cost-Sheet.pdf
"""
import pathlib, subprocess

HERE = pathlib.Path(__file__).resolve().parent
FONTS = (HERE.parents[1] / "reel/public/fonts").as_uri()
NAME = "ToothReferral-Outreach-Cost-Sheet"

CALLING, LINKEDIN, AIRCALL, NITESH = 450, 100, 50, 400
TOTAL = CALLING + LINKEDIN + AIRCALL + NITESH
DAYS = 22
CALLS_LO, CALLS_HI = 50 * DAYS, 60 * DAYS
CALL_CH = CALLING + AIRCALL
PER_CALL_HI, PER_CALL_LO = CALL_CH / CALLS_LO, CALL_CH / CALLS_HI

CSS = f"""
@font-face{{font-family:Inter;font-weight:400;src:url({FONTS}/inter-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:600;src:url({FONTS}/inter-latin-600-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:700;src:url({FONTS}/inter-latin-700-normal.woff2)}}
@font-face{{font-family:Jakarta;font-weight:800;src:url({FONTS}/plus-jakarta-sans-latin-800-normal.woff2)}}
@page{{size:Letter;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Inter,sans-serif;color:#13233a;font-size:10.5pt;line-height:1.45}}
.pg{{width:8.5in;height:11in;padding:.5in .6in;position:relative;page-break-after:always;overflow:hidden}}
.pg:last-child{{page-break-after:auto}}
h1{{font-family:Jakarta;font-weight:800;font-size:25pt;line-height:1.1}}
h2{{font-family:Jakarta;font-weight:800;font-size:14pt;margin-bottom:8px}}
.kick{{font-size:8.4pt;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:#0f8a7e;margin:16px 0 7px}}
.hero{{background:linear-gradient(135deg,#0d2a3f,#0f5d63);color:#fff;border-radius:18px;padding:22px 26px;display:flex;justify-content:space-between;align-items:center}}
.hero .kick{{color:#7fe3d4;margin:0 0 6px}}
.hero p{{color:#d6ecef;margin-top:8px;font-size:10.5pt;max-width:4.3in}}
.tot{{text-align:right}}.tot b{{font-family:Jakarta;font-size:40pt;display:block;line-height:1}}.tot span{{color:#7fe3d4;font-size:10pt}}
.cards{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}}
.c{{border:1px solid #dde6ee;border-radius:14px;padding:12px 13px}}
.c .v{{font-family:Jakarta;font-weight:800;font-size:20pt}}
.c .v small{{font-family:Inter;font-weight:600;font-size:9pt;color:#5a6b80}}
.c .n{{font-weight:700;font-size:10.2pt}}.c .d{{font-size:8.8pt;color:#5a6b80}}
.c.a{{border-top:4px solid #0f8a7e}}.c.b{{border-top:4px solid #3b6fd8}}.c.x{{border-top:4px solid #7a5cd6}}.c.s{{border-top:4px solid #f0a51c}}
/* flow */
.flow{{border:1px solid #dde6ee;border-radius:16px;padding:14px 14px 12px;background:#fafcfd}}
.lane{{display:flex;align-items:stretch;gap:0;margin-bottom:10px}}
.lab{{writing-mode:vertical-rl;transform:rotate(180deg);font-size:8.4pt;font-weight:800;letter-spacing:1px;color:#fff;border-radius:10px;padding:8px 5px;text-align:center;margin-right:8px}}
.step{{flex:1;background:#fff;border:1.5px solid #dde6ee;border-radius:12px;padding:9px 10px;font-size:8.9pt;color:#3c4d63}}
.step b{{display:block;color:#13233a;font-size:9.6pt;margin-bottom:2px}}
.ar{{width:22px;display:flex;align-items:center;justify-content:center;color:#8a99ab;font-size:15pt;font-weight:700}}
.goal{{background:#0f8a7e;border-color:#0f8a7e;color:#e6f5f2}}.goal b{{color:#fff}}
.l1 .lab{{background:#0f8a7e}}.l1 .step:not(.goal){{border-color:#bfe5df}}
.l2 .lab{{background:#3b6fd8}}.l2 .step:not(.goal){{border-color:#c9d8f6}}
.base{{display:flex;gap:10px;margin-top:2px}}
.base div{{flex:1;border-radius:10px;padding:8px 11px;font-size:8.9pt}}
.base .ni{{background:#f0ecfb;color:#4b3a8f}}.base .ac{{background:#fff3d9;color:#8a5a00}}
table{{width:100%;border-collapse:collapse;font-size:10pt}}
th{{text-align:left;font-size:8.4pt;letter-spacing:.8px;text-transform:uppercase;color:#5a6b80;border-bottom:2px solid #dde6ee;padding:7px 6px}}
td{{padding:8px 6px;border-bottom:1px solid #eef2f6;vertical-align:top}}
td.r,th.r{{text-align:right;white-space:nowrap}}
tr.t td{{border-top:2px solid #13233a;border-bottom:0;font-weight:800;font-size:11.5pt}}
.dot{{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:7px}}
.bar{{display:flex;height:26px;border-radius:8px;overflow:hidden;margin:4px 0 6px}}
.bar div{{white-space:nowrap;display:flex;align-items:center;justify-content:center;color:#fff;font-size:8.6pt;font-weight:700}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}
.box{{border:1px solid #dde6ee;border-radius:14px;padding:13px 15px}}
.box h3{{font-size:11pt;margin-bottom:6px}}
.box p,.box li{{font-size:9.6pt;color:#3c4d63}}
.box li{{margin:0 0 4px 16px}}
.big{{font-family:Jakarta;font-weight:800;font-size:19pt;color:#0f8a7e}}
.note{{font-size:8.8pt;color:#5a6b80;margin-top:8px}}
.ft{{position:absolute;bottom:.28in;left:.6in;right:.6in;display:flex;justify-content:space-between;font-size:8pt;color:#8a99ab}}
"""


def m(x):
    return f"${x:,.0f}"


def html():
    pct = lambda x: x / TOTAL * 100
    p1 = f"""<section class="pg">
<div class="hero"><div><div class="kick">Cost sheet · ToothReferral outreach</div>
<h1>Cold calling + cold<br>LinkedIn DMs</h1>
<p><b>{m(TOTAL)} a month</b> buys about <b>{CALLS_LO:,}–{CALLS_HI:,} researched calls</b> plus a LinkedIn DM to every connection that accepts. Both channels lead to one next step: a <b>free 30-day trial</b>.</p></div>
<div class="tot"><b>{m(TOTAL)}</b><span>total per month</span></div></div>

<div class="kick">1 · Where the money goes (per month)</div>
<div class="cards">
<div class="c a"><div class="n">Cold calling</div><div class="d">Alveena</div><div class="v">{m(CALLING)}<small> /mo</small></div></div>
<div class="c s"><div class="n">Aircall</div><div class="d">Calling software</div><div class="v">{m(AIRCALL)}<small> /mo</small></div></div>
<div class="c b"><div class="n">Cold LinkedIn DMs</div><div class="d">Suchitra's account</div><div class="v">{m(LINKEDIN)}<small> /mo</small></div></div>
<div class="c x"><div class="n">Nitesh</div><div class="d">Shared across both channels</div><div class="v">{m(NITESH)}<small> /mo</small></div></div>
</div>
<div class="bar">
<div style="width:{pct(CALLING)}%;background:#0f8a7e">Cold calling 45%</div>
<div style="width:{pct(AIRCALL)}%;background:#f0a51c">5%</div>
<div style="width:{pct(LINKEDIN)}%;background:#3b6fd8">10%</div>
<div style="width:{pct(NITESH)}%;background:#7a5cd6">Nitesh 40%</div></div>

<div class="kick">2 · How it works (workflow)</div>
<div class="flow">
<div class="lane l1"><div class="lab">COLD CALLING</div>
<div class="step"><b>1. Research</b>Find the office and learn about it before calling.</div><div class="ar">›</div>
<div class="step"><b>2. Call</b>Alveena calls through Aircall: 50–60 calls a day.</div><div class="ar">›</div>
<div class="step"><b>3. Conversation</b>Ask about their referral problems, then explain the fix.</div><div class="ar">›</div>
<div class="step goal"><b>4. Result</b>A sale or a free-trial sign-up.</div></div>
<div class="lane l2"><div class="lab">LINKEDIN DMs</div>
<div class="step"><b>1. Connect</b>Send connection requests from Suchitra's account.</div><div class="ar">›</div>
<div class="step"><b>2. Accepted</b>Only accepted connections can be messaged.</div><div class="ar">›</div>
<div class="step"><b>3. Send the DM</b>A short, problem-first message to each new connection.</div><div class="ar">›</div>
<div class="step goal"><b>4. Result (CTA)</b>Free-trial sign-up.</div></div>
<div class="base"><div class="ni"><b>Nitesh ({m(NITESH)}):</b> one shared cost that supports both channels.</div>
<div class="ac"><b>Aircall ({m(AIRCALL)}):</b> the phone system for the calling channel only.</div></div>
</div>
<div class="kick">3 · What to track each month</div>
<div class="two">
<div class="box"><h3>Cold calling</h3><ul><li>Calls made</li><li>Conversations (someone answered and talked)</li><li>Free-trial sign-ups and sales</li><li>Cost per sign-up = {m(CALL_CH)} ÷ sign-ups</li></ul></div>
<div class="box"><h3>LinkedIn DMs</h3><ul><li>Connection requests sent</li><li>Accepted connections</li><li>DMs sent and replies</li><li>Cost per sign-up = {m(LINKEDIN)} ÷ sign-ups</li></ul></div>
</div>
<div class="ft"><span>ToothReferral · Outreach cost sheet</span><span>1 / 2</span></div></section>"""

    p2 = f"""<section class="pg">
<div class="kick" style="margin-top:0">4 · Full breakdown</div>
<table>
<tr><th>Item</th><th>Who / what</th><th>What it covers</th><th class="r">Per month</th></tr>
<tr><td><span class="dot" style="background:#0f8a7e"></span>Cold calling</td><td>Alveena</td><td>50–60 researched calls a day. Goal: a sale or a free-trial sign-up.</td><td class="r">{m(CALLING)}</td></tr>
<tr><td><span class="dot" style="background:#f0a51c"></span>Aircall</td><td>Software</td><td>The phone system used to make the calls.</td><td class="r">{m(AIRCALL)}</td></tr>
<tr><td><span class="dot" style="background:#3b6fd8"></span>Cold LinkedIn DMs</td><td>Suchitra's account</td><td>Connection requests, then a DM to everyone who accepts. CTA: free-trial sign-up.</td><td class="r">{m(LINKEDIN)}</td></tr>
<tr><td><span class="dot" style="background:#7a5cd6"></span>Nitesh</td><td>Shared</td><td>Shared cost across both channels.</td><td class="r">{m(NITESH)}</td></tr>
<tr class="t"><td colspan="3">Total</td><td class="r">{m(TOTAL)}</td></tr>
</table>

<div class="kick">5 · Cost by channel</div>
<div class="two">
<div class="box"><h3>Cold calling channel</h3>
<p>Alveena {m(CALLING)} + Aircall {m(AIRCALL)}</p><div class="big">{m(CALL_CH)} / month</div>
<ul style="margin-top:6px"><li>50–60 calls a day × {DAYS} working days = <b>{CALLS_LO:,}–{CALLS_HI:,} calls a month</b></li>
<li>Cost per call: about <b>${PER_CALL_LO:.2f}–${PER_CALL_HI:.2f}</b></li></ul></div>
<div class="box"><h3>LinkedIn DM channel</h3>
<p>Suchitra's account</p><div class="big">{m(LINKEDIN)} / month</div>
<ul style="margin-top:6px"><li>The number of DMs depends on how many connection requests are accepted.</li>
<li>Cost per DM = $100 ÷ DMs sent that month (more accepted connections = cheaper per DM).</li></ul></div>
</div>
<p class="note">Nitesh ({m(NITESH)}) is shared, so it is not split between the two channels above.</p>

<div class="kick">6 · What it takes to pay for itself</div>
<div class="box">
<p style="color:#13233a;margin-bottom:8px">Each new customer pays ToothReferral every month. To cover the {m(TOTAL)} monthly cost:</p>
<table>
<tr><th>If new customers choose</th><th class="r">Price</th><th class="r">Customers to cover {m(TOTAL)}</th></tr>
<tr><td>Solo Office (1 office)</td><td class="r">$150 / month</td><td class="r"><b>7</b></td></tr>
<tr><td>Pro (2 offices)</td><td class="r">$200 / month</td><td class="r"><b>5</b></td></tr>
<tr><td>Enterprise (3+ offices)</td><td class="r">from $350 / month</td><td class="r"><b>3</b></td></tr>
</table>
<p class="note">Customers keep paying after the first month, so every customer won adds to the monthly revenue going forward. A free-trial sign-up counts once it becomes a paying customer.</p></div>

<p class="note">Assumption: {DAYS} working days a month. All figures are monthly, in US dollars.</p>
<div class="ft"><span>ToothReferral · Outreach cost sheet</span><span>2 / 2</span></div></section>"""
    return f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{p1}{p2}</body></html>"


if __name__ == "__main__":
    src = HERE / f"{NAME}.html"; src.write_text(html())
    js = HERE / "_pdf.cjs"
    js.write_text(f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.setViewportSize({{width:816,height:1056}});
await p.goto('{src.as_uri()}',{{waitUntil:'networkidle'}});await p.evaluate(()=>document.fonts.ready);
await p.pdf({{path:'{HERE / f"{NAME}.pdf"}',format:'Letter',printBackground:true,preferCSSPageSize:true}});
const n=await p.$$('.pg');for(let i=0;i<n.length;i++)await n[i].screenshot({{path:'{HERE}/_check'+(i+1)+'.png'}});
const o=await p.evaluate(()=>[...document.querySelectorAll('.pg')].map(s=>{{const ft=s.querySelector('.ft').getBoundingClientRect().top;let mx=0;
s.querySelectorAll(':scope > *:not(.ft)').forEach(e=>mx=Math.max(mx,e.getBoundingClientRect().bottom));return [Math.round(mx-s.getBoundingClientRect().top),Math.round(ft-s.getBoundingClientRect().top)]}}));
console.log('content vs footer:',JSON.stringify(o));await b.close();}})();""")
    subprocess.run(["node", str(js)], check=True)
    js.unlink(); src.unlink()
    print("ok")
