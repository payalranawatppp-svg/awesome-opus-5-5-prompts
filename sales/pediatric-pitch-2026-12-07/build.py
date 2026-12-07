"""Problem-first sales pitch for ToothReferral (pediatric page), as PDF + MD.

Facts come only from https://pediatric.toothreferral.com/ (client page, 7 Dec 2026).
Vejay's rules: no "GP", no "EHR", no "shared inbox", no doctors' names, no red (amber instead),
never blame the front desk, ROI only as "potential / up to".

Run: python3 build.py   ->  ToothReferral-Pediatric-Sales-Pitch.pdf / .md
"""
import pathlib, subprocess, re

HERE = pathlib.Path(__file__).resolve().parent
FONTS = (HERE.parents[1] / "reel/public/fonts").as_uri()
NAME = "ToothReferral-Pediatric-Sales-Pitch"

OPENER = [
    "Quick question: when a general dentist refers a child to you, what happens after they press “submit”?",
    "For most pediatric practices, the web form is where the system ends. After that it’s phone calls, "
    "chasing the parent for the insurance card, faxes, emails, and a referring office that never hears back.",
    "Nobody is doing anything wrong. Your team is busy, and the tools simply stop too early.",
    "ToothReferral picks up where the form stops. It turns every referral into one case that your office "
    "and the referring office work on together, from the first click until the child goes back to their dental home.",
]

# (problem, what happens today, how ToothReferral solves it)
PROBLEMS = [
    ("Chasing insurance cards by phone",
     "Your team calls the parent, waits, calls again. The visit can’t be scheduled until the card arrives.",
     "Your referral form can send the referring office straight to insurance submission, or ToothReferral "
     "emails the parent or caregiver a secure link to upload the card. Insurance can arrive before the child is "
     "even scheduled."),
    ("Phone tag between the two offices",
     "Questions about sedation, behavior or special needs bounce between voicemails and personal cell phones.",
     "Cloud messages live inside the referral. @mention any staff member at either office and answer the question "
     "in context. No personal texting, so work stays at work."),
    ("Notes that live on one person’s desk",
     "When that person is out, nobody knows what still needs to be done.",
     "Notes travel with the case, company-wide. Anyone on the team can see the next step and act on it, with no downtime."),
    ("Retyping the same notes twice",
     "Updates get typed once for the referral and again into the Practice Management Software (PMS).",
     "Update the referral status and a note is generated within seconds, ready to copy and paste into your PMS. "
     "Set a reminder for when to follow up with the family."),
    ("Letters sent by fax and email",
     "Correspondence is written, printed, signed, scanned and sent, and sometimes lost.",
     "Build letters from your own templates with smart phrases, route them from support staff to the doctor, "
     "and sign with the built-in DocuSign integration. Signed letters move automatically to the referring "
     "dentist’s ToothReferral portal. No emails."),
    ("Your work buried in the chart",
     "The referring dentist never sees what was done, so the relationship goes quiet.",
     "Every case shows all documents and X-rays in one timeline that can be viewed without downloading. "
     "The referring office downloads as much or as little as they want."),
]

JOURNEY = [
    ("Referral arrives", "Your professional referral page welcomes referring dentists, shows accepted insurance and "
     "your main pediatric services. Its built-in form makes referring easy and helps search visibility."),
    ("Family is ready", "A secure email asks the parent or caregiver for the child’s insurance, before scheduling."),
    ("Teams stay in sync", "Both offices message inside the referral. Questions get answered in context."),
    ("Loop closed", "Correspondence transfers automatically, and the referring dentist stays informed as the child "
     "returns to their dental home."),
]

PLANS = [
    ("Solo Office", "$150", "/month", "A single-office pediatric practice", False,
     ["1 office location", "Unlimited referrals sent and received", "HIPAA-compliant messaging",
      "Real-time referral tracking", "Pre-populated referral forms", "Email and chat support"]),
    ("Pro", "$200", "/month", "Growing across two offices", True,
     ["Everything in Solo Office", "Up to 2 office locations", "Multi-office workflow management",
      "Advanced analytics dashboard", "Custom referral form fields"]),
    ("Enterprise", "<span>from </span>$350", "/month", "Multi-location pediatric groups", False,
     ["3 or more office locations", "Role-based access controls", "Complete audit trails",
      "Custom onboarding and training", "Dedicated account manager", "API access"]),
]

QA = [
    ("Do referring dentists pay?", "No. ToothReferral is free for referring dentists. You invite them in."),
    ("Do we need a new website?", "No. You replace the form in your referral section with the embed code. "
     "Your website team pastes the prepared code in about 2 minutes."),
    ("Is the messaging secure?", "Yes. Messaging is HIPAA-compliant, on every plan."),
    ("Can we try it first?", "Yes. Every plan starts with a free 30-day trial."),
    ("We have two offices.", "That’s the Pro plan ($200/month): up to 2 locations and multi-office workflow."),
]

SHORT = ("Most pediatric practices accept referrals with a basic form, and the form stops at “submit.” "
         "ToothReferral keeps going: insurance comes in from the family before scheduling, both offices message "
         "inside the referral instead of playing phone tag, notes and signed letters move automatically, and the "
         "referring dentist sees the whole case. It’s free for them, $150 a month for you, and one extra "
         "case a month can cover it many times over. Start with a free 30-day trial.")

CLOSE = "Don’t just accept referrals. Build a system that multiplies them."


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


CSS = f"""
@font-face{{font-family:Inter;font-weight:400;src:url({FONTS}/inter-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:500;src:url({FONTS}/inter-latin-500-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:600;src:url({FONTS}/inter-latin-600-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:700;src:url({FONTS}/inter-latin-700-normal.woff2)}}
@font-face{{font-family:Jakarta;font-weight:800;src:url({FONTS}/plus-jakarta-sans-latin-800-normal.woff2)}}
@page{{size:Letter;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Inter,sans-serif;color:#13233a;font-size:10.6pt;line-height:1.5;background:#fff}}
.pg{{width:8.5in;height:11in;padding:.55in .65in .5in;position:relative;page-break-after:always;overflow:hidden}}
.pg:last-child{{page-break-after:auto}}
h1{{font-family:Jakarta;font-weight:800;font-size:27pt;line-height:1.1;letter-spacing:-.5px}}
h2{{font-family:Jakarta;font-weight:800;font-size:16pt;margin:0 0 8px;letter-spacing:-.2px}}
.kick{{font-size:8.6pt;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#0f8a7e;margin-bottom:6px}}
.lead{{font-size:11.5pt;color:#3c4d63;margin-top:10px}}
.hero{{background:linear-gradient(135deg,#0d2a3f,#0f5d63);color:#fff;border-radius:18px;padding:26px 30px;margin-bottom:20px}}
.hero .kick{{color:#7fe3d4}}
.hero .lead{{color:#d6ecef}}
.say{{border-left:4px solid #f0a51c;background:#fff8ea;border-radius:0 12px 12px 0;padding:14px 18px;margin:6px 0 18px}}
.say p{{margin:0 0 7px;font-size:11pt}}
.say p:last-child{{margin:0}}
.tag{{display:inline-block;font-size:8pt;font-weight:700;color:#8a5a00;background:#ffe6b3;border-radius:20px;padding:2px 9px;margin-bottom:8px}}
.prob{{display:grid;grid-template-columns:1fr 1.55fr;gap:0;border:1px solid #dde6ee;border-radius:12px;margin-bottom:9px;overflow:hidden}}
.prob .l{{background:#f4f7fa;padding:11px 14px}}
.prob .r{{padding:11px 14px}}
.prob h3{{font-size:10.8pt;font-weight:700;margin-bottom:3px}}
.prob .n{{color:#f0a51c;font-weight:800;margin-right:5px}}
.prob .today{{font-size:9.4pt;color:#5a6b80}}
.prob .fix{{font-size:9.8pt}}
.prob .fix b{{color:#0f8a7e}}
.jr{{display:grid;grid-template-columns:repeat(4,1fr);gap:9px;margin:4px 0 18px}}
.jr div{{border:1px solid #dde6ee;border-radius:12px;padding:11px 12px;font-size:9.2pt;color:#3c4d63}}
.jr b{{display:block;color:#13233a;font-size:10.2pt;margin:3px 0 3px}}
.jr i{{font-style:normal;display:inline-grid;place-items:center;width:22px;height:22px;border-radius:50%;background:#0f8a7e;color:#fff;font-weight:700;font-size:9pt}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}
.box{{border:1px solid #dde6ee;border-radius:14px;padding:14px 16px}}
.roi td{{padding:4px 0;font-size:10pt}}
.roi td:last-child{{text-align:right;font-weight:700}}
.roi tr.tot td{{border-top:1px solid #dde6ee;padding-top:7px;color:#0f8a7e;font-size:11pt}}
.big{{font-family:Jakarta;font-weight:800;font-size:24pt;color:#0f8a7e;line-height:1}}
.cmp{{display:flex;justify-content:space-between;align-items:baseline;padding:7px 0;border-bottom:1px dashed #dde6ee;font-size:10pt}}
.cmp:last-child{{border:0}}
.cmp b{{font-size:12pt;white-space:nowrap;margin-left:10px}}
.cmp small{{display:block;color:#5a6b80;font-size:8.6pt}}
.plans{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:6px 0 16px}}
.plan{{border:1px solid #dde6ee;border-radius:16px;padding:16px 15px;position:relative}}
.plan.pop{{border:2px solid #0f8a7e;box-shadow:0 6px 18px rgba(15,138,126,.14)}}
.plan .badge{{position:absolute;top:-11px;left:15px;background:#0f8a7e;color:#fff;font-size:7.8pt;font-weight:700;border-radius:20px;padding:3px 10px;letter-spacing:.4px}}
.plan h3{{font-size:12.5pt;font-weight:700}}
.plan .who{{font-size:8.8pt;color:#5a6b80;min-height:26px}}
.plan .price{{font-family:Jakarta;font-weight:800;font-size:22pt;margin:6px 0 8px}}
.plan .price span{{white-space:nowrap;font-family:Inter;font-weight:500;font-size:9.5pt;color:#5a6b80}}
.plan li{{list-style:none;font-size:9.2pt;padding:3px 0 3px 18px;position:relative}}
.plan li:before{{content:"";position:absolute;left:2px;top:8px;width:8px;height:5px;border-left:2px solid #0f8a7e;border-bottom:2px solid #0f8a7e;transform:rotate(-45deg)}}
.note{{font-size:9.4pt;color:#3c4d63;background:#eef8f6;border-radius:12px;padding:11px 15px;margin-bottom:16px}}
.steps{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-bottom:16px}}
.steps div{{background:#f4f7fa;border-radius:12px;padding:11px 13px;font-size:9.3pt;color:#3c4d63}}
.steps b{{display:block;color:#13233a;font-size:10.2pt;margin-bottom:2px}}
.qa{{margin-bottom:14px}}
.qa div{{display:grid;grid-template-columns:190px 1fr;padding:6px 0;border-bottom:1px solid #eef2f6;font-size:9.8pt}}
.qa b{{display:block}}
.close{{background:linear-gradient(135deg,#0d2a3f,#0f5d63);color:#fff;border-radius:16px;padding:18px 22px}}
.close .q{{font-family:Jakarta;font-weight:800;font-size:15pt;line-height:1.25}}
.close .u{{color:#7fe3d4;font-weight:600;margin-top:6px}}
.ft{{position:absolute;bottom:.28in;left:.65in;right:.65in;display:flex;justify-content:space-between;font-size:8pt;color:#8a99ab}}
"""


def footer(n):
    return f'<div class="ft"><span>ToothReferral · Pediatric sales pitch</span><span>{n} / 4</span></div>'


def html():
    p1 = f"""<section class="pg">
<div class="hero"><div class="kick">Sales pitch · Pediatric dentists</div>
<h1>A form stops at “submit.”<br>A referral journey keeps going.</h1>
<p class="lead">A problem-first talk track. Open with the question, walk through the problems the office already feels, then show the price.</p></div>
<div class="kick">1 · Open with this (about 30 seconds)</div>
<div class="say">{''.join(f'<p>{esc(x)}</p>' for x in OPENER)}</div>
<div class="kick">2 · The problems they already have, and the fix</div>
<span class="tag">Ask: “Which of these happens in your office?” Then spend time on the ones they nod at.</span>
{''.join(f'<div class="prob"><div class="l"><h3><span class="n">{i+1}</span>{esc(a)}</h3><div class="today">{esc(b)}</div></div><div class="r fix"><b>Fix:</b> {esc(c)}</div></div>' for i,(a,b,c) in enumerate(PROBLEMS[:3]))}
{footer(1)}</section>"""

    p2 = f"""<section class="pg">
{''.join(f'<div class="prob"><div class="l"><h3><span class="n">{i+4}</span>{esc(a)}</h3><div class="today">{esc(b)}</div></div><div class="r fix"><b>Fix:</b> {esc(c)}</div></div>' for i,(a,b,c) in enumerate(PROBLEMS[3:]))}
<div class="kick" style="margin-top:16px">3 · The whole journey in four steps</div>
<div class="jr">{''.join(f'<div><i>{i+1}</i><b>{esc(a)}</b>{esc(b)}</div>' for i,(a,b) in enumerate(JOURNEY))}</div>
<div class="kick">4 · Why it grows referrals, not just tracks them</div>
<div class="say"><p>It starts with one general dentist and your office. Inside ToothReferral, both teams join the conversation: front desks, office managers and assistants message each other with @mentions instead of calling.</p>
<p>As offices talk, referrals follow. Team members introduce colleagues, and new offices can connect with you just by being on the platform. One relationship becomes a growing network of referring practices.</p></div>
{footer(2)}</section>"""

    plans = "".join(
        f'<div class="plan{" pop" if pop else ""}">{"<span class=badge>MOST POPULAR</span>" if pop else ""}'
        f'<h3>{n}</h3><div class="who">{who}</div><div class="price">{pr}<span> {per}</span></div>'
        f'<ul>{"".join(f"<li>{esc(x)}</li>" for x in feats)}</ul></div>'
        for n, pr, per, who, pop, feats in PLANS)
    p3 = f"""<section class="pg">
<div class="kick">5 · The numbers (say “potential”)</div>
<div class="two">
<div class="box"><h2 style="font-size:12.5pt">One extra referral a month</h2>
<table class="roi" width="100%">
<tr><td>Extra completed cases</td><td>1 / month</td></tr>
<tr><td>Production per case (example)</td><td>$1,000</td></tr>
<tr><td>Potential extra production per year</td><td>$12,000</td></tr>
<tr><td>Solo Office subscription per year</td><td>$1,800</td></tr>
<tr class="tot"><td>Potential after subscription</td><td>$10,200</td></tr></table>
<p style="font-size:8.6pt;color:#5a6b80;margin-top:6px">Sedation and full-mouth cases often run $1,000–$5,000. One $1,000 case is about 6.7× the monthly fee.</p></div>
<div class="box"><h2 style="font-size:12.5pt">Compared with other ways to grow</h2>
<div class="cmp"><span>ToothReferral<small>Referral follow-through and office relationships</small></span><b>from $150</b></div>
<div class="cmp"><span>Google Ads<small>$30/day × 30 days of media spend</small></span><b>$900</b></div>
<div class="cmp"><span>Daily Instagram videos<small>15 hours of time at $50/hour</small></span><b>$750</b></div>
<p style="font-size:8.6pt;color:#5a6b80;margin-top:6px">Ads buy attention. Videos take time. ToothReferral supports follow-through.</p></div>
</div>
<div class="kick" style="margin-top:20px">6 · Pricing: one subscription, one shared platform</div>
<div class="plans">{plans}</div>
<div class="note"><b>Say this:</b> “Instead of giving your personal cell number to referring dentists, you invite them to join you on ToothReferral, and it’s free for them. Every plan starts with a free 30-day trial.”</div>
{footer(3)}</section>
<section class="pg">
<div class="kick">7 · Getting started (no new website needed)</div>
<div class="steps">
<div><b>1. Sign up</b>Start the free 30-day trial at ToothReferral.com.</div>
<div><b>2. Build the referral form</b>Create the practice’s form in ToothReferral and copy the embed code.</div>
<div><b>3. Send the code</b>The website team swaps it into the referral section. About 2 minutes to paste.</div></div>
<div class="kick">8 · Quick answers</div>
<div class="qa">{''.join(f'<div><b>{esc(q)}</b>{esc(a)}</div>' for q,a in QA)}</div>
<div class="kick">9 · If you only have 60 seconds</div>
<div class="say"><p>{esc(SHORT)}</p></div>
<div class="close"><div class="q">{esc(CLOSE)}</div><div class="u">Free 30-day trial · toothreferral.com</div></div>
{footer(4)}</section>"""
    return f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{p1}{p2}{p3}</body></html>"


def md():
    L = ["# ToothReferral for pediatric dentists: problem-first sales pitch", "",
         "## 1. Open with this (about 30 seconds)", ""] + [f"> {x}\n>" for x in OPENER] + ["",
         "## 2. The problems they already have, and the fix", "",
         "Ask: \"Which of these happens in your office?\" Spend time on the ones they nod at.", ""]
    for i, (a, b, c) in enumerate(PROBLEMS, 1):
        L += [f"**{i}. {a}.** Today: {b}", f"- **Fix:** {c}", ""]
    L += ["## 3. The journey in four steps", ""] + [f"{i}. **{a}:** {b}" for i, (a, b) in enumerate(JOURNEY, 1)]
    L += ["", "## 4. Why it grows referrals",
          "", "One general dentist and your office start talking inside ToothReferral. Team members introduce colleagues, "
          "and new offices connect just by being on the platform. One relationship becomes a network.", "",
          "## 5. The numbers (potential)", "",
          "- One extra $1,000 case a month: up to $12,000 a year in extra production.",
          "- Solo Office costs $1,800 a year, so potentially $10,200 after the subscription (about 6.7x the monthly fee per case).",
          "- Compare: Google Ads about $900 a month ($30/day); daily Instagram videos about $750 of time (15 h at $50/h).", "",
          "## 6. Pricing", ""]
    for n, pr, per, who, pop, feats in PLANS:
        L += [f"**{n}: {pr}{per}**{' (most popular)' if pop else ''}. {who}.", *[f"- {x}" for x in feats], ""]
    L += ["Free for referring dentists. Every plan starts with a free 30-day trial.", "",
          "## 7. Getting started", "", "1. Sign up at ToothReferral.com (free 30-day trial).",
          "2. Build the referral form in ToothReferral and copy the embed code.",
          "3. The website team swaps it into the referral section (about 2 minutes).", "",
          "## 8. Quick answers", ""] + [f"- **{q}** {a}" for q, a in QA]
    L += ["", "## 9. If you only have 60 seconds", "", SHORT, "", f"**{CLOSE}** Free 30-day trial at toothreferral.com.", ""]
    return "\n".join(L)


BANNED = [r"\bGP\b", r"\bEHR\b", r"shared inbox", r"\bDr\.?\s+[A-Z]", r"#(?:ff0000|e5|d32f2f|ff2d3a)"]


def check(text):
    bad = [b for b in BANNED if re.search(b, text, re.I if "inbox" in b else 0)]
    if bad:
        raise SystemExit(f"Rule check failed: {bad}")


if __name__ == "__main__":
    h = html()
    m = md()
    check(h); check(m)
    (HERE / f"{NAME}.html").write_text(h)
    (HERE / f"{NAME}.md").write_text(m)
    js = HERE / "_pdf.cjs"
    js.write_text(f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();
const p=await b.newPage();await p.goto('{(HERE / f"{NAME}.html").as_uri()}',{{waitUntil:'networkidle'}});
await p.evaluate(()=>document.fonts.ready);
await p.pdf({{path:'{HERE / f"{NAME}.pdf"}',format:'Letter',printBackground:true,preferCSSPageSize:true}});
await p.setViewportSize({{width:816,height:1056}});
const n=await p.$$('.pg');for(let i=0;i<n.length;i++){{await n[i].screenshot({{path:'{HERE}/_check'+(i+1)+'.png'}});}}
// overflow check
const o=await p.evaluate(()=>[...document.querySelectorAll('.pg')].map(s=>{{const ft=s.querySelector('.ft').getBoundingClientRect().top;
let m=0;s.querySelectorAll(':scope > *:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom));return [Math.round(m),Math.round(ft)]}}));
console.log('content-bottom vs footer-top per page:',JSON.stringify(o));await b.close();}})();""")
    subprocess.run(["node", str(js)], check=True)
    js.unlink()
    (HERE / f"{NAME}.html").unlink()
    print("ok")
