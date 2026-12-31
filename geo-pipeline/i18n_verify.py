#!/usr/bin/env python3
"""Acceptance check for the multilingual site (234 pages)."""
import glob
import html
import json
import os
import re
import sys

ROOT = "/Users/mapingyuan/WorkBuddy/2026-12-24-13-43-47/eclean-site"
BASE = "https://chinahotelsupplier.com"
LANGS = ["en", "ar", "nl", "fr", "de", "it", "pt", "ru", "es"]
REDLINE = [
    ("FDA certified", r"(?i)\bFDA\s+certified\b"),
    ("BSCI certified", r"(?i)\bBSCI\s+certified\b"),
    ("ISO 9001", r"(?i)\bISO\s*9001\b"),
    ("CE certified", r"(?i)\bCE\s+certified\b"),
    ("specific MOQ", r"(?i)\bMOQ\s*(?:of|:|is)?\s*\d+"),
    ("specific price USD", r"(?i)(?:\bUSD\s*\d|\$\s*\d)"),
    ("third-party logo", r"(?i)\bDays Inn\b"),
    ("fabricated percentage", r"(?i)\b\d{2,}\s*%"),
]
REDLINE_EXT = [
    ("EUR price", r"(?i)\b€\s*\d"),
    ("GBP price", r"(?i)\b£\s*\d"),
    ("RUB price", r"₽\s*\d"),
    ("MOQ digits", r"(?i)\bMOQ\b.{0,20}\d"),
]

errors = []
src_pages = sorted(
    [os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "*.html"))]
    + [os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "guides", "*.html"))]
    + [os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "categories", "*.html"))]
)
src_pages = [p.replace(os.sep, "/") for p in src_pages if "/geo-pipeline/" not in p]
# Google Search Console / site-verification files are single-purpose stubs, not content pages
src_pages = [p for p in src_pages if not re.match(r"^google[0-9a-f]+\.html$", p)]
print("source pages:", len(src_pages))

checked = 0
for lang in LANGS:
    for rel in src_pages:
        path = os.path.join(ROOT, rel if lang == "en" else lang + "/" + rel)
        if not os.path.exists(path):
            errors.append("MISSING %s" % path)
            continue
        checked += 1
        s = open(path, encoding="utf-8").read()
        plain = re.sub(r'style="[^"]*"', "", s)
        plain = re.sub(r'href="[^"]*"', "", plain)
        # strip JSON-LD/script for redline on visible text
        vis = re.sub(r"<script.*?</script>", "", plain, flags=re.S)
        for label, pat in REDLINE + REDLINE_EXT:
            m = re.search(pat, vis)
            if m:
                errors.append("REDLINE %s -> '%s' in %s/%s" % (label, m.group(0), lang, rel))
        # lang attr
        if ('lang="%s"' % lang) not in s[:400]:
            errors.append("LANG ATTR in %s/%s" % (lang, rel))
        if lang == "ar" and 'dir="rtl"' not in s[:400]:
            errors.append("RTL MISSING in ar/%s" % rel)
        # hreflang completeness (9 + x-default)
        for c in LANGS + ["x-default"]:
            if ('hreflang="%s"' % c) not in s:
                errors.append("HREFLANG %s missing in %s/%s" % (c, lang, rel))
        canon = BASE + "/" + (rel if lang == "en" else lang + "/" + rel)
        allowed = {canon, canon[:-len("index.html")]}
        canon_vals = re.findall(r'<link[^>]*rel="canonical"[^>]*>', s)
        canon_vals += re.findall(r'<link[^>]*href="[^"]*"[^>]*rel="canonical"[^>]*>', s)
        if not any(('href="%s"' % a) in tag for tag in canon_vals for a in allowed):
            errors.append("CANONICAL missing/wrong in %s/%s" % (lang, rel))
        # JSON-LD parses
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
        for i, b in enumerate(blocks):
            try:
                json.loads(b)
            except Exception as e:
                errors.append("JSON-LD ERR #%d in %s/%s: %s" % (i, lang, rel, e))
        # FAQ visible == JSON-LD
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
                errors.append("FAQ COUNT %s/%s ld=%d vis=%d" % (lang, rel, len(ld_faqs), len(visible)))
            else:
                for (lq, la), (vq, va) in zip(ld_faqs, visible):
                    if lq != vq or la != va:
                        errors.append("FAQ MISMATCH %s/%s: %s" % (lang, rel, lq[:50]))
        # links / assets
        base_dir = os.path.dirname(path)
        for href in re.findall(r'href="([^"]+)"', s):
            if href.startswith(("http://", "https://", "mailto:", "tel:", "#")):
                continue
            clean, _, frag = href.partition("#")
            if not clean:
                continue
            if clean.startswith("/"):
                target = os.path.join(ROOT, clean.lstrip("/"))
            else:
                target = os.path.normpath(os.path.join(base_dir, clean))
            if not os.path.exists(target):
                errors.append("BROKEN LINK %s in %s/%s" % (href, lang, rel))
        for src in re.findall(r'src="([^"]+)"', s):
            if src.startswith(("http://", "https://", "data:")) or not src:
                continue
            target = os.path.join(ROOT, src.lstrip("/")) if src.startswith("/assets/") else os.path.normpath(os.path.join(base_dir, src))
            if not os.path.exists(target):
                errors.append("BROKEN ASSET %s in %s/%s" % (src, lang, rel))
        # switcher present
        if 'class="lang-switch"' not in s:
            errors.append("SWITCHER MISSING in %s/%s" % (lang, rel))

print("checked pages:", checked, "expected:", len(src_pages) * len(LANGS))
print("\n" + ("PASS: all checks clean" if not errors else "FAIL: %d issue(s)" % len(errors)))
for e in errors[:60]:
    print("  -", e)
sys.exit(1 if errors else 0)
