#!/usr/bin/env python3
"""Idempotent internal links pointing to the Sensor & Specialty Hotel Bins page.

Concentrates anchor text "sensor and specialty hotel bins" from the pillar and
high-authority hub/category pages onto the made-to-order specialty page.
"""
import re

MARKER = 'id="specialty-link"'

TARGETS = {
    "index.html",
    "catalogue.html",
    "sourcing.html",
    "customization.html",
    "hotel-trash-cans.html",
    "guides/index.html",
    "guides/innovative-hotel-trash-bin-designs-2026.html",
    "guides/international-waste-bin-brands-design-benchmarks.html",
    "guides/hotel-sustainability-waste-separation-2026.html",
    "guides/zero-waste-hotel-waste-bin-procurement-2026.html",
    "categories/swing-top-pedal-bins.html",
    "categories/sorting-beverage-bins.html",
    "categories/lobby-receptacles.html",
}

BLOCK = (
    '<section class="section" ' + MARKER + '>'
    '<div class="container">'
    '<div class="qa-box">'
    '<strong>Need a special configuration?</strong> '
    'Beyond the published series, E-Clean develops and sources '
    '<a class="gold" href="{prefix}sensor-specialty-hotel-bins.html">sensor and specialty hotel bins</a> '
    '— touchless sensor bins, wall-mounted units, wipes dispensers, multi-compartment '
    'and outdoor bins, and anti-fingerprint finishes — made to your drawing or sample.'
    '</div></div></section>\n'
)


def inject(html_text, rel=""):
    if rel not in TARGETS or MARKER in html_text or "</main>" not in html_text:
        return html_text, 0
    prefix = "" if "/" not in rel else "../"
    return html_text.replace("</main>", BLOCK.format(prefix=prefix) + "</main>", 1), 1
