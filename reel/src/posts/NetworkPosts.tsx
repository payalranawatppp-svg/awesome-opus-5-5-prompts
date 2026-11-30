/**
 * Three animated LinkedIn image posts (1080×1350, 4:5), improved from the client's "One connection. A growing office network."
 * post. Each plays once (about 11 s) and ends on a clean still frame that also works as the static image.
 *
 *   Post-Network-Grows    one connection between two offices grows into a network of offices and team members
 *   Post-Referral-Journey one referral, start to finish, visible to both offices
 *   Post-Before-After     the same team members: tangled phone/fax/email vs one shared case
 *
 * Client rules: staff names only Tanya, Amanda, Greg, Barbara; no doctors' names (roles only); offices Gentle Dental /
 * St. Andrew's Family Dental + other demo offices; "general dentist"; no red (amber); no contact CTA; no "Just Refer It" text;
 * no growth guarantees; no stock or AI faces (initial avatars).
 */
import React from "react";
import { AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, Easing } from "remotion";
import { FontGate } from "../effects";
import { FONT_DISPLAY, FONT_UI } from "../theme";

export const POST_W = 1080;
export const POST_H = 1350;
export const POST_DUR = 330;
const FPS = 30;
const C = { ink: "#17142A", sub: "#5B5675", purple: "#6D4AE8", purpleSoft: "#EFEAFF", green: "#1F9D6B", greenSoft: "#E4F6EC", amber: "#E89D15", amberSoft: "#FFF1D6", line: "#E3DDF5", bg: "#FAF8FF" };
const cl = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const pop = (f: number, at: number) => (f < at ? 0 : spring({ frame: f - at, fps: FPS, config: { damping: 14, stiffness: 160 } }));
const ease = (f: number, a: number, b: number) => interpolate(f, [a, b], [0, 1], { ...cl, easing: Easing.bezier(0.65, 0, 0.35, 1) });

// ------------------------------------------------------------------------------------------------ shared pieces
const Frame: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <AbsoluteFill style={{ background: `radial-gradient(ellipse at 85% 0%, #EDE6FF 0%, transparent 55%), radial-gradient(ellipse at 0% 100%, #E4F6EC 0%, transparent 50%), ${C.bg}`, fontFamily: FONT_UI, color: C.ink }}>
    <AbsoluteFill style={{ backgroundImage: "radial-gradient(rgba(109,74,232,.10) 1.6px, transparent 1.7px)", backgroundSize: "36px 36px" }} />
    <FontGate>{children}</FontGate>
  </AbsoluteFill>
);

const Header: React.FC<{ kicker: string; title: React.ReactNode; f: number }> = ({ kicker, title, f }) => {
  const a = ease(f, 0, 18);
  return (
    <div style={{ position: "absolute", left: 70, right: 70, top: 64, opacity: a, transform: `translateY(${(1 - a) * 24}px)` }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <Img src={staticFile("tr/logo.png")} style={{ height: 54 }} />
        <span style={{ fontWeight: 700, fontSize: 22, color: C.purple }}>{kicker}</span>
      </div>
      <div style={{ marginTop: 34, fontFamily: FONT_DISPLAY, fontWeight: 800, fontSize: 60, lineHeight: 1.05, letterSpacing: "-0.03em" }}>{title}</div>
    </div>
  );
};

const Footer: React.FC<{ f: number; at: number; line: React.ReactNode }> = ({ f, at, line }) => {
  const a = ease(f, at, at + 20);
  return (
    <div style={{ position: "absolute", left: 70, right: 70, bottom: 60, opacity: a, transform: `translateY(${(1 - a) * 20}px)` }}>
      <div style={{ fontFamily: FONT_DISPLAY, fontWeight: 800, fontSize: 38, lineHeight: 1.15, letterSpacing: "-0.02em" }}>{line}</div>
      <div style={{ marginTop: 18, display: "flex", justifyContent: "space-between", alignItems: "center", fontSize: 24, fontWeight: 700 }}>
        <span style={{ color: C.sub }}>Set up in about 5 minutes</span>
        <span style={{ padding: "12px 26px", borderRadius: 999, background: C.purple, color: "#fff" }}>toothreferral.com</span>
      </div>
    </div>
  );
};

const Avatar: React.FC<{ x: number; y: number; ini: string; name: string; role: string; color: string; s: number; size?: number }> = ({ x, y, ini, name, role, color, s, size = 92 }) => (
  <div style={{ position: "absolute", left: x - 110, top: y - size / 2, width: 220, textAlign: "center", opacity: Math.min(1, s * 1.4), transform: `scale(${0.6 + 0.4 * s})` }}>
    <div style={{ margin: "0 auto", width: size, height: size, borderRadius: "50%", background: color, color: "#fff", display: "flex", alignItems: "center", justifyContent: "center",
      fontWeight: 800, fontSize: size * 0.34, boxShadow: `0 0 0 6px #fff, 0 0 0 9px ${color}33, 0 14px 30px rgba(30,20,80,.2)` }}>{ini}</div>
    <div style={{ marginTop: 14, fontWeight: 800, fontSize: 24 }}>{name}</div>
    <div style={{ fontSize: 19, color: C.sub }}>{role}</div>
  </div>
);

const OfficeCard: React.FC<{ x: number; y: number; name: string; kind: string; color: string; s: number; w?: number }> = ({ x, y, name, kind, color, s, w = 330 }) => (
  <div style={{ position: "absolute", left: x - w / 2, top: y - 52, width: w, padding: "16px 20px", borderRadius: 20, background: "#fff", border: `2px solid ${color}`,
    boxShadow: "0 20px 44px rgba(30,20,80,.16)", opacity: Math.min(1, s * 1.4), transform: `scale(${0.7 + 0.3 * s})`, display: "flex", gap: 14, alignItems: "center" }}>
    <div style={{ flex: "none", width: 52, height: 52, borderRadius: 14, background: color, display: "flex", alignItems: "center", justifyContent: "center" }}>
      <svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#fff" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M3 21h18M5 21V8l7-5 7 5v13M10 21v-5h4v5M9 11h6" /></svg>
    </div>
    <div style={{ minWidth: 0 }}>
      <div style={{ fontWeight: 800, fontSize: 22, lineHeight: 1.15 }}>{name}</div>
      <div style={{ fontSize: 17, color: C.sub }}>{kind}</div>
    </div>
  </div>
);

const Chip: React.FC<{ x: number; y: number; text: string; color: string; s: number; center?: boolean }> = ({ x, y, text, color, s, center = true }) => (
  <div style={{ position: "absolute", left: x, top: y, transform: `translateX(${center ? "-50%" : "0"}) scale(${0.8 + 0.2 * s})`, opacity: s, padding: "12px 22px", borderRadius: 999,
    background: color, color: "#fff", fontWeight: 700, fontSize: 22, whiteSpace: "nowrap", boxShadow: "0 12px 28px rgba(30,20,80,.22)" }}>{text}</div>
);

/** A line that draws itself from (x1,y1) to (x2,y2) between frames a..b. */
const DrawLine: React.FC<{ x1: number; y1: number; x2: number; y2: number; f: number; a: number; b: number; color: string; dash?: boolean; w?: number }> = ({ x1, y1, x2, y2, f, a, b, color, dash, w = 4 }) => {
  const t = ease(f, a, b);
  return <line x1={x1} y1={y1} x2={x1 + (x2 - x1) * t} y2={y1 + (y2 - y1) * t} stroke={color} strokeWidth={w} strokeLinecap="round" strokeDasharray={dash ? "2 12" : undefined} opacity={t > 0 ? 1 : 0} />;
};

// ================================================================================================ POST 1 · NETWORK GROWS
export const PostNetworkGrows: React.FC = () => {
  const f = useCurrentFrame();
  const L = 220, R = 860, OY = 400; // office row
  const TY = 620; // team row
  const team = [
    { x: 110, ini: "B", name: "Barbara", role: "Front Desk", color: C.green, at: 96, from: L },
    { x: 360, ini: "T", name: "Tanya", role: "Dental Assistant", color: C.green, at: 104, from: L },
    { x: 720, ini: "A", name: "Amanda", role: "Office Manager", color: C.purple, at: 112, from: R },
    { x: 970, ini: "G", name: "Greg", role: "Front Desk", color: C.purple, at: 120, from: R },
  ];
  const NY = 950; // new offices row
  const more = [
    { x: 190, name: "Riverside Family Dentistry", kind: "General dentist office", color: C.green, at: 176 },
    { x: 540, name: "Maple Grove Dental", kind: "General dentist office", color: C.green, at: 188 },
    { x: 890, name: "Bright Smile Dental", kind: "Specialist office", color: C.purple, at: 200 },
  ];
  const count = 2 + more.filter((m) => f >= m.at + 6).length;
  const msgT = (f - 66) % 34; // a cloud message travels across the first connection, a few times
  const msgOn = f > 66 && f < 170;
  const mx = L + 150 + ((R - 150) - (L + 150)) * ease(msgT, 0, 26);
  return (
    <Frame>
      <Header f={f} kicker="Your referral network" title={<>One conversation can grow into a <span style={{ color: C.purple }}>whole referral network.</span></>} />
      <svg width={POST_W} height={POST_H} style={{ position: "absolute", inset: 0 }}>
        <DrawLine x1={L + 150} y1={OY} x2={R - 150} y2={OY} f={f} a={44} b={64} color={C.purple} w={5} />
        {team.map((t, i) => <DrawLine key={i} x1={t.from} y1={OY + 52} x2={t.x} y2={TY - 50} f={f} a={t.at - 10} b={t.at + 4} color={t.color} w={3} />)}
        {more.map((m, i) => <DrawLine key={i} x1={540} y1={836} x2={m.x} y2={NY - 52} f={f} a={m.at - 12} b={m.at + 4} color={C.purple} dash w={4} />)}
      </svg>
      <Chip x={540} y={OY - 74} text="The first connection" color={C.purple} s={pop(f, 50)} />
      {msgOn && (
        <div style={{ position: "absolute", left: mx - 22, top: OY - 22, width: 44, height: 44, borderRadius: 14, background: "#fff", border: `2px solid ${C.purple}`, display: "flex", alignItems: "center", justifyContent: "center", boxShadow: "0 8px 18px rgba(109,74,232,.35)" }}>
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke={C.purple} strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round"><path d="M4 5h16v11H8l-4 4z" /></svg>
        </div>
      )}
      <OfficeCard x={L} y={OY} name="Gentle Dental" kind="General dentist office" color={C.green} s={pop(f, 22)} w={300} />
      <OfficeCard x={R} y={OY} name="St. Andrew’s Family Dental" kind="Specialist office" color={C.purple} s={pop(f, 30)} w={300} />
      {team.map((t, i) => <Avatar key={i} x={t.x} y={TY} ini={t.ini} name={t.name} role={t.role} color={t.color} s={pop(f, t.at)} />)}
      <Chip x={540} y={790} text="@mentions bring the right person in · secure messages on the case" color={C.ink} s={pop(f, 140)} />
      {more.map((m, i) => <OfficeCard key={i} x={m.x} y={NY} name={m.name} kind={m.kind} color={m.color} s={pop(f, m.at)} w={300} />)}
      <div style={{ position: "absolute", left: 0, right: 0, top: 1030, display: "flex", justifyContent: "center", alignItems: "baseline", gap: 12, opacity: ease(f, 176, 190) }}>
        <span style={{ fontFamily: FONT_DISPLAY, fontWeight: 800, fontSize: 64, color: C.purple }}>{count}</span>
        <span style={{ fontSize: 22, fontWeight: 700, color: C.sub }}>offices connected</span>
      </div>
      <Footer f={f} at={236} line={<>When everybody keeps talking, <span style={{ color: C.purple }}>it’s hard to forget you.</span></>} />
    </Frame>
  );
};

// ================================================================================================ POST 2 · REFERRAL JOURNEY
const STEPS = [
  { who: "Barbara · Gentle Dental", what: "Sends Maria Ortiz’s referral with her X-rays attached.", tag: "Referral sent", color: C.green },
  { who: "Both offices", what: "It opens as one case on both dashboards. No email to dig out.", tag: "One shared case", color: C.purple },
  { who: "Tanya · St. Andrew’s Family Dental", what: "“@Barbara could you send her latest bitewings?” Answered on the case.", tag: "Message + @mention", color: C.purple },
  { who: "Greg · St. Andrew’s Family Dental", what: "Books the consultation. Gentle Dental sees the new status right away.", tag: "Consultation Scheduled", color: C.amber },
  { who: "Amanda · St. Andrew’s Family Dental", what: "The signed consultation note goes back to Gentle Dental.", tag: "Loop closed", color: C.green },
];

export const PostReferralJourney: React.FC = () => {
  const f = useCurrentFrame();
  const top = 360, gap = 148, railX = 120;
  const at = (i: number) => 40 + i * 34;
  const tok = interpolate(f, STEPS.map((_, i) => at(i) + 6), STEPS.map((_, i) => top + i * gap + 50), cl);
  const fill = interpolate(f, [at(0), at(STEPS.length - 1) + 10], [0, (STEPS.length - 1) * gap], cl);
  return (
    <Frame>
      <Header f={f} kicker="One referral, start to finish" title={<>One referral. One shared case. <span style={{ color: C.purple }}>Every step visible to both offices.</span></>} />
      <div style={{ position: "absolute", left: railX - 3, top: top + 50, width: 6, height: (STEPS.length - 1) * gap, borderRadius: 3, background: C.line }} />
      <div style={{ position: "absolute", left: railX - 3, top: top + 50, width: 6, height: fill, borderRadius: 3, background: C.purple }} />
      {STEPS.map((s, i) => {
        const p = pop(f, at(i));
        return (
          <React.Fragment key={i}>
            <div style={{ position: "absolute", left: railX - 22, top: top + i * gap + 28, width: 44, height: 44, borderRadius: "50%", background: p > 0.5 ? s.color : "#fff", border: `3px solid ${s.color}`,
              color: "#fff", fontWeight: 800, fontSize: 20, display: "flex", alignItems: "center", justifyContent: "center" }}>{i + 1}</div>
            <div style={{ position: "absolute", left: 180, right: 70, top: top + i * gap, padding: "18px 24px", borderRadius: 20, background: "#fff", border: `1.5px solid ${C.line}`,
              boxShadow: "0 16px 36px rgba(30,20,80,.10)", opacity: Math.min(1, p * 1.4), transform: `translateX(${(1 - p) * 60}px)` }}>
              <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", gap: 12 }}>
                <span style={{ fontSize: 19, fontWeight: 700, color: C.sub }}>{s.who}</span>
                <span style={{ padding: "6px 14px", borderRadius: 999, fontSize: 17, fontWeight: 700, background: s.color === C.amber ? C.amberSoft : s.color === C.green ? C.greenSoft : C.purpleSoft, color: s.color === C.amber ? "#9A6400" : s.color, whiteSpace: "nowrap" }}>{s.tag}</span>
              </div>
              <div style={{ marginTop: 8, fontSize: 25, fontWeight: 600, lineHeight: 1.35 }}>{s.what}</div>
            </div>
          </React.Fragment>
        );
      })}
      {f > at(0) && <div style={{ position: "absolute", left: railX - 14, top: tok - 14, width: 28, height: 28, borderRadius: "50%", background: "#fff", border: `5px solid ${C.purple}`, boxShadow: "0 0 0 8px rgba(109,74,232,.18)" }} />}
      <Footer f={f} at={226} line={<>Not just a form. <span style={{ color: C.purple }}>A system for the whole team.</span></>} />
    </Frame>
  );
};

// ================================================================================================ POST 3 · BEFORE / AFTER
const PEOPLE = [
  { ini: "B", name: "Barbara", off: "Gentle Dental", color: C.green },
  { ini: "T", name: "Tanya", off: "St. Andrew’s", color: C.purple },
  { ini: "A", name: "Amanda", off: "St. Andrew’s", color: C.purple },
  { ini: "G", name: "Greg", off: "St. Andrew’s", color: C.purple },
];
const Mini: React.FC<{ x: number; y: number; p: (typeof PEOPLE)[number]; s: number }> = ({ x, y, p, s }) => (
  <div style={{ position: "absolute", left: x - 70, top: y - 36, width: 140, textAlign: "center", opacity: Math.min(1, s * 1.4), transform: `scale(${0.6 + 0.4 * s})` }}>
    <div style={{ margin: "0 auto", width: 72, height: 72, borderRadius: "50%", background: p.color, color: "#fff", display: "flex", alignItems: "center", justifyContent: "center", fontWeight: 800, fontSize: 26, boxShadow: "0 0 0 5px #fff, 0 10px 22px rgba(30,20,80,.2)" }}>{p.ini}</div>
    <div style={{ marginTop: 8, fontWeight: 800, fontSize: 20 }}>{p.name}</div>
    <div style={{ fontSize: 16, color: C.sub }}>{p.off}</div>
  </div>
);
const ICON: Record<string, string> = {
  phone: "M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2",
  mail: "M3 6h18v12H3zM3 7l9 6 9-6",
  fax: "M6 9V3h12v6M6 17H4v-7h16v7h-2M6 14h12v7H6z",
  note: "M5 3h14v14l-4 4H5zM15 21v-4h4",
};
const IconBubble: React.FC<{ x: number; y: number; d: string; s: number; label: string }> = ({ x, y, d, s, label }) => (
  <div style={{ position: "absolute", left: x - 60, top: y - 30, width: 120, textAlign: "center", opacity: s, transform: `scale(${0.7 + 0.3 * s})` }}>
    <div style={{ margin: "0 auto", width: 56, height: 56, borderRadius: 16, background: C.amberSoft, border: `2px solid ${C.amber}`, display: "flex", alignItems: "center", justifyContent: "center" }}>
      <svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#B57400" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d={d} /></svg>
    </div>
    <div style={{ marginTop: 4, fontSize: 16, fontWeight: 700, color: "#9A6400" }}>{label}</div>
  </div>
);

export const PostBeforeAfter: React.FC = () => {
  const f = useCurrentFrame();
  // top panel (before): people at the corners, tangled lines through phone / email / fax / sticky note
  const T = { y0: 330, h: 300 };
  const tp = [{ x: 170, y: T.y0 + 70 }, { x: 910, y: T.y0 + 70 }, { x: 170, y: T.y0 + 240 }, { x: 910, y: T.y0 + 240 }];
  const icons = [{ x: 420, y: T.y0 + 90, k: "phone", l: "Phone tag" }, { x: 660, y: T.y0 + 80, k: "mail", l: "Email" }, { x: 430, y: T.y0 + 220, k: "fax", l: "Fax" }, { x: 650, y: T.y0 + 230, k: "note", l: "Sticky note" }];
  const tangle: [number, number][] = [[0, 0], [0, 3], [1, 1], [1, 2], [2, 2], [2, 1], [3, 3], [3, 0], [0, 1], [3, 2]];
  // bottom panel (after): the same people around one case
  const B = { y0: 745, cx: 540, cy: 925 };
  const bp = [{ x: 170, y: B.cy - 95 }, { x: 910, y: B.cy - 95 }, { x: 170, y: B.cy + 95 }, { x: 910, y: B.cy + 95 }];
  const caseS = pop(f, 150);
  return (
    <Frame>
      <Header f={f} kicker="Same people, one conversation" title={<>Same team. Same patients. <span style={{ color: C.purple }}>One place to talk.</span></>} />
      {/* panel labels */}
      <div style={{ position: "absolute", left: 70, top: T.y0 - 40, fontSize: 22, fontWeight: 800, color: "#9A6400", opacity: ease(f, 20, 34) }}>Today: every update travels a different way</div>
      <div style={{ position: "absolute", left: 70, top: B.y0 - 40, fontSize: 22, fontWeight: 800, color: C.purple, opacity: ease(f, 140, 154) }}>With Tooth Referral: one shared case</div>
      <div style={{ position: "absolute", left: 70, right: 70, top: B.y0 - 64, height: 2, background: C.line }} />
      <svg width={POST_W} height={POST_H} style={{ position: "absolute", inset: 0 }}>
        {tangle.map(([p, ic], i) => {
          const a = tp[p], b = icons[ic];
          return <DrawLine key={i} x1={a.x} y1={a.y} x2={b.x} y2={b.y} f={f} a={40 + i * 6} b={58 + i * 6} color={C.amber} dash w={3} />;
        })}
        {bp.map((p, i) => <DrawLine key={i} x1={p.x} y1={p.y} x2={B.cx} y2={B.cy} f={f} a={164 + i * 6} b={180 + i * 6} color={C.purple} w={4} />)}
      </svg>
      {PEOPLE.map((p, i) => <Mini key={i} x={tp[i].x} y={tp[i].y} p={p} s={pop(f, 24 + i * 5)} />)}
      {icons.map((ic, i) => <IconBubble key={i} x={ic.x} y={ic.y} d={ICON[ic.k]} label={ic.l} s={pop(f, 34 + i * 6)} />)}
      {PEOPLE.map((p, i) => <Mini key={i} x={bp[i].x} y={bp[i].y} p={p} s={pop(f, 140 + i * 5)} />)}
      <div style={{ position: "absolute", left: B.cx - 190, top: B.cy - 92, width: 380, padding: "18px 22px", borderRadius: 22, background: "#fff", border: `2.5px solid ${C.purple}`,
        boxShadow: "0 22px 50px rgba(109,74,232,.25)", opacity: Math.min(1, caseS * 1.4), transform: `scale(${0.7 + 0.3 * caseS})` }}>
        <div style={{ fontSize: 17, fontWeight: 700, color: C.sub }}>Referral case</div>
        <div style={{ marginTop: 4, fontWeight: 800, fontSize: 26 }}>Maria Ortiz</div>
        <div style={{ fontSize: 18, color: C.sub }}>Implant consultation · #19</div>
        <div style={{ marginTop: 10, display: "flex", flexWrap: "wrap", gap: 6 }}>
          {["Messages", "X-rays", "Status", "Notes"].map((t, i) => (
            <span key={t} style={{ padding: "5px 12px", borderRadius: 999, fontSize: 16, fontWeight: 700, background: C.purpleSoft, color: C.purple, opacity: ease(f, 186 + i * 6, 196 + i * 6) }}>{t}</span>
          ))}
        </div>
      </div>
      <Footer f={f} at={230} line={<>Nobody did anything wrong. <span style={{ color: C.purple }}>The conversation just needed one home.</span></>} />
    </Frame>
  );
};
