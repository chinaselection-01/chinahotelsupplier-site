#!/usr/bin/env python3
"""In-page inquiry submission for the static contact.html (all 9 languages).

The static site (chinahotelsupplier.com on GitHub Pages) cannot call the cloud
database directly (exact-Origin match) and must not redirect buyers off-domain.
So we submit via a CORS-enabled, keyless form relay straight to
totti@chinahotelsupplier.com, show an inline confirmation, and stay on the page.

A capture-phase submit listener also suppresses the legacy mailto: handler in
assets/js/main.js so no email client ever opens.
"""
import json
import re

MARKER = 'id="inquiry-direct"'
OLD_MARKER = 'id="inquiry-bridge"'
ENDPOINT = "https://formsubmit.co/ajax/totti@chinahotelsupplier.com"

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

OLD_NOTE = "Submitting opens your email client addressed to totti@chinahotelsupplier.com. You can also message us directly on WhatsApp."
NEW_NOTE = "Submitting sends your requirements straight to our team. You can also message us directly on WhatsApp."

OK_MSG = {
    "en": "Thank you! Your inquiry has been received. We will reply by email soon.",
    "ar": "شكرًا لك! تم استلام استفسارك. سنرد عليك عبر البريد الإلكتروني قريبًا.",
    "nl": "Bedankt! Uw aanvraag is ontvangen. Wij reageren spoedig per e-mail.",
    "fr": "Merci ! Votre demande a bien été reçue. Nous vous répondrons par e-mail sous peu.",
    "de": "Vielen Dank! Ihre Anfrage ist eingegangen. Wir melden uns in Kürze per E-Mail.",
    "it": "Grazie! La sua richiesta è stata ricevuta. Le risponderemo via e-mail a breve.",
    "pt": "Obrigado! Sua consulta foi recebida. Responderemos por e-mail em breve.",
    "ru": "Спасибо! Ваш запрос получен. Мы ответим по электронной почте в ближайшее время.",
    "es": "¡Gracias! Hemos recibido su consulta. Le responderemos por correo electrónico muy pronto.",
}
ERR_MSG = {
    "en": "Sorry, we could not send your inquiry. Please email totti@chinahotelsupplier.com or message us on WhatsApp.",
    "ar": "عذرًا، تعذر إرسال استفسارك. يرجى المراسلة على totti@chinahotelsupplier.com أو عبر واتساب.",
    "nl": "Sorry, uw aanvraag kon niet worden verzonden. Mail naar totti@chinahotelsupplier.com of stuur een WhatsApp-bericht.",
    "fr": "Désolé, votre demande n'a pas pu être envoyée. Écrivez à totti@chinahotelsupplier.com ou contactez-nous sur WhatsApp.",
    "de": "Entschuldigung, Ihre Anfrage konnte nicht gesendet werden. Bitte mailen Sie an totti@chinahotelsupplier.com oder schreiben Sie per WhatsApp.",
    "it": "Siamo spiacenti, non è stato possibile inviare la richiesta. Scriva a totti@chinahotelsupplier.com o ci contatti su WhatsApp.",
    "pt": "Desculpe, não foi possível enviar sua consulta. Envie um e-mail para totti@chinahotelsupplier.com ou fale pelo WhatsApp.",
    "ru": "Извините, не удалось отправить запрос. Напишите на totti@chinahotelsupplier.com или в WhatsApp.",
    "es": "Lo sentimos, no se pudo enviar su consulta. Escriba a totti@chinahotelsupplier.com o contáctenos por WhatsApp.",
}


def script(lang="en"):
    ok = json.dumps(OK_MSG.get(lang, OK_MSG["en"]), ensure_ascii=False)
    err = json.dumps(ERR_MSG.get(lang, ERR_MSG["en"]), ensure_ascii=False)
    return (
        '<script ' + MARKER + '>\n'
        '(function(){\n'
        '  var f=document.getElementById("inquiry-form");if(!f)return;\n'
        '  var okMsg=' + ok + ';\n'
        '  var errMsg=' + err + ';\n'
        '  var fb=document.createElement("div");\n'
        '  fb.id="inquiry-feedback";\n'
        '  fb.style.cssText="display:none;margin:14px 0 0;padding:11px 14px;border-radius:8px;font-size:.86rem;line-height:1.5";\n'
        '  f.appendChild(fb);\n'
        '  function show(t,isOk){\n'
        '    fb.style.display="block";\n'
        '    fb.style.background=isOk?"#dcfce7":"#fee2e2";\n'
        '    fb.style.color=isOk?"#15803d":"#b91c1c";\n'
        '    fb.textContent=t;\n'
        '  }\n'
        '  document.addEventListener("submit",function(e){\n'
        '    if(e.target!==f)return;\n'
        '    e.preventDefault();e.stopPropagation();\n'
        '    var btn=f.querySelector(\'button[type="submit"]\');if(btn)btn.disabled=true;\n'
        '    var d={_subject:"New Inquiry - E-Clean Hotel Supplies",_template:"table",_captcha:"false"};\n'
        '    ["name","company","email","phone","series","quantity","destination","message"].forEach(function(k){\n'
        '      var el=f.elements.namedItem(k);if(el&&el.value)d[k]=el.value;\n'
        '    });\n'
        '    fetch("' + ENDPOINT + '",{\n'
        '      method:"POST",\n'
        '      headers:{"Content-Type":"application/json","Accept":"application/json"},\n'
        '      body:JSON.stringify(d)\n'
        '    }).then(function(r){return r.json().then(function(j){return {ok:r.ok,j:j};});})\n'
        '      .then(function(x){\n'
        '        if(x.ok&&x.j&&String(x.j.success)==="true"){show(okMsg,true);f.reset();}\n'
        '        else{show(errMsg,false);}\n'
        '      }).catch(function(){show(errMsg,false);})\n'
        '      .then(function(){if(btn)btn.disabled=false;});\n'
        '  },true);\n'
        '})();\n'
        '</script>\n'
    )


OLD_SCRIPT_RE = re.compile(r'<script\s*' + OLD_MARKER + r'>.*?</script>\s*', re.S)
BAD_SCRIPT_RE = re.compile(r'<script' + MARKER + r'>')


def inject(html_text, lang="en"):
    if 'id="inquiry-form"' not in html_text:
        return html_text, 0
    # Remove legacy redirect bridge if present (English live pages)
    html_text = OLD_SCRIPT_RE.sub("", html_text)
    # Fix previously malformed '<scriptid="inquiry-direct">' tag
    html_text = BAD_SCRIPT_RE.sub('<script ' + MARKER + '>', html_text)
    if MARKER in html_text:
        return html_text, 0
    for a, b in BUTTONS:
        html_text = html_text.replace(a, b)
    html_text = html_text.replace(OLD_NOTE, NEW_NOTE)
    if "</body>" in html_text:
        html_text = html_text.replace("</body>", script(lang) + "</body>", 1)
    else:
        html_text += script(lang)
    return html_text, 1
