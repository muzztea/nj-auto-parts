"""Page templates for Parts Bench."""
import html, json

esc = lambda s: html.escape(str(s), quote=True)

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Barlow:ital,wght@0,400;0,500;0,600;1,400&display=swap" rel="stylesheet">')

ICONS = {
    "box": '<path d="M200 44l86 40v86l-86 40-86-40V84z" fill="FG"/><path d="M114 84l86 40 86-40M200 124v86" stroke="BG" stroke-width="8" fill="none"/><path d="M157 64l86 40" stroke="BG" stroke-width="8" opacity=".5"/>',
    "drop": '<path d="M200 36c34 48 62 84 62 120a62 62 0 0 1-124 0c0-36 28-72 62-120z" fill="FG"/><path d="M172 160a30 30 0 0 0 28 30" stroke="BG" stroke-width="9" fill="none" stroke-linecap="round"/>',
    "calendar": '<rect x="132" y="56" width="136" height="128" rx="12" fill="FG"/><rect x="132" y="56" width="136" height="32" rx="12" fill="#121417"/><rect x="160" y="42" width="12" height="28" rx="6" fill="FG"/><rect x="228" y="42" width="12" height="28" rx="6" fill="FG"/>' + "".join(f'<rect x="{150 + c * 30}" y="{102 + r * 26}" width="18" height="16" rx="3" fill="BG" opacity="{.9 if (r, c) == (1, 2) else .4}"/>' for r in range(3) for c in range(4)),
    "gear": '<circle cx="200" cy="120" r="52" fill="FG"/>' + "".join(f'<rect x="188" y="44" width="24" height="30" rx="4" fill="FG" transform="rotate({a} 200 120)"/>' for a in range(0, 360, 45)) + '<circle cx="200" cy="120" r="22" fill="BG"/>',
    "wrench": '<path d="M262 52a44 44 0 0 0-56 56l-74 74a16 16 0 0 0 22 22l74-74a44 44 0 0 0 56-56l-26 26-20-6-6-20z" fill="FG"/>',
    "recycle": '<path d="M200 50l30 50h-60z" fill="FG"/><path d="M140 170l-30-50 30-10 30 50z" fill="FG" opacity=".8"/><path d="M290 160h-60v-30l60 0z" fill="FG" opacity=".8"/><circle cx="200" cy="130" r="26" fill="none" stroke="FG" stroke-width="10"/>',
    "disc": '<circle cx="200" cy="120" r="78" fill="FG"/><circle cx="200" cy="120" r="30" fill="BG"/>' + "".join(f'<circle cx="{200 + 52 * c}" cy="{120 + 52 * s}" r="6" fill="BG" opacity=".6"/>' for c, s in ((1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7))) + '<path d="M250 70a70 70 0 0 1 26 30l-24 10z" fill="#121417"/>',
}


class Theme:
    def __init__(self, cfg, live):
        self.c, self.live = cfg, live

    def art(self, p):
        cat = self.c["cats"][p["cat"]]
        if p.get("photo"):
            return f'<img src="{{root}}photos/{p["photo"]}.jpg" alt="{esc(p.get("photo_alt", ""))}" loading="lazy" width="680" height="510">'
        sym = ICONS[cat["icon"]].replace("FG", "#f5f1e8").replace("BG", cat["color"])
        stripes = "".join(f'<rect x="{x}" y="196" width="18" height="24" fill="#121417" opacity=".25" transform="skewX(-30)"/>' for x in range(120, 560, 36))
        return (f'<svg viewBox="0 0 400 220" role="img" aria-hidden="true" preserveAspectRatio="xMidYMid slice"><rect width="400" height="220" fill="{cat["color"]}"/>'
                f'<g opacity=".12" stroke="#fff">' + "".join(f'<path d="M{x} 0V220"/>' for x in range(0, 400, 20)) + "".join(f'<path d="M0 {y}H400"/>' for y in range(0, 220, 20)) + f'</g>{stripes}{sym}</svg>')

    def favicon(self):
        return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="6" fill="#1d2329"/><path d="M28 9a7 7 0 0 0-9 9l-9 9a2.5 2.5 0 0 0 3.5 3.5l9-9a7 7 0 0 0 9-9l-4 4-3-1-1-3z" fill="#ffb000"/></svg>'

    def logo(self, root):
        return (f'<a class="logo" href="{root}index.html"><svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="6" fill="#ffb000"/>'
                f'<path d="M28 9a7 7 0 0 0-9 9l-9 9a2.5 2.5 0 0 0 3.5 3.5l9-9a7 7 0 0 0 9-9l-4 4-3-1-1-3z" fill="#1d2329"/></svg><span>PARTS<b>BENCH</b></span></a>')

    def crumbs(self, root, items):
        parts = [f'<a href="{root}index.html">Home</a>'] + [f'<a href="{root}{h}">{esc(l)}</a>' if h else f'<span aria-current="page">{esc(l)}</span>' for l, h in items]
        return '<nav class="crumbs" aria-label="Breadcrumb">' + ' / '.join(parts) + "</nav>"

    def crumbs_ld(self, items):
        b = self.c["base"]
        out = [{"@type": "ListItem", "position": 1, "name": "Home", "item": b}]
        out += [{"@type": "ListItem", "position": i, "name": l, "item": b + h} for i, (l, h) in enumerate(items, 2)]
        return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": out}

    def dealer_box(self, p, heading):
        d = self.c["dealer"]
        heading = heading or "Thinking about replacing the car instead?"
        return (f'<aside class="shop"><p class="k">Our publisher</p><h3>{esc(heading)}</h3><p>{d["blurb"]}</p>'
                f'<p><a href="{d["links"]["inv"]}">Browse used cars in Paterson</a></p></aside>')

    def nice(self, d):
        return d.strftime("%b %-d, %Y")

    def card(self, p, root):
        cat = self.c["cats"][p["cat"]]
        return (f'<a class="card" href="{root}posts/{p["slug"]}.html"><div class="pic">{self.art(p).replace("{root}", root)}</div>'
                f'<div class="txt"><span class="tag" style="--c:{cat["color"]}">{esc(cat["label"])}</span><h3>{esc(p["title"])}</h3>'
                f'<p>{esc(p["desc"])}</p><span class="meta">{self.nice(p["date"])} · {p["mins"]} min</span></div></a>')

    def page(self, path, title, desc, body, *, root, jsonld=None, og_type="website", image=None):
        b = self.c["base"]
        url = b + (path[:-10] if path.endswith("index.html") else path)
        ld = "".join('<script type="application/ld+json">' + json.dumps(o).replace("</", "<\\/") + "</script>" for o in (jsonld or []) if o)
        nav = "".join(f'<a href="{root}{h}">{esc(t)}</a>' for t, h in self.c["nav"])
        image = image or b + "share.png"
        img = f'<meta property="og:image" content="{image}"><meta property="og:locale" content="en_US">'
        img += "".join(f'<meta name="{n}" content="{esc(v)}">' for n, v in (("google-site-verification", self.c.get("verify", {}).get("google")), ("msvalidate.01", self.c.get("verify", {}).get("bing"))) if v)
        return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}"><meta property="og:site_name" content="{esc(self.c['name'])}">{img}
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="{esc(self.c['name'])}" href="{root}feed.xml">
{FONTS}
<link rel="stylesheet" href="{root}style.css">
{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap bar">{self.logo(root)}<nav aria-label="Main">{nav}</nav></div></header>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
<div class="fcols"><div>{self.logo(root)}<p>{esc(self.c['tagline'])}</p></div>
<div><h2>Sections</h2>{''.join(f'<a href="{root}topics/{k}.html">{esc(v["label"])}</a>' for k, v in self.c["cats"].items())}</div>
<div><h2>More</h2><a href="{root}posts/">All articles</a><a href="{root}about.html">About and disclosure</a><a href="{root}privacy.html">Privacy</a><a href="{root}feed.xml">RSS feed</a></div></div>
<p class="fine">Prices, store policies and specs change. Always check your owner's manual and confirm fitment by VIN before buying a part. Parts Bench is published by {esc(self.c['dealer']['name'])}; see <a href="{root}about.html">About</a>.</p>
</div></footer>
</body>
</html>
"""

    def article(self, p, body, related):
        root = "../"
        cat = self.c["cats"][p["cat"]]
        rel = "".join(self.card(q, root) for q in related[:3])
        pic = self.art(p).replace("{root}", root)
        cap = f'<figcaption>{esc(p["photo_alt"])}</figcaption>' if p.get("photo") and p.get("photo_alt") else ""
        return f"""<section class="ahead"><div class="wrap two">
<div>{self.crumbs(root, [(cat['label'], f"topics/{p['cat']}.html"), (p['short'], None)])}
<span class="tag" style="--c:{cat['color']}">{esc(cat['label'])}</span><h1>{esc(p['title'])}</h1><p class="lede">{esc(p['lede'])}</p>
<p class="meta">Parts Bench shop notes · {self.nice(p['date'])} · {p['mins']} min read</p></div>
<figure class="pic">{pic}{cap}</figure></div></section>
<div class="wrap body"><article class="prose">{body}</article></div>
<section class="band"><div class="wrap"><h2 class="sec">Next up on the bench</h2><div class="grid">{rel}</div></div></section>"""

    def listing(self, label, intro, items, root):
        cards = "".join(self.card(p, root) for p in items) or "<p>New articles are on the way.</p>"
        return f'<section class="ahead slim"><div class="wrap">{self.crumbs(root, [(label, None)])}<h1>{esc(label)}</h1><p class="lede">{esc(intro)}</p></div></section><section class="band"><div class="wrap"><div class="grid">{cards}</div></div></section>'

    def home(self, order):
        root = ""
        cards = "".join(self.card(p, root) for p in order[:9])
        secs = "".join(f'<a href="topics/{k}.html" style="--c:{v["color"]}"><b>{esc(v["label"])}</b><span>{esc(v["intro"])}</span></a>' for k, v in self.c["cats"].items())
        return f"""<section class="hero"><div class="wrap">
<p class="kick">North Jersey · parts, fluids &amp; maintenance</p>
<h1>{self.c['hero']}</h1><p class="lede">{esc(self.c['hero_sub'])}</p>
<div class="quick">
<div><b>Need it today?</b><span>Chain parts stores: higher price, in stock, easy returns.</span></div>
<div><b>Can wait 2–5 days?</b><span>Online retailers: often much cheaper. Check fitment by VIN.</span></div>
<div><b>Older car, big part?</b><span>Self-serve and full-service salvage yards: the cheapest real OEM parts.</span></div>
</div></div></section>
<section class="band"><div class="wrap"><h2 class="sec">Latest from the bench</h2><div class="grid">{cards}</div><p class="all"><a href="posts/">Every article →</a></p></div></section>
<section class="band dark"><div class="wrap"><h2 class="sec">Sections</h2><div class="secs">{secs}</div></div></section>"""

    def about(self):
        d = self.c["dealer"]
        return f"""<section class="ahead slim"><div class="wrap">{self.crumbs('', [('About', None)])}<h1>About {esc(self.c['name'])}</h1><p class="lede">{esc(self.c['tagline'])}</p></div></section>
<div class="wrap body"><article class="prose">{self.c['about_html']}
<h2>Who publishes this site</h2>
<p>Parts Bench is published by <a href="{d['site']}">{esc(d['name'])}</a>, a used car dealership at {esc(d['address'])}. We buy, inspect and recondition cars every week, so we spend a lot of time sourcing parts and keeping older cars healthy. We don't sell parts and we don't take money from parts stores to rank them. When an article mentions the dealership, it's labeled.</p>
</article></div>"""


    def privacy(self, body):
        return f"""<section class="ahead slim"><div class="wrap">{self.crumbs('', [('Privacy', None)])}<h1>Privacy policy</h1><p class="lede">What this site collects, and what it doesn't.</p></div></section>
<div class="wrap body"><article class="prose">{body}</article></div>"""

    def not_found(self):
        r = f"/{self.c['repo_name']}/"
        return f'<section class="ahead slim"><div class="wrap"><h1>Wrong part number.</h1><p class="lede">That page isn\'t here. Try <a href="{r}posts/">all articles</a> or the <a href="{r}">home page</a>.</p></div></section>'
