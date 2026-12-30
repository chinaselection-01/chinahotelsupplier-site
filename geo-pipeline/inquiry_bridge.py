#!/usr/bin/env python3
"""Idempotent bridge from the static contact.html inquiry form to the cloud-hosted
inquiry submission page (portal/inquiry.html on the WorkBuddy Cloud Service domain).

The static site (chinahotelsupplier.com on GitHub Pages) cannot talk to the cloud
database directly (exact-Origin match). So on submit we forward the buyer's already
filled fields as query parameters to the cloud-domain inquiry page, where they are
pre-filled and submitted straight into the `inquiries` table.
"""
import re

MARKER = "id=\"inquiry-bridge\""
TARGET = "https://eclean-hotel-supplies.app.workbuddy.host/portal/inquiry.html?sharecode=PHCRAVIYOC"

# Button label replacements: remove "by email" wording across all 9 languages
BUTTONS = [
    ("Send Inquiry by Email →", "Send Inquiry →"),
    ("إرسال الاستفسار عن طريق البريد الإلكتروني →", "إرسال الاستفسار →"),
    ("Stuur een aanvraag per e-mail →", "Stuur een aanvraag →"),
    ("Envoyer une demande par e-mail →", "Envoyer une demande →"),
    ("Anfrage per E-Mail senden →", "Anfrage senden →"),
    ("Invia richiesta tramite e-mail →", "Invia richiesta →"),
    ("Enviar consulta por e-mail →", "Enviar consulta →"),
    ("Отправить запрос по электронной почте →", "Отправить запрос →"),
    ("Enviar consulta por correo electrónico →", "Enviar consulta →"),
]

OLD_NOTE = "Submitting opens your email client addressed to vmai20121@outlook.com. You can also message us directly on WhatsApp."
NEW_NOTE = "Submitting sends your requirements straight to our inquiry system. You can also message us directly on WhatsApp."

SCRIPT = (
    '<script' + MARKER + '>\n'
    '(function(){\n'
    '  var f=document.getElementById("inquiry-form");if(!f)return;\n'
    '  f.addEventListener("submit",function(e){\n'
    '    e.preventDefault();\n'
    '    var p=new URLSearchParams();\n'
    '    ["name","company","email","phone","series","quantity","destination","message"].forEach(function(k){\n'
    '      var el=f.elements.namedItem(k);if(el&&el.value)p.set(k,el.value);\n'
    '    });\n'
    '    window.location.href="' + TARGET + '"+(p.toString()?"&"+p.toString():"");\n'
    '  });\n'
    '})();\n'
    '</script>\n'
)


def inject(html_text, lang="en"):
    if MARKER in html_text or 'id="inquiry-form"' not in html_text:
        return html_text, 0
    for a, b in BUTTONS:
        html_text = html_text.replace(a, b)
    html_text = html_text.replace(OLD_NOTE, NEW_NOTE)
    if "</body>" in html_text:
        html_text = html_text.replace("</body>", SCRIPT + "</body>", 1)
    else:
        html_text += SCRIPT
    return html_text, 1
