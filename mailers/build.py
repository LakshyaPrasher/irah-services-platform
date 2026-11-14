"""Build the six IRAH awareness mailers (structured content -> HTML source).

Run:  python mailers/build.py
Then: python mailers/render.py
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "mailers"
OUT.mkdir(exist_ok=True)

# --------------------------------------------------------------------------
# icon set (line icons, 24×24, inherited from the original mailer artwork)
# --------------------------------------------------------------------------

ICONS = {
    "bank": "M3 9.8 12 4.2l9 5.6M5.4 11.2v7.4M9.8 11.2v7.4M14.2 11.2v7.4M18.6 11.2v7.4M3.2 20.4h17.6",
    "trend": "M4 16.8l4.8-5.6 3.6 2.8L18.4 7M14.6 7h3.8v3.8",
    "house": "M4 11.4 12 4.8l8 6.6v7.4a1.6 1.6 0 0 1-1.6 1.6H5.6A1.6 1.6 0 0 1 4 18.8zM9.6 20.4v-5.6h4.8v5.6",
    "document": "M6.6 3.6h7.2l4 4v12.8H6.6zM13.8 3.6v4h4M9.6 12h5.2M9.6 15.4h5.2M9.6 18.8h3.2",
    "shield": "M12 3.4l7.4 2.9v5.5c0 4.5-3.1 7.5-7.4 8.4-4.3-.9-7.4-3.9-7.4-8.4V6.3zM8.8 12l2.2 2.2 4.2-4.4",
    "lock": "M5 10.4h14a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1v-9a1 1 0 0 1 1-1zM8.4 10.4V7.6a3.6 3.6 0 0 1 7.2 0v2.8M12 15v2.6",
    "users": "M9 11.2a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM3.6 20c0-3 2.4-5.2 5.4-5.2s5.4 2.2 5.4 5.2M15.6 5.8a2.9 2.9 0 0 1 0 5.6M17 14.8c2.1.4 3.4 2.2 3.4 4.6",
    "card": "M3.4 6.8h17.2a1 1 0 0 1 1 1v8.4a1 1 0 0 1-1 1H3.4a1 1 0 0 1-1-1V7.8a1 1 0 0 1 1-1zM2.4 10.4h19.2M6 14.4h3.4",
    "calendar": "M4 5.8h16a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1v-13a1 1 0 0 1 1-1zM8 3.4v4M16 3.4v4M3 9.8h18M7.6 13.4h2M12.4 13.4h2M7.6 16.8h2M12.4 16.8h2",
    "target": "M12 3.6a8.4 8.4 0 1 0 0 16.8 8.4 8.4 0 0 0 0-16.8zM12 7.8a4.2 4.2 0 1 0 0 8.4 4.2 4.2 0 0 0 0-8.4z",
    "plus": "M12 5.2v13.6M5.2 12h13.6",
    "rupee": "M7 5.4h10M7 9.4h10M14.6 5.4c2.6 0 4 1.8 4 4s-1.4 4-4 4H7.6l6.6 6.2",
    "folder": "M3.4 6.8h5.6l2 2.4h9.6a1 1 0 0 1 1 1v9.6a1 1 0 0 1-1 1H3.4a1 1 0 0 1-1-1V7.8a1 1 0 0 1 1-1z",
    "gem": "M12 3.4l5.6 5.2L12 20.6 6.4 8.6zM6.4 8.6h11.2M9.6 8.6L12 3.4l2.4 5.2",
    "mail": "M3.4 5.8h17.2a1 1 0 0 1 1 1v10.4a1 1 0 0 1-1 1H3.4a1 1 0 0 1-1-1V6.8a1 1 0 0 1 1-1zM3.6 7.4L12 13.2l8.4-5.8",
    "pen": "M4 20l1.2-4.4L16 4.8l3.2 3.2L8.4 18.8zM13.6 7.2l3.2 3.2",
    "globe": "M12 3.6a8.4 8.4 0 1 0 0 16.8 8.4 8.4 0 0 0 0-16.8zM3.6 12h16.8M12 3.6c2.6 2.4 3.9 5.2 3.9 8.4s-1.3 6-3.9 8.4c-2.6-2.4-3.9-5.2-3.9-8.4s1.3-6 3.9-8.4z",
    "bell": "M6.4 16.8V11a5.6 5.6 0 0 1 11.2 0v5.8l1.6 2.2H4.8zM9.8 21h4.4",
    "clock": "M12 3.6a8.4 8.4 0 1 0 0 16.8 8.4 8.4 0 0 0 0-16.8zM12 7.4V12l3.2 2.2",
    "key": "M8 4.6a3.4 3.4 0 1 0 0 6.8 3.4 3.4 0 0 0 0-6.8zM10.4 10.4L20 20M16.6 16.6l2-2M19 19l1.4-1.4",
    "phone": "M6.2 3.6h3.2l1.6 4-2 1.7a12.6 12.6 0 0 0 5.7 5.7l1.7-2 4 1.6v3.2a2 2 0 0 1-2.2 2A17.8 17.8 0 0 1 4.2 5.8a2 2 0 0 1 2-2.2z",
    "leaf": "M4.6 19.4c0-8 5.4-13.4 14.8-14.8C19 12.6 13.6 18 5.6 18M4.6 19.4c2-3.4 4.4-5.8 7.4-7.4",
    "alert": "M12 3.8 21 19.6H3zM12 9.8v4.6M12 17.2v.2",
    "layers": "M12 3.6 21 8l-9 4.6L3 8zM3 12l9 4.6 9-4.6M3 16l9 4.6 9-4.6",
    "sliders": "M4 8h8M16 8h4M4 16h4M12 16h8M14 5v6M8 13v6",
    "cart": "M3 4h2l2.4 10.2h10.2L20 7H6M9.6 20a1 1 0 1 0 0-2 1 1 0 0 0 0 2zM18 20a1 1 0 1 0 0-2 1 1 0 0 0 0 2z",
}


def ico(name, cls="ico"):
    return (f'<span class="{cls}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="{ICONS[name]}"/></svg></span>')


# --------------------------------------------------------------------------
# block helpers
# --------------------------------------------------------------------------

def card(icon, title, text):
    return f'<div class="card">{ico(icon)}<div><h4>{title}</h4><p>{text}</p></div></div>'


def cards(cells, cols):
    return (f'<div class="cards" style="grid-template-columns:repeat({cols},1fr)">'
            + "".join(card(*c) for c in cells) + "</div>")


def mini(icon, title, text, warm=False):
    cls = "mini mini-warm" if warm else "mini"
    return f'<div class="{cls}">{ico(icon)}<div><h4>{title}</h4><p>{text}</p></div></div>'


def minis(cells, cols):
    return (f'<div class="minis" style="grid-template-columns:repeat({cols},1fr)">'
            + "".join(mini(*c) for c in cells) + "</div>")


def group(n, title, items):
    rows = "".join(
        f'<div class="gli"><div class="lihead">{ico(icon, "ico")}<h4>{t}</h4></div><p>{d}</p></div>'
        for icon, t, d in items
    )
    return f'<div class="group"><h3><span class="n">{n}</span>{title}</h3>{rows}</div>'


def groups(cols):
    return '<div class="groups">' + "".join(cols) + "</div>"


def bullets(items):
    return '<div class="bullets">' + "".join(f'<div class="bullet">{i}</div>' for i in items) + "</div>"


def colgroup(icon, title, items):
    return (f'<div class="col colgroup"><h3>{ico(icon, "ico")}<span>{title}</span></h3>{bullets(items)}</div>')


def split(left, right):
    return f'<div class="split">{left}{right}</div>'


def chips(cells):
    return '<div class="chips">' + "".join(
        f'<div class="chip">{ico(icon, "ico")}<div class="chip-copy"><strong>{t}</strong><p>{d}</p></div></div>'
        for icon, t, d in cells
    ) + "</div>"


def note(text):
    return f'<div class="note"><span class="note-mark">!</span><p>{text}</p></div>'


def also(label, text):
    return f'<div class="also"><b>{label}</b><span>{text}</span></div>'


def principle(fig, fig_label, text):
    return f"""
    <div class="principle">
      <div class="p-fig"><b>{fig}</b><span>{fig_label}</span></div>
      <div class="p-copy"><span class="k">The principle</span><p>{text}</p></div>
    </div>"""


def section(num, title, content):
    return f"""
    <div class="sec-row">
      <div class="sec"><span class="sec-num">{num}</span><h2>{title}</h2><span class="sec-line"></span></div>
      {content}
    </div>"""


def band(cells):
    out = "".join(
        f'<div><div class="k">{ico(icon, "bk")}{label}</div><div class="v">{value}</div></div>'
        for icon, label, value in cells
    )
    return f'<section class="band">{out}</section>'


FOOTER = """
  <footer class="footer">
    <div class="f-lock">
      <img src="../assets/images/logo.png" alt="">
      <div class="f-name">IRAH SERVICES LLP<span>Guide · Grow · Secure</span></div>
    </div>
    <div class="f-sep"></div>
    <div class="f-person">
      <span class="fi"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M12 11.6a3.8 3.8 0 1 0 0-7.6 3.8 3.8 0 0 0 0 7.6zM4.8 20.4c0-3.6 3.2-6 7.2-6s7.2 2.4 7.2 6"/></svg></span>
      <div><div class="nm">Hari Kant Prasher</div><div class="rl">Managing Director &amp; Partner</div></div>
    </div>
    <div class="f-sep"></div>
    <div class="f-contact">
      <div><span class="fi"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="M3.8 7l8.2 6 8.2-6"/></svg></span>harikant.irah@gmail.com</div>
      <div><span class="fi"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M6.2 3.6h3.2l1.6 4-2 1.7a12.6 12.6 0 0 0 5.7 5.7l1.7-2 4 1.6v3.2a2 2 0 0 1-2.2 2A17.8 17.8 0 0 1 4.2 5.8a2 2 0 0 1 2-2.2z"/></svg></span>8558822528</div>
    </div>
    <div class="f-tag">
      <div class="l1">Your Goals.<br>Our Commitment.</div>
      <div class="l2">Financial Journey</div>
    </div>
  </footer>"""


def shell(slug, title, guide_no, eyebrow, headline, standfirst, photo, body, band_cells, h1_size=60):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>IRAH · {title}</title>
<link rel="stylesheet" href="mailer.css">
<script>
if (window.self !== window.top) {{
  document.documentElement.classList.add('in-iframe');
}} else {{
  function fitStandalone() {{
    var m = document.querySelector('.mail');
    if (!m) return;
    var avail = Math.min(window.innerWidth - 32, 1080);
    if (avail < 1080) {{
      var s = Math.max(0.28, avail / 1080);
      m.style.transformOrigin = 'top center';
      m.style.transform = 'scale(' + s.toFixed(4) + ')';
      m.style.marginBottom = Math.round((s - 1) * 1080) + 'px';
    }} else {{
      m.style.transform = '';
      m.style.marginBottom = '';
    }}
  }}
  window.addEventListener('DOMContentLoaded', fitStandalone);
  window.addEventListener('resize', fitStandalone);
}}
</script>
</head>
<body>
<main class="mail">
  <div class="topbar"></div>

  <header class="masthead">
    <div class="lockup">
      <img src="../assets/images/logo.png" alt="IRAH Services LLP">
      <div>
        <div class="lockup-name">IRAH</div>
        <div class="lockup-sub">Services LLP</div>
      </div>
    </div>
    <div class="series">
      <div class="series-rule"></div>
      <div class="series-txt">Disciplined steps<br>for a secure tomorrow</div>
    </div>
  </header>
  <div class="masthead-rule"></div>

  <section class="hero">
    <div class="hero-copy">
      <div class="eyebrow">{eyebrow}</div>
      <h1 style="font-size:{h1_size}px">{headline}</h1>
      <p class="standfirst">{standfirst}</p>
    </div>
    <figure class="hero-photo">
      <div class="hero-photo-clip"><img src="../assets/images/mailers/photos/{photo}.jpg" alt=""></div>
    </figure>
  </section>

  <section class="body">
{body}
  </section>

{band(band_cells)}
{FOOTER.replace("{guide_no}", guide_no)}
</main>
</body>
</html>
"""


PAGES = []

# --------------------------------------------------------------------------
# 01 — Emergency & Medical Fund
# --------------------------------------------------------------------------
PAGES.append(("emergency-fund", dict(
    title="Emergency & Medical Fund",
    guide_no="No. 01",
    eyebrow="Protection &amp; Risk · Rule 1",
    headline="Emergency Fund &amp;<br>Medical Emergency Fund",
    standfirst="Be prepared for life’s uncertainties — build the emergency and medical cushion first.",
    photo="01-emergency-fund",
    h1_size=43,
    body=principle(
        "6–9<small>×</small>", "months of household expenses, kept liquid",
        "Maintain a <strong>separate family emergency fund</strong> in a conservative, liquid instrument — a flexi FD, arbitrage fund or liquid fund — and keep a second corpus for medical emergencies.",
    ) + section("01", "Four habits that keep it ready", cards([
        ("bank", "Keep it accessible", "Park it in liquid, low-risk instruments you can reach."),
        ("folder", "Keep it separate", "Maintain it separately from regular investments."),
        ("calendar", "Review it periodically", "Reassess every year, or after a major event (e.g. marriage, child, home loan)."),
        ("plus", "Include a medical corpus", "An additional buffer for medical emergencies, held in low-risk, high-liquidity instruments."),
    ], 2)) + section("02", "Where the fund sits", cards([
        ("leaf", "Flexi FD", "Partial withdrawal without breaking the deposit."),
        ("trend", "Arbitrage fund", "Low volatility, equity taxation."),
        ("bank", "Liquid fund", "High liquidity, low volatility."),
    ], 3)),
    band_cells=[
        ("target", "Goal", "Financially prepared for the unexpected, without disrupting long-term goals."),
        ("clock", "Time frame", "Immediate"),
        ("key", "Takeaway", "A small cushion today can make a big difference tomorrow."),
    ],
)))

# --------------------------------------------------------------------------
# 02 — Medical Insurance
# --------------------------------------------------------------------------
PAGES.append(("medical-insurance", dict(
    title="Medical Insurance",
    guide_no="No. 02",
    eyebrow="Protection &amp; Risk",
    headline="Medical Insurance",
    standfirst="Stay protected, and focus on what truly matters. A comprehensive health insurance cover lets treatment decisions stay medical — never financial.",
    photo="02-medical-insurance",
    h1_size=64,
    body=principle(
        "₹40–50<small>L</small>", "recommended family cover, expandable",
        "Adequate health cover ensures you and your family receive the <strong>best medical care without financial stress</strong>. Review the sum insured as medical costs rise.",
    ) + section("01", "Two moves, every year", cards([
        ("calendar", "Pay the premium on schedule", "Timely renewal keeps cover active and benefits intact."),
        ("plus", "Lift cover to ₹50 lakh", "Increase the base cover, or add a top-up / super top-up."),
    ], 2)) + section("02", "Key features to consider", cards([
        ("rupee", "Coverage amount", "Base cover with a total expandable limit of ₹40–50 lakh."),
        ("target", "Minor deductible", "₹25,000–₹1,00,000 deductible reduces the premium cost."),
        ("shield", "Top-up / super top-up", "Enhances coverage further at a lower premium."),
        ("trend", "Multiplier options", "Cover grows 2×–3× automatically with no claim bonus."),
        ("document", "Right declaration", "Disclose medical history accurately to avoid claim rejection."),
        ("users", "Family floater", "Covers the entire family under one plan for greater flexibility."),
    ], 3)),
    band_cells=[
        ("target", "Goal", "Adequate health cover of ₹40–50 lakh, expandable, for a worry-free life."),
        ("clock", "Time frame", "Ongoing"),
        ("shield", "Remember", "Renew on time, enhance next, declare honestly."),
    ],
)))

# --------------------------------------------------------------------------
# 03 — Term Insurance
# --------------------------------------------------------------------------
PAGES.append(("term-insurance", dict(
    title="Term Insurance",
    guide_no="No. 03",
    eyebrow="Protection &amp; Risk",
    headline="Term Insurance",
    standfirst="Financial protection for the people who matter — helping your family meet future liabilities and maintain their lifestyle in your absence.",
    photo="03-term-insurance",
    h1_size=64,
    body=principle(
        "65", "cover to age 65, or the liability period",
        "Size the cover to your liabilities — <strong>home loan, education, household expenses</strong> — and keep the policy in force through your earning years.",
    ) + section("01", "Why it matters — and what to check", split(
        colgroup("shield", "Why term insurance", [
            "Provides a <strong>lump sum</strong> to your family in your absence.",
            "Covers existing and future <strong>liabilities</strong> — home loan, education, family commitments.",
            "Ensures <strong>financial stability</strong>, so your family’s goals are not derailed.",
            "Provides for liabilities — it is <strong>not a replacement for income</strong>.",
        ]),
        colgroup("sliders", "Key considerations", [
            "<strong>Coverage amount</strong> that meets total liabilities and future needs.",
            "<strong>Policy term</strong> to age 65, or the liability period — whichever is later.",
            "<strong>Affordable premiums</strong>: compare plans, including online options.",
            "<strong>Right declaration</strong> of all material information, to avoid claim rejection later.",
        ]),
    )) + section("02", "Points to keep in mind", minis([
        ("target", "Assess liabilities", "Loans, education and dependants."),
        ("trend", "Compare plans", "Across insurers, online included."),
        ("document", "Keep it simple", "Pure term, adequate cover."),
        ("calendar", "Review cover", "Increase with a new loan or a child."),
    ], 4)) + note("<strong>An important note.</strong> Term insurance is a protection tool for your family’s liabilities — not an investment, and not a means of wealth creation. Disclose all material information, and carry sufficient cover until 65 or the end of your liability period."),
    band_cells=[
        ("target", "Goal", "Every family liability covered, if you are not there to pay it."),
        ("clock", "Horizon", "To age 65, or the end of the liability period"),
        ("shield", "Note", "The right cover today ensures your family’s tomorrow remains secure."),
    ],
)))

# --------------------------------------------------------------------------
# 04 — Family Asset Register
# --------------------------------------------------------------------------
PAGES.append(("family-asset-register", dict(
    title="Family Asset Register",
    guide_no="No. 04",
    eyebrow="Legacy &amp; Succession",
    headline="Family Asset<br>Register",
    standfirst="Organise. Document. Empower your family with one complete record of every asset — without passwords or security questions.",
    photo="04-family-asset-register",
    h1_size=58,
    body=principle(
        "Zero", "passwords or security questions recorded",
        "Create a <strong>complete and updated register</strong> so your loved ones can easily access and manage every asset when needed — clear, current and free of secrets.",
    ) + section("01", "What to include", cards([
        ("bank", "Bank accounts", "Account type, number, branch, IFSC, last 4 card digits &amp; RM contact."),
        ("trend", "Investments", "Demat (DP/Client ID), MF folios, FDs, bonds, EPF, PPF, NPS &amp; policies."),
        ("house", "Property details", "Address, ownership, sale deed / agreement &amp; builder, society or lawyer."),
        ("document", "Important documents", "PAN, Aadhaar, Voter ID, passport, licence, UAN, ESIC &amp; storage location."),
        ("gem", "Other valuables", "Gold, jewellery, art, vehicles (RC), bank lockers &amp; loans given or taken."),
        ("users", "Key contacts", "Family, chartered accountant, lawyer, financial distributor &amp; confidants."),
    ], 3)) + section("02", "Why it matters", chips([
        ("users", "Easy access", "Your family can manage matters when needed."),
        ("shield", "Less risk", "Of loss, fraud or legal complication."),
        ("folder", "Nothing scattered", "One reliable source, kept current."),
        ("target", "Clarity", "Peace of mind for you and your loved ones."),
        ("leaf", "Small effort", "A big difference, created today."),
    ])),
    band_cells=[
        ("target", "Goal", "A complete, updated register the family can use."),
        ("clock", "Time frame", "Immediate"),
        ("lock", "Important note", "Never store passwords. Keep it in a safe, accessible place."),
    ],
)))

# --------------------------------------------------------------------------
# 05 — Nominations & Succession
# --------------------------------------------------------------------------
PAGES.append(("nominations-succession", dict(
    title="Nominations & Succession",
    guide_no="No. 05",
    eyebrow="Legacy &amp; Succession",
    headline="Nominations &amp;<br>Succession Planning",
    standfirst="Ensure your assets reach the right people — one line on an account form decides how smoothly your family inherits what you built.",
    photo="05-nominations-succession",
    h1_size=46,
    body=principle(
        "12", "nomination checkpoints, in this guide",
        "Keep a complete summary of every account, update each nomination, and back them with a <strong>valid Will</strong>. A nominee is a custodian — the Will decides who inherits.",
    ) + section("01", "What to check and keep updated", minis([
        ("bank", "Savings accounts", "Updated on every account."),
        ("rupee", "Fixed deposits", "Across banks and NBFCs."),
        ("trend", "Demat accounts", "Trading and investment."),
        ("folder", "Mutual funds", "A nominee on every folio."),
        ("document", "Bonds &amp; debentures", "Nomination on all securities."),
        ("mail", "Post office", "PPF, NSC, KVP and other schemes."),
        ("lock", "Bank lockers", "Registered for every locker."),
        ("shield", "Other assets", "Insurance, Provident Fund, NPS."),
        ("pen", "Will &amp; succession", "Valid Will; review after major life changes.", True),
        ("key", "Safe custody", "Original Will stored safely; location shared.", True),
        ("users", "Executor awareness", "Knows their role &amp; where Will is kept.", True),
        ("layers", "Succession details", "Assets, liabilities, nominees &amp; contacts.", True),
    ], 4)) + section("02", "Why it matters", chips([
        ("trend", "Smooth transfer", "Assets reach the right people."),
        ("clock", "Fewer delays", "Less legal confusion and family strain."),
        ("document", "Family aware", "They know where documents are."),
        ("key", "Executor ready", "Able to act efficiently."),
        ("shield", "Peace of mind", "For you now, and for them."),
    ])),
    band_cells=[
        ("target", "Goal", "A smooth, hassle-free transfer of every asset."),
        ("clock", "Time frame", "Immediate"),
        ("pen", "Action", "Review the Will, verify nominations, keep the original safe, inform the executor."),
    ],
)))

# --------------------------------------------------------------------------
# 06 — Credit & Debit Card Safety
# --------------------------------------------------------------------------
PAGES.append(("card-safety", dict(
    title="Credit & Debit Card Safety",
    guide_no="No. 06",
    eyebrow="Digital &amp; Financial Safety",
    headline="Credit &amp; Debit<br>Card Safety",
    standfirst="Use cards smartly: keep limits low, monitor usage and follow the basics. Limits can always be raised temporarily when needed.",
    photo="06-card-safety",
    h1_size=58,
    body=principle(
        "Zero", "OTPs you should ever share",
        "Set appropriate limits, monitor usage and <strong>follow the basics</strong> to protect yourself from fraud — control is a habit, not a setting.",
    ) + section("01", "Four habits, fourteen rules", groups([
        group("A", "Set &amp; manage limits", [
            ("card", "Set low daily limits", "Keep minimum (e.g. ₹50,000); raise temporarily."),
            ("sliders", "Separate limits", "Different caps for domestic and international use."),
            ("globe", "Block international use", "Off unless you are actually travelling."),
            ("bank", "Disable cash withdrawal", "No cash advances on credit cards."),
        ]),
        group("B", "Secure your OTPs", [
            ("lock", "Never share OTPs", "No bank asks for OTP, PIN, CVV or card details — on any channel."),
            ("phone", "Beware fraud calls", "Urgency and authority are warning signs."),
            ("shield", "Use official channels", "Use the bank’s app, site, branch or helpline."),
            ("bell", "Enable alerts", "SMS, email and app alerts for every charge."),
        ]),
        group("C", "Monitor usage", [
            ("document", "Review statements", "Look for unfamiliar entries."),
            ("rupee", "Verify all charges", "Ensure every charge is genuine; query it at once."),
            ("calendar", "Track recurring debits", "Review OTT, subscriptions &amp; utilities; cancel unused."),
        ]),
        group("D", "Use responsibly", [
            ("cart", "Use only when needed", "Planned expenses, not impulse."),
            ("globe", "Forex usage", "Use a forex card, or enable temporarily; check rates &amp; charges."),
            ("alert", "Report &amp; block quickly", "Lost or misused? Report at once."),
        ]),
    ])) + note("<strong>If a card is lost or misused:</strong> call the bank, block it in the app, and report at cybercrime.gov.in or 1930."),
    band_cells=[
        ("target", "Goal", "Cards used safely, with limits low and usage monitored."),
        ("clock", "Time frame", "Immediate"),
        ("shield", "Result", "Safe transactions; far greater peace of mind."),
    ],
)))


for slug, data in PAGES:
    (OUT / f"{slug}.html").write_text(shell(slug, **data), encoding="utf-8")
    print("wrote", OUT / f"{slug}.html")
