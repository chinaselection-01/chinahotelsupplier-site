#!/usr/bin/env python3
"""Extract all translatable English strings from the 26 source pages.

Collects:
  - visible text nodes
  - translatable attributes: title, alt, placeholder, content (meta/og), aria-label
  - JSON-LD string values (all free-text fields)
Deduplicates and writes i18n/source_strings.json
"""
import glob
import json
import os
import re
from bs4 import BeautifulSoup, NavigableString

ROOT = "/Users/mapingyuan/WorkBuddy/2026-12-24-13-43-47/eclean-site"
OUT = os.path.join(ROOT, "geo-pipeline", "i18n")
os.makedirs(OUT, exist_ok=True)

ATTRS = ("title", "alt", "placeholder", "content", "aria-label")
# JSON-LD keys whose values are structural identifiers, NOT translatable
LD_SKIP_KEYS = {"@context", "@id", "@type", "url", "item", "image", "logo",
                "telephone", "email", "identifier", "sku", "gtin", "mpn",
                "sameAs", "potentialAction", "target", "query-input"}


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def collect():
    pages = sorted(
        glob.glob(os.path.join(ROOT, "*.html"))
        + glob.glob(os.path.join(ROOT, "guides", "*.html"))
        + glob.glob(os.path.join(ROOT, "categories", "*.html"))
    )
    strings = set()
    for f in pages:
        soup = BeautifulSoup(open(f, encoding="utf-8").read(), "lxml")
        for t in soup.find_all("title"):
            if norm(t.get_text()):
                strings.add(norm(t.get_text()))
        for node in soup.find_all(True):
            if node.name in ("script", "style", "noscript"):
                continue
            for a in ATTRS:
                v = node.get(a)
                if v and norm(v) and not re.search(r"https?://|mailto:|\.webp|\.jpg|\.png|\.css|\.js", v):
                    strings.add(norm(v))
            for ch in node.children:
                if isinstance(ch, NavigableString) and not isinstance(ch, type(soup.new_string(""))):
                    pass
        # visible text nodes
        for s in soup.stripped_strings:
            if s and norm(s):
                strings.add(norm(s))
        # JSON-LD free text
        for sc in soup.find_all("script", attrs={"type": "application/ld+json"}):
            try:
                data = json.loads(sc.string or sc.get_text())
            except Exception:
                continue
            walk_ld(data, strings)
    return sorted(strings)


def walk_ld(obj, strings, key=None):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in LD_SKIP_KEYS:
                continue
            walk_ld(v, strings, k)
    elif isinstance(obj, list):
        for it in obj:
            walk_ld(it, strings, key)
    elif isinstance(obj, str) and key not in LD_SKIP_KEYS:
        s = norm(obj)
        if s and not re.search(r"https?://|chinahotelsupplier\.com", s):
            strings.add(s)


if __name__ == "__main__":
    ss = collect()
    out = os.path.join(OUT, "source_strings.json")
    json.dump(ss, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("unique strings:", len(ss), "words:", sum(len(s.split()) for s in ss))
    print("chars:", sum(len(s) for s in ss), "->", out)
