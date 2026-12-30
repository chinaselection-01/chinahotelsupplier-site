#!/usr/bin/env python3
"""Idempotent injection of cross-links to our sister sites in the footer.

Dofollow on purpose: these are our own brand sites, intended to pass link equity.
Anchor before <div class="footer-bottom">.
"""

SISTER_SITES = [
    ("https://stwadd.com/", "STWADD — Insulated Water Bottles &amp; Tumblers"),
    ("https://ssmug.com/", "SSMug — Stainless Steel Drinkware"),
    ("https://ezogear.com/", "EZO Gear — Gaming Desks &amp; Chairs"),
    ("https://petmanufacturer.com/", "Pet Manufacturer — Dog Cages, Cat Trees &amp; Carriers"),
]

HEADINGS = {
    "en": "Friendly Links",
    "es": "Enlaces Amigos",
    "fr": "Liens Amicaux",
    "de": "Freundschaftslinks",
    "it": "Link Amichevoli",
    "pt": "Links Amigos",
    "nl": "Vriendschappelijke Links",
    "ru": "Дружественные ссылки",
    "ar": "روابط صديقة",
}

ANCHOR = '<div class="footer-bottom">'


def block(lang="en"):
    title = HEADINGS.get(lang, HEADINGS["en"])
    links = "\n".join(
        '        <a href="%s" target="_blank" rel="noopener">%s</a>' % (u, t)
        for u, t in SISTER_SITES
    )
    return (
        '    <div class="sister-sites">\n'
        '      <h4>%s</h4>\n'
        '      <div class="sister-sites__links">\n'
        '%s\n'
        '      </div>\n'
        '    </div>\n' % (title, links)
    )


def inject(html_text, lang="en"):
    """Insert the sister-sites block once, right before .footer-bottom."""
    if 'class="sister-sites"' in html_text or ANCHOR not in html_text:
        return html_text, 0
    return html_text.replace(ANCHOR, block(lang) + "    " + ANCHOR, 1), 1
