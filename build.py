#!/usr/bin/env python3
"""Builds the Tree Toys site into plain HTML files.

Run:  python3 build.py
Edits go in this file (copy and structure) and css/site.css (look).
The generated .html files are committed so the host only has to copy files.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).parent
SIZES = json.loads((ROOT / "img" / "sizes.json").read_text())

FILM = "https://treetoys.com/wp-content/uploads/2020/12/TT_final_edit_compressed.mp4"
BOOK = "https://treetoys.com/nuremberg-book/"
ARROW = ('<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
         'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="M13 6l6 6-6 6"/></svg>')

PAGES = {
    "home": ("", "Tree Toys | OEM and own-brand toy manufacturing",
             "Tree Toys designs and makes science kits, wooden games and puzzles for other brands, and runs two of its own: WILD! Science and Roo Games."),
    "make": ("make-it-yours/", "Make it yours | OEM and own-brand manufacturing | Tree Toys",
             "Put your brand on science kits, wooden games and puzzles. Start from the Tree Toys range or build something of your own."),
    "quality": ("quality/", "Quality and compliance | Tree Toys",
                "How Tree Toys products are audited and tested: BV, Sedex, ICTI, SGS, FSC, ISO 9001, ISO 8124 and CE."),
    "about": ("about/", "About Tree Toys",
              "Australian-founded and Taipei-based, Tree Toys has been designing and making children's products for more than thirty years."),
    "contact": ("contact/", "Meet us and contact | Tree Toys",
                "Meet Tree Toys at Spielwarenmesse Nuremberg, 2 to 6 February 2027, or send us an enquiry."),
}


class Page:
    def __init__(self, key):
        self.key = key
        self.path, self.title, self.desc = PAGES[key]
        self.up = "../" if self.path else ""

    def url(self, key):
        return (self.up + PAGES[key][0]) or "./"

    def img(self, name, alt, cls="", lazy=True):
        w, h = SIZES[name]
        c = f' class="{cls}"' if cls else ""
        l = ' loading="lazy" decoding="async"' if lazy else ""
        return f'<img src="{self.up}img/{name}" alt="{alt}" width="{w}" height="{h}"{c}{l}>'

    def link(self, key, label, cls="arrow-link"):
        return f'<a class="{cls}" href="{self.url(key)}">{label} {ARROW}</a>'

    # ---- shared pieces
    def head(self):
        return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{self.title}</title>
<meta name="description" content="{self.desc}">
<meta name="robots" content="noindex, nofollow">
<meta property="og:title" content="{self.title}">
<meta property="og:description" content="{self.desc}">
<meta property="og:type" content="website">
<link rel="icon" href="{self.up}img/logo-tt.png">
<link rel="preload" href="{self.up}fonts/bricolage-grotesque.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{self.up}fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{self.up}css/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="notice">Test build. Forms are not connected yet.</div>
<header class="site-header">
<div class="wrap">
<a class="logo" href="{self.url('home')}" aria-label="Tree Toys home">{self.img('logo-tt.png', 'Tree Toys', lazy=False)}</a>
<nav class="nav" aria-label="Main">
{self.nav('make', 'Make it yours')}
{self.nav('quality', 'Quality')}
{self.nav('about', 'About')}
{self.nav('contact', 'Meet us')}
<a class="btn btn--dark btn--sm" href="{'#talk' if self.key in ('home', 'make', 'contact') else self.url('contact') + '#talk'}">Start a conversation</a>
</nav>
</div>
</header>
<main id="main">
'''

    def nav(self, key, label):
        cur = ' aria-current="page"' if key == self.key else ""
        return f'<a href="{self.url(key)}"{cur}>{label}</a>'

    def foot(self):
        return f'''</main>
<footer class="site-footer">
<div class="wrap">
<div class="cols3">
<div class="col">
<div class="logo-chip">{self.img('logo-tt.png', 'Tree Toys')}</div>
<div class="tagline">Dreamed up. Drawn up. Made properly.</div>
<div>Makers of WILD! Science and Roo Games</div>
</div>
<div class="col">
<b>Tree Toys Corporation</b>
<div>8F, No. 16, Lane 120, Sec. 1, Neihu Road, Neihu District, Taipei 114, Taiwan</div>
<a href="mailto:info@treetoys.com.tw">info@treetoys.com.tw</a>
<a href="tel:+886227978086">+886 2 2797 8086</a>
</div>
<div class="col">
<b>The Tree Toys Preview</b>
<div>Our trade newsletter, every two months: new ranges, launches and where to find us.</div>
<a href="{self.url('contact')}#talk"><b>Sign up for The Preview</b></a>
<div class="links"><a href="https://wildscience.net/">WILD! Science</a><a href="https://www.roogames.co/">Roo Games</a><a href="https://treetoys.com/privacy/">Privacy</a></div>
</div>
</div>
<div class="legal">© 2026 Tree Toys Corporation</div>
</div>
</footer>
</body>
</html>
'''

    def hero(self, eyebrow, h1, lead, extra=""):
        return f'''<section class="hero hero--page">
<div class="wrap">
<div class="hero__grid">
<div class="stack">
<p class="eyebrow">{eyebrow}</p>
<h1>{h1}</h1>
</div>
<div class="hero__side">
<p>{lead}</p>
{extra}
</div>
</div>
</div>
</section>
'''

    def talk(self, heading='Tell us what you have <span class="hl">in mind.</span>'):
        return f'''<section class="section section--dark" id="talk">
<div class="wrap talk">
<div class="stack">
<h2>{heading}</h2>
<p class="lead">A few lines is plenty. Someone from the sales team will come back to you, not a form letter.</p>
<div class="aside">
<b>Rather meet in person?</b>
<div>Spielwarenmesse Nuremberg, 2 to 6 February 2027. Meetings run 30 minutes.</div>
<a href="{BOOK}">Book a time in Nuremberg</a>
</div>
</div>
<form class="form" action="#" method="post" onsubmit="return false">
<div class="fields">
<div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
<div class="field"><label for="f-company">Company</label><input id="f-company" name="company" type="text" autocomplete="organization" required></div>
<div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
<div class="field"><label for="f-country">Country</label><input id="f-country" name="country" type="text" autocomplete="country-name" required></div>
</div>
<fieldset>
<legend>What are you interested in?</legend>
<div class="choices">
<label><input type="checkbox" name="interest" value="Science kits">Science kits</label>
<label><input type="checkbox" name="interest" value="Wooden games">Wooden games</label>
<label><input type="checkbox" name="interest" value="Puzzles and preschool">Puzzles and preschool</label>
<label><input type="checkbox" name="interest" value="Not sure yet">Not sure yet</label>
</div>
</fieldset>
<fieldset>
<legend>How would you like to start?</legend>
<div class="choices">
<label><input type="radio" name="start" value="A">From your range (A)</label>
<label><input type="radio" name="start" value="B">Something of our own (B)</label>
</div>
</fieldset>
<div class="field"><label for="f-msg">Anything else we should know</label><textarea id="f-msg" name="message" rows="4"></textarea></div>
<button class="btn btn--dark" type="submit">Send enquiry</button>
<p class="form__note">Test build: this form does not send yet.</p>
</form>
</div>
</section>
'''


STEPS = '''<ol class="steps">
<li><b><span>1</span>Talk</b>Tell us your market, your shelf and what you want the range to do.</li>
<li><b><span>2</span>Shape</b>We propose products, contents and a packaging direction for your brand.</li>
<li><b><span>3</span>Sample</b>Review and approve samples before production begins.</li>
<li><b><span>4</span>Order</b>Confirm quantities and timing once you're happy with the sample.</li>
<li><b><span>5</span>Production</b>We manufacture and ship, product and packaging together.</li>
</ol>'''

CHANGES = [("Artwork", "Your brand, your design", "Logo, colours and illustration across the whole pack."),
           ("Packaging", "Your format", "Box size, structure, window and finish to suit your shelf."),
           ("Contents", "Your set", "Choose the experiments, pieces and components that go in."),
           ("Exclusive parts", "Your own pieces", "Specially designed components made only for your product.")]

OPT_A = ("Option A", "Start from our range",
         "Pick from kits and games we already make. We put your brand, your artwork and your languages on a packaging system that's been built for the shelf.",
         ["The fastest way to a finished range", "Established products. Ready-to-adapt packaging.", "One look across every box"])
OPT_B = ("Option B", "Build something of your own",
         "Change what's in the box, not just what's on it. Custom components, exclusive parts, a set built around your market, or a new product developed together.",
         ["Contents chosen for your customers", "Packaging in your own visual language", "A product your competitors can't offer"])

Q_MIN = ("What are the minimums and lead times?", "Practical minimums and clear production timelines. Tell us the range you have in mind and we'll give you straight answers on quantities and timing.")
Q_NAME = ("Whose name is on the pack?", "Your brand leads the pack. Kinlea Holdings / Tree Toys remains the designer and maker of the product, and our IP notice stays on the box.")
Q_SAMPLE = ("Do we see it before you make it?", "Always. You review and approve samples before production begins.")


def qa(items):
    return '<dl class="qa">\n' + "\n".join(f"<div><dt>{q}</dt><dd>{a}</dd></div>" for q, a in items) + "\n</dl>"


def film(p):
    return (f'<div class="film"><video controls preload="none" poster="{p.up}img/film-poster.jpg" '
            f'aria-label="Two minutes inside Tree Toys"><source src="{FILM}" type="video/mp4">'
            f'<a href="{FILM}">Watch the Tree Toys film</a></video></div>')


# ------------------------------------------------------------------ home
def home():
    p = Page("home")
    return p.head() + f'''<section class="hero">
<div class="wrap">
<div class="hero__grid">
<h1>We make toys for other brands. <span class="hl">We also run two of our own.</span></h1>
<div class="hero__side">
<p>That second part is why the first part works. Tree Toys designs and makes science kits, wooden games and puzzles, and sells its own as WILD! Science and Roo Games. What we learn on our shelf goes into yours.</p>
<div class="btn-row">
<a class="btn btn--yellow" href="#talk">Start a conversation</a>
<a class="btn btn--ghost" href="#proof">See the evidence</a>
</div>
</div>
</div>
<figure>
<figcaption>Our own shelf: the 2027 WILD! Science range.</figcaption>
{p.img('shelf-wide.jpg', 'The full 2027 WILD! Science range laid out across four retail bays', lazy=False)}
</figure>
</div>
</section>
<div class="strip">
<div class="wrap">
<span class="tagline">Dreamed up. Drawn up. Made properly.</span>
<span>Australian-founded · Taipei-based · 30+ years · Audited: BV · Sedex · ICTI · SGS · FSC</span>
</div>
</div>

<section class="section section--tight-bottom" aria-labelledby="offer-h">
<div class="wrap cols">
<div class="stack">
<p class="eyebrow">Make it yours</p>
<h2 class="h2--sm" id="offer-h">Science kits and wooden games, under your brand.</h2>
<p class="lead">Start from a range that already works on shelf, or bring us the idea and we'll build it with you. Your logo goes where ours would.</p>
{p.link('make', 'See how Make it yours works')}
</div>
<div class="packs">
{p.img('oem-chem.jpg', 'A chemistry lab kit in generic packaging with a your-logo panel', 'left')}
{p.img('oem-frame.jpg', 'A wooden frame game in generic packaging')}
{p.img('oem-snail.jpg', 'A wooden pull-along toy and its box in generic packaging', 'left')}
</div>
</div>
</section>

<section class="section section--tight-bottom" id="proof">
<div class="wrap stack stack--lg">
<div class="stack narrow">
<p class="eyebrow">The evidence</p>
<h2>Four things we do for our own brands before we do them for yours.</h2>
</div>
<div class="evidence">
<article>
<div class="stack">
<div class="tag"><span class="num">01</span>{p.img('logo-ws.webp', 'WILD! Science')}</div>
<h3>Plan a range, not a one-off.</h3>
<p class="lead">One master brand, six ranges, 41 kits. Each range has a clear role and price tier, so two bays or four still read as one system.</p>
</div>
{p.img('ws-families.jpg', 'Six WILD! Science packs, one from each range', 'pic pic--32')}
</article>
<article class="flip">
<div class="stack">
<div class="tag"><span class="num">02</span>{p.img('logo-ws.webp', 'WILD! Science')}</div>
<h3>Design the pack to sell from the shelf.</h3>
<p class="lead">Every WILD! Science kit has new artwork for 2027: clearer titles, one family look, and the experiment on the front where a child can see it.</p>
</div>
{p.img('endcap.jpg', 'The 2027 WILD! Science range on a retail end cap', 'pic pic--32 pic--top')}
</article>
<article>
<div class="stack">
<div class="tag"><span class="num">03</span>{p.img('logo-roo.png', 'Roo Games')}</div>
<h3>Build formats that keep growing.</h3>
<p class="lead">Glow &amp; Solve turns a giant floor puzzle into a mystery: build it, shine the UV torch, solve the case. Same system, new adventure with every title.</p>
</div>
{p.img('roo-glow.jpg', 'Two children shining a UV torch over a Glow and Solve floor puzzle', 'pic pic--32')}
</article>
<article class="flip">
<div class="stack">
<div class="tag"><span class="num">04</span></div>
<h3>Take it through the audits.</h3>
<p class="lead">Our own kits face the same checks your quality team will ask about: BV, Sedex, ICTI, SGS and FSC. The compliance team sits in our Taipei office, next to the designers.</p>
{p.link('quality', 'Quality and compliance')}
</div>
{p.img('lab.jpg', 'A compliance technician testing a sample in the lab', 'pic pic--32')}
</article>
</div>
<div class="brand-links"><span>See the brands for yourself:</span><a href="https://wildscience.net/">wildscience.net</a><a href="https://www.roogames.co/">roogames.co</a></div>
</div>
</section>

<section class="section" id="make">
<div class="wrap panel">
<div class="cols cols--end">
<h2>Now put <span class="hl">your name</span> on it.</h2>
<p class="lead">Make it yours. The science and the wood are ours. The brand on the front of the box is yours, and you don't have to start from zero.</p>
</div>
<div class="packs packs--4">
{p.img('oem-earth.jpg', 'An earth science lab kit in generic packaging')}
{p.img('oem-frame.jpg', 'A wooden frame game in generic packaging')}
{p.img('oem-geode.jpg', 'A crystal geode lab kit in generic packaging')}
{p.img('oem-kloak.jpg', 'A wooden strategy game in generic packaging')}
</div>
<div class="grid grid--2">
<div class="option"><p class="eyebrow">{OPT_A[0]}</p><h3>{OPT_A[1]}</h3><p>{OPT_A[2]}</p><p class="punch">The fastest way to a finished range.</p></div>
<div class="option"><p class="eyebrow">{OPT_B[0]}</p><h3>{OPT_B[1]}</h3><p>{OPT_B[2]}</p><p class="punch">A product your competitors can't offer.</p></div>
</div>
<dl class="grid grid--4 changes">
{"".join(f"<div><dt>{k}</dt><dd>{d}</dd></div>" for k, _, d in CHANGES)}
</dl>
<a class="btn btn--yellow" href="{p.url('make')}" style="align-self: flex-start">How Make it yours works</a>
</div>
</section>

<section class="section section--sand" id="questions">
<div class="wrap cols cols--top">
<div class="stack">
<p class="eyebrow">Before you ask</p>
<h2>Straight answers.</h2>
<p class="lead">The questions a product manager asks in the first meeting, answered here so the meeting can be about your range.</p>
<a class="btn btn--dark" href="#talk" style="align-self: flex-start; margin-top: 8px">Ask us something else</a>
</div>
{qa([("Can we change what's in the box?", "Yes. Choose the experiments, pieces and components, or have parts designed only for your product."), Q_NAME, Q_MIN, Q_SAMPLE,
     ("Is it audited and tested?", "Audited: BV, Sedex, ICTI, SGS and FSC. ISO 9001 quality management [CERTIFICATE HOLDER TO CONFIRM]. Products tested to ISO 8124 and CE requirements."),
     ("Will our product end up on your website?", "No. Every pack shown here is a Tree Toys product in generic packaging. We never show another customer's product.")])}
</div>
</section>

<section class="section section--tight-bottom">
<div class="wrap stack" style="gap: 36px">
<h2 class="h2--sm">Five steps, one team.</h2>
{STEPS}
</div>
</section>

<section class="section" id="people">
<div class="wrap cols">
<div class="stack">
<p class="eyebrow">Who you'd be working with</p>
<h2 class="h2--sm">Australian&#8209;founded. Taipei&#8209;based. Thirty years in.</h2>
<p class="lead">Design, development, art and compliance sit together in our Taipei office. Production is in China. One team handles the product and the packaging, so nothing falls between two suppliers.</p>
{p.link('about', 'About Tree Toys')}
</div>
{film(p)}
</div>
</section>
''' + p.talk() + p.foot()


# ------------------------------------------------------------------ make it yours
def make():
    p = Page("make")

    def opt(o, pics):
        lis = "".join(f"<li>{b}</li>" for b in o[3])
        return (f'<article class="card"><div class="card__pics">{"".join(p.img(n, a) for n, a in pics)}</div>'
                f'<div class="card__body"><p class="eyebrow">{o[0]}</p><h3>{o[1]}</h3><p>{o[2]}</p><ul class="plus">{lis}</ul></div></article>')

    return p.head() + p.hero("OEM and own-brand manufacturing", 'Make it <span class="hl">yours.</span>',
        "The science and the wood are ours. The brand on the front of the box is yours. Start from a range that already works on shelf, or bring us the idea and we'll build it with you.",
        '<div class="btn-row"><a class="btn btn--yellow" href="#talk">Talk to us about your range</a></div>') + f'''
<section class="section section--tight-bottom">
<div class="wrap stack stack--lg">
<div class="stack narrow">
<p class="eyebrow">Two ways to start</p>
<h2>You don't have to start from zero.</h2>
<p class="lead">We already make the products and we already have the packaging system. How much of it you change is up to you.</p>
</div>
<div class="grid grid--2">
{opt(OPT_A, [('oem-earth.jpg', 'An earth science lab kit in generic packaging'), ('oem-kloak.jpg', 'A wooden strategy game in generic packaging')])}
{opt(OPT_B, [('oem-stacker.jpg', 'A wooden shape stacker and its box in generic packaging'), ('oem-geode.jpg', 'A crystal geode lab kit in generic packaging')])}
</div>
</div>
</section>

<section class="section">
<div class="wrap stack" style="gap: 36px">
<h2 class="h2--sm">What you can change: as much or as little as you need.</h2>
<div class="grid grid--4">
{"".join(f'<div class="rule"><div class="eyebrow">{k}</div><div class="t">{t}</div><p>{d}</p></div>' for k, t, d in CHANGES)}
</div>
</div>
</section>

<section class="section section--sand">
<div class="wrap stack stack--lg">
<div class="cols cols--end">
<h2>Science on one side. Wood on the other.</h2>
<p class="lead">Science kits, wooden games, preschool games and puzzles. We make them under our own brands, WILD! Science and Roo Games, and under the brands of the companies we manufacture for.</p>
</div>
<div class="packs packs--wall">
{p.img('oem-chem.jpg', 'A chemistry lab kit in generic packaging', 'left')}
{p.img('oem-earth.jpg', 'An earth science lab kit in generic packaging')}
{p.img('oem-geode.jpg', 'A crystal geode lab kit in generic packaging')}
{p.img('oem-frame.jpg', 'A wooden frame game in generic packaging')}
{p.img('oem-match.jpg', 'A wooden shape matching toy and its box in generic packaging', 'left')}
{p.img('oem-snail.jpg', 'A wooden pull-along toy and its box in generic packaging', 'left')}
</div>
<p class="small">Images show Tree Toys products in generic packaging. We never show another customer's product.</p>
</div>
</section>

<section class="section">
<div class="wrap stack" style="gap: 36px">
<p class="eyebrow">How it works</p>
<h2 class="h2--sm">Five steps, one team.</h2>
{STEPS}
</div>
</section>

<section class="section section--sand">
<div class="wrap cols cols--top">
<div class="stack">
<p class="eyebrow">Before you ask</p>
<h2>Straight answers.</h2>
</div>
{qa([Q_MIN, Q_NAME, Q_SAMPLE, ("Who handles the packaging?", "We do. One team handles the product and the packaging, so nothing falls between two suppliers.")])}
</div>
</section>
''' + p.talk() + p.foot()


# ------------------------------------------------------------------ quality
def quality():
    p = Page("quality")
    audits = [("BV", "Bureau Veritas: testing and inspection"), ("Sedex", "Supplier Ethical Data Exchange"), ("ICTI", "ICTI Ethical Toy Program"),
              ("SGS", "Testing, inspection and certification"), ("FSC", "Forest Stewardship Council")]
    return p.head() + p.hero("Quality and compliance", 'We put our own name through it <span class="hl">first.</span>',
        "The checks your quality team will ask about are ones our own brands already face. WILD! Science and Roo Games go to retail under these audits and test standards.") + f'''
<section class="section section--tight-bottom">
<div class="wrap stack stack--lg">
<div class="stack narrow">
<p class="eyebrow">Audits</p>
<h2>Third-party audited.</h2>
</div>
<div class="grid grid--5">
{"".join(f'<div class="audit"><div class="t">{n}</div><p>{w}</p><p class="todo">[SCOPE AND CERTIFICATE TO CONFIRM]</p></div>' for n, w in audits)}
</div>
</div>
</section>

<section class="section">
<div class="wrap cols">
{p.img('lab.jpg', 'A compliance technician testing a sample in the lab', 'pic pic--32')}
<div class="stack">
<p class="eyebrow">Standards</p>
<h2 class="h2--sm">What the product is tested to.</h2>
<ul class="spec">
<li><b>Quality management</b><span>ISO 9001 [CERTIFICATE HOLDER TO CONFIRM]</span></li>
<li><b>Toy safety</b><span>ISO 8124</span></li>
<li><b>European market</b><span>CE requirements</span></li>
</ul>
<p class="small">Selling somewhere with its own rules? Tell us the market and we'll tell you what the product needs.</p>
</div>
</div>
</section>

<section class="section section--sand">
<div class="wrap grid grid--3">
<div class="stack"><h3>A compliance team, in house</h3><p>Compliance sits in our Taipei office alongside design and development, so safety questions are answered while the product is still on the drawing board.</p></div>
<div class="stack"><h3>Samples before production</h3><p>You review and approve samples before production begins. Nothing is made at volume until you have signed it off.</p></div>
<div class="stack"><h3>Documents on request</h3><p>Test documentation is sent by email on request. Ask for what your quality team needs and we'll send it.</p>{p.link('contact', 'Request documents')}</div>
</div>
</section>

<section class="section">
<div class="wrap callout">
<h2>Got a compliance question about <span class="hl">your market?</span></h2>
<div class="stack"><p>Send it over. It goes to the people who deal with it every day.</p><a class="btn btn--yellow" href="{p.url('contact')}#talk" style="align-self: flex-start">Start a conversation</a></div>
</div>
</section>
''' + p.foot()


# ------------------------------------------------------------------ about
def about():
    p = Page("about")

    def brand(logo, name, tag, body, url, label, img, alt):
        return (f'<article class="card">{p.img(img, alt, "cover-1610")}<div class="card__body">'
                f'<div class="brand-head">{p.img(logo, "")}<div><h3>{name}</h3><div class="small">{tag}</div></div></div>'
                f'<p>{body}</p><a class="arrow-link" href="{url}">{label} {ARROW}</a></div></article>')

    return p.head() + p.hero("About Tree Toys", 'Australian-founded. Taipei-based. <span class="hl">Thirty years in.</span>',
        "We design and make children's products: science kits, wooden games, preschool games and puzzles. We sell our own as WILD! Science and Roo Games, and we make them for other brands.") + f'''
<section class="section section--tight-bottom">
<div class="wrap cols">
{film(p)}
<div class="stack">
<p class="eyebrow">Our story</p>
<h2 class="h2--sm">Making children's products properly for more than thirty years.</h2>
<p class="lead">[FOUNDING STORY: the year, who started it, and why Taipei. Two or three plain sentences from Dennis or Crystal.]</p>
</div>
</div>
</section>

<section class="section">
<div class="wrap stack" style="gap: 36px">
<h2 class="h2--sm">Where the work happens.</h2>
<div class="grid grid--3">
<div class="rule"><div class="eyebrow">Taipei</div><div class="t">Design to compliance</div><p>Design, development, art, compliance and sales sit together in our Taipei office.</p></div>
<div class="rule"><div class="eyebrow">China</div><div class="t">Production</div><p>[HOW PRODUCTION IS DESCRIBED: own factory, partner factories, or both. To confirm.]</p></div>
<div class="rule"><div class="eyebrow">Worldwide</div><div class="t">Sold through partners</div><p>WILD! Science and Roo Games reach families through distributors and retailers around the world.</p></div>
</div>
</div>
</section>

<section class="section section--sand">
<div class="wrap stack stack--lg">
<div class="stack narrow">
<p class="eyebrow">Our own brands</p>
<h2>Two brands we own and run.</h2>
</div>
<div class="grid grid--2">
{brand('logo-ws.webp', 'WILD! Science', 'Science kits, ages 3+ to 10+', 'Six ranges, 41 kits, one master brand. Rebuilt for 2027 with new artwork on every kit.', 'https://wildscience.net/', 'Visit wildscience.net', 'endcap.jpg', 'The 2027 WILD! Science range on a retail end cap')}
{brand('logo-roo.png', 'Roo Games', 'Games, puzzles and wooden play', 'Nine ranges and 45 titles, from first wooden toys to strategy games.', 'https://www.roogames.co/', 'Visit roogames.co', 'at-poster.jpg', 'Adventure Tiles artwork: four young explorers looking out over a valley')}
</div>
</div>
</section>

<section class="section">
<div class="wrap stack" style="gap: 32px">
<div class="stack narrow">
<p class="eyebrow">The team</p>
<h2 class="h2--sm">The people you'd be working with.</h2>
</div>
<div class="grid grid--4">
{'<div class="ph">[PHOTO, NAME, ROLE]</div>' * 4}
</div>
<p class="todo">[Names, titles and current photos to come from Dennis. The photos on the live site date from 2020.]</p>
</div>
</section>
''' + p.foot()


# ------------------------------------------------------------------ contact
def contact():
    p = Page("contact")

    def stand(img, alt, name, hall, body, url, label):
        return (f'<article class="card">{p.img(img, alt, "cover-21")}<div class="card__body"><p class="eyebrow">{hall}</p>'
                f'<h3>{name}</h3><p>{body}</p><a class="btn btn--dark btn--sm" href="{url}" style="align-self: flex-start">{label}</a></div></article>')

    return p.head() + p.hero("Meet us", 'See it on the table in <span class="hl">Nuremberg.</span>',
        "Spielwarenmesse, 2 to 6 February 2027. Two brands, two stands. Meetings run 30 minutes, so bring your range plans and we'll get straight into it.",
        f'<div class="btn-row"><a class="btn btn--yellow" href="{BOOK}">Book a time in Nuremberg</a></div>') + f'''
<section class="section">
<div class="wrap grid grid--2">
{stand('ws-stand.jpg', 'The WILD! Science stand design for Spielwarenmesse 2027', 'WILD! Science', 'Hall 5 · Stand D-16', 'Explore the refreshed range in person, see how the new packaging works together on shelf, and talk through your 2027 selection with the team behind it.', 'https://treetoys.com/nuremberg-hall-5/', 'Book a meeting at Hall 5')}
{stand('roo-stand.jpg', 'The Roo Games stand design for Spielwarenmesse 2027', 'Roo Games', 'Hall 10.1 · Stand B-21', 'The latest games ready to play. From 5pm, Tuesday to Friday, drop in for a drink. No appointment needed.', 'https://treetoys.com/nuremberg-hall-10/', 'Book a Roo Games meeting')}
</div>
</section>
''' + p.talk('Not going to Nuremberg? <span class="hl">Write to us.</span>') + f'''
<section class="section">
<div class="wrap grid grid--3">
<div class="stack" style="gap: 10px"><p class="eyebrow">Office</p><div class="rule" style="border: 0; padding: 0"><div class="t">Tree Toys Corporation</div></div><p>8F, No. 16, Lane 120, Sec. 1, Neihu Road, Neihu District, Taipei 114, Taiwan</p></div>
<div class="stack" style="gap: 10px"><p class="eyebrow">Email and phone</p><a class="arrow-link" href="mailto:info@treetoys.com.tw">info@treetoys.com.tw</a><a class="arrow-link" href="tel:+886227978086">+886 2 2797 8086</a></div>
<div class="stack" style="gap: 10px"><p class="eyebrow">The Tree Toys Preview</p><p>Our trade newsletter, every two months: new ranges, launches and where to find us.</p><a class="arrow-link" href="#talk">Sign up for The Preview {ARROW}</a></div>
</div>
</section>
''' + p.foot()


BUILDERS = {"home": home, "make": make, "quality": quality, "about": about, "contact": contact}
BANNED = ["novelt", "vertically integrated", "world-class", "innovat", "solutions"]

if __name__ == "__main__":
    for key, fn in BUILDERS.items():
        html = fn()
        low = html.lower()
        for word in BANNED:
            assert word not in low, (key, word)
        assert html.count("<h1") == 1, key
        out = ROOT / PAGES[key][0] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
        print(out.relative_to(ROOT), len(html))
