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
    "stock": ("stock-our-brands/", "Stock our brands | WILD! Science and Roo Games | Tree Toys",
              "For distributors and retailers: stock WILD! Science science kits and Roo Games. Ask for the 2027 catalogue."),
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
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="nav" id="nav" aria-label="Main">
{self.nav('make', 'Make it yours')}
{self.nav('stock', 'Stock our brands')}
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
        return f'''<section class="section preview-band" aria-labelledby="preview-h">
<div class="wrap cols">
<div class="stack" style="gap: 8px">
<h2 class="h2--sm" id="preview-h">The Tree Toys Preview</h2>
<p class="lead">Our trade newsletter, every two months: new ranges, launches and where to find us.</p>
</div>
<form class="inline-form" action="#" method="post" data-to="sales@treetoys.com.tw">
<label for="p-email">Email</label>
<div class="inline-form__row"><input id="p-email" name="email" type="email" autocomplete="email" required><button class="btn btn--dark" type="submit">Sign up</button></div>
<p class="form__note">Test build: this form does not send yet.</p>
</form>
</div>
</section>
</main>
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
<b>Site</b>
<a href="{self.url('make')}">Make it yours</a>
<a href="{self.url('stock')}">Stock our brands</a>
<a href="{self.url('quality')}">Quality and compliance</a>
<div class="links"><a href="https://wildscience.net/">WILD! Science</a><a href="https://www.roogames.co/">Roo Games</a><a href="https://treetoys.com/privacy/">Privacy</a></div>
</div>
</div>
<div class="legal">© 2026 Tree Toys Corporation</div>
</div>
</footer>
<script>
(function () {{
  var b = document.querySelector('.menu-btn'), n = document.getElementById('nav');
  if (b && n) b.addEventListener('click', function () {{
    var open = n.classList.toggle('open');
    b.setAttribute('aria-expanded', open ? 'true' : 'false');
  }});
  document.querySelectorAll('form').forEach(function (f) {{ f.addEventListener('submit', function (e) {{ e.preventDefault(); }}); }});
}})();
</script>
</body>
</html>
'''

    def lite(self):
        return f'''<section class="section section--tight-bottom" id="pack" aria-label="Lighter first steps">
<div class="wrap grid grid--2">
<div class="lite">
<p class="eyebrow">Not ready to talk yet?</p>
<h3>Get the capability pack</h3>
<p>A short PDF: who we are, what we make, our audits and the five steps. Email only.</p>
<form class="inline-form" action="#" method="post" data-to="sales@treetoys.com.tw">
<label for="k-email">Email</label>
<div class="inline-form__row"><input id="k-email" name="email" type="email" autocomplete="email" required><button class="btn btn--dark" type="submit">Send me the pack</button></div>
<p class="form__note">[CAPABILITY PACK PDF TO COME FROM OPS] Test build: this form does not send yet.</p>
</form>
</div>
<div class="lite">
<p class="eyebrow">Prefer to see a face?</p>
<h3>Book a video call</h3>
<p>Thirty minutes with the sales team, any time of year. Bring your range plans.</p>
<a class="btn btn--dark" href="#talk" style="align-self: flex-start">Book a video call</a>
<p class="form__note">[VIDEO CALL BOOKING LINK TO COME FROM OPS]</p>
</div>
</div>
</section>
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
<form class="form" action="#" method="post" data-to="sales@treetoys.com.tw">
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

Q_MIN = ("What are the minimums and lead times?", "It depends on the product, the packaging and how much you change. Tell us the range and we will give you both in our first reply.")
Q_NAME = ("Whose name is on the pack?", "Your brand leads the pack. Kinlea Holdings / Tree Toys remains the designer and maker of the product, and our IP notice stays on the box.")
Q_SAMPLE = ("Do we see it before you make it?", "Always. You review and approve samples before production begins.")


def qa(items):
    return '<dl class="qa">\n' + "\n".join(f"<div><dt>{q}</dt><dd>{a}</dd></div>" for q, a in items) + "\n</dl>"


def film(p):
    return (f'<figure class="film-fig"><div class="film"><video controls preload="none" poster="{p.up}img/film-poster.jpg" '
            f'aria-label="Inside Tree Toys, a two-minute film"><source src="{FILM}" type="video/mp4">'
            f'<a href="{FILM}">Watch the Tree Toys film</a></video></div>'
            f'<figcaption><b>Inside Tree Toys.</b> Two minutes: the Taipei office, the lab, the packing lines and the people.</figcaption></figure>')


TC = '<span class="tc">[TO CONFIRM]</span>'


def factory(p, heading="Where it is made."):
    return f'''<section class="section" id="factory">
<div class="wrap stack stack--lg">
<div class="cols cols--end">
<div class="stack"><p class="eyebrow">The factory and the people</p><h2>{heading}</h2></div>
<p class="lead">[HOW PRODUCTION IS DESCRIBED: own factory, partner factories, or both. To confirm with Dennis.]</p>
</div>
<div class="cols cols--top">
{film(p)}
<div class="proof-photos">
<figure>{p.img('paint-line.jpg', 'A drying line of fans on the painting floor', 'pic pic--43')}<figcaption>Drying line on the painting floor.</figcaption></figure>
<figure>{p.img('lab-real.jpg', 'Three members of the compliance team working in the Taipei lab', 'pic pic--43')}<figcaption>The compliance lab in our Taipei office.</figcaption></figure>
</div>
</div>
</div>
</section>
'''



# ------------------------------------------------------------------ home
LOGODROP = r"""<script>
(function () {
  var roots = [].slice.call(document.querySelectorAll('[data-quads]')); if (!roots.length) return;
  var FH = 600, faces = [], layers = [], inputs = [], clears = [];
  function adj(m) { return [m[4]*m[8]-m[5]*m[7], m[2]*m[7]-m[1]*m[8], m[1]*m[5]-m[2]*m[4], m[5]*m[6]-m[3]*m[8], m[0]*m[8]-m[2]*m[6], m[2]*m[3]-m[0]*m[5], m[3]*m[7]-m[4]*m[6], m[1]*m[6]-m[0]*m[7], m[0]*m[4]-m[1]*m[3]]; }
  function mul(a, b) { var c = [], i, j, k, t; for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) { t = 0; for (k = 0; k < 3; k++) t += a[3*i+k] * b[3*k+j]; c[3*i+j] = t; } return c; }
  function basis(p) { var m = [p[0], p[2], p[4], p[1], p[3], p[5], 1, 1, 1], a = adj(m), v = [a[0]*p[6]+a[1]*p[7]+a[2], a[3]*p[6]+a[4]*p[7]+a[5], a[6]*p[6]+a[7]*p[7]+a[8]]; return mul(m, [v[0], 0, 0, 0, v[1], 0, 0, 0, v[2]]); }
  function fit(el, w, h, q) { /* q: top-left, top-right, bottom-right, bottom-left */
    var t = mul(basis([q[0][0], q[0][1], q[1][0], q[1][1], q[3][0], q[3][1], q[2][0], q[2][1]]), adj(basis([0, 0, w, 0, 0, h, w, h])));
    for (var i = 0; i < 9; i++) t[i] /= t[8];
    el.style.width = w + 'px'; el.style.height = h + 'px';
    el.style.transform = 'matrix3d(' + [t[0], t[3], 0, t[6], t[1], t[4], 0, t[7], 0, 0, 1, 0, t[2], t[5], 0, t[8]].join(',') + ')';
  }
  function box(el, l, t, w, h) { el.style.left = l + '%'; el.style.top = t + '%'; el.style.width = w + '%'; el.style.height = h + '%'; return el; }
  function mk(cls, parent) { var e = document.createElement(cls === 'face__logo' ? 'img' : 'div'); e.className = cls; if (cls === 'face__logo') e.alt = ''; parent.appendChild(e); return e; }
  roots.forEach(function (root) {
    var blank = root.querySelector('.blank'), layer = root.querySelector('.blank__faces'), D = JSON.parse(root.getAttribute('data-quads'));
    layers.push(layer); inputs.push(root.querySelector('input[type=file]')); clears.push(root.querySelector('.lineup__clear'));
    layer.style.width = D.w + 'px'; layer.style.height = D.h + 'px';
    Object.keys(D.boxes).forEach(function (name) {
      var b = D.boxes[name];
      ['front', 'side', 'top'].forEach(function (f) {
        var el = mk('face', layer), w = f === 'top' ? FH : Math.round(FH * b.aspect[f]), h = f === 'top' ? Math.round(FH / b.aspect.top) : FH;
        fit(el, w, h, b[f]); faces.push({ el: el, box: name, face: f });
      });
    });
    function size() { layer.style.transform = 'scale(' + blank.clientHeight / D.h + ')'; }
    size(); window.addEventListener('resize', size);
    if (window.ResizeObserver) new ResizeObserver(size).observe(blank);
    ['dragenter', 'dragover'].forEach(function (t) { root.addEventListener(t, function (e) { e.preventDefault(); root.classList.add('over'); }); });
    ['dragleave', 'drop'].forEach(function (t) { root.addEventListener(t, function (e) { e.preventDefault(); root.classList.remove('over'); }); });
    root.addEventListener('drop', function (e) { take(e.dataTransfer.files[0]); });
  });

  function paint(src, colour, light) {
    layers.forEach(function (l) { l.style.setProperty('--brand', colour || '#222'); });
    faces.forEach(function (o) {
      var el = o.el, logo; el.textContent = '';
      if (!src) { if (o.face === 'front') { var ph = mk('face__ph', el); ph.textContent = 'Your logo'; if (o.box === 'wide') ph.style.inset = '17% 22%'; } return; }
      if (o.face === 'side') { box(mk('face__fill', el), 0, 0, 100, 100); return; }
      if (o.face === 'top') { if (o.box === 'square') box(mk('face__fill', el), 0, 0, 100, 100); return; }
      if (light) { box(mk('face__fill', el), 0, 0, 100, 100); logo = box(mk('face__logo', el), 14, 22, 72, 56); }
      else if (o.box === 'tall') { box(mk('face__fill', el), 0, 76, 100, 24); logo = box(mk('face__logo', el), 10, 11, 80, 54); }
      else if (o.box === 'wide') { box(mk('face__fill', el), 0, 0, 30, 100); logo = box(mk('face__logo', el), 36, 17, 58, 66); }
      else { box(mk('face__fill', el), 0, 0, 100, 100); box(mk('face__chip', el), 12, 18, 76, 64); logo = box(mk('face__logo', el), 19, 25, 62, 50); }
      logo.src = src;
    });
  }
  function tone(img) { /* the logo's main colour, so the boxes pick up the brand and not just a sticker */
    try {
      var c = document.createElement('canvas'), n = 48; c.width = c.height = n; var x = c.getContext('2d'); x.drawImage(img, 0, 0, n, n);
      var d = x.getImageData(0, 0, n, n).data, vivid = {}, dark = {}, i, r, g, b, mx, mn, k;
      for (i = 0; i < d.length; i += 4) { if (d[i+3] < 140) continue; r = d[i]; g = d[i+1]; b = d[i+2]; mx = Math.max(r, g, b); mn = Math.min(r, g, b);
        k = (r >> 4) + ',' + (g >> 4) + ',' + (b >> 4);
        if (mx > 60 && mx - mn > 0.3 * mx && mn < 200) vivid[k] = (vivid[k] || 0) + 1; else if (mx < 110) dark[k] = (dark[k] || 0) + 1; }
      var pool = Object.keys(vivid).length ? vivid : dark, best = Object.keys(pool).sort(function (p, q) { return pool[q] - pool[p]; })[0];
      if (!best) return '#222'; var v = best.split(',').map(function (s) { return s * 16 + 8; }); return 'rgb(' + v.join(',') + ')';
    } catch (e) { return '#222'; }
  }
  var url;
  function take(file) {
    if (!file || !/^image\//.test(file.type)) return;
    if (url) URL.revokeObjectURL(url); url = URL.createObjectURL(file);
    var img = new Image();
    img.onload = function () {
      var src = url, t = tone(img), light = false;
      try { /* cut away empty margins so the mark fills its space, and notice a white-on-clear logo */
        var k = Math.min(1, 900 / Math.max(img.naturalWidth || 900, img.naturalHeight || 900)), w = Math.max(1, Math.round((img.naturalWidth || 900) * k)), h = Math.max(1, Math.round((img.naturalHeight || 900) * k));
        var c = document.createElement('canvas'); c.width = w; c.height = h; var x = c.getContext('2d'); x.drawImage(img, 0, 0, w, h);
        var d = x.getImageData(0, 0, w, h).data, l = w, r = -1, tp = h, bt = -1, sum = 0, n = 0, i, px, py, bgw = d[3] > 250 && d[0] > 244 && d[1] > 244 && d[2] > 244;
        for (py = 0; py < h; py++) for (px = 0; px < w; px++) { i = (py * w + px) * 4;
          if (d[i+3] < 24 || (bgw && d[i] > 244 && d[i+1] > 244 && d[i+2] > 244)) continue;
          if (px < l) l = px; if (px > r) r = px; if (py < tp) tp = py; if (py > bt) bt = py; sum += (d[i] + d[i+1] + d[i+2]) / 3; n++; }
        if (r > l && bt > tp) { var o = document.createElement('canvas'); o.width = r - l + 1; o.height = bt - tp + 1; o.getContext('2d').drawImage(c, l, tp, o.width, o.height, 0, 0, o.width, o.height); src = o.toDataURL('image/png'); }
        light = n > 0 && sum / n > 215;
      } catch (e) {}
      paint(src, t, light); clears.forEach(function (c) { c.hidden = false; });
    };
    img.src = url;
  }
  inputs.forEach(function (input) { input.addEventListener('change', function () { take(input.files[0]); }); });
  clears.forEach(function (c) { c.addEventListener('click', function () { inputs.forEach(function (i) { i.value = ''; }); clears.forEach(function (k) { k.hidden = true; }); paint(null); }); });
  paint(null);
})();
</script>
"""


def home():
    p = Page("home")
    facts = [("30+", "years making children's products"), ("41", "WILD! Science kits"), ("45", "Roo Games titles"), ("5", "third-party audits")]
    tbc = [("172,000 sq ft", "factory production area"), ("150+", "staff"), ("500,000+", "units a month"), ("[N]", "countries sold in")]
    quads = (ROOT / "img" / "hero-blank.json").read_text().replace('"', "&quot;")
    bw, bh = SIZES["hero-blank.webp"]

    def ev(logo, title, body, img, alt, extra=""):
        by = f'<div class="by">{p.img(logo[0], "")}{logo[1]}</div>' if logo else ""
        return f'<article>{p.img(img, alt, "shot")}{by}<h3>{title}</h3><p>{body}</p>{extra}</article>'

    return p.head() + f"""<section class="stage">
<div class="wrap stage__top">
<h1><span>We make toys for other brands.</span> <span>We also run two of our own.</span></h1>
<div class="stage__side">
<p class="stage__lead">We design, make and sell our own two brands, WILD! Science and Roo Games. What we learn selling them goes into what we make for you.</p>
<div class="btn-row">
<a class="btn btn--dark" href="#talk">Start a conversation</a>
<a class="btn btn--line" href="#pack">Get the capability pack</a>
</div>
</div>
</div>
<div class="lineup" id="lineup" data-quads="{quads}">
<figure class="lineup__g lineup__g--ws">
{p.img('hero-ws.webp', 'Three WILD! Science kits: Science Unboxed, Caves and Geodes Lab and Bubble Tea Kitchen', lazy=False)}
<figcaption>{p.img('logo-ws.webp', 'WILD! Science', 'mark', lazy=False)}<span>Our brand</span></figcaption>
</figure>
<figure class="lineup__g lineup__g--blank">
<div class="blank" style="--ar: {bw} / {bh}">{p.img('hero-blank.webp', 'Three plain white boxes, waiting for a brand', lazy=False)}<div class="blank__faces" aria-hidden="true"></div></div>
<figcaption>
<b>Your brand</b>
<label class="btn btn--dark btn--sm lineup__pick"><input type="file" accept="image/*" aria-describedby="drop-note">Try it with your logo</label>
<button class="lineup__clear" type="button" hidden>Remove logo</button>
<span class="lineup__note" id="drop-note">Choose a file or drop it on the boxes. It stays in your browser. Nothing is uploaded.</span>
</figcaption>
</figure>
<figure class="lineup__g lineup__g--roo">
{p.img('hero-roo.webp', 'Three Roo Games boxes: Dino Quest, Who Stole the Cookie? and Adventure Tiles', lazy=False)}
<figcaption>{p.img('logo-roo.png', 'Roo Games', 'mark', lazy=False)}<span>Our brand</span></figcaption>
</figure>
</div>
</section>
<div class="strip">
<div class="wrap">
<span class="tagline">Dreamed up. Drawn up. Made properly.</span>
<span>Australian-founded · Taipei-based · Audited: BV · Sedex · ICTI · SGS · FSC</span>
</div>
</div>

<section class="section" aria-label="Tree Toys in numbers">
<div class="wrap">
<dl class="facts">
{"".join(f'<div><dt>{v}</dt><dd>{l}</dd></div>' for v, l in facts)}
</dl>
<dl class="facts facts--tbc">
{"".join(f'<div><dt>{v}</dt><dd>{l} {TC}</dd></div>' for v, l in tbc)}
</dl>
</div>
</section>

<section class="section section--tight-top section--tight-bottom" id="shelf">
<div class="wrap cols cols--end">
<h2>Made here. Sold there.</h2>
<p class="lead">This is our own shelf: the 2027 WILD! Science range. We planned it, designed it, tested it and sell it to retailers ourselves.</p>
</div>
</section>
<div class="bleed">{p.img('shelf-wide.jpg', 'The full 2027 WILD! Science range laid out across four retail bays')}</div>

<section class="section" id="proof">
<div class="wrap stack stack--lg">
<h2 class="narrow">Four things we do for our own brands before we do them for yours.</h2>
<div class="proof">
{ev(('logo-ws.webp', 'WILD! Science'), 'Plan a range, not a one-off.', 'One master brand, six ranges, 41 kits. Each range has a clear role and price tier, so two bays or four still read as one system.', 'ws-families.jpg', 'Six WILD! Science packs, one from each range')}
{ev(('logo-ws.webp', 'WILD! Science'), 'Design the pack to sell from the shelf.', 'Every WILD! Science kit has new artwork for 2027: clearer titles, one family look, and the experiment on the front where a child can see it.', 'endcap.jpg', 'The 2027 WILD! Science range on a retail end cap')}
{ev(('logo-roo.png', 'Roo Games'), 'Build formats that keep growing.', 'Glow &amp; Solve turns a giant floor puzzle into a mystery: build it, shine the UV torch, solve the case. Same system, new adventure with every title.', 'roo-glow.jpg', 'Two children shining a UV torch over a Glow and Solve floor puzzle')}
{ev(None, 'Take it through the audits.', 'Our own kits face the same checks your quality team will ask about: BV, Sedex, ICTI, SGS and FSC. The compliance team sits in our Taipei office, next to the designers.', 'lab-real.jpg', 'Three members of the compliance team working in the Taipei lab', p.link('quality', 'Quality and compliance'))}
</div>
</div>
</section>

<section class="yours" id="make" data-quads="{quads}">
<div class="wrap yours__head">
<h2>Now put your name on it.</h2>
<div class="yours__pick">
<label class="btn btn--dark lineup__pick"><input type="file" accept="image/*" aria-describedby="drop-note-2">Try it with your logo</label>
<button class="lineup__clear" type="button" hidden>Remove logo</button>
<span class="lineup__note" id="drop-note-2">It stays in your browser. Nothing is uploaded.</span>
</div>
</div>
<div class="blank yours__boxes" style="--ar: {bw} / {bh}">{p.img('hero-blank.webp', 'Three plain white boxes, waiting for a brand')}<div class="blank__faces" aria-hidden="true"></div></div>
</section>
<section class="section" aria-label="Two ways to start">
<div class="wrap stack stack--lg">
<p class="lead yours__lead">Make it yours. The science and the wood are ours. The brand on the front of the box is yours. You do not have to start from zero.</p>
<div class="yours__packs">
{p.img('oem-earth.jpg', 'An earth science lab kit in generic packaging')}
{p.img('oem-frame.jpg', 'A wooden frame game in generic packaging')}
{p.img('oem-geode.jpg', 'A crystal geode lab kit in generic packaging')}
{p.img('oem-kloak.jpg', 'A wooden strategy game in generic packaging')}
</div>
<div class="yours__opts">
<div><p class="eyebrow">{OPT_A[0]}</p><h3>{OPT_A[1]}</h3><p>{OPT_A[2]}</p><p class="punch">The fastest way to a finished range.</p></div>
<div><p class="eyebrow">{OPT_B[0]}</p><h3>{OPT_B[1]}</h3><p>{OPT_B[2]}</p><p class="punch">A product your competitors can't offer.</p></div>
</div>
<a class="btn btn--dark" href="{p.url('make')}" style="align-self: flex-start">How Make it yours works</a>
</div>
</section>

<section class="section section--dark" id="factory">
<div class="wrap stack stack--lg">
<div class="cols cols--end">
<div class="stack"><p class="eyebrow">The factory and the people</p><h2>Where it is made.</h2></div>
<p class="lead">[HOW PRODUCTION IS DESCRIBED: own factory, partner factories, or both. To confirm with Dennis.]</p>
</div>
<div class="made">
{film(p)}
<div class="proof-photos">
<figure>{p.img('paint-line.jpg', 'A drying line of fans on the painting floor', 'pic pic--43')}<figcaption>Drying line on the painting floor.</figcaption></figure>
<figure>{p.img('lab-real.jpg', 'Three members of the compliance team working in the Taipei lab', 'pic pic--43')}<figcaption>The compliance lab in our Taipei office.</figcaption></figure>
</div>
</div>
</div>
</section>

<section class="section section--tight-top" id="stock">
<div class="wrap callout callout--sand">
<div class="stack">
<p class="eyebrow">Distributors and retailers</p>
<h2 class="h2--sm">Want to stock WILD! Science or Roo Games?</h2>
</div>
<div class="stack"><p>Tell us your country and your channel. We will send the 2027 catalogue and put you in touch with the right person.</p><a class="btn btn--dark" href="{p.url('stock')}" style="align-self: flex-start">Stock our brands</a></div>
</div>
</section>

<section class="section section--sand" id="questions">
<div class="wrap cols cols--top">
<div class="stack">
<p class="eyebrow">Before you ask</p>
<h2>Straight answers.</h2>
<p class="lead">The questions a product manager asks in the first meeting.</p>
</div>
{qa([Q_NAME, Q_MIN, Q_SAMPLE,
     ("Is it audited and tested?", "Audited: BV, Sedex, ICTI, SGS and FSC. ISO 9001 quality management [CERTIFICATE HOLDER TO CONFIRM]. Products tested to ISO 8124 and CE requirements."),
     ])}
</div>
</section>

""" + LOGODROP + p.lite() + p.talk() + p.foot()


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
    audits = [("BV", "Bureau Veritas"), ("Sedex", "Supplier Ethical Data Exchange"), ("ICTI", "ICTI Ethical Toy Program"),
              ("SGS", "SGS"), ("FSC", "Forest Stewardship Council")]
    markets = ["European Union", "United Kingdom", "United States", "Australia and New Zealand"]

    def cert(n, w):
        return (f'<div class="audit"><div class="t">{n}</div><p>{w}</p><dl class="cert">'
                f'<div><dt>Certificate</dt><dd>{TC}</dd></div><div><dt>Holder</dt><dd>{TC}</dd></div>'
                f'<div><dt>Number</dt><dd>{TC}</dd></div><div><dt>Valid to</dt><dd>{TC}</dd></div></dl>'
                f'<span class="dl-off">Download [DOCUMENT TO COME]</span></div>')

    return p.head() + p.hero("Quality and compliance", 'We put our own name through it <span class="hl">first.</span>',
        "The checks your quality team will ask about are ones our own brands already face. WILD! Science and Roo Games go to retail under these audits and test standards.",
        '<div class="btn-row"><span class="btn btn--ghost" aria-disabled="true">Download the certificate pack [TO COME]</span></div>') + f"""
<section class="section section--tight-bottom">
<div class="wrap stack stack--lg">
<div class="stack narrow">
<p class="eyebrow">Audits</p>
<h2>Third-party audited.</h2>
</div>
<div class="grid grid--5">
{"".join(cert(n, w) for n, w in audits)}
</div>
</div>
</section>

<section class="section">
<div class="wrap cols">
{p.img('lab-real.jpg', 'Three members of the compliance team working in the Taipei lab', 'pic pic--32')}
<div class="stack">
<p class="eyebrow">Standards</p>
<h2 class="h2--sm">What the product is tested to.</h2>
<ul class="spec">
<li><b>Quality management</b><span>ISO 9001 [CERTIFICATE HOLDER TO CONFIRM]</span></li>
<li><b>Toy safety</b><span>ISO 8124</span></li>
<li><b>European market</b><span>CE requirements</span></li>
</ul>
</div>
</div>
</section>

<section class="section section--sand" id="markets">
<div class="wrap cols cols--top">
<div class="stack">
<p class="eyebrow">Selling in</p>
<h2 class="h2--sm">Standards by market.</h2>
<p class="lead">Choose where you sell to see what we test to.</p>
</div>
<div class="markets">
{"".join(f'<details><summary>{m}</summary><p>[STANDARDS WE TEST TO FOR THIS MARKET: wording to come from the compliance team]</p></details>' for m in markets)}
</div>
</div>
</section>

<section class="section">
<div class="wrap grid grid--3">
<div class="stack"><h3>A compliance team, in house</h3><p>Compliance sits in our Taipei office with design and development. Safety questions are answered while the product is still on the drawing board.</p></div>
<div class="stack"><h3>Samples before production</h3><p>You review and approve samples before production begins. Nothing is made at volume until you have signed it off.</p></div>
<div class="stack"><h3>Documents on request</h3><p>Test documentation is sent by email on request. Ask for what your quality team needs and we will send it.</p>{p.link('contact', 'Request documents')}</div>
</div>
</section>

<section class="section section--tight-top">
<div class="wrap callout">
<h2>Got a compliance question about <span class="hl">your market?</span></h2>
<div class="stack"><p>Send it over. It goes to the people who deal with it every day.</p><a class="btn btn--yellow" href="{p.url('contact')}#talk" style="align-self: flex-start">Start a conversation</a></div>
</div>
</section>
""" + p.foot()


# ------------------------------------------------------------------ about
def about():
    p = Page("about")

    def brand(logo, name, tag, body, url, label, img, alt):
        return (f'<article class="card">{p.img(img, alt, "cover-1610")}<div class="card__body">'
                f'<div class="brand-head">{p.img(logo, "")}<div><h3>{name}</h3><div class="small">{tag}</div></div></div>'
                f'<p>{body}</p><a class="arrow-link" href="{url}">{label} {ARROW}</a></div></article>')

    return p.head() + p.hero("About Tree Toys", 'Australian-founded. Taipei-based. <span class="hl">Thirty years in.</span>',
        "We design and make children's products: science kits, wooden games, preschool games and puzzles. We sell our own as WILD! Science and Roo Games, and we make them for other brands.") + f"""
<section class="section section--tight-bottom">
<div class="wrap cols">
{p.img('factory.jpg', 'The Tree Toys building, with a container truck leaving the gate', 'pic pic--32')}
<div class="stack">
<p class="eyebrow">Our story</p>
<h2 class="h2--sm">Making children's products properly for more than thirty years.</h2>
<p class="lead">[FOUNDING STORY: the year, who started it, and why Taipei. Two or three plain sentences from Dennis or Crystal.]</p>
</div>
</div>
</section>
""" + factory(p, "Where the work happens.") + f"""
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
{p.link('stock', 'Stock our brands')}
</div>
</section>

<section class="section">
<div class="wrap stack" style="gap: 32px">
<div class="stack narrow">
<p class="eyebrow">The team</p>
<h2 class="h2--sm">The people you would be working with.</h2>
</div>
<div class="grid grid--4">
{'<div class="ph">[PHOTO, NAME, ROLE]</div>' * 4}
</div>
<p class="todo">[Names, titles and current photos to come from Dennis. The photos on the current site date from 2020.]</p>
</div>
</section>
""" + p.foot()


# ------------------------------------------------------------------ contact
def contact():
    p = Page("contact")

    def stand(img, alt, name, hall, body, url, label):
        return (f'<article class="card"><figure class="capfig">{p.img(img, alt, "cover-21")}<figcaption>2027 stand design</figcaption></figure>'
                f'<div class="card__body"><p class="eyebrow">{hall}</p>'
                f'<h3>{name}</h3><p>{body}</p><a class="btn btn--dark btn--sm" href="{url}" style="align-self: flex-start">{label}</a></div></article>')

    return p.head() + p.hero("Meet us", 'See it on the table in <span class="hl">Nuremberg.</span>',
        "Spielwarenmesse, 2 to 6 February 2027. Two brands, two stands. Meetings run 30 minutes. Bring your range plans.",
        f'<div class="btn-row"><a class="btn btn--yellow" href="{BOOK}">Book a time in Nuremberg</a></div>') + f"""
<section class="section section--tight-bottom">
<div class="wrap grid grid--2">
{stand('ws-stand.jpg', 'Design for the WILD! Science stand at Spielwarenmesse 2027', 'WILD! Science', 'Hall 5 · Stand D-16', 'See the new range in person, see how the new packaging works together on shelf, and plan your 2027 selection with the team behind it.', 'https://treetoys.com/nuremberg-hall-5/', 'Book a meeting at Hall 5')}
{stand('roo-stand.jpg', 'Design for the Roo Games stand at Spielwarenmesse 2027', 'Roo Games', 'Hall 10.1 · Stand B-21', 'The latest games, ready to play. From 5pm, Tuesday to Friday, come for a drink. No appointment needed.', 'https://treetoys.com/nuremberg-hall-10/', 'Book a Roo Games meeting')}
</div>
</section>
""" + p.lite() + p.talk('Not going to Nuremberg? <span class="hl">Write to us.</span>') + f"""
<section class="section section--tight-bottom">
<div class="wrap grid grid--3">
<div class="stack" style="gap: 10px"><p class="eyebrow">Office</p><div class="rule" style="border: 0; padding: 0"><div class="t">Tree Toys Corporation</div></div><p>8F, No. 16, Lane 120, Sec. 1, Neihu Road, Neihu District, Taipei 114, Taiwan</p></div>
<div class="stack" style="gap: 10px"><p class="eyebrow">Email and phone</p><a class="arrow-link" href="mailto:info@treetoys.com.tw">info@treetoys.com.tw</a><a class="arrow-link" href="tel:+886227978086">+886 2 2797 8086</a></div>
<div class="stack" style="gap: 10px"><p class="eyebrow">Stockists</p><p>Distributor or retailer? Ask for the 2027 catalogue.</p>{p.link('stock', 'Stock our brands')}</div>
</div>
</section>
""" + p.foot()


# ------------------------------------------------------------------ stock our brands
def stock():
    p = Page("stock")

    def brand(logo, name, tag, body, url, label, img, alt):
        return (f'<article class="card">{p.img(img, alt, "cover-1610")}<div class="card__body">'
                f'<div class="brand-head">{p.img(logo, "")}<div><h3>{name}</h3><div class="small">{tag}</div></div></div>'
                f'<p>{body}</p><a class="arrow-link" href="{url}">{label} {ARROW}</a></div></article>')

    channels = ["Distributor", "Retailer", "Online retailer", "Wholesaler", "Importer", "Agent", "Other"]
    return p.head() + p.hero("For distributors and retailers", 'Stock <span class="hl">our brands.</span>',
        "WILD! Science and Roo Games are sold through distributors and retailers around the world. Tell us your country and your channel, and we will send the 2027 catalogue.",
        '<div class="btn-row"><a class="btn btn--yellow" href="#catalogue">Ask for the catalogue</a></div>') + f"""
<section class="section section--tight-bottom">
<div class="wrap grid grid--2">
{brand('logo-ws.webp', 'WILD! Science', 'Science kits, ages 3+ to 10+', 'Six ranges, 41 kits, one master brand. New artwork on every kit for 2027.', 'https://wildscience.net/', 'See the range on the WILD! Science trade site', 'endcap.jpg', 'The 2027 WILD! Science range on a retail end cap')}
{brand('logo-roo.png', 'Roo Games', 'Games, puzzles and wooden play', 'Nine ranges and 45 titles, from first wooden toys to strategy games.', 'https://www.roogames.co/', 'See the range on the Roo Games trade site', 'at-poster.jpg', 'Adventure Tiles artwork: four young explorers looking out over a valley')}
</div>
</section>

<section class="section section--dark" id="catalogue">
<div class="wrap talk">
<div class="stack">
<h2>Ask for the <span class="hl">2027 catalogue.</span></h2>
<p class="lead">We will send it by email and put you in touch with the right person for your country.</p>
<div class="aside">
<b>Coming to Nuremberg?</b>
<div>Spielwarenmesse, 2 to 6 February 2027. Meetings run 30 minutes.</div>
<a href="{BOOK}">Book a time in Nuremberg</a>
</div>
</div>
<form class="form" action="#" method="post" data-to="sales@treetoys.com.tw">
<div class="fields">
<div class="field"><label for="s-name">Your name</label><input id="s-name" name="name" type="text" autocomplete="name" required></div>
<div class="field"><label for="s-company">Company</label><input id="s-company" name="company" type="text" autocomplete="organization" required></div>
<div class="field"><label for="s-email">Email</label><input id="s-email" name="email" type="email" autocomplete="email" required></div>
<div class="field"><label for="s-country">Country</label><input id="s-country" name="country" type="text" autocomplete="country-name" required></div>
<div class="field"><label for="s-channel">Your channel</label><select id="s-channel" name="channel" required><option value="">Choose one</option>{"".join(f"<option>{c}</option>" for c in channels)}</select></div>
</div>
<fieldset>
<legend>Which brands?</legend>
<div class="choices">
<label><input type="checkbox" name="brand" value="WILD! Science">WILD! Science</label>
<label><input type="checkbox" name="brand" value="Roo Games">Roo Games</label>
</div>
</fieldset>
<div class="choices"><label><input type="checkbox" name="catalogue" value="yes" checked>Send me the 2027 catalogue</label></div>
<div class="field"><label for="s-msg">Anything else we should know</label><textarea id="s-msg" name="message" rows="3"></textarea></div>
<button class="btn btn--dark" type="submit">Send</button>
<p class="form__note">Test build: this form does not send yet.</p>
</form>
</div>
</section>
""" + p.foot()



BUILDERS = {"home": home, "make": make, "stock": stock, "quality": quality, "about": about, "contact": contact}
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
