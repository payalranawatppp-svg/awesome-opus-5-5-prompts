"""Four new Tooth Referral LinkedIn carousels (30 Nov 2026), each on a topic not used before and each with its own look:

  1  Analytics       "Do you know where every referral is right now?"   ink-navy + amber, canonical analytics crops
  2  Website form    "Your website's referral form sends an email. Then what?"   white + green, browser mock-ups
  3  Day-Prep        "Start the clinical day prepared, not searching."   night teal, pre-op screen mock-ups
  4  Network         "Referrals follow relationships."   warm cream + purple, network map

Rules applied (CLAUDE.md, toothreferral-messaging skill, user changes):
- staff names only Tanya, Amanda, Greg, Barbara; no doctors' names; offices Gentle Dental / St. Andrew's Family Dental
  (+ canonical analytics offices); patients may be named
- "general dentist", never GP; no EHR abbreviation; never "shared inbox"; no contact CTA (toothreferral.com / set up in about
  5 minutes); no red in our graphics (amber); never condescend to the front desk; both general dentists and specialists
- analytics numbers only from reel/public/analytics-ref (canonical crops + its numbers); ROI only as "potential"
- user deletions: no "Just Refer It" text (the logo's own tagline stays), no caption page, no "TASK" labels, PDFs < 30 MB
- render 4x, pages stored as JPEG q92 (4:4:4) -> one PDF per carousel + a zip of all four
"""
import html, json, os, subprocess, tempfile, zipfile
from PIL import Image
import img2pdf

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = '/home/user/awesome-opus-5-5-prompts/reel/public'
F = PUB + '/fonts'
E = html.escape
AREF = lambda f: f'file://{PUB}/analytics-ref/{f}'
LOGO = f'file://{PUB}/tr/logo.png'
XRAY = 'file://' + os.path.join(HERE, 'img', 'pano.png')

THEMES = {
 'ink':   dict(bg='radial-gradient(ellipse at 85% 90%, #2B2470 0%, transparent 55%), linear-gradient(165deg, #0E1428 0%, #0A0F1F 100%)',
              ink='#F3F5FF', sub='#BAC2E2', acc='#FFB020', acc2='#9C8CFF', dark=1, line='rgba(255,255,255,.14)', panel='rgba(255,255,255,.06)'),
 'paper': dict(bg='radial-gradient(ellipse at 90% 0%, #DDF4E8 0%, transparent 50%), linear-gradient(180deg, #FFFFFF 0%, #F3F7F4 100%)',
              ink='#10231B', sub='#41564C', acc='#1F9D6B', acc2='#6D4AE8', dark=0, line='#DCE7E0', panel='#FFFFFF'),
 'teal':  dict(bg='radial-gradient(ellipse at 15% 95%, #0F4A4A 0%, transparent 55%), linear-gradient(160deg, #0C1D21 0%, #08151A 100%)',
              ink='#EAF7F5', sub='#A6C8C3', acc='#2DD4BF', acc2='#B39DFF', dark=1, line='rgba(255,255,255,.13)', panel='rgba(255,255,255,.05)'),
 'cream': dict(bg='radial-gradient(ellipse at 85% 80%, #F3D9FF 0%, transparent 50%), linear-gradient(170deg, #FFF8EE 0%, #FCEFDD 100%)',
              ink='#22163D', sub='#5B4E70', acc='#6D4AE8', acc2='#E89D15', dark=0, line='#EADFCB', panel='#FFFFFF'),
}

CSS = '''
@font-face { font-family: J; src: url(file://F/plus-jakarta-sans-latin-800-normal.woff2); font-weight: 800; }
@font-face { font-family: J; src: url(file://F/plus-jakarta-sans-latin-700-normal.woff2); font-weight: 700; }
@font-face { font-family: I; src: url(file://F/inter-latin-500-normal.woff2); font-weight: 500; }
@font-face { font-family: I; src: url(file://F/inter-latin-600-normal.woff2); font-weight: 600; }
@font-face { font-family: I; src: url(file://F/inter-latin-700-normal.woff2); font-weight: 700; }
@font-face { font-family: I; src: url(file://F/inter-latin-800-normal.woff2); font-weight: 800; }
* { box-sizing: border-box; margin: 0; }
body { width: 1080px; height: 1350px; overflow: hidden; font-family: I; color: var(--ink); background: var(--bg); position: relative; }
.page { position: absolute; inset: 0; padding: 54px 68px 46px; display: flex; flex-direction: column; }
.top { display: flex; justify-content: space-between; align-items: center; }
.top img { height: 56px; } .dark .top img { filter: brightness(0) invert(1); }
.topic { font-weight: 700; font-size: 20px; color: var(--acc); display: flex; gap: 12px; align-items: center; }
.topic i { font-style: normal; color: var(--sub); font-weight: 600; }
h1 { font-family: J; font-weight: 800; font-size: 68px; line-height: 1.04; letter-spacing: -.03em; margin-top: 44px; }
h1 em { font-style: normal; color: var(--acc); }
.lead { margin-top: 20px; font-size: 27px; line-height: 1.42; color: var(--sub); font-weight: 500; max-width: 920px; }
.lead b { color: var(--ink); font-weight: 700; }
.stage { flex: 1; position: relative; margin-top: 30px; min-height: 0; }
.foot { margin-top: 18px; display: flex; justify-content: space-between; font-size: 20px; font-weight: 700; color: var(--acc); }
.shot { position: absolute; border-radius: 16px; overflow: hidden; background: #fff; box-shadow: 0 40px 80px rgba(10,10,40,.35), 0 8px 20px rgba(10,10,40,.18); border: 1.5px solid rgba(109,74,232,.25); }
.shot img { display: block; width: 100%; }
.chip { position: absolute; display: inline-flex; align-items: center; gap: 10px; padding: 14px 24px; border-radius: 999px; font-weight: 700; font-size: 24px; color: #fff; box-shadow: 0 14px 30px rgba(10,10,40,.28); white-space: nowrap; }
.amber { background: #E89D15; } .green { background: #1F9D6B; } .purple { background: #6D4AE8; } .teal { background: #0F9F8F; }
.ui { position: absolute; background: #fff; color: #17142A; border-radius: 20px; box-shadow: 0 40px 80px rgba(10,10,40,.32), 0 8px 20px rgba(10,10,40,.15); border: 1.5px solid rgba(109,74,232,.2); font-size: 21px; overflow: hidden; }
.ui h4 { font-family: I; font-weight: 800; font-size: 25px; }
.ui .mut { color: #6B6785; font-size: 17px; }
.uidark { background: #1A242F; color: #F1F5F9; border-color: rgba(255,255,255,.12); }
.uidark .mut { color: #9AA8B6; }
.pill { display: inline-block; padding: 5px 13px; border-radius: 999px; font-size: 16px; font-weight: 700; }
.list { display: flex; flex-direction: column; gap: 20px; }
.item { display: flex; gap: 20px; align-items: flex-start; font-size: 29px; line-height: 1.38; padding: 26px 28px; border-radius: 18px; background: var(--panel); border: 1.5px solid var(--line); }
.item .n { flex: none; width: 50px; height: 50px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 20px; color: #fff; background: var(--acc); }
.dark .item .n { color: #0A0F1F; }
.item b { font-weight: 700; }
.big { font-family: J; font-weight: 800; letter-spacing: -.03em; line-height: 1; }
.cta { display: inline-flex; align-items: center; gap: 14px; padding: 22px 34px; border-radius: 999px; font-size: 30px; font-weight: 800; background: var(--acc); color: #fff; }
.dark .cta { color: #0A0F1F; }
.av { flex: none; width: 40px; height: 40px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 15px; color: #fff; }
'''.replace('file://F', 'file://' + F)


def page(theme, topic, n, total, h1, lead, stage):
    t = THEMES[theme]
    vars_ = ';'.join(f'--{k}:{v}' for k, v in t.items() if k != 'dark')
    foot = 'Swipe →' if n < total else ''
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>'
            f'<body class="{"dark" if t["dark"] else ""}" style="{vars_}"><div class="page">'
            f'<div class="top"><img src="{LOGO}"><div class="topic">{E(topic)} <i>{n} / {total}</i></div></div>'
            f'<h1>{h1}</h1>' + (f'<p class="lead">{lead}</p>' if lead else '') +
            f'<div class="stage"><div class="inner" style="position:absolute;left:0;top:0;width:944px;height:100%;transform-origin:0 0">{stage}</div></div>'
            f'<div class="foot"><span>toothreferral.com</span><span>{foot}</span></div></div></body></html>')


def shot(src, left, top, width, rx=8, ry=-14, rz=0):
    return (f'<div class="shot" style="left:{left}px;top:{top}px;width:{width}px;transform:perspective(1800px) rotateX({rx}deg) rotateY({ry}deg) rotateZ({rz}deg)">'
            f'<img src="{src}"></div>')


def chip(text, left, top, tone='amber', rot=0):
    return f'<div class="chip {tone}" style="left:{left}px;top:{top}px;transform:rotate({rot}deg)">{text}</div>'


def items(rows, top=0):
    return (f'<div class="list" style="position:absolute;left:0;right:0;top:{top}px">'
            + ''.join(f'<div class="item"><span class="n">{i}</span><span>{r}</span></div>' for i, r in enumerate(rows, 1)) + '</div>')


# =================================================================================== 1 · ANALYTICS (ink)
A = 'Analytics'
ANALYTICS = [
 ('Do you know where every referral is <em>right now?</em>',
  'Last 30 days on one specialist office’s dashboard: <b>28 referrals received.</b> Each one is a patient someone is waiting to hear about.',
  '<div class="big" style="position:absolute;left:0;top:0;font-size:300px;color:var(--acc)">28</div>'
  '<div style="position:absolute;left:8px;top:300px;font-size:26px;font-weight:700;color:var(--sub)">referrals received · +27% vs the prior 30 days</div>'
  + shot(AREF('01-header-kpis.png'), 0, 380, 940, rx=8, ry=-10, rz=0)),
 ('Referrals rarely vanish. They <em>slip between steps.</em>',
  'A voicemail with no follow-up. A visit with no completion note. Nobody did anything wrong; the steps just live in different places.',
  shot(AREF('03-volume-funnel.png'), 20, 10, 900, rx=8, ry=12, rz=-1)
  + chip('Received 28 → Contacted 25 → Scheduled 20 → Completed 9', 60, 340, 'amber', -1)
  + chip('See the drop-off between every step', 330, 430, 'purple', 1)
  + '<div style="position:absolute;left:0;top:540px;width:940px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px">'
  + ''.join(f'<div style="padding:20px 22px;border-radius:18px;background:var(--panel);border:1.5px solid var(--line)"><div class="big" style="font-size:56px;color:var(--acc)">{v}</div><div style="margin-top:8px;font-size:19px;font-weight:600;color:var(--sub)">{k}</div></div>' for v, k in [('11%', 'drop-off · received to contacted'), ('20%', 'drop-off · contacted to scheduled'), ('55%', 'drop-off · scheduled to completed')]) + '</div>'),
 ('See how long each step <em>really takes.</em>',
  'Lifecycle clocks show the time from receipt to first contact, to scheduling and to completion, against the previous period.',
  '<div style="position:absolute;left:0;top:0;display:flex;gap:18px">'
  + ''.join(f'<div style="padding:20px 24px;border-radius:18px;background:var(--panel);border:1.5px solid var(--line)"><div class="big" style="font-size:66px;color:var(--acc)">{v}</div>'
            f'<div style="margin-top:8px;font-size:21px;font-weight:600;color:var(--sub)">{k}</div></div>'
            for v, k in [('3.7 h', 'to first contact'), ('16.9 h', 'to schedule'), ('10.3 d', 'to completion')]) + '</div>'
  + shot(AREF('04-lifecycle-clocks.png'), 0, 200, 940, rx=8, ry=-10, rz=0)
  + chip('Solid line: this period · dashed: the period before', 300, 630, 'purple', -1)),
 ('A to-do list <em>built from your own data.</em>',
  '<b>Needs attention</b> flags what is stuck and gives the fix in one click, so the team works the list instead of hunting for it.',
  shot(AREF('06-needs-staff.png'), 0, 0, 940, rx=8, ry=10, rz=-1)
  + chip('2 visits past date, no note → Mark complete', 40, 300, 'amber', -1)
  + chip('2 patients not reached → Re-assign', 120, 380, 'amber', 1)
  + chip('3 insurance requests over 48 h → Send reminder', 60, 460, 'purple', -1)),
 ('Referring patients? <em>You get your own view.</em>',
  'The <b>Sent</b> view is built for the general dentist’s office: where each patient went, and whether the loop was closed.',
  '<div style="position:absolute;left:0;width:940px;top:0;display:grid;grid-template-columns:1fr 1fr;gap:22px">'
  + ''.join(f'<div style="padding:30px;border-radius:22px;background:var(--panel);border:1.5px solid var(--line)">'
            f'<div style="font-size:30px;font-weight:800;color:{c}">{h}</div><div style="margin-top:6px;font-size:20px;color:var(--sub)">{s}</div>'
            + ''.join(f'<div style="margin-top:16px;padding:18px 20px;border-radius:14px;background:rgba(255,255,255,.07);font-size:24px;font-weight:600">{x}</div>' for x in xs) + '</div>'
            for h, s, c, xs in [('Received', 'for the specialist’s office', 'var(--acc)', ['Time to first contact', 'Case acceptance', 'Ghost rate', 'Needs attention']),
                                ('Sent', 'for the general dentist’s office', 'var(--acc2)', ['Recipient turnaround', 'Loop closure', 'Patient leakage', 'Most responsive offices'])])
  + '</div><div style="position:absolute;left:0;top:560px;width:940px;font-size:30px;font-weight:800;line-height:1.3">Same referrals. Both sides of the relationship.</div>'),
 ('Know where every referral stands. <em>Every day.</em>',
  'One dashboard for the whole team, whether you refer or receive. Export a PDF for the owner in one click.',
  shot(AREF('05-consultations.png'), 0, 250, 940, rx=8, ry=-10, rz=0)
  + '<div style="position:absolute;left:0;top:0;width:940px"><div style="font-size:30px;font-weight:800;line-height:1.25">Set up in about 5 minutes.</div>'
    '<div style="margin-top:12px;width:560px;font-size:22px;color:var(--sub);line-height:1.4">Funnel, clocks, consultations and staff responsiveness come from the referrals you already work.</div>'
    '<div class="cta" style="position:absolute;right:0;top:0">toothreferral.com</div></div>'),
]

# =================================================================================== 2 · WEBSITE FORM (paper)
def browser(inner, left, top, width, height, url='yourpractice.com/referrals', rx=6, ry=-10):
    return (f'<div class="ui" style="left:{left}px;top:{top}px;width:{width}px;height:{height}px;transform:perspective(1800px) rotateX({rx}deg) rotateY({ry}deg)">'
            '<div style="height:44px;background:#EEF1EF;display:flex;align-items:center;gap:8px;padding:0 16px;border-bottom:1px solid #DCE3DF">'
            + ''.join(f'<span style="width:12px;height:12px;border-radius:50%;background:{c}"></span>' for c in ['#C9D2CD', '#C9D2CD', '#C9D2CD'])
            + f'<span style="margin-left:14px;flex:1;background:#fff;border-radius:8px;padding:5px 12px;font-size:14px;color:#5D6B64">{url}</span></div>'
            f'<div style="padding:22px">{inner}</div></div>')


FIELD = lambda l, v='': (f'<div style="margin-top:16px"><div class="mut" style="font-weight:600">{l}</div>'
                         f'<div style="margin-top:6px;height:50px;border:1.5px solid #D5DDD8;border-radius:10px;padding:11px 14px;font-size:20px">{v}</div></div>')
TOG = lambda l, on=True: (f'<div style="display:flex;justify-content:space-between;align-items:center;padding:15px 0;border-bottom:1px solid #EEF1EF;font-size:20px;font-weight:600">{l}'
                          f'<span style="width:44px;height:24px;border-radius:999px;background:{"#1F9D6B" if on else "#CBD5D0"};position:relative">'
                          f'<span style="position:absolute;top:3px;{"right" if on else "left"}:3px;width:18px;height:18px;border-radius:50%;background:#fff"></span></span></div>')

WEB = 'Website referral form'
WEBFORM = [
 ('Your website’s referral form sends an email. <em>Then what?</em>',
  'Someone has to notice it, open it, retype it and call the other office back. Every step depends on a busy person catching it.',
  browser('<h4>Refer a patient</h4>' + FIELD('Patient name') + FIELD('Referring office') + FIELD('Reason for referral')
          + '<div style="margin-top:20px;display:inline-block;padding:12px 26px;border-radius:10px;background:#9AA6A0;color:#fff;font-weight:700">Submit</div>', 0, 0, 520, 560)
  + '<div class="ui" style="left:570px;top:40px;width:370px;padding:24px;transform:rotate(3deg)"><div class="mut" style="font-weight:700">Inbox · 1 new</div>'
    '<div style="margin-top:12px;font-weight:700">New form submission</div><div class="mut" style="margin-top:4px">from your website · no attachments</div>'
    '<div style="margin-top:14px;height:10px;border-radius:6px;background:#EEF1EF"></div><div style="margin-top:8px;height:10px;width:70%;border-radius:6px;background:#EEF1EF"></div></div>'
  + chip('Retype it', 600, 300, 'amber', -3) + chip('Call back', 740, 380, 'amber', 2) + chip('Find the X-rays', 610, 460, 'amber', -1)),
 ('A web form submits once <em>and stops.</em>',
  None,
  items(['<b>No case is created.</b> The details arrive as text someone has to move by hand.',
         '<b>No status.</b> The referring office can’t see if the patient was reached.',
         '<b>No files.</b> X-rays and insurance follow by email, fax or phone.',
         '<b>No history.</b> When someone is out, nobody knows what was already done.'], 0)
  + '<div style="position:absolute;left:0;top:700px;width:940px;font-size:32px;font-weight:800;line-height:1.3;color:var(--acc)">A system keeps working after the form is sent.</div>'),
 ('Put a referral form on your website that <em>starts a case.</em>',
  'Build it in the dashboard, preview it live, then copy one embed code onto your site.',
  '<div class="ui" style="left:0;top:0;width:530px;padding:28px;transform:perspective(1800px) rotateY(12deg)"><h4>Embed settings</h4><div class="mut" style="margin-top:4px">Referral web form for dental specialists</div>'
  + ''.join(TOG(l, on) for l, on in [('Tooth numbers', True), ('Chief complaint', True), ('Office map', True), ('Send a secure link to the patient', True), ('Upload information manually', False), ('Pediatric chart', False)])
  + '<div style="margin-top:20px;display:inline-block;padding:13px 24px;border-radius:10px;background:#1F9D6B;color:#fff;font-weight:700">Get embed code</div></div>'
  + '<div class="ui" style="left:570px;top:60px;width:370px;padding:24px;transform:perspective(1800px) rotateY(-12deg)"><div class="mut" style="font-weight:700">Live patient preview</div>'
    '<div style="margin-top:10px;font-weight:800;font-size:22px">St. Andrew’s Family Dental</div><div class="mut">Welcome! Send us your referral in a minute.</div>'
    '<div style="margin-top:10px;display:flex;flex-wrap:wrap;gap:6px">' + ''.join(f'<span class="pill" style="background:#E7F6EE;color:#15724F">{s}</span>' for s in ['Implants', 'Bone graft', 'IV sedation']) + '</div>'
    + FIELD('Patient name', 'Maria Ortiz') + FIELD('Tooth numbers', '#19') + FIELD('Chief complaint', 'Pain on chewing') + '</div>'),
 ('Every submission lands in your dashboard, <em>not an inbox.</em>',
  'It arrives as a new referral case, ready to work, and Analytics counts it as a website referral.',
  '<div class="ui" style="left:0;top:0;width:940px;padding:22px 24px"><div style="display:flex;justify-content:space-between"><h4>Incoming Referrals</h4><span class="pill" style="background:#EFEAFF;color:#5B3FD6">1 new</span></div>'
  + ''.join(f'<div style="display:grid;grid-template-columns:44px 1.3fr 1.7fr 1fr;gap:14px;align-items:center;padding:22px 12px;margin-top:10px;border-radius:12px;{"background:#E9F7EF;border:1.5px solid #1F9D6B" if h else "border:1.5px solid #EEF1EF"}">'
            f'<span class="av" style="background:{c}">{i}</span><span style="font-weight:700">{n}</span><span class="mut" style="font-size:16px">{o}</span>'
            f'<span class="pill" style="background:{pb};color:{pc};justify-self:start">{s}</span></div>'
            for i, n, o, s, h, c, pb, pc in [('MO', 'Maria Ortiz', 'Gentle Dental · via website form', 'New', 1, '#1F9D6B', '#E7F6EE', '#15724F'),
                                              ('MT', 'Michael Turner', 'Maple Grove Dental', 'Scheduled', 0, '#6D4AE8', '#EFEAFF', '#5B3FD6'),
                                              ('BS', 'Bob Smith', 'Riverside Family Dentistry', 'Left a Voicemail', 0, '#E89D15', '#FFF1D6', '#9A6400'),
                                              ('CR', 'Carla Reyes', 'Bright Smile Dental', 'Consultation Scheduled', 0, '#6D4AE8', '#EFEAFF', '#5B3FD6'),
                                              ('EH', 'Emma Hughes', 'Gentle Dental', 'Received', 0, '#1F9D6B', '#E7F6EE', '#15724F')]) + '</div>'
  + chip('Referral sources: Embed widget', 560, 560, 'green', -1)),
 ('Easier for the <em>referring office</em> too.',
  'The general dentist’s front desk sends everything in one go, and nobody has to call to check it arrived.',
  items(['<b>Tooth numbers and chief complaint</b> in the form, not in a phone message.',
         '<b>Upload information manually</b> when the office wants to add more detail.',
         '<b>A secure link</b> lets the patient add their own insurance details.'], 0)
  + '<div class="ui" style="left:120px;top:470px;width:700px;padding:24px"><h4>Referral for Maria Ortiz · #19</h4><div class="mut" style="margin-top:4px">From Gentle Dental to St. Andrew’s Family Dental</div>'
  + '<div style="margin-top:16px;display:flex;flex-wrap:wrap;gap:10px">' + ''.join(f'<span class="pill" style="background:{b};color:{c};font-size:18px;padding:8px 14px">{t}</span>' for t, b, c in [('Tooth #19', '#EFEAFF', '#5B3FD6'), ('Chief complaint: pain on chewing', '#EFEAFF', '#5B3FD6'), ('Secure insurance link sent ✓', '#E7F6EE', '#15724F')]) + '</div></div>'),
 ('Turn your website into a <em>referral source.</em>',
  'A form that starts a tracked case for your whole team. Set up in about 5 minutes.',
  browser('<div style="font-weight:800;font-size:24px">Refer a patient to St. Andrew’s Family Dental</div><div class="mut" style="margin-top:4px">Secure · arrives as a referral case</div>'
          + FIELD('Patient name', 'Maria Ortiz') + FIELD('Referring office', 'Gentle Dental')
          + FIELD('Tooth numbers', '#19') + '<div style="margin-top:20px;display:inline-block;padding:13px 26px;border-radius:10px;background:#1F9D6B;color:#fff;font-weight:700">Send referral</div>', 160, 0, 780, 560, 'standrewsfamilydental.com/refer', rx=4, ry=-8)
  + '<div class="cta" style="position:absolute;left:0;top:620px">toothreferral.com</div>'),
]

# =================================================================================== 3 · DAY-PREP (teal)
DP = 'Day-Prep Station'
SCHED = [('8:00', 'Maria Ortiz', 'Implant consultation · #19', 'Gentle Dental', 1), ('9:30', 'Michael Turner', 'Extraction consult · #30', 'Maple Grove Dental', 0),
         ('11:00', 'Bob Smith', 'Bone graft review', 'Riverside Family Dentistry', 0), ('1:30', 'Carla Reyes', 'Implant restoration · #8', 'Gentle Dental', 0)]
DARKUI = lambda inner, l, t, w, extra='': f'<div class="ui uidark" style="left:{l}px;top:{t}px;width:{w}px;{extra}">{inner}</div>'

DAYPREP = [
 ('7:45 AM. First patient at 8:00. <em>Is everything in one place?</em>',
  'The X-ray, the referral reason, the question for the referring office. Mornings shouldn’t start with a search.',
  '<div class="big" style="position:absolute;left:0;top:0;font-size:300px;color:var(--acc)">7:45</div>'
  + chip('Pano in an email', 0, 360, 'amber', -2) + chip('Note on a sticky', 330, 450, 'amber', 2) + chip('Question still unanswered', 40, 550, 'amber', -1)
  + chip('Referral reason in a fax', 500, 360, 'amber', 3) + chip('Who confirmed the patient?', 470, 640, 'amber', -2)),
 ('The <em>Provider’s Day-Prep Station.</em>',
  'Pick the provider and the date. Today’s scheduled patients, straight from your referrals, on one full screen.',
  DARKUI('<div style="display:flex;justify-content:space-between;align-items:center;padding:18px 22px;border-bottom:1px solid rgba(255,255,255,.1)"><h4>Provider’s Day-Prep Station</h4>'
         '<span class="pill" style="background:rgba(45,212,191,.15);color:#5EEAD4">Today · Mon, Dec 1</span></div>'
         + ''.join(f'<div style="display:grid;grid-template-columns:90px 1fr 1fr;gap:14px;align-items:center;font-size:23px;padding:28px 24px;{"background:rgba(45,212,191,.10)" if h else ""};border-bottom:1px solid rgba(255,255,255,.06)">'
                   f'<span style="font-weight:800;font-size:22px;color:{"#5EEAD4" if h else "#F1F5F9"}">{t}</span><span><b>{n}</b><div class="mut">{r}</div></span><span class="mut" style="text-align:right">Referred by {o}</span></div>'
                   for t, n, r, o, h in SCHED), 0, 0, 940)),
 ('Referral details and X-rays, <em>ready before the patient sits down.</em>',
  'Who referred the patient, what for, and the images, on the same screen the provider prepares from.',
  DARKUI('<div style="padding:20px 22px"><div class="mut" style="font-weight:700;letter-spacing:.04em">PATIENT &amp; REFERRING INFO</div>'
         '<div style="margin-top:14px;display:grid;grid-template-columns:1fr 1fr;gap:16px 24px;font-size:23px">'
         '<div><div class="mut">Patient</div><b>Maria Ortiz</b> <span class="pill" style="background:rgba(45,212,191,.15);color:#5EEAD4">Consultation</span></div>'
         '<div><div class="mut">Referring office</div><b>Gentle Dental</b></div><div><div class="mut">Referred for</div><b>Implant consultation · #19</b></div>'
         '<div><div class="mut">Referred by</div><b>Barbara, Gentle Dental</b></div></div></div>', 0, 0, 940)
  + DARKUI(f'<div style="padding:20px"><img src="{XRAY}" style="display:block;width:100%;border-radius:10px"><div class="mut" style="margin-top:12px">Panoramic X-ray · taken Nov 2026 · 1 of 2</div></div>',
           180, 300, 580, 'transform:perspective(1800px) rotateX(6deg)')
  + chip('Shared with both offices', 620, 600, 'teal', -2)),
 ('A question for the team? <em>Ask it right there.</em>',
  'Administrative Notes are private to your office. @mention a teammate and the answer waits on the case.',
  DARKUI('<div style="padding:20px 22px"><div style="display:flex;justify-content:space-between"><h4>Administrative notes</h4><span class="mut">company only</span></div>'
         '<div class="mut" style="margin-top:4px">Not shared with other companies.</div>'
         + ''.join(f'<div style="margin-top:14px;padding:14px 16px;border-radius:12px;background:rgba(255,255,255,.06)"><div class="mut">{w}</div><div style="margin-top:6px;font-size:23px;line-height:1.4">{b}</div></div>'
                   for w, b in [('Tanya · 7:41 AM', '<span style="color:#B39DFF;font-weight:700">@Amanda</span> Maria Ortiz confirmed for 8:00. Is the newest pano on her case?'),
                                ('Amanda · 7:44 AM', '<span style="color:#B39DFF;font-weight:700">@Tanya</span> Yes, Gentle Dental sent it yesterday. It’s attached, taken Nov 2026.'),
                                ('Greg · 7:46 AM', 'Room 2 is set up for her consultation.')])
         + '</div>', 0, 0, 940)
  + chip('Private · only your office', 600, 470, 'purple', 2)),
 ('Built for everyone <em>who touches the visit.</em>',
  None,
  items(['<b>The provider</b> sees the day, the reasons and the images on one screen.',
         '<b>The front desk</b> confirms patients and answers questions in notes, not hallways.',
         '<b>The assistant</b> knows which X-rays are new before the room is set up.',
         '<b>The referring office</b> gets the update through the case, not a phone call.'], 0)),
 ('Start the clinical day <em>prepared, not searching.</em>',
  'Day-Prep is part of every Tooth Referral account. Set up in about 5 minutes.',
  DARKUI(''.join(f'<div style="display:grid;grid-template-columns:90px 1fr;gap:12px;padding:20px 24px;border-bottom:1px solid rgba(255,255,255,.06)"><b style="color:#5EEAD4">{t}</b><span><b>{n}</b> <span class="mut">· {r}</span></span></div>'
                 for t, n, r, o, h in SCHED), 0, 0, 940, 'font-size:24px;transform:perspective(1800px) rotateX(8deg)')
  + '<div class="cta" style="position:absolute;left:290px;top:330px">toothreferral.com</div>'),
]

# =================================================================================== 4 · NETWORK (cream)
NW = 'Your referral network'


def network(w=940, h=520):
    nodes = [(470, 260, 'St. Andrew’s Family Dental', 'SA', '#6D4AE8', 64), (130, 90, 'Gentle Dental', 'GD', '#1F9D6B', 44), (810, 90, 'Maple Grove Dental', 'MG', '#1F9D6B', 44),
             (120, 430, 'Riverside Family Dentistry', 'RF', '#1F9D6B', 44), (820, 430, 'Bright Smile Dental', 'BS', '#1F9D6B', 44), (470, 470, 'Summit Dental Group', 'SD', '#E89D15', 40)]
    s = f'<svg width="{w}" height="{h}" style="position:absolute;left:0;top:0;overflow:visible">'
    for x, y, *_ in nodes[1:]:
        s += f'<line x1="470" y1="260" x2="{x}" y2="{y}" stroke="#6D4AE8" stroke-opacity=".35" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"/>'
    for x, y, name, ini, col, r in nodes:
        s += (f'<circle cx="{x}" cy="{y}" r="{r + 10}" fill="{col}" fill-opacity=".12"/><circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'
              f'<text x="{x}" y="{y + 7}" text-anchor="middle" font-family="I" font-weight="800" font-size="{20 if r > 50 else 16}" fill="#fff">{ini}</text>'
              f'<text x="{x}" y="{y + r + 34}" text-anchor="middle" font-family="I" font-weight="700" font-size="19" fill="#22163D">{E(name)}</text>')
    return s + '</svg>'


MSG = lambda who, off, txt, me, col: (f'<div style="display:flex;gap:12px;margin-top:16px;{"flex-direction:row-reverse" if me else ""}">'
                                      f'<span class="av" style="background:{col}">{who[0]}</span><div style="max-width:620px;padding:14px 18px;border-radius:16px;'
                                      f'background:{"#6D4AE8;color:#fff" if me else "#F4F1FB"}"><div style="font-size:14px;font-weight:700;opacity:.8">{who} · {off}</div>'
                                      f'<div style="margin-top:4px;font-size:22px;line-height:1.4">{txt}</div></div></div>')

NETWORK = [
 ('Referrals follow relationships. <em>Relationships follow communication.</em>',
  'The offices you hear from every week are the ones you talk to easily. Tooth Referral makes that the default, whether you refer or receive.',
  network()),
 ('Most offices only talk <em>when something goes wrong.</em>',
  'A missing X-ray, a patient who never called, an update nobody sent. The relationship lives in phone tag and faxes.',
  chip('“Did the patient ever call you?”', 0, 20, 'amber', -2) + chip('“Can you resend the X-rays?”', 400, 120, 'amber', 2)
  + chip('“We left a voicemail.”', 60, 230, 'amber', -1) + chip('“Who’s handling this one?”', 420, 340, 'amber', 1)
  + '<div style="position:absolute;left:0;width:940px;top:470px;font-size:30px;font-weight:700;line-height:1.4">Not because anyone is careless. Because the conversation has nowhere to live.</div>'),
 ('Invite your network <em>in minutes.</em>',
  'Send a ready-made invitation, add offices by hand or upload a list. Invited offices add you as a favorite.',
  '<div class="ui" style="left:0;top:0;width:600px;padding:28px;transform:perspective(1800px) rotateY(10deg)"><h4>Invite your Network</h4>'
  '<div class="mut" style="margin-top:4px">Copy the template email or add offices</div>'
  '<div style="margin-top:16px;padding:20px;border-radius:12px;background:#F7F4FD;font-size:21px;line-height:1.55">We now share referrals on Tooth Referral. Join us for:'
  + ''.join(f'<div style="margin-top:6px">✓ <b>{b}</b></div>' for b in ['Direct Collaboration', 'Centralized &amp; Secure', 'Real-Time Access', 'SEO &amp; Marketing']) + '</div>'
  '<div style="margin-top:16px;display:flex;gap:10px">' + ''.join(f'<span style="padding:9px 16px;border-radius:9px;border:1.5px solid #D9CCFB;color:#5B3FD6;font-weight:700;font-size:19px">{b}</span>' for b in ['Copy email', 'Manual entry', 'Upload CSV']) + '</div></div>'
  + chip('Connected Network Member', 560, 460, 'green', 2) + chip('Gentle Dental joined', 640, 545, 'purple', -2)),
 ('Connected offices <em>talk on the case.</em>',
  'Every message sits next to the patient it is about, for both offices, so nobody has to remember who said what.',
  '<div class="ui" style="left:0;top:0;width:940px;padding:22px 24px"><div style="display:flex;justify-content:space-between"><h4>Office Communication · Michael Turner</h4>'
  '<span class="pill" style="background:#E7F6EE;color:#15724F">● Connected Network Member</span></div>'
  + MSG('Greg', 'St. Andrew’s Family Dental', '<b style="color:#E9E2FF">@Barbara</b> Michael’s consult went well. The signed note is on the case.', True, '#6D4AE8')
  + MSG('Barbara', 'Gentle Dental', 'Thanks Greg! We’ll book his next cleaning after the procedure. Anything you need from us?', False, '#1F9D6B')
  + MSG('Greg', 'St. Andrew’s Family Dental', 'Just his latest bitewings, whenever you have them.', True, '#6D4AE8')
  + MSG('Barbara', 'Gentle Dental', 'Uploaded to the case just now.', False, '#1F9D6B') + '</div>'),
 ('See who you work with <em>most.</em>',
  'Top senders show which offices send you patients. In the Sent view, the general dentist sees the most responsive specialists.',
  shot(AREF('02-senders-procedures.png'), 0, 0, 940, rx=8, ry=-10, rz=0)
  + shot(AREF('07-outcomes-sources.png'), 0, 420, 940, rx=8, ry=10, rz=0)
  + chip('Click any office to see what they sent', 40, 320, 'purple', -1)
  + chip('Referral sources: Network · Embed widget · Manual', 330, 670, 'green', 1)),
 ('When everybody keeps talking, <em>it’s hard to forget you.</em>',
  'Build the relationship one case at a time. Set up in about 5 minutes.',
  '<div style="position:absolute;left:0;top:0;width:940px;height:600px">' + network() + '</div>'
  + '<div class="cta" style="position:absolute;left:300px;top:640px">toothreferral.com</div>'),
]

CAROUSELS = [
 ('1-Analytics-Where-Every-Referral-Stands', 'ink', A, ANALYTICS),
 ('2-Website-Form-That-Starts-A-Case', 'paper', WEB, WEBFORM),
 ('3-Day-Prep-Station-Start-The-Day-Prepared', 'teal', DP, DAYPREP),
 ('4-Referral-Network-Relationships', 'cream', NW, NETWORK),
]


FIT = "const st=document.querySelector('.stage'),inn=document.querySelector('.inner');const S=st.getBoundingClientRect();let L=1e9,T=1e9,R=-1e9,B=-1e9;inn.querySelectorAll(':scope > *').forEach(e=>{const r=e.getBoundingClientRect();L=Math.min(L,r.left);T=Math.min(T,r.top);R=Math.max(R,r.right);B=Math.max(B,r.bottom)});const w=R-L,h=B-T,s=Math.min(944/w,(S.height-8)/h,1.6);const x0=(944-w*s)/2,y0=Math.max(0,(S.height-h*s)/2);inn.style.transform=`translate(${x0-(L-S.left)*s}px,${y0-(T-S.top)*s}px) scale(${s})`;return s;"


def render(name, theme, topic, slides):
    tmp = tempfile.mkdtemp()
    paths = []
    for i, (h1, lead, stage) in enumerate(slides, 1):
        p = os.path.join(tmp, f's{i:02d}.html'); open(p, 'w').write(page(theme, topic, i, len(slides), h1, lead, stage)); paths.append(p)
    js = os.path.join(tmp, 'r.cjs'); rj = os.path.join(tmp, 'r.json')
    open(js, 'w').write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
        "const pg=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:4});const out=[];"
        f"for(const f of {json.dumps(paths)}){{await pg.goto('file://'+f);await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(150);"
        "await pg.evaluate(()=>{"+FIT+"});"
        ""
        "out.push(await pg.evaluate(()=>{const s=document.querySelector('.stage').getBoundingClientRect();const bad=[];"
        "document.querySelectorAll('.inner > *').forEach(e=>{const r=e.getBoundingClientRect();if(r.right>1080-40||r.left<28||r.bottom>s.bottom+6)bad.push([e.className||e.tagName,Math.round(r.left),Math.round(r.right),Math.round(r.bottom),Math.round(s.bottom)])});"
        "const l=document.querySelector('.lead');return {stageH:Math.round(s.height),bad,sc:0}}));"
        "await pg.screenshot({path:f.replace('.html','.png')});}"
        f"require('fs').writeFileSync('{rj}',JSON.stringify(out));await b.close()}})()")
    subprocess.run(['node', js], check=True)
    rep = json.load(open(rj))
    prev = os.path.join(HERE, 'preview'); os.makedirs(prev, exist_ok=True)
    jpgs = []
    for i, p in enumerate(paths, 1):
        j = os.path.join(prev, f'{name.split("-")[0]}-{i:02d}.jpg')
        Image.open(p.replace('.html', '.png')).convert('RGB').save(j, quality=88, subsampling=0, optimize=True); jpgs.append(j)
    pdf = os.path.join(HERE, f'ToothReferral-Carousel-{name}.pdf')
    open(pdf, 'wb').write(img2pdf.convert(jpgs, layout_fun=img2pdf.get_layout_fun((1080, 1350))))
    for i, r in enumerate(rep, 1):
        if r['bad'] or r['stageH'] < 380: print('  CHECK', name, i, r)
    print(name, len(slides), 'slides', round(os.path.getsize(pdf) / 1e6, 1), 'MB')
    return pdf


if __name__ == '__main__':
    pdfs = [render(*c) for c in CAROUSELS]
    z = os.path.join(HERE, 'ToothReferral-4-New-Carousels.zip')
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_STORED) as zf:
        for p in pdfs: zf.write(p, os.path.basename(p))
    print('zip', round(os.path.getsize(z) / 1e6, 1), 'MB')
