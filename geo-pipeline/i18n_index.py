#!/usr/bin/env python3
"""Sync sitemap.xml (with hreflang), indexnow_urllist.json and llms.txt for 234 pages."""
import glob
import json
import os

ROOT = "/Users/mapingyuan/WorkBuddy/2026-12-24-13-43-47/eclean-site"
BASE = "https://chinahotelsupplier.com"
LANGS = ["en", "ar", "nl", "fr", "de", "it", "pt", "ru", "es"]
TODAY = "2026-12-29"

src = sorted(
    [os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "*.html"))]
    + [os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "guides", "*.html"))]
    + [os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "categories", "*.html"))]
)
src = [p.replace(os.sep, "/") for p in src if "/geo-pipeline/" not in p]
# canonical rel: index.html at root -> "" (trailing slash); others -> rel
def url_for(lang, rel):
    p = "" if rel == "index.html" else rel
    return BASE + "/" + (p if lang == "en" else lang + "/" + p)

def priority(rel):
    if rel == "index.html": return "1.0"
    if rel in ("catalogue.html", "sourcing.html", "contact.html"): return "0.9"
    if rel.startswith("guides/") and not rel.endswith("index.html"): return "0.8"
    if rel.startswith("categories/"): return "0.8"
    return "0.7"

lines = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
all_urls = []
for lang in LANGS:
    for rel in src:
        u = url_for(lang, rel)
        all_urls.append(u)
        lines.append("  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>%s</priority>" % (u, TODAY, priority(rel)))
        for c in LANGS:
            lines.append('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (c, url_for(c, rel)))
        lines.append('    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % url_for("en", rel))
        lines.append("  </url>")
lines.append("</urlset>")
open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
json.dump(all_urls, open(os.path.join(ROOT, "indexnow_urllist.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# llms.txt: append language availability note
llms = open(os.path.join(ROOT, "llms.txt"), encoding="utf-8").read()
marker = "## Multilingual versions"
if marker not in llms:
    note = (
        "\n" + marker + "\n"
        "This website is published in 9 languages under /{lang}/ paths "
        "(en root, ar Arabic, nl Dutch, fr French, de German, it Italian, pt Portuguese, ru Russian, es Spanish). "
        "Language versions are linked via hreflang and an in-header language switcher. "
        "All product specifications, company facts and compliance boundaries are identical across languages.\n"
    )
    open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write(llms.rstrip() + "\n" + note)

print("sitemap urls:", len(all_urls), "= %d pages x %d langs" % (len(src), len(LANGS)))
