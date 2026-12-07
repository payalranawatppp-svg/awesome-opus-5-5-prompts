"""Word-for-word sales speech for business development associates (pediatric dentists).

Built from the pitch draft in build.py (same facts, same rules). Facts only from
https://pediatric.toothreferral.com/. Rules: no "GP", no "EHR", no "shared inbox", no doctors' names,
no red, never blame the front desk, ROI only as "potential / up to".

Run: python3 build_speech.py  ->  ToothReferral-Pediatric-Sales-Speech.pdf / .md
"""
import pathlib, subprocess, re, importlib.util

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("pitch", HERE / "build.py")
P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
NAME = "ToothReferral-Pediatric-Sales-Speech"

# Each part: (title, time, goal, [lines]); a line is ("say", text) or ("cue", text)
PARTS = [
    ("Introduction", "20 sec", "Be warm, be brief, ask for a moment.", [
        ("say", "Hi, this is [your name] with ToothReferral. Thanks for taking a moment."),
        ("say", "I work with pediatric practices on one thing: what happens to a referral after a general dentist sends it."),
        ("say", "Can I ask you two quick questions to see if this is even relevant for you?"),
        ("cue", "Wait for a yes. If they are busy, offer a better time and stop there."),
    ]),
    ("Discovery questions", "60 sec", "Let them describe the problem in their own words. Listen more than you talk.", [
        ("say", "When a general dentist refers a child to you today, how does it usually come in? A form on your website, a fax, an email, a phone call?"),
        ("cue", "Listen. Write down the words they use."),
        ("say", "And after it comes in, what usually slows things down before the child is scheduled?"),
        ("cue", "Most offices mention one of these: getting the insurance card from the parent, calling back and forth with the referring office, or keeping everyone updated. Remember which one they pick. That is where you spend your time next."),
        ("say", "That’s really common. Nobody is doing anything wrong. Your team is busy, and the tools simply stop too early. A web form stops at “submit.” Everything after that is phone calls and emails."),
    ]),
    ("The solution, problem by problem", "90 sec", "Talk only about the problems they mentioned. Use one sentence for the problem and one for the fix.", [
        ("say", "ToothReferral picks up where the form stops. Every referral becomes one case that your office and the referring office work on together. Let me show you what that means for what you just told me."),
        ("cue", "If they mentioned INSURANCE:"),
        ("say", "Your referral form can send the referring office straight to insurance submission, or ToothReferral emails the parent or caregiver a secure link to upload the card. So the insurance can be in before the child is even scheduled. No more calling the parent three times."),
        ("cue", "If they mentioned PHONE TAG or questions between offices:"),
        ("say", "Both offices message inside the referral. You can @mention anyone on either team, so a question about sedation, behavior or special needs gets answered right there, in context. No voicemails, and nobody texting from a personal phone."),
        ("cue", "If they mentioned KEEPING THE TEAM UPDATED:"),
        ("say", "Notes travel with the case for the whole office. If someone is out, the next person sees exactly what still needs to be done and picks it up. When you update the status, a note is generated in seconds that you can paste into your Practice Management Software."),
        ("cue", "If they mentioned LETTERS, FAXES or the doctor’s time:"),
        ("say", "Your team builds the letter from your own templates, routes it to the doctor, and the doctor signs with DocuSign. The signed letter goes to the referring dentist’s ToothReferral portal automatically. No fax, no email."),
        ("cue", "Then always close the loop with this:"),
        ("say", "And the referring dentist sees the whole case, with X-rays and documents in one timeline. When they can see the work you did, they keep sending you patients."),
    ]),
    ("Why it grows referrals", "30 sec", "Move from “saves time” to “brings patients”.", [
        ("say", "Here’s the part most practices don’t expect. ToothReferral is free for the general dentists who refer to you. You invite them in, instead of giving out your personal cell number."),
        ("say", "Once both teams are talking inside ToothReferral, referrals follow. Team members introduce colleagues, and new offices can connect with you just by being on the platform. One good relationship becomes a network."),
    ]),
    ("Value and pricing", "45 sec", "Say “potential”. Never promise a number.", [
        ("say", "Let me put it in numbers. If ToothReferral helps you complete just one extra case a month, at about a thousand dollars, that’s potentially twelve thousand dollars a year. The Solo Office plan is a hundred and fifty dollars a month, eighteen hundred a year."),
        ("say", "For comparison, a month of Google Ads at thirty dollars a day is about nine hundred dollars, and that only buys attention. ToothReferral helps you follow through on the referrals you already get."),
        ("say", "There are three plans. Solo Office is $150 a month for one location. Pro is $200 a month for up to two locations, with the advanced analytics dashboard and custom form fields. That’s our most popular plan. Enterprise starts at $350 a month for three or more locations, with role-based access, audit trails, custom onboarding and a dedicated account manager."),
        ("cue", "Name only the plan that fits them. One location: Solo Office. Two: Pro. Three or more: Enterprise."),
    ]),
    ("The ask", "20 sec", "Ask for one clear next step: the free trial.", [
        ("say", "Every plan starts with a free 30-day trial. You don’t need a new website. You build your referral form in ToothReferral, and your website team swaps in the code. It takes about two minutes to paste."),
        ("say", "Would it make sense to start the trial this week, so you can see it with your own referrals?"),
        ("cue", "Then stop talking and wait for the answer."),
    ]),
]

OBJECTIONS = [
    ("“We already have a referral form.”",
     "That’s great, and you keep the same spot on your website. The difference is what happens after “submit.” Your form stays, but now it starts a case both offices can work on, with insurance, messages and letters in one place."),
    ("“It’s too expensive.”",
     "I understand. The Solo Office plan is $150 a month. One extra completed case a month could cover it many times over, and the trial is free for 30 days, so you can judge it on your own referrals."),
    ("“Our referring dentists won’t sign up for another tool.”",
     "It’s free for them, and it saves them phone calls too. They can see the status and get your signed letters without chasing you."),
    ("“We don’t have time to set it up.”",
     "You build the form in ToothReferral, and your website team pastes the prepared code. It takes about two minutes. No new website needed."),
    ("“Is it secure?”",
     "Yes. Messaging is HIPAA-compliant on every plan."),
    ("“We have more than one office.”",
     "Pro covers up to two locations with multi-office workflow. Enterprise covers three or more, with role-based access and a dedicated account manager."),
    ("“Let me think about it.”",
     "Of course. What would you want to see to feel sure? The 30-day trial is free, so you can try it with real referrals before deciding anything."),
]

DOS = [
    "Ask before you tell. Let them name the problem first.",
    "Talk about their problem, not every feature.",
    "Always say “general dentist” or “referring office” in full, never an abbreviation.",
    "Problems come from busy days and old tools. Never suggest the front desk is doing it wrong.",
    "Say “potentially” or “could” about money. Never promise a number.",
    "End every call with one clear next step: the free 30-day trial.",
]

SHORT = ("Hi, this is [your name] with ToothReferral. Most pediatric practices take referrals through a web form, "
         "and the form stops at “submit.” After that it’s calling parents for insurance and phone tag with the "
         "referring office. ToothReferral turns every referral into one case both offices share: the parent uploads "
         "insurance through a secure link, both teams message inside the referral, and signed letters go back "
         "automatically. It’s free for the general dentists who refer to you and starts at $150 a month for your "
         "office, with a free 30-day trial. Would it be worth trying with your own referrals?")

esc = P.esc
EXTRA = """
@page{size:Letter;margin:.55in .65in .6in}
.pg{width:auto;height:auto;padding:0;overflow:visible;page-break-after:auto}
.part{break-inside:avoid-page;border:1px solid #dde6ee;border-radius:14px;padding:14px 18px 10px;margin-bottom:12px}
.ph{display:flex;align-items:baseline;gap:10px;margin-bottom:2px}
.ph .num{font-family:Jakarta;font-weight:800;font-size:15pt;color:#f0a51c}
.ph h2{margin:0;font-size:14pt}
.ph .t{margin-left:auto;font-size:8.6pt;font-weight:700;color:#0f8a7e;background:#e6f5f2;border-radius:20px;padding:2px 10px;white-space:nowrap}
.goal{font-size:9.2pt;color:#5a6b80;margin-bottom:8px}
.line{font-size:11.3pt;line-height:1.55;margin:0 0 8px;padding-left:14px;border-left:3px solid #0f8a7e}
.cue{font-size:9pt;font-weight:600;color:#8a5a00;background:#fff3d9;border-radius:8px;padding:5px 10px;margin:0 0 8px;display:block}
.cue:before{content:"COACH NOTE \\00b7 ";font-weight:800;letter-spacing:.6px}
.obj{break-inside:avoid;display:grid;grid-template-columns:1fr 2fr;gap:14px;padding:8px 0;border-bottom:1px solid #eef2f6;font-size:10pt}
.obj b{font-size:10.2pt}
.dos li{font-size:10pt;margin:0 0 5px 18px}
.sec{break-before:page}
.keep{break-inside:avoid}
"""


def html():
    parts = ""
    for i, (t, tm, goal, lines) in enumerate(PARTS, 1):
        body = "".join(f'<p class="line">{esc(x)}</p>' if k == "say" else f'<span class="cue">{esc(x)}</span>' for k, x in lines)
        parts += (f'<div class="part"><div class="ph"><span class="num">{i}</span><h2>{esc(t)}</h2>'
                  f'<span class="t">{tm}</span></div><div class="goal">Goal: {esc(goal)}</div>{body}</div>')
    objs = "".join(f'<div class="obj"><b>{esc(q)}</b><span>{esc(a)}</span></div>' for q, a in OBJECTIONS)
    plans = "".join(
        f'<div class="plan{" pop" if pop else ""}">{"<span class=badge>MOST POPULAR</span>" if pop else ""}'
        f'<h3>{n}</h3><div class="who">{who}</div><div class="price">{pr}<span> {per}</span></div>'
        f'<ul>{"".join(f"<li>{esc(x)}</li>" for x in feats)}</ul></div>'
        for n, pr, per, who, pop, feats in P.PLANS)
    return f"""<!doctype html><html><head><meta charset=utf-8><style>{P.CSS}{EXTRA}</style></head><body><div class="pg">
<div class="hero"><div class="kick">Sales speech · Business development team · Pediatric dentists</div>
<h1>The ToothReferral<br>sales speech</h1>
<p class="lead">Word-for-word lines to say, with coach notes on when to pause, ask and listen. About 4–5 minutes in full. Lines in the teal bar are spoken; amber notes are for you only.</p></div>
<div class="kick">Before you call</div>
<div class="note" style="margin-bottom:14px"><b>The one idea to get across:</b> a form stops at “submit.” ToothReferral keeps the referral moving between both offices until the child is back at their dental home. Replace [your name] with your own name.</div>
{parts}
<div class="sec"></div>
<div class="kick">7 · Handling common objections</div>
<div style="margin-bottom:16px">{objs}</div>
<div class="keep"><div class="kick">8 · Pricing to keep in front of you</div>
<div class="plans">{plans}</div>
<div class="note">Free for referring dentists. Every plan starts with a free 30-day trial.</div></div>
<div class="keep"><div class="kick">9 · The 30-second version (voicemail or busy front desk)</div>
<div class="say"><p>{esc(SHORT)}</p></div></div>
<div class="keep"><div class="kick">10 · Do’s for every call</div>
<ul class="dos">{''.join(f'<li>{esc(x)}</li>' for x in DOS)}</ul></div>
<div class="close" style="margin-top:14px"><div class="q">{esc(P.CLOSE)}</div><div class="u">Free 30-day trial · toothreferral.com</div></div>
</div></body></html>"""


def md():
    L = ["# The ToothReferral sales speech (pediatric dentists)", "",
         "Word-for-word lines for business development associates. *Italic lines are coach notes, not spoken.*", ""]
    for i, (t, tm, goal, lines) in enumerate(PARTS, 1):
        L += [f"## {i}. {t} ({tm})", f"Goal: {goal}", ""]
        L += [(f"> {x}" if k == "say" else f"*{x}*") + "\n" for k, x in lines]
    L += ["## 7. Handling common objections", ""] + [f"- **{q}** {a}" for q, a in OBJECTIONS]
    L += ["", "## 8. Pricing", ""]
    for n, pr, per, who, pop, feats in P.PLANS:
        L += [f"**{n}: {pr.replace('<span>','').replace('</span>','')}{per}**{' (most popular)' if pop else ''}. {who}.", *[f"- {x}" for x in feats], ""]
    L += ["Free for referring dentists. Every plan starts with a free 30-day trial.", "",
          "## 9. The 30-second version", "", f"> {SHORT}", "", "## 10. Do's for every call", ""] + [f"- {x}" for x in DOS]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    h, m = html(), md()
    for t in (h, m):
        bad = [b for b in [r"\bGP\b", r"\bEHR\b", r"shared inbox", r"\bDr\.?\s+[A-Z]"] if re.search(b, t)]
        if bad:
            raise SystemExit(f"Rule check failed: {bad}")
    src = HERE / f"{NAME}.html"; src.write_text(h)
    (HERE / f"{NAME}.md").write_text(m)
    js = HERE / "_pdf.cjs"
    js.write_text(f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('{src.as_uri()}',{{waitUntil:'networkidle'}});await p.evaluate(()=>document.fonts.ready);
await p.pdf({{path:'{HERE / f"{NAME}.pdf"}',format:'Letter',printBackground:true,preferCSSPageSize:true,displayHeaderFooter:true,
headerTemplate:'<span></span>',footerTemplate:'<div style="width:100%;font-size:9px;font-family:Arial,sans-serif;color:#8a99ab;padding:0 .65in;display:flex;justify-content:space-between"><span>ToothReferral · Sales speech for the business development team</span><span><span class=pageNumber></span> / <span class=totalPages></span></span></div>'}});
await b.close();}})();""")
    subprocess.run(["node", str(js)], check=True)
    js.unlink(); src.unlink()
    print("ok")
