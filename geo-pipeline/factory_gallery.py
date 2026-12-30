#!/usr/bin/env python3
"""Idempotent injection of real E-Clean factory / warehouse photographs.

- Replaces the generic stock `factory-building.webp` on index.html and
  about.html (all languages) with real in-house workshop/warehouse shots.
- Adds a 4-photo real factory gallery to about.html before the CTA band,
  with a 9-language heading and short neutral caption.

No fabricated numbers, certifications, years, prices or superlatives.
"""

EYEBROWS = {
    "en": "Factory &amp; Warehouse",
    "es": "Fábrica y Almacén",
    "fr": "Usine &amp; Entrepôt",
    "de": "Werk &amp; Lager",
    "it": "Fabbrica e Magazzino",
    "pt": "Fábrica e Armazém",
    "nl": "Fabriek &amp; Magazijn",
    "ru": "Завод и Склад",
    "ar": "المصنع والمستودع",
}

HEADINGS = {
    "en": "Inside Our Workshop",
    "es": "Dentro de Nuestro Taller",
    "fr": "À l'Intérieur de Notre Atelier",
    "de": "Einblick in Unsere Werkstatt",
    "it": "Dentro la Nostra Officina",
    "pt": "Dentro da Nossa Oficina",
    "nl": "In Onze Werkplaats",
    "ru": "Внутри Нашего Цеха",
    "ar": "داخل ورشتنا",
}

SUBTITLES = {
    "en": "Production floor, panel cutting, packing and finished-goods storage at our own facility.",
    "es": "Planta de producción, corte de paneles, embalaje y almacenamiento de productos terminados en nuestras propias instalaciones.",
    "fr": "Atelier de production, découpe de panneaux, emballage et stockage des produits finis dans notre propre usine.",
    "de": "Produktionshalle, Plattenzuschnitt, Verpackung und Lagerung fertiger Waren in unserem eigenen Werk.",
    "it": "Reparto di produzione, taglio dei pannelli, imballaggio e stoccaggio dei prodotti finiti nel nostro stabilimento.",
    "pt": "Planta de produção, corte de painéis, embalagem e armazenamento de produtos acabados nas nossas próprias instalações.",
    "nl": "Productievloer, paneelsnijden, verpakking en opslag van eindproducten in onze eigen fabriek.",
    "ru": "Производственный цех, раскрой панелей, упаковка и хранение готовой продукции на нашем собственном предприятии.",
    "ar": "أرضية الإنتاج، قطع الألواح، التغليف، وتخزين المنتجات النهائية في منشأتنا الخاصة.",
}

CAPTIONS = {
    "en": ["Production floor & finished bins", "Panel cutting & processing", "Packing & carton storage", "Stainless steel bin bodies in storage"],
    "es": ["Planta de producción y cubos terminados", "Corte y procesamiento de paneles", "Embalaje y almacén de cartones", "Cuerpos de acero inoxidable en almacén"],
    "fr": ["Atelier et poubelles finies", "Découpe et façonnage des panneaux", "Emballage et stock de cartons", "Corps en acier inoxydable en stock"],
    "de": ["Produktionshalle und fertige Behälter", "Plattenzuschnitt und Bearbeitung", "Verpackung und Kartonlager", "Edelstahl-Behälterkörper im Lager"],
    "it": ["Reparto di produzione e contenitori finiti", "Taglio e lavorazione dei pannelli", "Imballaggio e magazzino cartoni", "Corpi in acciaio inox in magazzino"],
    "pt": ["Planta de produção e caixas acabadas", "Corte e processamento de painéis", "Embalagem e armazenamento de cartões", "Corpos em aço inoxidável em armazém"],
    "nl": ["Productievloer en afgewerkte bakken", "Paneelsnijden en bewerking", "Verpakking en kartonopslag", "Roestvrijstalen baklichamen in opslag"],
    "ru": ["Производственный цех и готовая продукция", "Раскрой и обработка панелей", "Упаковка и склад коробов", "Корпуса из нержавеющей стали на складе"],
    "ar": ["أرضية الإنتاج والحاويات النهائية", "قطع الألواح ومعالجتها", "التغليف ومستودع الكرتون", "أجسام الفولاذ المقاوم للصدأ في المستودع"],
}

PHOTOS = [
    "factory-floor-workshop.webp",
    "factory-panel-cutting.webp",
    "factory-warehouse-cartons.webp",
    "factory-steel-bodies.webp",
]

VIDEO_HEADINGS = {
    "en": "A Look Inside Production",
    "es": "Un Vistazo a la Producción",
    "fr": "Un Aperçu de la Production",
    "de": "Ein Blick in die Produktion",
    "it": "Uno Sguardo alla Produzione",
    "pt": "Um Olhar Sobre a Produção",
    "nl": "Een Kijkje in de Productie",
    "ru": "Взгляд на Производство",
    "ar": "نظرة على الإنتاج",
}

VIDEO_TEXT = {
    "en": "Woven storage baskets being checked and packed at our workshop.",
    "es": "Cestas de almacenamiento trenzadas revisadas y empaquetadas en nuestro taller.",
    "fr": "Paniers de rangement tressés contrôlés et emballés dans notre atelier.",
    "de": "Geflochtene Aufbewahrungskörbe werden in unserer Werkstatt geprüft und verpackt.",
    "it": "Cesti di stoccaggio intrecciati controllati e imballati nel nostro laboratorio.",
    "pt": "Cestos de armazenamento trançados verificados e embalados na nossa oficina.",
    "nl": "Gevlochten opbergmanden worden in onze werkplaats gecontroleerd en verpakt.",
    "ru": "Плетёные корзины для хранения проверяются и упаковываются в нашем цехе.",
    "ar": "سلال تخزين مضفورة تُفحص وتُغلف في ورشتنا.",
}

CTA = '<section class="cta-band">'


def _prefix(html_text):
    if 'src="/assets/img/factory-building.webp"' in html_text:
        return "/"
    return ""


def inject(html_text, rel="", lang="en"):
    """Return (html, change_count). Safe to call repeatedly."""
    n = 0
    pre = _prefix(html_text) or ("" if lang == "en" else "/")

    # 1. Replace the stock factory photo on index / about with a real in-house shot
    if rel in ("index.html", "about.html"):
        real = "factory-steel-bodies.webp" if rel == "index.html" else "factory-warehouse-cartons.webp"
        old = 'src="%sassets/img/factory-building.webp"' % pre
        new = 'src="%sassets/img/%s"' % (pre, real)
        if old in html_text:
            html_text = html_text.replace(old, new)
            n += 1

    # 2. Add the 4-photo real gallery to about.html
    if rel == "about.html" and 'class="factory-gallery"' not in html_text and CTA in html_text:
        eyebrow = EYEBROWS.get(lang, EYEBROWS["en"])
        heading = HEADINGS.get(lang, HEADINGS["en"])
        subtitle = SUBTITLES.get(lang, SUBTITLES["en"])
        caps = [c.replace("&", "&amp;") for c in CAPTIONS.get(lang, CAPTIONS["en"])]
        cards = "\n".join(
            '          <figure class="factory-photo"><img src="%sassets/img/%s" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure>'
            % (pre, photo, caps[i], caps[i])
            for i, photo in enumerate(PHOTOS)
        )
        block = (
            '  <section class="section section--cream">\n'
            '    <div class="container">\n'
            '      <div class="section-head"><div class="eyebrow">%s</div><h2>%s</h2><p>%s</p></div>\n'
            '      <div class="factory-gallery">\n'
            '%s\n'
            '      </div>\n'
            '    </div>\n'
            '  </section>\n\n'
            % (eyebrow, heading, subtitle, cards)
        )
        html_text = html_text.replace(CTA, block + CTA, 1)
        n += 1

    # 3. Add the workshop video block to about.html
    if rel == "about.html" and 'class="factory-video-wrap"' not in html_text and CTA in html_text:
        vh = VIDEO_HEADINGS.get(lang, VIDEO_HEADINGS["en"])
        vt = VIDEO_TEXT.get(lang, VIDEO_TEXT["en"])
        vblock = (
            '  <section class="section">\n'
            '    <div class="container">\n'
            '      <div class="section-head"><div class="eyebrow">%s</div><h2>%s</h2><p>%s</p></div>\n'
            '      <div class="factory-video-wrap">\n'
            '        <video controls preload="none" playsinline poster="%sassets/img/factory-video-poster.webp">'
            '<source src="%sassets/video/factory-woven-baskets.mp4" type="video/mp4"></video>\n'
            '      </div>\n'
            '    </div>\n'
            '  </section>\n\n'
            % (EYEBROWS.get(lang, EYEBROWS["en"]), vh, vt, pre, pre)
        )
        html_text = html_text.replace(CTA, vblock + CTA, 1)
        n += 1

    return html_text, n
