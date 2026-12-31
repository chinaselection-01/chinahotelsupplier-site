#!/usr/bin/env python3
"""Render 8 translated static language trees + inject hreflang & switcher into all pages.

Layout:
  /index.html ... (English original, body untouched; hreflang + switcher injected)
  /es/index.html, /es/guides/..., /es/categories/...  (Spanish mirror)
  ... fr de it pt nl ru ar
Assets are shared from root /assets/ (not duplicated).
"""
import glob
import html
import json
import os
import re
import shutil
from bs4 import BeautifulSoup, NavigableString

ROOT = "/Users/mapingyuan/WorkBuddy/2026-12-24-13-43-47/eclean-site"
I18N = os.path.join(ROOT, "geo-pipeline", "i18n")
TRANS = os.path.join(I18N, "translations.json")
BASE = "https://chinahotelsupplier.com"

LANGS = [
    ("en", "English", "🇬🇧", "ltr"),
    ("ar", "Arabic", "🇸🇦", "rtl"),
    ("nl", "Dutch", "🇳🇱", "ltr"),
    ("fr", "French", "🇫🇷", "ltr"),
    ("de", "German", "🇩🇪", "ltr"),
    ("it", "Italian", "🇮🇹", "ltr"),
    ("pt", "Portuguese", "🇵🇹", "ltr"),
    ("ru", "Russian", "🇷🇺", "ltr"),
    ("es", "Spanish", "🇪🇸", "ltr"),
]
LANG_CODES = [x[0] for x in LANGS]
TARGET = [x[0] for x in LANGS if x[0] != "en"]

# Strings that must stay in English (legal entity, brand, contact details)
KEEP = [
    "E-Clean (Guangzhou) Smart Home Supplies Co., Ltd.",
    "E-Clean", "E-CLEAN", "ONE STOP PURCHASE CENTER",
    "One-Stop Hotel Supplies Supplier & Manufacturer from Guangzhou | E-Clean",
]


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def is_keep(s):
    s = norm(s)
    if s in KEEP:
        return True
    if re.search(r"@|https?://|\+86|wa\.me|chinahotelsupplier\.com", s):
        return True
    return False


def tr(s, lang, cache):
    s = norm(s)
    if not s or lang == "en" or is_keep(s):
        return s
    return cache.get(s, {}).get(lang) or s


def relpath(page):
    return os.path.relpath(page, ROOT).replace(os.sep, "/")


def hreflang_block(rel, cur_lang):
    lines = []
    for code, *_ in LANGS:
        u = BASE + "/" + (rel if code == "en" else code + "/" + rel)
        lines.append('<link rel="alternate" hreflang="%s" href="%s">' % (code, u))
    lines.append('<link rel="alternate" hreflang="x-default" href="%s/%s">' % (BASE, rel))
    return "\n".join(lines)


def switcher_html(cur_lang, rel):
    cur = next((x for x in LANGS if x[0] == cur_lang), LANGS[0])
    opts = []
    for code, name, flag, _ in LANGS:
        u = BASE + "/" + (rel if code == "en" else code + "/" + rel)
        active = ' class="is-active"' if code == cur_lang else ""
        opts.append('<a href="%s"%s><span class="ls-flag">%s</span>%s</a>' % (u, active, flag, name))
    return (
        '<div class="lang-switch" data-lang="%s">'
        '<button type="button" class="lang-switch__btn" aria-label="Language">'
        '<span class="ls-flag">%s</span><span class="ls-name">%s</span><span class="ls-caret">▾</span>'
        '</button><div class="lang-switch__menu">%s</div></div>'
        % (cur_lang, cur[2], cur[1], "".join(opts))
    )


def fix_assets(soup):
    """Point all asset references to root /assets/."""
    for tag in soup.find_all(True):
        for attr in ("src", "href", "data-book-img", "poster"):
            v = tag.get(attr)
            if not v:
                continue
            m = re.match(r"^(\.\./)*assets/(.*)$", v)
            if m:
                tag[attr] = "/assets/" + m.group(2)
            elif re.match(r"^(\.\./)+(llms\.txt|sitemap\.xml|robots\.txt)$", v):
                tag[attr] = "/" + re.sub(r"^(\.\./)+", "", v)


def translate_soup(soup, lang, cache):
    # text nodes
    for s in list(soup.strings):
        t = norm(str(s))
        if t and not is_keep(t):
            r = tr(t, lang, cache)
            if r != t:
                s.replace_with(r)
    # attributes
    for tag in soup.find_all(True):
        if tag.name in ("script", "style"):
            continue
        for attr in ("title", "alt", "placeholder", "content", "aria-label"):
            v = tag.get(attr)
            if not v:
                continue
            t = norm(v)
            if t and not is_keep(t) and not re.search(r"https?://|mailto:|\.webp|\.jpg|\.png|\.css|\.js", v):
                r = tr(t, lang, cache)
                if r != t:
                    tag[attr] = r
    # JSON-LD free text values
    for sc in soup.find_all("script", attrs={"type": "application/ld+json"}):
        try:
            data = json.loads(sc.string or sc.get_text())
        except Exception:
            continue
        walk_translate(data, lang, cache)
        sc.string = json.dumps(data, ensure_ascii=False, indent=2)


LD_SKIP = {"@context", "@id", "@type", "url", "item", "image", "logo",
           "telephone", "email", "identifier", "sku", "sameAs", "target", "query-input"}


def walk_translate(obj, lang, cache, key=None, parent=None, pkey=None):
    if isinstance(obj, dict):
        for k, v in list(obj.items()):
            if k in LD_SKIP:
                continue
            walk_translate(v, lang, cache, k, obj, k)
    elif isinstance(obj, list):
        for i, it in enumerate(obj):
            walk_translate(it, lang, cache, key, obj, i)
    elif isinstance(obj, str) and key not in LD_SKIP:
        t = norm(obj)
        if t and not is_keep(t) and not re.search(r"https?://|chinahotelsupplier\.com", t):
            r = tr(t, lang, cache)
            if r != t and parent is not None:
                parent[pkey] = r


def sync_faq(soup):
    """Make visible FAQ text byte-identical to FAQPage JSON-LD (translated answers)."""
    faqs = []
    for sc in soup.find_all("script", attrs={"type": "application/ld+json"}):
        try:
            d = json.loads(sc.string or sc.get_text())
        except Exception:
            continue
        nodes = []
        if isinstance(d, dict) and d.get("@type") == "FAQPage":
            nodes = d.get("mainEntity", [])
        elif isinstance(d, dict) and "@graph" in d:
            for g in d["@graph"]:
                if g.get("@type") == "FAQPage":
                    nodes = g.get("mainEntity", [])
        for x in nodes:
            faqs.append((x.get("name", ""), x["acceptedAnswer"]["text"]))
    details = soup.find_all("details")
    if len(faqs) != len(details):
        return
    for (q, a), det in zip(faqs, details):
        sm = det.find("summary")
        p = det.find("p")
        if sm:
            sm.clear()
            sm.append(q)
        if p:
            p.clear()
            p.append(a)


def inject_head(soup, rel, lang, cur_dir_lang):
    # remove previous hreflang / canonical to avoid duplicates
    for lk in soup.find_all("link", rel="alternate", hreflang=True):
        lk.decompose()
    for lk in soup.find_all("link", rel="canonical"):
        lk.decompose()
    html_tag = soup.find("html")
    if html_tag:
        html_tag["lang"] = lang
        if lang == "ar":
            html_tag["dir"] = "rtl"
        elif "dir" in html_tag.attrs:
            del html_tag["dir"]
    canon = BASE + "/" + (rel if lang == "en" else lang + "/" + rel)
    block = hreflang_block(rel, lang) + '\n<link rel="canonical" href="%s">' % canon
    soup.head.append(BeautifulSoup(block, "html.parser"))


def inject_switcher(soup, lang, rel):
    old = soup.find("div", class_="lang-switch")
    if old:
        old.decompose()
    html_tag = soup.find("html")
    dir_ = html_tag.get("dir", "ltr") if html_tag else "ltr"
    sw = switcher_html(lang, rel)
    header = soup.find("header", class_="site-header")
    inner = header.find("div", class_="header-inner") if header else None
    if inner:
        # put switcher right after brand, before menu-toggle/nav
        brand = inner.find("a", class_="brand")
        node = BeautifulSoup(sw, "html.parser")
        if brand:
            brand.insert_after(node)
        else:
            inner.append(node)
    # script for switcher
    sc = soup.new_tag("script")
    sc.string = "(function(){var b=document.querySelector('.lang-switch__btn'),m=document.querySelector('.lang-switch__menu');if(!b||!m)return;b.addEventListener('click',function(e){e.stopPropagation();m.classList.toggle('open');});document.addEventListener('click',function(){m.classList.remove('open');});})();"
    soup.body.append(sc)


def inject_en_string(raw, path, rel):
    """Inject hreflang + switcher into English page without re-serializing DOM."""
    block = hreflang_block(rel, "en")
    # insert before </head>
    raw = raw.replace("</head>", block + "\n</head>", 1)
    sw = switcher_html("en", rel)
    # insert right after brand anchor
    m = re.search(r'(<a class="brand".*?</a>)', raw, re.S)
    if m:
        raw = raw[:m.end()] + "\n    " + sw + raw[m.end():]
    script = ("<script>(function(){var b=document.querySelector('.lang-switch__btn'),"
              "m=document.querySelector('.lang-switch__menu');if(!b||!m)return;"
              "b.addEventListener('click',function(e){e.stopPropagation();m.classList.toggle('open');});"
              "document.addEventListener('click',function(){m.classList.remove('open');});})();</script>")
    raw = raw.replace("</body>", script + "\n</body>", 1)
    open(path, "w", encoding="utf-8").write(raw)


def main():
    cache = json.load(open(TRANS, encoding="utf-8")) if os.path.exists(TRANS) else {}
    pages = sorted(
        glob.glob(os.path.join(ROOT, "*.html"))
        + glob.glob(os.path.join(ROOT, "guides", "*.html"))
        + glob.glob(os.path.join(ROOT, "categories", "*.html"))
    )
    pages = [p for p in pages if "/geo-pipeline/" not in p]
    print("source pages:", len(pages))

    backup = "/Users/mapingyuan/WorkBuddy/2026-12-24-13-43-47/eclean-site-v1.0"

    for p in pages:
        rel = relpath(p)
        raw = open(p, encoding="utf-8").read()
        clean_path = os.path.join(backup, rel)
        if os.path.exists(clean_path):
            clean = open(clean_path, encoding="utf-8").read()
        else:
            # New page added after v1.0: use its current English source before injection
            clean = raw
        # Keep the updated logo tagline consistent across regenerated translations
        clean = clean.replace("<small>SMART HOME SUPPLIES</small>", "<small>ONE STOP PURCHASE CENTER</small>")
        # Keep the public inquiry email consistent across regenerated translations
        clean = clean.replace("705545314@qq.com", "totti@chinahotelsupplier.com")
        clean = clean.replace("vmai20121@outlook.com", "totti@chinahotelsupplier.com")

        # English original: string-level injection only (body untouched)
        if 'rel="alternate" hreflang="en"' not in raw:
            inject_en_string(raw, p, rel)

        # Keep sister-site cross-links on English pages (idempotent)
        from sister_sites import inject as inject_sister
        from factory_gallery import inject as inject_factory
        from factory_map import inject as inject_map
        from inquiry_bridge import inject as inject_bridge
        from admin_entry import inject as inject_admin
        from pillar_links import inject as inject_pillar
        from specialty_links import inject as inject_specialty
        en_now = open(p, encoding="utf-8").read()
        en_out, _ = inject_sister(en_now, "en")
        en_out, _ = inject_factory(en_out, rel, "en")
        en_out, _ = inject_map(en_out, "en", rel)
        en_out, _ = inject_admin(en_out, "en", rel)
        en_out, _ = inject_pillar(en_out, rel)
        en_out, _ = inject_specialty(en_out, rel)
        if rel == "contact.html":
            en_out, _ = inject_bridge(en_out, "en")
        if en_out != en_now:
            open(p, "w", encoding="utf-8").write(en_out)

        # 8 translated mirrors (from clean 1.0 English source)
        for lang in TARGET:
            s = BeautifulSoup(clean, "lxml")
            fix_assets(s)
            translate_soup(s, lang, cache)
            sync_faq(s)
            inject_head(s, rel, lang, lang)
            inject_switcher(s, lang, rel)
            s_str, _ = inject_sister(str(s), lang)
            s = BeautifulSoup(s_str, "lxml")
            s_str, _ = inject_factory(str(s), rel, lang)
            s = BeautifulSoup(s_str, "lxml")
            s_str, _ = inject_map(str(s), lang, rel)
            s = BeautifulSoup(s_str, "lxml")
            s_str, _ = inject_admin(str(s), lang, rel)
            s = BeautifulSoup(s_str, "lxml")
            s_str, _ = inject_pillar(str(s), rel)
            s = BeautifulSoup(s_str, "lxml")
            s_str, _ = inject_specialty(str(s), rel)
            s = BeautifulSoup(s_str, "lxml")
            if rel == "contact.html":
                s_str, _ = inject_bridge(str(s), lang)
                s = BeautifulSoup(s_str, "lxml")
            if rel == "sourcing.html":
                from sourcing_gallery import inject as inject_gallery
                s_str, _ = inject_gallery(str(s), "/")
                s = BeautifulSoup(s_str, "lxml")
            out = os.path.join(ROOT, lang, rel)
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "w", encoding="utf-8").write(str(s))
    print("rendered:", len(pages), "x", len(TARGET), "=", len(pages) * len(TARGET), "translated pages")


if __name__ == "__main__":
    main()
