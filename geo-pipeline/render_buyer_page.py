#!/usr/bin/env python3
"""
E-Clean GEO buyer landing page renderer.

Follows the STWADD GEO/SEO playbook:
  - 4 JSON-LD blocks (Article / Organization / FAQPage / BreadcrumbList)
  - Quick answer first, conversion components right after
  - 4 mandatory validators before writing a page
  - 5-place index registration (hub, llms.txt, sitemap, IndexNow, CSV)
"""
import csv
import datetime
import html
import json
import os
import re
import sys
import urllib.parse

ROOT = "/Users/mapingyuan/WorkBuddy/2026-12-24-13-43-47/eclean-site"
BASE = "https://chinahotelsupplier.com"
TODAY = datetime.date.today().isoformat()
ORG_ID = BASE + "/#organization"

COMPANY = {
    "name": "E-Clean (Guangzhou) Smart Home Supplies Co., Ltd.",
    "brand": "E-Clean",
    "url": BASE + "/",
    "email": "totti@chinahotelsupplier.com",
    "phone": "+86 186 6602 3051",
    "wa_number": "8618666023051",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "No. 32, Longwan Industrial Zone, Shawan Subdistrict, Panyu District",
        "addressLocality": "Guangzhou",
        "addressRegion": "Guangdong",
        "addressCountry": "CN",
    },
}

# Verified against the 2026 E-Clean product manual only. Anything not in the
# manual (certifications, MOQ, lead time, prices, named clients, founding year)
# is a redline and must never be written into a published page.
REDLINE = [
    ("FDA certified", r"(?i)\bFDA\s+certified\b"),
    ("BSCI certified", r"(?i)\bBSCI\s+certified\b"),
    ("ISO 9001", r"(?i)\bISO\s*9001\b"),
    ("SGS certified", r"(?i)\bSGS\s+certified\b"),
    ("CE certified", r"(?i)\bCE\s+certified\b"),
    ("RoHS certified", r"(?i)\bRoHS\s+certified\b"),
    ("FSC certified", r"(?i)\bFSC\s+certified\b"),
    ("as featured in", r"(?i)\bas featured in\b"),
    ("media coverage", r"(?i)\bmedia coverage\b"),
    ("founding year", r"(?i)\b(?:since|founded in)\s+(?:19|20)\d{2}\b"),
    ("years in business", r"(?i)\b\d+\+?\s+years\b"),
    ("specific MOQ", r"(?i)\bMOQ\s*(?:of|:|is)?\s*\d+"),
    ("specific minimum order", r"(?i)\bminimum order\s+(?:quantity\s+)?(?:of\s+)?\d+"),
    ("specific lead time", r"(?i)\blead time\s*(?:of|:|is)?\s*\d+"),
    ("delivery days", r"(?i)\bdelivery in\s+\d+\s+days\b"),
    ("free samples", r"(?i)\bfree samples?\b"),
    ("trade terms", r"(?i)\b(?:FOB|EXW|CIF)\b"),
    ("specific price", r"(?i)(?:\bUSD\s*\d|\$\s*\d)"),
    ("third-party logo as client", r"(?i)\bDays Inn\b"),
    ("superlative claim", r"(?i)\b(?:largest|world.?s|No\.?\s*1|leading manufacturer)\b|\bTop\s+\d+\s+(?:suppliers?|manufacturers?|brands?|companies|exporters?)\b"),
    ("fabricated percentage", r"(?i)\b\d{2,}\s*%"),
]

FAQ_HEADING = "Frequently Asked Questions"


def esc(s):
    return html.escape(s, quote=True)


def q(s):
    return urllib.parse.quote(s)


def wa_link(d):
    return "https://wa.me/%s?text=%s" % (COMPANY["wa_number"], q(d["wa_text"]))


def mail_link(d):
    return "mailto:%s?subject=%s&body=%s" % (
        COMPANY["email"], q(d["mail_subject"]), q(d["mail_body"])
    )


def ld_blocks(d, url):
    org = {
        "@type": "Organization",
        "@id": ORG_ID,
        "name": COMPANY["name"],
        "alternateName": COMPANY["brand"],
        "url": COMPANY["url"],
        "email": COMPANY["email"],
        "telephone": COMPANY["phone"],
        "address": COMPANY["address"],
        "contactPoint": {
            "@type": "ContactPoint",
            "telephone": COMPANY["phone"],
            "email": COMPANY["email"],
            "contactType": "sales",
            "availableLanguage": ["English", "Chinese"],
        },
    }
    article = {
        "@type": "Article",
        "headline": d["title"],
        "description": d["desc"],
        "datePublished": TODAY,
        "dateModified": TODAY,
        "keywords": d["keywords"],
        "author": {"@id": ORG_ID},
        "publisher": {"@id": ORG_ID},
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
    }
    faq = {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}
            for f in d["faqs"]
        ],
    }
    crumb = {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Buyer's Guides", "item": BASE + "/guides/index.html"},
            {"@type": "ListItem", "position": 3, "name": d["title"], "item": url},
        ],
    }
    return "\n".join(
        '<script type="application/ld+json">\n%s\n</script>' % json.dumps(b, ensure_ascii=False, indent=2)
        for b in (article, org, faq, crumb)
    )


def prefix_links(s, prefix):
    return re.sub(
        r'href="((?!https?:|mailto:|tel:|#)[^"]+)"',
        lambda m: 'href="%s%s"' % (prefix, m.group(1)),
        s,
    )


def header(active="guides", prefix=""):
    return prefix_links("""<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="index.html"><span class="brand-mark">E</span><span>E-CLEAN<small>ONE STOP PURCHASE CENTER</small></span></a>
    <button class="menu-toggle" aria-label="Menu">☰</button>
    <nav class="nav">
      <a href="index.html">Home</a>
      <a href="catalogue.html">Products</a>
      <a href="sourcing.html">One-Stop Sourcing</a>
      <a href="guides/index.html" class="%s">Buyer's Guides</a>
      <a href="customization.html">Customization</a>
      <a href="about.html">About</a>
      <a href="contact.html">Contact</a>
      <a class="btn btn--gold btn--sm nav-cta" href="https://wa.me/8618666023051" target="_blank" rel="noopener">WhatsApp Us</a>
    </nav>
  </div>
</header>""" % ("active" if active == "guides" else ""), prefix)


def footer(prefix=""):
    return prefix_links("""<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <div class="brand"><span class="brand-mark">E</span><span>E-CLEAN<small>ONE STOP PURCHASE CENTER</small></span></div>
        <p>E-Clean (Guangzhou) Smart Home Supplies Co., Ltd. — high-end hotel guestroom supplies and customized luxury household products. R&amp;D · Production · Customization.</p>
      </div>
      <div><h4>Explore</h4><ul><li><a href="index.html">Home</a></li><li><a href="catalogue.html">Product Catalogue</a></li><li><a href="sourcing.html">One-Stop Sourcing</a></li><li><a href="guides/index.html">Buyer's Guides</a></li><li><a href="customization.html">Customization</a></li><li><a href="about.html">About Us</a></li><li><a href="contact.html">Contact</a></li></ul></div>
      <div><h4>Product Lines</h4><ul><li><a href="categories/guest-room-open-bins.html">Guest Room &amp; Open-Top Bins</a></li><li><a href="categories/swing-top-pedal-bins.html">Swing-Top &amp; Pedal Bins</a></li><li><a href="categories/lobby-receptacles.html">Lobby Receptacles</a></li><li><a href="categories/sorting-beverage-bins.html">Sorting &amp; Beverage</a></li><li><a href="categories/acrylic-organizers.html">Acrylic Organizers</a></li><li><a href="categories/leather-accessories.html">PU Leather Accessories</a></li></ul></div>
      <div><h4>Contact</h4><ul><li>Phone / WhatsApp: <a href="https://wa.me/8618666023051">+86 186 6602 3051</a></li><li>Email: <a href="mailto:totti@chinahotelsupplier.com">totti@chinahotelsupplier.com</a></li><li>No. 32, Longwan Industrial Zone, Shawan Subdistrict, Panyu District, Guangzhou, China</li></ul></div>
    </div>
    <div class="footer-bottom"><span>© 2026 E-Clean (Guangzhou) Smart Home Supplies Co., Ltd. All rights reserved.</span><span>Guangzhou · Qingyuan · Shaxi, Panyu</span></div>
  </div>
</footer>""", prefix)


def render(d):
    url = BASE + "/" + d["slug"]
    sections_html = "\n".join(
        '<section class="section %s"><div class="container"><div class="section-head">'
        '<div class="eyebrow">%s</div><h2>%s</h2></div>%s</div></section>'
        % (s.get("tone", ""), esc(s["eyebrow"]), esc(s["h2"]), s["html"])
        for s in d["sections"]
    )
    faq_html = "\n".join(
        '<details%s><summary>%s</summary><p>%s</p></details>'
        % (" open" if i == 0 else "", esc(f["q"]), f["a"])
        for i, f in enumerate(d["faqs"])
    )
    related_html = "\n".join(
        '<a class="guide-card" href="%s"><span class="guide-tag">%s</span><strong>%s</strong>'
        '<span class="guide-arrow">Read guide →</span></a>'
        % (esc(r["href"]), esc(r["tag"]), esc(r["label"]))
        for r in d["related"]
    )
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta name="keywords" content="%s">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="%s">
<meta property="og:type" content="article">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:image" content="%s">
<meta property="og:site_name" content="%s">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="../assets/css/style.css">
%s
</head>
<body>
%s
<main>
  <section class="page-hero">
    <div class="container">
      <div class="breadcrumb"><a href="../index.html">Home</a> / <a href="index.html">Buyer's Guides</a> / %s</div>
      <div class="eyebrow">%s</div>
      <h1>%s</h1>
      <p class="lead">%s</p>
    </div>
  </section>

  <section class="section section--cream" style="padding-top:36px">
    <div class="container">
      <div class="qa-box"><strong>Quick answer:</strong> %s</div>
      <div class="convert-bar">
        <a class="btn btn--gold" href="%s" target="_blank" rel="noopener">Ask on WhatsApp →</a>
        <a class="btn btn--outline" href="%s">Email E-Clean</a>
        <a class="btn btn--outline" href="../catalogue.html">Full Specification Catalogue</a>
        <span class="convert-note">%s · %s</span>
      </div>
    </div>
  </section>

%s

  <section class="section section--cream">
    <div class="container">
      <div class="section-head"><div class="eyebrow">Where E-Clean Fits</div><h2>Verifiable Supply Facts</h2></div>
      <ul class="list">
        <li><strong>Two production bases</strong> — Guangzhou and Qingyuan, China, with an office and large warehouse in Shaxi, Panyu District, Guangzhou.</li>
        <li><strong>Published specifications</strong> — millimetre-level dimensions, materials and finishes for every series are printed in the 2026 product manual and on the <a class="gold" href="../catalogue.html">specification catalogue</a>.</li>
        <li><strong>Custom logo and specifications</strong> — logo, colour, material and dimensions are customizable on request across bins and guestroom accessories.</li>
        <li><strong>One-stop supporting programme</strong> — bins, trays, holders, tissue boxes, soap dispensers and baskets from a single supplier for star hotels, property enterprises and hotel supplies distributors.</li>
        <li><strong>Full-process service</strong> — pre-sales consultation, personalized customization and after-sales support.</li>
      </ul>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head"><div class="eyebrow">Related Buyer Guides</div><h2>Keep Specifying Your Project</h2></div>
      <div class="guide-grid">%s</div>
    </div>
  </section>

  <section class="section section--cream" id="faq">
    <div class="container">
      <div class="section-head"><div class="eyebrow">%s</div><h2>Sourcing Facts, Stated Plainly</h2></div>
      <div class="faq">%s</div>
    </div>
  </section>

  <section class="cta-band">
    <div class="container cta-inner">
      <div>
        <div class="eyebrow">Next Step</div>
        <h2>Send Your Model List And Finish Schedule</h2>
        <p>%s</p>
      </div>
      <div style="display:flex;gap:12px;flex-wrap:wrap">
        <a class="btn btn--gold" href="%s" target="_blank" rel="noopener">WhatsApp E-Clean</a>
        <a class="btn btn--outline-light" href="%s">Send an Enquiry</a>
      </div>
    </div>
  </section>
</main>
%s
<script src="../assets/js/main.js"></script>
</body>
</html>
""" % (
        esc(d["title"]), esc(d["desc"]), esc(d["keywords"]), url,
        esc(d["title"]), esc(d["desc"]), url, BASE + "/" + d["og_image"], COMPANY["name"],
        ld_blocks(d, url),
        header(prefix="../"),
        esc(d["crumb_label"]), esc(d["eyebrow"]), esc(d["h1"]), d["lead"],
        d["quick_answer"],
        wa_link(d), mail_link(d), COMPANY["email"], COMPANY["phone"],
        sections_html,
        related_html,
        FAQ_HEADING, faq_html,
        d["next_step"],
        wa_link(d), "../contact.html",
        footer(prefix="../"),
    )


def validate(page_path, doc, content, batch_slugs=None):
    """Four mandatory validators. Fail fast, never write a bad page."""
    batch_slugs = batch_slugs or set()
    # 1. Redline blacklist (exclude inline CSS and URL-encoded hrefs, where %20 etc. are layout/encoding)
    plain = re.sub(r'style="[^"]*"', '', content)
    plain = re.sub(r'href="[^"]*"', '', plain)
    for label, pat in REDLINE:
        m = re.search(pat, plain)
        if m:
            raise ValueError("REDLINE '%s' matched '%s' in %s" % (label, m.group(0), page_path))

    # 2. Internal links exist (allow links to pages in the same batch, checked after all are written)
    base_dir = os.path.dirname(page_path)
    for href in re.findall(r'href="([^"]+)"', content):
        if href.startswith(("http://", "https://", "mailto:", "tel:", "#")):
            continue
        clean = href.split("#")[0]
        if not clean:
            continue
        target = os.path.normpath(os.path.join(base_dir, clean))
        if not os.path.exists(target):
            if target in batch_slugs:
                continue
            raise ValueError("BROKEN LINK '%s' -> '%s' in %s" % (href, target, page_path))
        frag = href.split("#")[1] if "#" in href else None
        if frag and clean.endswith(".html"):
            target_html = open(target, encoding="utf-8").read()
            if ('id="%s"' % frag) not in target_html and ('name="%s"' % frag) not in target_html:
                raise ValueError("BROKEN ANCHOR '%s' in %s" % (href, page_path))

    # 3. JSON-LD parses
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', content, re.S)
    if len(blocks) != 4:
        raise ValueError("Expected 4 JSON-LD blocks, got %d in %s" % (len(blocks), page_path))
    for b in blocks:
        json.loads(b)
    faq_ld = json.loads(blocks[2])
    if len(faq_ld["mainEntity"]) != len(doc["faqs"]):
        raise ValueError("FAQPage JSON-LD count mismatch in %s" % page_path)
    for item, f in zip(faq_ld["mainEntity"], doc["faqs"]):
        if item["name"] != f["q"] or item["acceptedAnswer"]["text"] != f["a"]:
            raise ValueError("FAQPage JSON-LD differs from page text in %s" % page_path)

    # 4. Word count >= 850 in main body
    m = re.search(r'<main>(.*?)</main>', content, re.S)
    text = re.sub(r'<[^>]+>', ' ', m.group(1) if m else "")
    text = html.unescape(text)
    words = [w for w in re.split(r'\s+', text) if w]
    if len(words) < 850:
        raise ValueError("WORD COUNT %d < 850 in %s" % (len(words), page_path))
    return len(words)


def register(d):
    """Five-place index registration, idempotent."""
    url = BASE + "/" + d["slug"]
    name = d["title"]

    # 1. guides/index.html (CollectionPage ListItem + guide-card)
    hub = os.path.join(ROOT, "guides", "index.html")
    s = open(hub, encoding="utf-8").read()
    if "<!-- GUIDE_CARD:%s -->" % d["id"] not in s:
        card = (
            '        <!-- GUIDE_CARD:%s -->\n'
            '        <a class="guide-card" href="%s"><span class="guide-tag">%s</span>'
            '<strong>%s</strong><span class="guide-desc">%s</span>'
            '<span class="guide-arrow">Read guide →</span></a>\n'
            % (d["id"], d["slug"].split("/")[-1], esc(d["cluster"]), esc(name), esc(d["card_desc"]))
        )
        s = s.replace("        <!-- GUIDE_CARDS -->", card + "        <!-- GUIDE_CARDS -->")
        # add to CollectionPage ListItem
        pos = len(re.findall(r'"@type": "ListItem"', s)) + 1
        li = (
            '      ,{"@type": "ListItem", "position": %d, "name": %s, "url": "%s"}'
            % (pos, json.dumps(name, ensure_ascii=False), url)
        )
        s = s.replace("    ]\n  }\n}\n</script>", li + "\n    ]\n  }\n}\n</script>", 1)
        open(hub, "w", encoding="utf-8").write(s)

    # 2. llms.txt
    llms = os.path.join(ROOT, "llms.txt")
    s = open(llms, encoding="utf-8").read()
    if url not in s:
        line = "- [%s](%s) — %s\n" % (name, url, d["card_desc"])
        s = s.replace("## Product catalogue", line + "\n## Product catalogue")
        open(llms, "w", encoding="utf-8").write(s)

    # 3. sitemap.xml
    sm = os.path.join(ROOT, "sitemap.xml")
    s = open(sm, encoding="utf-8").read()
    if "<loc>%s</loc>" % url not in s:
        entry = "  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n" % (url, TODAY)
        s = s.replace("</urlset>", entry + "</urlset>")
        open(sm, "w", encoding="utf-8").write(s)

    # 4. indexnow_urllist.json
    idx = os.path.join(ROOT, "indexnow_urllist.json")
    urls = json.load(open(idx, encoding="utf-8"))
    if url not in urls:
        urls.append(url)
        json.dump(urls, open(idx, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    # 5. seo-keywords CSV
    csv_path = os.path.join(ROOT, "seo-keywords", "hotel-supplies-keywords.csv")
    with open(csv_path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
        fields = rows[0].keys()
    for row in rows:
        if row["id"] == d["id"]:
            row["status"] = "published"
            row["published_date"] = TODAY
    with open(csv_path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(fields))
        w.writeheader()
        w.writerows(rows)


def main():
    batch = sys.argv[1] if len(sys.argv) > 1 else "pages_p0.json"
    data = json.load(open(os.path.join(ROOT, "geo-pipeline", batch), encoding="utf-8"))
    batch_slugs = {os.path.join(ROOT, d["slug"]) for d in data}
    rendered = []
    # Pass 1: render + validate all pages before writing (cross-batch links allowed)
    for d in data:
        page_path = os.path.join(ROOT, d["slug"])
        content = render(d)
        words = validate(page_path, d, content, batch_slugs)
        rendered.append((d, page_path, content, words))
    # Pass 2: write + register
    for d, page_path, content, words in rendered:
        os.makedirs(os.path.dirname(page_path), exist_ok=True)
        with open(page_path, "w", encoding="utf-8") as f:
            f.write(content)
        register(d)
        print("OK  %-6s %-4d words  %s" % (d["id"], words, d["slug"]))
    # Pass 3: full internal-link recheck now that all pages exist
    for d, page_path, content, words in rendered:
        validate(page_path, d, content)
    print("Rendered, verified and registered %d pages." % len(data))


if __name__ == "__main__":
    main()
