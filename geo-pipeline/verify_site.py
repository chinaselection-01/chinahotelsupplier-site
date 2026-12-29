#!/usr/bin/env python3
"""Full-site GEO/SEO acceptance check."""
import csv
import glob
import html
import json
import os
import re
import sys

ROOT = "/Users/mapingyuan/WorkBuddy/2026-12-24-13-43-47/eclean-site"
BASE = "https://chinahotelsupplier.com"
sys.path.insert(0, os.path.dirname(__file__))
from render_buyer_page import REDLINE  # noqa: E402

errors = []
html_files = sorted(
    glob.glob(os.path.join(ROOT, "*.html"))
    + glob.glob(os.path.join(ROOT, "guides", "*.html"))
    + glob.glob(os.path.join(ROOT, "categories", "*.html"))
)
print("Checking %d HTML pages" % len(html_files))

for f in html_files:
    rel = os.path.relpath(f, ROOT)
    s = open(f, encoding="utf-8").read()
    base_dir = os.path.dirname(f)

    # 1. Redline (exclude inline CSS)
    plain = re.sub(r'style="[^"]*"', '', s)
    plain = re.sub(r'href="[^"]*"', '', plain)
    for label, pat in REDLINE:
        m = re.search(pat, plain)
        if m:
            errors.append("REDLINE %s -> %s in %s" % (label, m.group(0), rel))

    # 2. All internal links + anchors + image assets
    for href in re.findall(r'href="([^"]+)"', s):
        if href.startswith(("http://", "https://", "mailto:", "tel:", "#")):
            continue
        clean, _, frag = href.partition("#")
        if not clean:
            continue
        target = os.path.normpath(os.path.join(base_dir, clean))
        if not os.path.exists(target):
            errors.append("BROKEN LINK %s in %s" % (href, rel))
        elif frag and clean.endswith(".html"):
            t = open(target, encoding="utf-8").read()
            if ('id="%s"' % frag) not in t and ('name="%s"' % frag) not in t:
                errors.append("BROKEN ANCHOR %s in %s" % (href, rel))
    for src in re.findall(r'src="([^"]+)"', s):
        if src.startswith(("http://", "https://", "data:")) or not src:
            continue
        if not os.path.exists(os.path.normpath(os.path.join(base_dir, src))):
            errors.append("BROKEN ASSET %s in %s" % (src, rel))

    # 3. JSON-LD parses
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    for i, b in enumerate(blocks):
        try:
            json.loads(b)
        except Exception as e:
            errors.append("JSON-LD ERROR #%d in %s: %s" % (i, rel, e))

    # 4. FAQPage JSON-LD matches visible FAQ text
    visible = []
    for q, a in re.findall(r'<details[^>]*>\s*<summary>(.*?)</summary>\s*<p>(.*?)</p>', s, re.S):
        txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", a))).strip()
        visible.append((html.unescape(q).strip(), txt))
    ld_faqs = []
    for b in blocks:
        d = json.loads(b)
        if isinstance(d, dict) and d.get("@type") == "FAQPage":
            ld_faqs = [(x["name"], x["acceptedAnswer"]["text"]) for x in d["mainEntity"]]
        elif isinstance(d, dict) and "@graph" in d:
            for g in d["@graph"]:
                if g.get("@type") == "FAQPage":
                    ld_faqs = [(x["name"], x["acceptedAnswer"]["text"]) for x in g["mainEntity"]]
    if ld_faqs:
        if len(ld_faqs) != len(visible):
            errors.append("FAQ COUNT MISMATCH in %s: ld=%d visible=%d" % (rel, len(ld_faqs), len(visible)))
        else:
            for (lq, la), (vq, va) in zip(ld_faqs, visible):
                if lq != vq or la != va:
                    errors.append("FAQ TEXT MISMATCH in %s: %s" % (rel, lq[:60]))

# 5. P0 landing pages word count >= 850 + 4 JSON-LD blocks
for f in sorted(glob.glob(os.path.join(ROOT, "guides", "*.html"))):
    if f.endswith("index.html"):
        continue
    rel = os.path.relpath(f, ROOT)
    s = open(f, encoding="utf-8").read()
    m = re.search(r"<main>(.*?)</main>", s, re.S)
    words = re.split(r"\s+", html.unescape(re.sub(r"<[^>]+>", " ", m.group(1))))
    words = [w for w in words if w]
    if len(words) < 850:
        errors.append("WORD COUNT %d < 850 in %s" % (len(words), rel))
    if len(re.findall(r'<script type="application/ld\+json">', s)) != 4:
        errors.append("JSON-LD BLOCK COUNT != 4 in %s" % rel)
    print("  %-4d words  %s" % (len(words), rel))

# 5b. Category pages: 3 JSON-LD blocks, canonical, breadcrumb, collection structured data
for f in sorted(glob.glob(os.path.join(ROOT, "categories", "*.html"))):
    rel = os.path.relpath(f, ROOT)
    s = open(f, encoding="utf-8").read()
    if len(re.findall(r'<script type="application/ld\+json">', s)) != 3:
        errors.append("CATEGORY JSON-LD BLOCK COUNT != 3 in %s" % rel)
    if '<link rel="canonical" href="https://chinahotelsupplier.com/categories/' not in s:
        errors.append("CATEGORY CANONICAL MISSING in %s" % rel)
    if '"@type": "BreadcrumbList"' not in s or '"@type": "CollectionPage"' not in s:
        errors.append("CATEGORY STRUCTURED DATA MISSING in %s" % rel)

# 6. Five-place index consistency
sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
idx = set(json.load(open(os.path.join(ROOT, "indexnow_urllist.json"), encoding="utf-8")))
llms = open(os.path.join(ROOT, "llms.txt"), encoding="utf-8").read()
hub = open(os.path.join(ROOT, "guides", "index.html"), encoding="utf-8").read()
rows = list(csv.DictReader(open(os.path.join(ROOT, "seo-keywords", "hotel-supplies-keywords.csv"), encoding="utf-8-sig")))
published = [r for r in rows if r["status"] == "published"]
print("Published keywords: %d / %d" % (len(published), len(rows)))
for r in published:
    url = BASE + "/" + r["slug"]
    if "<loc>%s</loc>" % url not in sm:
        errors.append("NOT IN SITEMAP: %s" % url)
    if url not in idx:
        errors.append("NOT IN INDEXNOW: %s" % url)
    if url not in llms:
        errors.append("NOT IN LLMS.TXT: %s" % url)
    if url not in hub:
        errors.append("NOT IN HUB: %s" % url)

# sitemap vs indexnow exact match
sm_urls = set(re.findall(r"<loc>([^<]+)</loc>", sm))
if sm_urls != idx:
    errors.append("SITEMAP/INDEXNOW DIFF: %s" % (sm_urls ^ idx))

print("\n" + ("PASS: all checks clean" if not errors else "FAIL: %d issue(s)" % len(errors)))
for e in errors:
    print("  -", e)
sys.exit(1 if errors else 0)
