#!/usr/bin/env python3
"""Inject royalty-free Pexels category illustration galleries into sourcing.html.

For the 5 coordinated (partner-sourced) category groups, add 2 royalty-free
stock photos each so buyers can see what product families E-Clean coordinates.
All images are Pexels free-to-use licence (https://www.pexels.com/license/),
explicitly captioned as category illustrations, NOT E-Clean product photos,
with exact models/specs/quotes confirmed per inquiry.

The caption is deliberately kept in English and never passes through the i18n
translation cache or FAQ JSON-LD, so it cannot break FAQ consistency or redlines.
"""
import re

# Ordered by the 5 coordinated groups with .cat-chips (index 0 = own-manufactured core lines)
GALLERIES = [
    ("pexels-leather-desk-1.webp", "pexels-leather-desk-2.webp"),
    ("pexels-amenities-1.webp", "pexels-amenities-2.webp"),
    ("pexels-lobby-1.webp", "pexels-lobby-2.webp"),
    ("pexels-guestroom-1.webp", "pexels-guestroom-2.webp"),
    ("pexels-bathroom-1.webp", "pexels-bathroom-2.webp"),
]

NOTE = ("Category illustration only — royalty-free stock photo via Pexels "
        "(pexels.com/license), not an E-Clean product photograph. Coordinated "
        "supply families are quoted against your list; exact models, dimensions "
        "and prices are confirmed per inquiry.")


def gallery_block(imgs, prefix):
    figs = "".join(
        '<figure class="sourcing-photo"><img src="%sassets/img/%s" alt="Category illustration" loading="lazy"></figure>'
        % (prefix, fn) for fn in imgs
    )
    return ('<div class="sourcing-gallery">%s</div>\n'
            '<p class="gallery-note">%s</p>\n' % (figs, NOTE))


def inject(html_str, prefix=""):
    """Idempotent injection. prefix='' for root English page, '/' for translated mirrors."""
    if 'class="sourcing-gallery"' in html_str:
        return html_str, 0
    parts = re.split(r'(?=<div class="sourcing-group">)', html_str)
    idx = 0
    n = 0
    for i, part in enumerate(parts):
        if '<div class="cat-chips">' not in part:
            continue
        if idx == 0:  # own-manufactured core lines: uses own catalogue images elsewhere
            idx += 1
            continue
        gi = idx - 1
        if gi >= len(GALLERIES):
            idx += 1
            continue
        block = gallery_block(GALLERIES[gi], prefix)
        parts[i] = part.replace('<div class="cat-chips">', block + '<div class="cat-chips">', 1)
        n += 1
        idx += 1
    return "".join(parts), n
