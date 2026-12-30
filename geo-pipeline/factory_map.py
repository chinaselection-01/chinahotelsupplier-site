#!/usr/bin/env python3
"""Idempotent injection of a Tencent Maps location block on contact.html.

Compliance: China-domestic map rendering uses Tencent Maps GL JS (GCJ-02).
Google Maps / Apple Maps / OSM overseas tiles are not used.
Key is an explicit placeholder: the site owner must apply for their own
Tencent Location Service key and replace it, then configure a Referer whitelist.

Anchor: <section class="section section--cream" id="faq">
"""
import json

# Approximate GCJ-02 centre of Longwan Industrial Zone, Shawan, Panyu, Guangzhou.
# Owner should replace with the exact gate/pin coordinate if available.
LAT = 22.905
LNG = 113.340
NAME = "E-Clean (Guangzhou) Smart Home Supplies Co., Ltd."
ADDRESS = "No. 32, Longwan Industrial Zone, Shawan Subdistrict, Panyu District, Guangzhou, Guangdong, China"
KEY_PLACEHOLDER = "Please apply for your own key at the Tencent Location Service Open Platform and replace this placeholder"
TMAP_URL = (
    "https://map.qq.com/?type=marker&isopeninfowin=1&markertype=1"
    "&pointx=%s&pointy=%s&name=E-Clean%%20Guangzhou%%20Production%%20Base" % (LNG, LAT)
)

HEADINGS = {
    "en": "Where to Find Us",
    "es": "Dónde Encontrarnos",
    "fr": "Où Nous Trouver",
    "de": "So Finden Sie Uns",
    "it": "Dove Trovarci",
    "pt": "Onde Nos Encontrar",
    "nl": "Waar U Ons Vindt",
    "ru": "Как Нас Найти",
    "ar": "أين تجدنا",
}

DESCS = {
    "en": "Our production base is in Longwan Industrial Zone, Shawan, Panyu, Guangzhou. Map pin shows the industrial-zone area; contact us for the exact gate and visit arrangement.",
    "es": "Nuestra base de producción está en la Zona Industrial Longwan, Shawan, Panyu, Guangzhou. El marcador muestra la zona industrial; contáctenos para la puerta exacta y la visita.",
    "fr": "Notre base de production se trouve dans la zone industrielle de Longwan, Shawan, Panyu, Guangzhou. Le repère indique la zone industrielle ; contactez-nous pour l'entrée exacte.",
    "de": "Unser Produktionsstandort befindet sich im Longwan Industriegebiet, Shawan, Panyu, Guangzhou. Der Marker zeigt das Industriegebiet; kontaktieren Sie uns für das genaue Tor.",
    "it": "La nostra base produttiva si trova nella Zona Industriale Longwan, Shawan, Panyu, Guangzhou. Il segnaposto indica la zona; contattaci per l'ingresso esatto.",
    "pt": "Nossa base de produção fica na Zona Industrial Longwan, Shawan, Panyu, Guangzhou. O marcador mostra a área industrial; entre em contato para o portão exato.",
    "nl": "Onze productiebasis ligt in Longwan Industrial Zone, Shawan, Panyu, Guangzhou. De markering toont het industriegebied; neem contact op voor de exacte poort.",
    "ru": "Наша производственная база находится в промышленной зоне Лунвань, Шавань, Паньюй, Гуанчжоу. Метка показывает район; свяжитесь с нами для точного въезда.",
    "ar": "تقع قاعدة الإنتاج لدينا في المنطقة الصناعية لونغوان، شاوان، بانيو، قوانغتشو. يوضح المؤشر المنطقة الصناعية؛ تواصل معنا للبوابة الدقيقة.",
}

OPEN_LINKS = {
    "en": "Open in Tencent Maps",
    "es": "Abrir en Tencent Maps",
    "fr": "Ouvrir dans Tencent Maps",
    "de": "In Tencent Maps öffnen",
    "it": "Apri in Tencent Maps",
    "pt": "Abrir no Tencent Maps",
    "nl": "Openen in Tencent Maps",
    "ru": "Открыть в Tencent Maps",
    "ar": "افتح في Tencent Maps",
}

KEY_HINT = {
    "en": "Open the location in Tencent Maps, or contact us for directions and visit arrangements.",
    "es": "Abra la ubicación en Tencent Maps o contáctenos para indicaciones y visitas.",
    "fr": "Ouvrez l'emplacement dans Tencent Maps ou contactez-nous pour l'itinéraire et les visites.",
    "de": "Öffnen Sie den Standort in Tencent Maps oder kontaktieren Sie uns für Anfahrt und Besuche.",
    "it": "Apri la posizione in Tencent Maps o contattaci per indicazioni e visite.",
    "pt": "Abra a localização no Tencent Maps ou entre em contato para direções e visitas.",
    "nl": "Open de locatie in Tencent Maps of neem contact op voor route en bezoek.",
    "ru": "Откройте расположение в Tencent Maps или свяжитесь с нами для маршрута и визита.",
    "ar": "افتح الموقع في Tencent Maps أو تواصل معنا للاتجاهات وترتيب الزيارة.",
}

ANCHOR = '<section class="section section--cream" id="faq">'
MARKER = 'id="factory-location"'


def block(lang="en"):
    title = HEADINGS.get(lang, HEADINGS["en"])
    desc = DESCS.get(lang, DESCS["en"])
    link = OPEN_LINKS.get(lang, OPEN_LINKS["en"])
    hint = KEY_HINT.get(lang, KEY_HINT["en"])
    return (
        '  <section class="section" id="factory-location">\n'
        '    <div class="container">\n'
        '      <div class="section-head"><div class="eyebrow">Factory Location</div><h2>%s</h2><p>%s</p></div>\n'
        '      <div class="factory-map-wrap">\n'
        '        <div id="factory-map-canvas" class="factory-map-canvas">\n'
        '          <div class="factory-map-fallback"><strong>%s</strong><p>%s</p><p>%s</p><p><a class="gold" href="%s" target="_blank" rel="noopener">%s →</a></p></div>\n'
        '        </div>\n'
        '      </div>\n'
        '    </div>\n'
        '  </section>\n\n'
        % (title, desc, NAME, ADDRESS, hint, TMAP_URL, link)
    )


PIN_SVG = (
    "<svg xmlns='http://www.w3.org/2000/svg' width='28' height='38' viewBox='0 0 28 38'>"
    "<path fill='%23c9a24b' d='M14 0C6.3 0 0 6.3 0 14c0 10 14 24 14 24s14-14 14-24C28 6.3 21.7 0 14 0z'/>"
    "<circle cx='14' cy='14' r='5' fill='%23fff'/></svg>"
)


def script_block(lang="en"):
    # Explicit placeholder key (non-default scenario): owner applies for own key.
    # Fallback text stays visible if key is not configured or SDK fails to load.
    js = (
        '(function(){'
        'var k="%s";'
        'if(k.indexOf("Please apply for your own key")===0||typeof TMap==="undefined")return;'
        'try{'
        'var m=new TMap.Map("factory-map-canvas",{zoom:14,center:new TMap.LatLng(%s,%s)});'
        'new TMap.MultiMarker({map:m,styles:{pin:new TMap.MarkerStyle({'
        'width:28,height:38,anchor:{x:14,y:38},'
        'src:"data:image/svg+xml;utf8,"+encodeURIComponent(%s)'
        '})},geometries:[{id:"f1",styleId:"pin",position:new TMap.LatLng(%s,%s)}]});'
        'var box=document.querySelector("#factory-map-canvas .factory-map-fallback");'
        'if(box)box.style.display="none";'
        '}catch(e){}})();'
        % (KEY_PLACEHOLDER, LAT, LNG, json.dumps(PIN_SVG), LAT, LNG)
    )
    return (
        '<script src="https://map.qq.com/api/gljs?v=1.exp&amp;key=%s"></script>\n'
        '<script>%s</script>\n' % (KEY_PLACEHOLDER, js)
    )


def inject(html_text, lang="en", rel=None):
    """Insert the location block + map script once on contact.html only."""
    if rel not in (None, "contact.html"):
        return html_text, 0
    if MARKER in html_text or ANCHOR not in html_text:
        return html_text, 0
    html_text = html_text.replace(ANCHOR, block(lang) + "  " + ANCHOR, 1)
    if "</body>" in html_text:
        html_text = html_text.replace("</body>", script_block(lang) + "</body>", 1)
    return html_text, 1
