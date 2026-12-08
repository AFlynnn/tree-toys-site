"""Builds a one-file-entry preview (hash routes) for hosts that cannot serve folders, e.g. a claude.ai artifact.
Run from the repo root after build.py:  python3 _qa/preview.py OUT_DIR"""
import re, sys, shutil, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
VIEWS = {"home": "index.html", "make-it-yours": "make-it-yours/index.html", "stock-our-brands": "stock-our-brands/index.html",
         "quality": "quality/index.html", "about": "about/index.html", "contact": "contact/index.html"}
NAMES = "|".join(v for v in VIEWS if v != "home")

def fix(h):
    h = h.replace("../img/", "img/").replace("../css/", "css/").replace("../fonts/", "fonts/")
    h = re.sub(rf'href="(?:\.\./|\./)?({NAMES})/(#talk)?"', lambda m: f'href="#{m.group(1)}"' + (' data-then="talk"' if m.group(2) else ""), h)
    h = re.sub(r'href="(?:\.\./|\./)"', 'href="#home"', h)
    h = re.sub(r'href="#(talk|proof|make|questions|pack|catalogue|shelf|factory|markets|stock|main)"', r'href="#home" data-scroll="\1"', h)
    h = re.sub(r"<video.*?</video>", '<img src="img/film-poster.jpg" alt="Still from the Tree Toys film" style="width:100%;aspect-ratio:16/9;object-fit:cover"><p style="position:absolute;left:16px;bottom:16px;margin:0;background:#F2B33D;color:#151B17;padding:8px 16px;border-radius:999px;font-weight:700;font-size:15px">Film plays on the real site</p>', h, flags=re.S)
    return h.replace('<div class="film">', '<div class="film" style="position:relative">')

home = fix((ROOT / VIEWS["home"]).read_text())
head = home[:home.index('<main id="main">')]
head = re.sub(r"<title>.*?</title>", "<title>Tree Toys website: test build</title>\n<meta name=\"claude:search\" content=\"Test build of the Tree Toys trade website, a toy manufacturer that makes science kits, wooden games and puzzles for other brands and runs WILD! Science and Roo Games. Six pages in one preview: home, make it yours, stock our brands, quality, about and contact. The home page has a line-up of product boxes where a visitor can try their own logo on plain white boxes.\">", head)
head = re.sub(r'<link rel="preload"[^>]*>\n', "", head).replace(' aria-current="page"', "")
PB = '<section class="section preview-band"'
tail = home[home.index(PB):]
body = ""
for v, f in VIEWS.items():
    h = fix((ROOT / f).read_text())
    body += f'<div data-view="{v}" hidden>\n{h[h.index(chr(60) + "main id=" + chr(34) + "main" + chr(34) + ">") + 16:h.index(PB)]}\n</div>\n'
JS = """<script>
(function(){
var views=[].slice.call(document.querySelectorAll('[data-view]'));
function show(name,then){var v=views.filter(function(x){return x.dataset.view===name})[0]||views[0];
views.forEach(function(x){x.hidden=x!==v});
document.querySelectorAll('.nav a').forEach(function(a){if(a.getAttribute('href')==='#'+v.dataset.view&&!a.classList.contains('btn'))a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')});
var n=document.getElementById('nav');if(n)n.classList.remove('open');
var t=then&&v.querySelector('#'+then);if(t)t.scrollIntoView();else window.scrollTo(0,0);return v}
function cur(){return views.filter(function(x){return !x.hidden})[0]}
function go(n,then){try{history.replaceState(null,'','#'+n)}catch(_){}show(n,then)}
document.addEventListener('click',function(e){var a=e.target.closest('a');if(!a)return;
if(a.dataset.scroll){e.preventDefault();var t=cur().querySelector('#'+a.dataset.scroll);if(t)t.scrollIntoView({behavior:'smooth'});else if(a.dataset.scroll==='talk')go('contact','talk');else if(a.dataset.scroll==='pack')go('home','pack');return}
if(a.dataset.then){e.preventDefault();go(a.getAttribute('href').slice(1),a.dataset.then)}});
window.addEventListener('hashchange',function(){show(location.hash.slice(1))});
show(location.hash.slice(1));
})();
</script>
"""
out = head + '<main id="main">\n' + body + tail.replace("</body>", JS + "</body>")
(OUT / "index.html").write_text(out)
for d in ("css", "img", "fonts"):
    shutil.copytree(ROOT / d, OUT / d, dirs_exist_ok=True)
for junk in list(OUT.glob("fonts/*.txt")) + [OUT / "img" / "sizes.json"]:
    junk.unlink(missing_ok=True)
left = re.findall(r'href="(?!#|https?:|mailto:|tel:|img/|css/)[^"]*"', out)
print("views", out.count("data-view="), "unrouted links", left)
