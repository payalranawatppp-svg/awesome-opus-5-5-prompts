"""Ten feature carousels (7 Dec 2026), one feature each, from 10-Carousel-Topics.md. Same engine as
carousels/new-topics-2026-11-30/build.py (page shell, 4x render, auto-fit stage, JPEG q90 pages -> PDF), new looks per carousel.

Rules (Vejay + user): staff only Tanya, Amanda, Greg, Barbara; no doctors' names (roles only); offices Gentle Dental (general
dentist) / St. Andrew's Family Dental (specialist) + demo offices; "general dentist" never GP; never "EHR" (write electronic
health record); never "shared inbox"; no contact CTA (toothreferral.com / set up in about 5 minutes); no red in our graphics
(amber); never condescend to the front desk (human error, not fault); both offices; one message per post; claim only listed
features; no "Just Refer It" text (logo tagline only); no caption page; no TASK labels; each PDF < 30 MB.
"""
import html, importlib.util, os, re, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('engine', os.path.join(HERE, '..', 'new-topics-2026-11-30', 'build.py'))
B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
B.HERE = HERE
B.CSS += '''
.ui { box-shadow: 0 14px 30px rgba(10,10,40,.16), 0 3px 8px rgba(10,10,40,.10) !important; font-size: 23px !important; }
.dark .ui:not(.uidark) { box-shadow: 0 14px 34px rgba(0,0,0,.45) !important; }
.ui h4 { font-size: 28px !important; } .ui .mut { font-size: 18px !important; }
.chip { box-shadow: 0 8px 18px rgba(10,10,40,.20) !important; }
.dark .ck { color: #0A0F1F !important; }
'''
E = html.escape
page, chip, items = B.page, B.chip, B.items
PANO = 'file://' + os.path.abspath(os.path.join(HERE, '..', 'new-topics-2026-11-30', 'img', 'pano.png'))

B.THEMES.update({
 'slate': dict(bg='radial-gradient(ellipse at 80% 90%, #0E3A52 0%, transparent 55%), linear-gradient(165deg, #111A24 0%, #0B1118 100%)',
               ink='#EEF6FB', sub='#A9BCCB', acc='#38BDF8', acc2='#B39DFF', dark=1, line='rgba(255,255,255,.13)', panel='rgba(255,255,255,.05)'),
 'sand':  dict(bg='radial-gradient(ellipse at 90% 10%, #FFE7B8 0%, transparent 50%), linear-gradient(175deg, #FFFBF3 0%, #FBF1DE 100%)',
               ink='#2A1F0E', sub='#6B5A40', acc='#B36B00', acc2='#6D4AE8', dark=0, line='#EFDFC2', panel='#FFFFFF'),
 'plum':  dict(bg='radial-gradient(ellipse at 80% 85%, #4B2A9E 0%, transparent 55%), linear-gradient(160deg, #1D1240 0%, #130B2C 100%)',
               ink='#F5F1FF', sub='#C9BEF0', acc='#C4B5FD', acc2='#5EEAD4', dark=1, line='rgba(255,255,255,.14)', panel='rgba(255,255,255,.06)'),
 'mint':  dict(bg='radial-gradient(ellipse at 10% 0%, #CDF3EC 0%, transparent 50%), linear-gradient(180deg, #F7FDFB 0%, #EAF7F3 100%)',
               ink='#0E2620', sub='#46605A', acc='#0F8F80', acc2='#6D4AE8', dark=0, line='#D3ECE6', panel='#FFFFFF'),
 'sky':   dict(bg='radial-gradient(ellipse at 90% 0%, #DCE8FF 0%, transparent 55%), linear-gradient(180deg, #FAFCFF 0%, #EEF3FC 100%)',
               ink='#0F1B33', sub='#4A5878', acc='#2563EB', acc2='#1F9D6B', dark=0, line='#DCE4F3', panel='#FFFFFF'),
 'graphite': dict(bg='radial-gradient(ellipse at 15% 90%, #3B2F6B 0%, transparent 55%), linear-gradient(165deg, #19181F 0%, #111016 100%)',
               ink='#F4F3F8', sub='#B7B4C8', acc='#A78BFA', acc2='#FBBF24', dark=1, line='rgba(255,255,255,.13)', panel='rgba(255,255,255,.05)'),
})

# --------------------------------------------------------------------------------------------- small UI kit
P, G, AM, AMS = '#6D4AE8', '#1F9D6B', '#E89D15', '#FFF1D6'
STAFF = {'Barbara': ('B', G, 'Front Desk · Gentle Dental'), 'Tanya': ('T', P, 'Front Desk · St. Andrew’s'),
         'Amanda': ('A', '#8B5CF6', 'Office Manager · St. Andrew’s'), 'Greg': ('G', '#0F9F8F', 'Front Desk · St. Andrew’s')}


def card(inner, l, t, w, dark=False, extra='', pad=26):
    return f'<div class="ui{" uidark" if dark else ""}" style="left:{l}px;top:{t}px;width:{w}px;padding:{pad}px;{extra}">{inner}</div>'


def av(name, size=44):
    ini, col, _ = STAFF[name]
    return (f'<span style="flex:none;width:{size}px;height:{size}px;border-radius:50%;background:{col};color:#fff;display:inline-flex;'
            f'align-items:center;justify-content:center;font-weight:800;font-size:{int(size * .4)}px">{ini}</span>')


def pill(t, bg='#EFEAFF', fg='#5B3FD6', fs=17):
    return f'<span class="pill" style="background:{bg};color:{fg};font-size:{fs}px;white-space:nowrap">{t}</span>'


STATUS = {'New': ('#EFEAFF', '#5B3FD6'), 'Received': ('#E7F6EE', '#15724F'), 'Left a Voicemail': (AMS, '#9A6400'),
          'Consultation Scheduled': ('#E6F0FF', '#1D4ED8'), 'Scheduled': ('#E6F0FF', '#1D4ED8'), 'Completed': ('#E7F6EE', '#15724F'),
          'Consultation Completed': ('#E7F6EE', '#15724F'), 'Declined Appointment': (AMS, '#9A6400'), 'Unable to Contact': (AMS, '#9A6400')}
st = lambda s, fs=16: pill(s, *STATUS.get(s, ('#EFEAFF', '#5B3FD6')), fs=fs)


STAFF_ROLE = {'Amanda': 'Office Manager', 'Tanya': 'Front Desk', 'Greg': 'Front Desk', 'Barbara': 'Front Desk'}


def head(title, sub=None, right=''):
    return (f'<div style="display:flex;justify-content:space-between;align-items:center;gap:12px"><div><h4>{title}</h4>'
            + (f'<div class="mut" style="margin-top:3px">{sub}</div>' if sub else '') + f'</div>{right}</div>')


def big(text, size, top=0, left=0, color='var(--acc)'):
    return f'<div class="big" style="position:absolute;left:{left}px;top:{top}px;font-size:{size}px;color:{color}">{text}</div>'


def note(text, top, left=0, width=940, size=30, color='var(--ink)'):
    return f'<div style="position:absolute;left:{left}px;top:{top}px;width:{width}px;font-size:{size}px;font-weight:800;line-height:1.3;color:{color}">{text}</div>'


def cta(top, left=0):
    return f'<div class="cta" style="position:absolute;left:{left}px;top:{top}px">toothreferral.com</div>'


def close(line, checks=(), top=0):
    rows = ''.join(f'<div style="display:flex;gap:16px;align-items:center;padding:20px 24px;border-radius:18px;background:var(--panel);border:1.5px solid var(--line);font-size:27px;font-weight:600">'
                   f'<span class="ck" style="flex:none;width:44px;height:44px;border-radius:50%;background:var(--acc);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800">✓</span>{c}</div>' for c in checks)
    return (note(line, top, size=34) + f'<div style="position:absolute;left:0;top:{top + 130}px;width:940px;display:flex;flex-direction:column;gap:16px">{rows}</div>'
            + cta(top + 150 + 100 * len(checks)))


# ============================================================================================== 1 · PRE-OP VIEWER (slate)
def dp_bar():
    return ('<div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap;padding:16px 20px;border-bottom:1px solid rgba(255,255,255,.1)">'
            '<b style="font-size:22px">Provider’s Day-Prep Station</b>'
            + ''.join(f'<span style="padding:7px 12px;border-radius:8px;background:#2A3442;font-size:17px">{x}</span>' for x in ['Provider ▾', 'Today', 'Maria Ortiz · Consultation ▾'])
            + '</div>')


INFO = ('<div class="mut" style="font-weight:700;letter-spacing:.04em">PATIENT &amp; REFERRING INFO</div>'
        '<div style="margin-top:12px;display:grid;grid-template-columns:1fr 1fr;gap:14px 22px;font-size:21px">'
        '<div><div class="mut">Patient name</div><b>Maria Ortiz</b></div><div><div class="mut">DOB</div><b>03/14/1962</b></div>'
        '<div><div class="mut">Referring office</div><b>Gentle Dental</b></div><div><div class="mut">Referred by</div><b>Barbara</b></div>'
        '<div style="grid-column:1/3"><div class="mut">Referred for</div><b>Implant consultation · #19</b></div></div>')
VIEWER = (f'<div style="position:relative;padding:18px 56px"><img src="{PANO}" style="display:block;width:100%;border-radius:10px">'
          '<span style="position:absolute;left:8px;top:45%;width:36px;height:36px;border-radius:50%;background:#2A3442;display:flex;align-items:center;justify-content:center">‹</span>'
          '<span style="position:absolute;right:8px;top:45%;width:36px;height:36px;border-radius:50%;background:#2A3442;display:flex;align-items:center;justify-content:center">›</span></div>'
          '<div style="display:flex;gap:10px;justify-content:center;padding-bottom:16px">'
          f'<img src="{PANO}" style="width:96px;border-radius:6px;outline:3px solid #8B5CF6"><img src="{PANO}" style="width:96px;border-radius:6px;opacity:.55;filter:hue-rotate(160deg)"></div>')
NOTES = ('<div style="display:flex;justify-content:space-between"><b style="font-size:21px">Administrative notes (company only)</b></div>'
         '<div class="mut" style="margin-top:4px">Not shared with other companies.</div>'
         + ''.join(f'<div style="margin-top:12px;padding:12px 14px;border-radius:10px;background:rgba(255,255,255,.06)"><div class="mut">{w}</div><div style="margin-top:4px;font-size:20px;line-height:1.4">{b}</div></div>'
                   for w, b in [('Tanya · 7:40 AM', '<span style="color:#B39DFF;font-weight:700">@Amanda</span> Is this the newest pano for Maria Ortiz?'),
                                ('Amanda · 7:43 AM', '<span style="color:#B39DFF;font-weight:700">@Tanya</span> Yes, Gentle Dental sent it yesterday, taken Nov 2026.')]))

C1 = ('Pre-op viewer', 'slate', [
 ('The 3 things a provider should never have to <em>ask for</em> before a patient sits down.', None,
  items(['<b>The X-ray</b>, the newest one, not last year’s.', '<b>The reason</b> the referring office sent the patient.',
         '<b>The referring office</b>, and who to ask if something is missing.'])),
 ('All three exist. They just live in <em>different places.</em>',
  'So someone walks to the front desk, opens an email, or calls the other office. Nobody did anything wrong; the information was simply scattered.',
  chip('X-ray in an email', 0, 0, 'amber', -2) + chip('Reason on a fax page', 420, 60, 'amber', 2) + chip('Referring office in a voicemail', 40, 150, 'amber', -1)
  + chip('Question on a sticky note', 470, 230, 'amber', 1) + note('The provider waits. The patient waits.', 360, size=32)),
 ('Today’s patients, from your referrals, <em>on one screen.</em>',
  'Pick the provider and the date. The Day-Prep Station shows each scheduled patient with their referral.',
  card(dp_bar() + ''.join(f'<div style="display:grid;grid-template-columns:90px 1fr auto;gap:14px;align-items:center;padding:22px 20px;border-bottom:1px solid rgba(255,255,255,.06);{"background:rgba(56,189,248,.10)" if i == 0 else ""}">'
                          f'<b style="font-size:23px;color:{"#7DD3FC" if i == 0 else "#F1F5F9"}">{t}</b><span style="font-size:22px"><b>{n}</b><div class="mut">{r}</div></span><span class="mut">{o}</span></div>'
                          for i, (t, n, r, o) in enumerate([('8:00', 'Maria Ortiz', 'Implant consultation · #19', 'Gentle Dental'), ('9:30', 'Michael Turner', 'Extraction consult · #30', 'Maple Grove Dental'),
                                                            ('11:00', 'Bob Smith', 'Bone graft review', 'Riverside Family Dentistry'), ('1:30', 'Carla Reyes', 'Implant restoration · #8', 'Gentle Dental')])),
       0, 0, 940, True, pad=0)),
 ('The referral and the X-ray, <em>side by side.</em>',
  'Patient and referring info on the left. The image viewer in the middle, with arrows and thumbnails for every X-ray on the case.',
  card(INFO, 0, 0, 380, True) + card(VIEWER, 410, 0, 530, True, pad=0)),
 ('A question for the team? Ask it <em>right next to the image.</em>',
  'Administrative Notes open beside the viewer. @mention a teammate and the answer waits there. The other office never sees them.',
  card(NOTES, 0, 0, 940, True) + chip('Private · only your office', 560, 330, 'purple', 2)),
 ('Prepared before the patient <em>sits down.</em>', 'For every office that receives referrals.',
  close('The X-ray, the reason and the referring office, on one screen. Set up in about 5 minutes.', ['Today’s patients from your referrals', 'Referral info beside the X-ray viewer', 'Private notes with @mentions'])),
])

# ============================================================================================== 2 · STATUS CHIPS (sand)
CHIPS = ['Left a Voicemail', 'Voicemail Not Set Up', 'Unable to Contact', 'Spoke with Patient / Scheduled', 'Declined Appointment', 'Referred Out', 'Cancelled', 'Other']
STATUS_CARD = ('<h4>Status &amp; Schedule</h4><div class="mut" style="margin-top:4px">Update referral status, call the office, or schedule an appointment.</div>'
               '<div class="mut" style="margin-top:16px;font-weight:700">Log a contact attempt</div><div style="margin-top:10px;display:flex;flex-wrap:wrap;gap:10px">'
               + ''.join(pill(c, AMS if i < 3 else '#EFEAFF', '#9A6400' if i < 3 else '#5B3FD6', 19) for i, c in enumerate(CHIPS)) + '</div>'
               '<div style="margin-top:18px;display:flex;gap:12px;align-items:center"><span style="flex:1;padding:12px 14px;border:1.5px solid #E5E1F0;border-radius:10px;font-size:19px">Left a Voicemail ▾</span>'
               '<span style="padding:12px 18px;border-radius:10px;border:1.5px solid #6D4AE8;color:#6D4AE8;font-weight:700;font-size:19px">Update Status</span></div>')
C2 = ('Contact attempts', 'sand', [
 ('Left a voicemail. <em>Then what?</em>', 'Nobody tells you this about lost referrals: most of them don’t disappear. They wait for a second call nobody knew to make.',
  big('1', 300) + note('voicemail, and no record of it anywhere the team can see', 90, left=200, width=740, size=34)
  + chip('Who called her?', 40, 360, 'amber', -2) + chip('When?', 360, 420, 'amber', 2) + chip('Should we try again?', 520, 360, 'amber', -1)),
 ('“I left a message” lives in <em>one person’s head.</em>', 'Then that person is with a patient, or off on Friday. It’s human, and it happens in every busy office.',
  items(['<b>The next person</b> doesn’t know a call was made.', '<b>The patient</b> gets two calls, or none.', '<b>The referring office</b> calls to ask what happened.'])),
 ('Log every attempt <em>in one tap.</em>', 'On the case: the contact-attempt chips record what happened, so the whole team sees it.',
  card(STATUS_CARD, 0, 0, 940)),
 ('Anyone can pick up <em>the next call.</em>', 'Each attempt is on the case with a name and a time, so Tanya can follow up on Greg’s call without asking.',
  card(head('Maria Ortiz · contact attempts', 'St. Andrew’s Family Dental')
       + ''.join(f'<div style="display:flex;gap:14px;align-items:center;margin-top:16px;padding:14px 16px;border-radius:12px;background:#FBF8F1">{av(w)}<span style="flex:1;font-size:21px"><b>{w}</b> · {t}</span>{st(s, 17)}</div>'
                 for w, t, s in [('Greg', 'Mon 9:12 AM', 'Left a Voicemail'), ('Tanya', 'Tue 10:05 AM', 'Left a Voicemail'), ('Tanya', 'Tue 2:40 PM', 'Consultation Scheduled')]), 0, 0, 940)),
 ('The referring office sees it <em>without calling.</em>', 'The status shows on the case for Gentle Dental too, and a notification is created when it changes.',
  card(head('Outgoing referrals', 'Gentle Dental') + ''.join(f'<div style="display:grid;grid-template-columns:1.2fr 1.4fr auto;gap:14px;align-items:center;padding:18px 6px;border-bottom:1px solid #F1ECE2;font-size:21px"><b>{n}</b><span class="mut">{o}</span>{st(s, 17)}</div>'
       for n, o, s in [('Maria Ortiz', 'St. Andrew’s Family Dental', 'Consultation Scheduled'), ('Michael Turner', 'St. Andrew’s Family Dental', 'Left a Voicemail'), ('Bob Smith', 'Bright Smile Dental', 'Received')]), 0, 0, 940)
  + card('<b style="font-size:20px">Success</b><div style="font-size:18px;margin-top:4px">Status updated successfully! A notification has been created.</div>', 420, 360, 520, extra='background:#E9F7EF;border-color:#1F9D6B')),
 ('Every attempt counted. <em>Nobody guessing.</em>', 'Whether you refer or receive.', close('One tap on the case, visible to the whole team and the other office. Set up in about 5 minutes.', ['Every attempt logged with a name and time', 'Anyone can make the next call', 'The referring office sees the status'])),
])

# ============================================================================================== 3 · ACTIVITY LOG (paper)
LOG = [('Barbara', 'Nov 3, 8:41 AM', 'new referral created for St. Andrew’s Family Dental'), ('Tanya', 'Nov 3, 9:05 AM', 'status changed to Received'),
       ('Barbara', 'Nov 3, 11:20 AM', 'updated: x-rays added'), ('Greg', 'Nov 4, 10:12 AM', 'Left a Voicemail'),
       ('Tanya', 'Nov 4, 2:30 PM', 'status changed to Consultation Scheduled'), ('Amanda', 'Nov 14, 4:05 PM', 'consultation note signed and sent')]


def logcard(n, w=940):
    return card(head('Activity log', 'Every step, with who did it and when.') + ''.join(
        f'<div style="display:flex;gap:14px;align-items:center;margin-top:14px">{av(a, 40)}<span style="font-size:20px;line-height:1.35"><b>{a}</b> <span class="mut">({t})</span> {x}</span></div>'
        for a, t, x in LOG[:n]), 0, 0, w)


C3 = ('Activity log', 'paper', [
 ('Every referral can tell you <em>its own story.</em>', 'I bet you didn’t know: the case keeps a record of every step, with a name and a time.', logcard(3)),
 ('“Who updated this?” “When did the X-rays come in?”', 'Questions like these cost minutes every day, and they always need the one person who knows.',
  chip('“Did someone call her?”', 0, 0, 'amber', -2) + chip('“Who changed the status?”', 430, 70, 'amber', 2) + chip('“When did Gentle Dental send the X-rays?”', 40, 170, 'amber', -1)
  + note('The answers exist. They just aren’t written down in one place.', 310, size=32)),
 ('The activity log: <em>who did what, and when.</em>', 'Received, X-rays added, a voicemail, a status change, a signed note. Each entry has the person and the time.', logcard(6)),
 ('Someone out today? <em>The next person carries on.</em>', 'Tanya is off. Greg opens the case, reads the log, and knows exactly where it stands.',
  logcard(5, 600) + card('<div class="mut" style="font-weight:700">Greg sees</div><div style="margin-top:10px;font-size:24px;font-weight:800;line-height:1.3">Consult booked Nov 4 by Tanya. Note still to sign.</div>', 630, 120, 310, extra='border-color:#1F9D6B')),
 ('Both offices see the <em>same history.</em>', 'The referring office doesn’t have to ask what happened. The record is on the case they share.',
  items(['<b>The front desk</b> stops answering “did you get it?” calls.', '<b>The office manager</b> sees the work without chasing anyone.', '<b>A new team member</b> learns the case in a minute.'])),
 ('The case remembers, <em>so your team doesn’t have to.</em>', None, close('A complete history on every referral, for both offices. Set up in about 5 minutes.', ['Who did what, and when', 'Cover for a colleague in a minute', 'The same record for both offices'])),
])

# ============================================================================================== 4 · NOTIFICATIONS (plum)
NOTIFS = [('Barbara', 'created a new referral for Maria Ortiz', 'Status', '2 min'), ('Tanya', 'mentioned you in a message on Michael Turner', 'Mentions', '14 min'),
          ('Barbara', 'Maria Ortiz submitted insurance (front and back)', 'Insurance Submission', '1 h'), ('Greg', 'scheduled Bob Smith · Thu, Dec 11, 2:30 PM', 'Status', '2 h'),
          ('Amanda', 'sent a completion note for Carla Reyes', 'Case Correspondence', 'Yesterday')]


def notifcard(n, w=940, filters=True):
    tabs = ('<div style="display:flex;gap:8px;margin-top:14px;flex-wrap:wrap">' + ''.join(pill(t, '#6D4AE8' if i == 0 else '#F1EEFB', '#fff' if i == 0 else '#5B3FD6', 17) for i, t in enumerate(['All', 'Unread', 'Read'])) +
            '<span style="width:14px"></span>' + ''.join(pill(t, '#F1EEFB', '#5B3FD6', 17) for t in ['Audience: Company ▾', 'Type: All ▾']) + '</div>') if filters else ''
    return card(head('Notifications', None, pill('3 unread', '#EFEAFF', '#5B3FD6', 17)) + tabs + ''.join(
        f'<div style="display:flex;gap:14px;align-items:center;margin-top:12px;padding:14px;border-radius:12px;background:{"#F7F4FF" if i < 3 else "#fff"};border:1.5px solid #EEE9FB">{av(a, 40)}'
        f'<span style="flex:1;font-size:19px;line-height:1.35"><b>{a}</b> {x}<div class="mut">{tp}</div></span><span class="mut">{t}</span></div>'
        for i, (a, x, tp, t) in enumerate(NOTIFS[:n])), 0, 0, w)


C4 = ('Notifications', 'plum', [
 ('Most of you will skip this, and miss the <em>next update</em> from the other office.', None, notifcard(3, filters=False)),
 ('Updates arrive by email, phone and fax. <em>Some get missed.</em>', 'Not because anyone is careless. Because there are too many places to check in a busy day.',
  chip('Email from the other office', 0, 0, 'amber', -2) + chip('Voicemail at lunch', 470, 70, 'amber', 2) + chip('Fax in the tray', 60, 160, 'amber', -1)
  + chip('Message on someone’s phone', 430, 240, 'amber', 1) + note('Four places to check. One update missed.', 370, size=32)),
 ('One feed for <em>every case event.</em>', 'New referrals, messages and @mentions, insurance submitted, visits scheduled, completion notes: all in one list.', notifcard(5)),
 ('Filter to what <em>you</em> need to see.', 'All, Unread or Read. Company-wide or just mine. By type: Status, Mentions, Insurance Submission, Case Correspondence.',
  card('<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:18px">' + ''.join(
      f'<div><div class="mut" style="font-weight:700">{h}</div><div style="margin-top:10px;display:flex;flex-direction:column;gap:10px">' + ''.join(pill(o, '#6D4AE8' if j == 0 else '#F1EEFB', '#fff' if j == 0 else '#5B3FD6', 18) for j, o in enumerate(opts)) + '</div></div>'
      for h, opts in [('Show', ['All', 'Unread', 'Read']), ('Audience', ['Company', 'Me']), ('Type', ['Status', 'Mentions', 'Insurance Submission', 'Case Correspondence'])]) + '</div>', 0, 0, 940)),
 ('Open a notification, <em>land on the case.</em>', 'No searching. The message, the X-rays and the status are right there, for both offices.',
  notifcard(2, 520, False) + card(head('Michael Turner', 'Extraction consult · #30', st('Scheduled')) + '<div style="margin-top:16px;padding:14px;border-radius:12px;background:#F7F4FF;font-size:20px;line-height:1.4"><b>Tanya</b> · St. Andrew’s<br>'
                               '<span style="color:#6D4AE8;font-weight:700">@Amanda</span> His bitewings from Gentle Dental are on the case now.</div>', 560, 120, 380)),
 ('Nothing from the other office <em>slips past.</em>', 'Whether you refer or receive.', close('One feed, filtered your way, linked to every case. Set up in about 5 minutes.', ['Every case event in one list', 'Filter by audience and type', 'One click to the case'])),
])

# ============================================================================================== 5 · SIGNED NOTES (cream)
WHO = ('<h4>Prepare Consultation Note</h4><div class="mut" style="margin-top:4px">Review, edit, and sign the consultation note before sending it.</div>'
       '<div style="margin-top:14px;padding:16px;border-radius:12px;background:#F7F4FD;font-size:20px;line-height:1.5">Dear Gentle Dental team,<br>Thank you for referring <b>Maria Ortiz</b> to our office. '
       'We completed her implant consultation for tooth #19 today…</div>'
       '<div style="margin-top:16px;font-weight:800;font-size:20px">Who signs this note?</div>'
       + ''.join(f'<div style="display:flex;gap:12px;align-items:center;margin-top:10px;font-size:20px"><span style="width:22px;height:22px;border-radius:50%;border:2px solid #6D4AE8;{"background:radial-gradient(#6D4AE8 45%, #fff 50%)" if i == 2 else ""}"></span>{o}</div>'
                 for i, o in enumerate(['I’ll sign it myself', 'Sign on behalf of a doctor', 'Route to a doctor to sign']))
       + '<div style="margin-top:18px;display:inline-block;padding:13px 22px;border-radius:10px;background:#6D4AE8;color:#fff;font-weight:700;font-size:19px">Route to the doctor to sign</div>')
C5 = ('Signed notes', 'cream', [
 ('The note that costs more than you think: <em>the one nobody signed.</em>', 'It’s written. It just waits in a pile for a signature, then for a fax.',
  card('<div class="mut" style="font-weight:700">Consultation note · Maria Ortiz</div><div style="margin-top:10px;font-size:22px;line-height:1.5;color:#3b3550">Thank you for referring Maria Ortiz to our office…</div>'
       '<div style="margin-top:26px;border-top:2px dashed #E3B567;padding-top:10px;color:#9A6400;font-weight:700;font-size:20px">Signature: waiting</div>', 140, 0, 660, extra='transform:rotate(-2deg)')
  + chip('Day 3: still unsigned', 560, 330, 'amber', 3)),
 ('Paper notes take the <em>long way back.</em>', None,
  items(['<b>Printed</b> for a signature.', '<b>Waiting</b> on a desk between patients.', '<b>Scanned or faxed</b> to the referring office.', '<b>Filed</b>, and asked about again a week later.'])),
 ('The assistant prepares it. <em>The doctor signs it.</em>', 'In Prepare Consultation Note, choose who signs: yourself, on behalf of a doctor, or route it to a doctor.',
  card(WHO, 0, 0, 940)),
 ('Signed digitally, <em>inside Tooth Referral.</em>', 'The doctor signs with DocuSign without leaving the case. No printing, no scanning.',
  card('<div class="mut" style="font-weight:700">Sign consultation note</div><div style="margin-top:12px;font-size:20px;line-height:1.5">…We have scheduled placement for December 3 and will send a restoration timeline.<br><br>Sincerely,</div>'
       '<svg width="360" height="90" viewBox="0 0 360 90" style="margin-top:6px"><path d="M10 60 C40 10, 70 90, 100 40 S150 20, 170 55 S230 80, 260 30 S320 50, 350 40" fill="none" stroke="#1B2A6B" stroke-width="4" stroke-linecap="round"/></svg>'
       '<div style="border-top:1.5px solid #ddd;padding-top:8px" class="mut">Signed digitally · DocuSign</div>', 0, 0, 600)
  + card('<div style="font-size:24px;font-weight:800;color:#1F9D6B">All done</div><div style="font-size:19px;margin-top:6px">Your document is signed.</div>', 640, 200, 300, extra='border-color:#1F9D6B')),
 ('Visible to both offices, <em>automatically.</em>', 'The signed note appears under Signed notes on the case, and the referral list shows a Signed Referral link.',
  card(head('Signed notes', 'Visible to both offices') + ''.join(f'<div style="display:flex;justify-content:space-between;align-items:center;margin-top:14px;padding:14px 16px;border-radius:12px;border:1.5px solid #E7E1F5;font-size:20px"><span><b>{a}</b><div class="mut">{b}</div></span>{pill(c, "#E7F6EE", "#15724F")}</div>'
       for a, b, c in [('Referral', 'Signed by Gentle Dental', 'Signed'), ('Consultation Note', 'Signed Dec 1, 2026', 'Signed')]), 0, 0, 560)
  + card(head('Incoming Referrals') + '<div style="display:flex;justify-content:space-between;align-items:center;margin-top:14px;font-size:20px"><b>Maria Ortiz</b><span style="color:#6D4AE8;font-weight:700;text-decoration:underline">Signed Referral</span></div>'
         '<div class="mut" style="margin-top:6px">Consultation completed</div>', 590, 60, 350)
  + card('<b style="font-size:19px">Consultation Note signed and sent successfully.</b>', 340, 330, 600, extra='background:#E9F7EF;border-color:#1F9D6B')),
 ('Prepared by the team. Signed in seconds. <em>Sent back automatically.</em>', None, close('The general dentist gets the signed note on the case, no fax needed. Set up in about 5 minutes.', ['Route the note to the doctor', 'Signed digitally with DocuSign', 'Visible to both offices'])),
])

# ============================================================================================== 6 · CASES COMPLETED (mint)
DONE = [('Maria Ortiz', 'Implant placement · #19', 'St. Andrew’s Family Dental'), ('Michael Turner', 'Extraction · #30', 'St. Andrew’s Family Dental'),
        ('Carla Reyes', 'Root canal · #8', 'Bright Smile Dental'), ('Bob Smith', 'Bone graft', 'St. Andrew’s Family Dental')]


def donecard(i, w):
    n, p_, o = DONE[i]
    return (f'<div style="padding:18px;border-radius:16px;background:#fff;border:1.5px solid #D3ECE6;box-shadow:0 12px 28px rgba(14,38,32,.08)">'
            f'<img src="{PANO}" style="display:block;width:100%;height:110px;object-fit:cover;border-radius:10px;filter:grayscale(1)">'
            f'<div style="margin-top:12px;display:flex;justify-content:space-between;align-items:center"><b style="font-size:21px">{n}</b>{st("Completed", 15)}</div>'
            f'<div class="mut" style="margin-top:4px">{p_}</div><div class="mut">{o}</div></div>')


C6 = ('Cases Completed', 'mint', [
 ('A question for general dentists: what happened to the <em>last patient you referred?</em>', None,
  card('<div style="font-size:34px;font-weight:800;line-height:1.3">“Did he ever have that implant done?”</div><div class="mut" style="margin-top:10px;font-size:22px">Asked at the patient’s next cleaning, months later.</div>', 60, 0, 820)
  + chip('Nobody told the office', 540, 210, 'amber', 2)),
 ('The patient comes back, and <em>nobody knows what was done.</em>', 'The specialist did the work. The update just never made it back to the referring office.',
  items(['<b>The hygienist</b> asks the patient, who isn’t sure.', '<b>The front desk</b> calls the specialist to ask.', '<b>The restorative plan</b> waits for paperwork.'])),
 ('Cases Completed: <em>see every outcome.</em>', '“Browse before & after outcomes from your patients’ specialist visits.” One page for the general dentist’s office.',
  '<div style="position:absolute;left:0;top:0;width:940px;display:grid;grid-template-columns:1fr 1fr;gap:20px">' + ''.join(donecard(i, 460) for i in range(4)) + '</div>'),
 ('The completion note and files <em>sit on the case.</em>', 'Open a completed case: the signed note, the X-rays and the messages from both offices are all there.',
  card(head('Maria Ortiz · Implant placement #19', 'Completed at St. Andrew’s Family Dental', st('Completed')) + ''.join(
      f'<div style="display:flex;justify-content:space-between;align-items:center;margin-top:14px;padding:14px 16px;border-radius:12px;background:#F4FBF9;font-size:20px"><span>{a}</span><span class="mut">{b}</span></div>'
      for a, b in [('Consultation Note · signed', 'Dec 1, 2026'), ('Completion note · signed', 'Dec 3, 2026'), ('X-rays · 3 images', 'Shared with both offices'), ('Office Communication · 6 messages', 'Last: Greg, Dec 3')]), 0, 0, 940)),
 ('The next visit starts from <em>real information.</em>', 'The restorative follow-up is planned with the specialist’s notes in hand, not from memory.',
  card('<div style="display:flex;gap:14px;align-items:flex-start">' + av('Barbara') + '<div style="font-size:21px;line-height:1.45"><b>Barbara</b> · Gentle Dental<br>Thanks Greg! We’ll book Maria’s crown visit for January. The note is already on her case.</div></div>', 0, 0, 940)
  + card('<div style="display:flex;gap:14px;align-items:flex-start">' + av('Greg') + '<div style="font-size:21px;line-height:1.45"><b>Greg</b> · St. Andrew’s<br>Perfect. Healing check photos are attached too.</div></div>', 120, 220, 820)),
 ('Closing the loop is how specialists <em>keep referrals coming.</em>', 'For the office that refers and the office that receives.', close('Every completed case, with its notes and files, for the referring office. Set up in about 5 minutes.', ['Every outcome in Cases Completed', 'Signed notes and X-rays on the case', 'Follow-up planned from real information'])),
])

# ============================================================================================== 7 · OUTGOING (sky)
OUT = [('Maria Ortiz', 'St. Andrew’s Family Dental', 'Consultation Scheduled', 'Nov 3', 'Nov 4'), ('Michael Turner', 'St. Andrew’s Family Dental', 'Left a Voicemail', 'Nov 5', 'Nov 6'),
       ('Carla Reyes', 'Bright Smile Dental', 'Completed', 'Oct 21', 'Nov 28'), ('Bob Smith', 'Maple Grove Dental', 'Received', 'Nov 26', 'Nov 26')]


def outcard(rows, w=940, hl=-1):
    return card(head('Outgoing Referrals', 'Gentle Dental · referrals you sent') + '<div style="display:grid;grid-template-columns:1.1fr 1.5fr 1.3fr .6fr .7fr;gap:10px;margin-top:16px;font-size:16px;font-weight:700;color:#6B7590">'
                '<span>Patient</span><span>Receiving office</span><span>Status</span><span>Sent</span><span>Last update</span></div>' + ''.join(
                    f'<div style="display:grid;grid-template-columns:1.1fr 1.5fr 1.3fr .6fr .7fr;gap:10px;align-items:center;padding:16px 4px;border-top:1px solid #EEF2FA;font-size:19px;{"background:#EEF4FF" if i == hl else ""}">'
                    f'<b>{a}</b><span class="mut">{b}</span><span>{st(c, 15)}</span><span class="mut">{d}</span><span class="mut">{e}</span></div>' for i, (a, b, c, d, e) in enumerate(rows)), 0, 0, w)


C7 = ('Outgoing referrals', 'sky', [
 ('You weren’t supposed to see how many referrals <em>never get scheduled.</em>', 'For general dentists: once a referral leaves your office, where does it go?',
  big('?', 320, 0, 380, '#2563EB') + chip('Sent on Monday', 60, 120, 'amber', -2) + chip('Patient called?', 640, 80, 'amber', 2) + chip('Booked?', 120, 260, 'amber', 1) + chip('Seen?', 660, 250, 'amber', -2)),
 ('Once it’s sent, <em>it’s out of sight.</em>', 'The referral form goes out, and the office has to call the specialist to find out what happened.',
  items(['<b>The front desk</b> keeps a list on paper, or in their head.', '<b>The patient</b> says they’re “waiting for a call”.', '<b>The doctor</b> asks at the next visit, and nobody knows.'])),
 ('Outgoing: every referral <em>you sent, in one list.</em>', 'Receiving office, status, sent date and last update, for every patient.', outcard(OUT)),
 ('Watch the status change <em>as the specialist works it.</em>', 'Received, Left a Voicemail, Consultation Scheduled, Completed. Each update shows on your side.',
  outcard(OUT[:2], hl=0) + '<div style="position:absolute;left:0;top:330px;width:940px;display:flex;gap:14px;align-items:center;flex-wrap:wrap">'
  + ' <span style="font-size:26px;color:#4A5878">→</span> '.join(st(s, 20) for s in ['Received', 'Left a Voicemail', 'Consultation Scheduled', 'Completed']) + '</div>'),
 ('Something missing? <em>Ask on the case.</em>', 'Messages go both ways, on the patient they are about.',
  card(head('Office Communication · Michael Turner') + ''.join(
      f'<div style="display:flex;gap:14px;margin-top:16px;{"flex-direction:row-reverse" if me else ""}">{av(a)}<div style="max-width:640px;padding:14px 18px;border-radius:16px;background:{"#2563EB;color:#fff" if me else "#EEF3FC"};font-size:20px;line-height:1.4">'
      f'<div style="font-size:15px;font-weight:700;opacity:.8">{a} · {o}</div>{t}</div></div>'
      for a, o, t, me in [('Tanya', 'St. Andrew’s', 'We left Michael a voicemail. Do you have a second number for him?', False),
                          ('Barbara', 'Gentle Dental', 'Yes, his work line is on the case now. He prefers afternoons.', True)]), 0, 0, 940)),
 ('Send it, and still <em>see where it is.</em>', 'Built for the general dentist’s office.', close('Every referral you send, with its status and a direct line to the specialist. Set up in about 5 minutes.', ['One list of every referral you sent', 'Status updates as the specialist works', 'Messages both ways on the case'])),
])

# ============================================================================================== 8 · INSURANCE ACCEPTANCE (ink)
TOG = lambda l, on: (f'<div style="display:flex;justify-content:space-between;align-items:center;padding:18px 0;border-bottom:1px solid #EEE;font-size:22px;font-weight:600">{l}'
                     f'<span style="width:54px;height:30px;border-radius:999px;background:{"#1F9D6B" if on else "#CBD0DA"};position:relative"><span style="position:absolute;top:4px;{"right" if on else "left"}:4px;width:22px;height:22px;border-radius:50%;background:#fff"></span></span></div>')
CARRIERS = ['Delta Dental', 'MetLife', 'Cigna', 'Aetna', 'Guardian', 'United Concordia']
C8 = ('Insurance acceptance', 'ink', [
 ('Stop losing referrals to one question: <em>“Do they take my insurance?”</em>', None,
  big('“Do you take…”', 110, 0, 0, '#FFB020') + note('asked by the patient, the referring office, and sometimes nobody, so the referral never happens.', 170, size=30, color='#BAC2E2')),
 ('The question comes before <em>every referral.</em>', 'When the answer isn’t visible, people call, guess, or send the patient somewhere else.',
  items(['<b>The referring office</b> calls to check before sending.', '<b>The patient</b> calls again after the referral.', '<b>Your front desk</b> answers the same question all day.'])),
 ('Set it once: <em>In-Network, Out-of-Network, Fee-for-Service.</em>', 'Insurance acceptance lives in your Company Settings.',
  card(head('Insurance acceptance', 'Stop losing referrals to the “Do they take my insurance?” question.') + TOG('In-Network', True) + TOG('Out-of-Network', True) + TOG('Fee-for-Service', False), 0, 0, 940)),
 ('The carriers you accept show <em>on your referral form.</em>', 'Once insurance acceptance is filled in, the referring office and the patient see it up front.',
  card('<div class="mut" style="font-weight:700">Referral form · St. Andrew’s Family Dental</div><div style="margin-top:8px;font-size:24px;font-weight:800">Insurance accepted</div>'
       '<div style="margin-top:14px;display:flex;flex-wrap:wrap;gap:12px">' + ''.join(pill(c, '#EFEAFF', '#5B3FD6', 22) for c in CARRIERS) + '</div>'
       + ''.join(f'<div style="margin-top:18px"><div class="mut" style="font-weight:600">{l}</div><div style="margin-top:6px;height:54px;border:1.5px solid #E3E0EE;border-radius:10px;padding:12px 14px;font-size:21px">{v}</div></div>' for l, v in [('Patient name', 'Maria Ortiz'), ('Referring office', 'Gentle Dental')]), 0, 0, 940)),
 ('No insurance? Show them <em>your membership plans.</em>', 'Add your plans under Memberships, and a “No Dental Insurance? View Membership Plans” link gives uninsured patients a clear next step.',
  card('<div class="mut" style="font-weight:700">Referral form · St. Andrew’s Family Dental</div><div style="margin-top:8px;font-size:26px;font-weight:800">Insurance accepted</div>'
       '<div style="margin-top:12px;display:flex;flex-wrap:wrap;gap:12px">' + ''.join(pill(c, '#EFEAFF', '#5B3FD6', 21) for c in CARRIERS[:4]) + '</div>'
       '<div style="margin-top:22px;padding:18px 20px;border-radius:14px;background:#F4F1FD;display:flex;justify-content:space-between;align-items:center;gap:12px;font-size:22px">'
       '<span><b>No Dental Insurance?</b> <span style="color:#6D4AE8;font-weight:700;text-decoration:underline">View Membership Plans</span></span></div>', 0, 0, 940)
  + card('<h4>Settings · Memberships</h4><div class="mut" style="margin-top:4px">Your practice’s membership plans</div>'
         + ''.join(f'<div style="display:flex;justify-content:space-between;margin-top:14px;padding:14px 16px;border-radius:12px;border:1.5px solid #ECE8F7;font-size:21px"><b>{a}</b><span class="mut">{b}</span></div>' for a, b in [('Adult Preventive Plan', '2 cleanings · X-rays · exams'), ('Family Plan', 'For uninsured families')]), 160, 330, 780)),
 ('Answer it once, in settings, and stop <em>answering it on the phone.</em>', 'For specialists, referring offices and patients.', close('Insurance acceptance on your form, plus a path for uninsured patients. Set up in about 5 minutes.', ['In-Network, Out-of-Network, Fee-for-Service', 'Accepted carriers on your referral form', 'Membership plans for uninsured patients'])),
])

# ============================================================================================== 9 · TEAM & OFFICES (teal)
TEAM = [('Amanda', 'Office Manager', 'Downtown, Lakeview', True), ('Tanya', 'Front Desk', 'Downtown', True), ('Greg', 'Front Desk', 'Lakeview', True)]
C9 = ('Team and offices', 'teal', [
 ('What would happen if your whole team saw the same referral, <em>at every location?</em>', None,
  card('<div style="display:flex;gap:18px;align-items:center;justify-content:center">' + ''.join(av(n, 84) for n in ['Amanda', 'Tanya', 'Greg']) + '</div>'
       '<div style="margin-top:20px;text-align:center;font-size:24px;font-weight:800">One referral · two locations · the whole team</div>', 120, 0, 700, True)),
 ('Referrals live with <em>one person, at one desk.</em>', 'When that person is busy or away, the referral waits. It isn’t anyone’s fault; the system only had one door.',
  items(['<b>One login</b>, shared or guarded by one person.', '<b>One location</b> knows; the other doesn’t.', '<b>One inbox</b> everyone has to ask about.'])),
 ('Dental Team: <em>everyone with their own role.</em>', 'Invite staff as Office Manager, Front Desk, Dental Assistant, RDH, Associate Dentist and more.',
  card(head('Dental Team', 'St. Andrew’s Family Dental', '<span style="padding:10px 16px;border-radius:10px;background:#0F9F8F;color:#fff;font-weight:700;font-size:18px">+ Invite</span>') + ''.join(
      f'<div style="display:grid;grid-template-columns:52px 1fr 1fr auto;gap:14px;align-items:center;padding:16px 0;border-bottom:1px solid rgba(255,255,255,.08);font-size:21px">{av(n)}<b>{n}</b><span class="mut">{r}</span>{pill("BAA accepted", "rgba(45,212,191,.15)", "#5EEAD4", 16)}</div>'
      for n, r, o, b in TEAM) + '<div style="display:grid;grid-template-columns:52px 1fr 1fr auto;gap:14px;align-items:center;padding:16px 0;font-size:21px"><span style="width:44px;height:44px;border-radius:50%;border:2px dashed #5EEAD4"></span><span class="mut">Associate Dentist</span><span class="mut">Dental Assistant · RDH</span>' + pill('Invite sent', 'rgba(255,255,255,.08)', '#A6C8C3', 16) + '</div>', 0, 0, 940, True)),
 ('Offices: <em>every location, one system.</em>', 'Add each location and assign each person to the offices they work at.',
  ''.join(card(f'<div style="display:flex;gap:14px;align-items:center"><span style="width:52px;height:52px;border-radius:14px;background:#0F9F8F;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:800">{k[0]}</span>'
               f'<div><b style="font-size:22px">St. Andrew’s Family Dental</b><div class="mut">{k} location</div></div></div>'
               + ''.join(f'<div style="display:flex;gap:12px;align-items:center;margin-top:14px;font-size:20px">{av(n, 38)}<b>{n}</b><span class="mut">{STAFF_ROLE[n]}</span></div>' for n in ns), x, 0, 450, True)
          for k, ns, x in [('Downtown', ['Amanda', 'Tanya'], 0), ('Lakeview', ['Amanda', 'Greg'], 490)])
  + chip('Amanda works at both', 330, 300, 'teal', -1)),
 ('Anyone can pick up <em>where someone left off.</em>', 'Everyone on the case can see it, @mention the right person, and carry on.',
  card('<div style="display:flex;gap:14px;align-items:flex-start">' + av('Tanya') + '<div style="font-size:21px;line-height:1.45"><b>Tanya</b> · Downtown<br><span style="color:#5EEAD4;font-weight:700">@Greg</span> Maria Ortiz is booking at Lakeview. Her X-rays are on the case.</div></div>', 0, 0, 940, True)
  + card('<div style="display:flex;gap:14px;align-items:flex-start">' + av('Greg') + '<div style="font-size:21px;line-height:1.45"><b>Greg</b> · Lakeview<br>Got it, I’ll confirm her for Thursday.</div></div>', 120, 200, 820, True)),
 ('Not just a form. <em>A system for the whole team.</em>', 'For single offices and multi-location practices.', close('Your whole team and every location on the same referrals. Set up in about 5 minutes.', ['Every team member with their own role', 'Every location in one system', 'Anyone can pick up a case'])),
])

# ============================================================================================== 10 · FILES (graphite)
def xthumb(label, sub, w=250):
    return (f'<div style="width:{w}px;padding:12px;border-radius:14px;background:#fff;border:1.5px solid #E7E1F5;color:#17142A">'
            f'<img src="{PANO}" style="display:block;width:100%;border-radius:8px"><div style="margin-top:8px;font-weight:700;font-size:18px">{label}</div><div class="mut" style="font-size:15px">{sub}</div></div>')


C10 = ('Files and X-rays', 'graphite', [
 ('Never ask for the same X-ray twice: <em>3 places it should never live.</em>', None,
  items(['<b>An email attachment</b> someone has to search for.', '<b>A personal phone</b>, where it doesn’t belong.', '<b>A fax page</b> nobody can zoom into.'])),
 ('The image exists. Nobody can find <em>the right version.</em>', 'It’s not carelessness. Files just travel through too many channels between two busy offices.',
  chip('pano_old.jpg', 0, 0, 'amber', -2) + chip('pano_final_v2.jpg', 420, 60, 'amber', 2) + chip('Fwd: Fwd: x-rays', 40, 150, 'amber', -1) + chip('Scan_0042.pdf', 500, 230, 'amber', 1)
  + note('Which one is the newest?', 360, size=34)),
 ('Attachments, <em>shared with both offices.</em>', 'X-rays, documents and signed notes live on the case, for the general dentist’s office and the specialist’s office.',
  card(head('Attachments', 'Imaging, documents, and signed notes shared with both offices.') + '<div style="margin-top:16px;display:flex;gap:18px;flex-wrap:wrap">'
       + xthumb('New Pano 2026.jpg', '11/06/2026 · Download') + xthumb('Bitewings.jpg', '11/06/2026 · Download')
       + '<div style="flex:1;min-width:280px;padding:18px;border-radius:14px;border:1.5px solid #E7E1F5;font-size:19px"><b>Documents</b><div class="mut" style="margin-top:8px">Referral letter.pdf</div><div class="mut">Medical history.pdf</div>'
         '<div style="margin-top:14px"><b>Signed notes</b></div><div class="mut" style="margin-top:6px">Consultation Note · signed</div></div></div>', 0, 0, 940)),
 ('All Attachments: <em>put them in the right order.</em>', 'Drag the cards to set the order the specialist and exports see.',
  card(head('All Attachments', 'Drag to set the order') + '<div style="margin-top:16px;display:flex;gap:16px;align-items:flex-end">'
       + '<div style="transform:rotate(-3deg) translateY(-18px);box-shadow:0 18px 36px rgba(0,0,0,.25);border-radius:14px">' + xthumb('1 · New Pano 2026', 'X-ray', 270) + '</div>'
       + xthumb('2 · Bitewings', 'X-ray', 270) + xthumb('3 · Referral letter', 'Document', 270) + '</div>', 0, 0, 940)),
 ('Need a copy? <em>One click.</em>', 'Download PDF for your records, or Download PDF for the patient.',
  card('<div style="display:flex;gap:14px;flex-wrap:wrap">' + ''.join(f'<span style="padding:16px 22px;border-radius:12px;border:2px solid #6D4AE8;color:#6D4AE8;font-weight:700;font-size:22px">{t}</span>' for t in ['Edit Referral', 'Download PDF', 'Download PDF for patient']) + '</div>'
       '<div class="mut" style="margin-top:16px;font-size:19px">From the referral page, for Maria Ortiz · Implant consultation #19</div>', 0, 0, 940)
  + card('<div class="mut" style="font-weight:700">Referral · PDF</div><div style="margin-top:8px;font-size:24px;font-weight:800">Maria Ortiz · Implant consultation #19</div>'
         '<div class="mut">From Gentle Dental to St. Andrew’s Family Dental</div>' + ''.join(f'<div style="margin-top:12px;height:12px;width:{w}%;border-radius:6px;background:#ECE8F7"></div>' for w in (92, 80, 86, 60))
         + f'<img src="{PANO}" style="margin-top:16px;width:260px;border-radius:8px">', 200, 230, 540)),
 ('One case. Every file. <em>Both offices.</em>', None, close('X-rays, documents and signed notes in one place, in the right order. Set up in about 5 minutes.', ['Attachments shared with both offices', 'Drag to set the order', 'Download PDF, also for the patient'])),
])

CAROUSELS = [('01-Pre-Op-Viewer', C1), ('02-Contact-Attempts', C2), ('03-Activity-Log', C3), ('04-Notifications', C4), ('05-Signed-Notes', C5),
             ('06-Cases-Completed', C6), ('07-Outgoing-Referrals', C7), ('08-Insurance-Acceptance', C8), ('09-Team-And-Offices', C9), ('10-Files-And-X-rays', C10)]

BANNED = [r'\bGP\b', r'\bGPs\b', r'\bEHR\b', r'shared inbox', r'contact us', r'just refer it', r'\bTASK\b', r'\bDr\.', r'Lee Davis', r'Kilbourn', r'Barbara Smith',
          r'Jane White', r'Colpack', r'Flora', r'Charlson', r'Sally', r'Holland', r'D Care', r'guarantee']


def check_text():
    bad = []
    for name, (topic, theme, slides) in CAROUSELS:
        for i, (h1, lead, stage) in enumerate(slides, 1):
            txt = re.sub(r'<[^>]+>', ' ', f'{h1} {lead or ""} {stage}')
            for pat in BANNED:
                if re.search(pat, txt, re.I):
                    bad.append((name, i, pat))
            for red in ['#FF0000', '#DC2626', '#EF4444', '#E11D48', '#F43F5E', '#B91C1C', ':RED', ' RED;', 'CRIMSON']:
                if red in stage.upper(): bad.append((name, i, 'red ' + red))
    return bad


if __name__ == '__main__':
    only = sys.argv[1:]
    bad = check_text()
    print('TEXT CHECK', 'OK' if not bad else bad)
    pdfs = []
    for name, (topic, theme, slides) in CAROUSELS:
        if only and not any(name.startswith(o) for o in only):
            pdfs.append(os.path.join(HERE, f'ToothReferral-Carousel-{name}.pdf')); continue
        pdfs.append(B.render(name, theme, topic, slides))
    for part, chunk in [('1-of-2', pdfs[:5]), ('2-of-2', pdfs[5:])]:  # two zips, each under 30 MB
        z = os.path.join(HERE, f'ToothReferral-Feature-Carousels-Part-{part}.zip')
        with zipfile.ZipFile(z, 'w', zipfile.ZIP_STORED) as zf:
            for p in chunk:
                if os.path.exists(p): zf.write(p, os.path.basename(p))
        print(os.path.basename(z), round(os.path.getsize(z) / 1e6, 1), 'MB')
