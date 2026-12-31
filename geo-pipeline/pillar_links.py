#!/usr/bin/env python3
"""Idempotent internal links pointing to the Hotel Trash Cans pillar page.

Organic SEO signal: concentrate anchor text "hotel trash cans" from the
high-authority hub/category pages onto one B2B-intent pillar page.
"""
import re

MARKER = 'id="pillar-link"'

TARGETS = {
    "index.html",
    "catalogue.html",
    "sourcing.html",
    "guides/index.html",
    "guides/hotel-trash-can-supplier-china.html",
    "guides/wholesale-hotel-guestroom-waste-bin-manufacturer.html",
    "guides/how-to-choose-hotel-waste-bins-for-guestrooms.html",
    "guides/hotel-wastebasket-buying-guide-guest-rooms.html",
    "categories/guest-room-open-bins.html",
    "categories/swing-top-pedal-bins.html",
    "categories/slim-square-bins.html",
    "categories/lobby-receptacles.html",
    "categories/human-figure-bins.html",
    "categories/sorting-beverage-bins.html",
}

BLOCK = (
    '<section class="section" ' + MARKER + '>'
    '<div class="container">'
    '<div class="qa-box">'
    '<strong>Explore the full range:</strong> '
    'Compare published dimensions, materials and finishes across the complete '
    '<a class="gold" href="{prefix}hotel-trash-cans.html">hotel trash cans</a> '
    'buyer overview, organized by guestroom, lobby, corridor and public-area zone.'
    '</div></div></section>\n'
)


def inject(html_text, rel=""):
    if rel not in TARGETS or MARKER in html_text or "</main>" not in html_text:
        return html_text, 0
    prefix = "" if "/" not in rel else "../"
    return html_text.replace("</main>", BLOCK.format(prefix=prefix) + "</main>", 1), 1
