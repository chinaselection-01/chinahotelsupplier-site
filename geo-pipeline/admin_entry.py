#!/usr/bin/env python3
"""Discreet staff/management portal link in the site footer (all 9 languages).

Buyers never need this; it is a low-profile entry for the site owner to reach
the cloud-backed admin portal (inquiry stats + product management). nofollow so
search engines do not treat it as a public navigation link.
"""
import re

MARKER = 'id="admin-entry"'
PORTAL = "https://eclean-hotel-supplies.app.workbuddy.host/portal/index.html?sharecode=PHCRAVIYOC"
LINK = (
    '<a ' + MARKER + ' href="' + PORTAL + '" target="_blank" rel="nofollow noopener" '
    'title="Management Portal" style="opacity:.55;font-size:.72rem;margin-left:14px">Admin</a>'
)
BAD_LINK = '<a' + MARKER + ' href="' + PORTAL + '"'
ANCHOR = '<div class="footer-bottom">'


def inject(html_text, lang="en", rel=""):
    if ANCHOR not in html_text:
        return html_text, 0
    # Fix previously malformed '<aid="admin-entry"' tag
    if BAD_LINK in html_text:
        html_text = html_text.replace(BAD_LINK, '<a ' + MARKER + ' href="' + PORTAL + '"')
        return html_text, 1
    if MARKER in html_text:
        return html_text, 0
    # Append the discreet link inside the footer-bottom line, right before its closing </div>
    idx = html_text.find(ANCHOR)
    end = html_text.find("</div>", idx)
    if end == -1:
        return html_text, 0
    html_text = html_text[:end] + LINK + html_text[end:]
    return html_text, 1
