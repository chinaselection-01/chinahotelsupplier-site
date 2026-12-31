#!/usr/bin/env python3
"""Split catalogue.html's own-manufactured sections into standalone category pages.

Spec blocks (dimensions, materials, colours) are extracted verbatim from
catalogue.html so no number is ever retyped. Each page gets its own title,
canonical, OG, BreadcrumbList + CollectionPage + FAQPage JSON-LD, related
buyer guides, original manual page links and a FAQ whose visible text matches
its structured data word-for-word.
"""
import html
import json
import os
import re

ROOT = "/Users/mapingyuan/WorkBuddy/2026-12-24-13-43-47/eclean-site"
BASE = "https://chinahotelsupplier.com"
DATE = "2026-12-28"

SRC = open(os.path.join(ROOT, "catalogue.html"), encoding="utf-8").read()


def balanced_blocks(text, open_tag_pat, tag_name="div"):
    """Return list of balanced HTML snippets starting at each open_tag_pat match."""
    out = []
    for m in re.finditer(open_tag_pat, text):
        start = m.start()
        depth = 0
        pos = start
        op = re.compile(r"<%s\b" % tag_name)
        cl = re.compile(r"</%s>" % tag_name)
        while pos < len(text):
            mo = op.search(text, pos)
            mc = cl.search(text, pos)
            if not mc:
                break
            if mo and mo.start() < mc.start():
                depth += 1
                pos = mo.end()
            else:
                depth -= 1
                pos = mc.end()
                if depth == 0:
                    out.append(text[start:pos])
                    break
    return out


def section_content(section_id):
    m = re.search(r'<section[^>]*id="%s"[^>]*>(.*?)</section>' % section_id, SRC, re.S)
    assert m, "section not found: %s" % section_id
    body = m.group(1)
    # drop the section-head; keep cat-blocks and any direct content
    return body


def cat_blocks(section_id):
    body = section_content(section_id)
    blocks = balanced_blocks(body, r'<div class="cat-block">')
    if blocks:
        return blocks
    # sections without cat-block wrappers: take container content after section-head
    heads = balanced_blocks(body, r'<div class="section-head">')
    assert heads, "no section-head in %s" % section_id
    after = body[body.index(heads[0]) + len(heads[0]):]
    # strip the closing </div> of container and </section>
    inner = re.sub(r'\s*</div>\s*</section>\s*$', '', after)
    return ['<div class="cat-block">\n' + inner.strip() + '\n</div>']


# Category definitions: all specs come from the manual via catalogue.html
CATS = [
    dict(
        slug="guest-room-open-bins",
        series="Series 01 – 03 · Manual pp. 03–05",
        title="Guest Room &amp; Open-Top Hotel Bins | Round, Stainless &amp; Ribbed | E-Clean",
        desc="Guest room round coated bins Ø225 × H265 mm, 201 stainless steel open-top bins from 8L to 22L, and ribbed vertical-stripe round bins. Millimetre-level specifications from the E-Clean product manual; custom logo and finishes on request.",
        keywords="guest room bin, hotel round waste bin, stainless steel open top bin 22L, ribbed hotel bin, coated guestroom can, E-Clean",
        lead="Three open-top round series for hotel guestrooms, bathrooms and public interiors. All dimensions are in millimetres and drawn from the E-Clean product manual. Customizable — logo and specifications on request.",
        blocks=cat_blocks("guest-room-bins"),
        subseries=["Guest Room Cans — Coated-finish Round Bins", "Stainless Steel Round Bins — Open-top Metal Bins", "Ribbed Bins — Vertical-stripe Round Series"],
        guides=[
            ("wholesale-hotel-guestroom-waste-bin-manufacturer.html", "Guestroom Waste Bins", "Open-top and coated round series for hotel rooms, with full published dimensions."),
            ("hotel-trash-can-supplier-china.html", "Hotel Trash Can Supplier", "How E-Clean's published bin series map to hotel procurement requirements."),
        ],
        manual=[3, 4, 5],
        faqs=[
            ("What sizes are available in E-Clean's open-top stainless steel round bins?",
             "Five capacities are published: 8L Ø200 × H250 mm, 10L Ø225 × H265 mm, 15L Ø243 × H330 mm, 18L Ø243 × H400 mm and 22L Ø243 × H500 mm. All use 201 stainless steel with a bottom rubber ring."),
            ("What is the specification of the coated guest room round bin?",
             "The Guest Room Can is Ø225 × H265 mm with an inner plastic bucket, an outer coated finish and a silent bottom strip. It is offered in eight colours: Black, White, Grey, Gold, Orange, Blue, Brushed Steel and Wood Grain."),
            ("What colours and capacities does the ribbed round series have?",
             "The ribbed vertical-stripe series has two published models: Round 10L Ø225 × H255 mm and Round 15L Ø245 × H300 mm. Six standard colours: Orange, Off-white, Green, Charcoal, Galaxy Grey and Mint Green."),
            ("Can E-Clean customize the logo or finish on these guest room bins?",
             "Yes. Logo and specifications are customizable on request. Send your logo artwork, target finish and quantity with your enquiry so E-Clean can confirm the customization scope."),
        ],
    ),
    dict(
        slug="swing-top-pedal-bins",
        series="Series 04 · Manual p. 06",
        title="Hotel Swing-Top &amp; Pedal Bins | Stainless Steel Covered Series | E-Clean",
        desc="Covered stainless steel hotel bins with swing lids and hands-free pedal options: swing-top 7L/10L/15L and pedal 5L/12L. Published dimensions where printed in the manual; custom logo and specifications on request.",
        keywords="hotel swing top bin, stainless steel swing lid bin, hotel pedal bin, hands free hotel waste bin, covered hotel bin, E-Clean",
        lead="Covered stainless steel series with swing lids and hands-free pedal options for hotel guestrooms and washrooms. Where the manual does not print a dimension, it is stated plainly rather than estimated.",
        blocks=cat_blocks("covered-bins"),
        subseries=["Swing-top 7L / 10L / 15L Series", "Pedal 5L / 12L Series"],
        guides=[
            ("hotel-swing-top-bin-stainless-steel-supplier.html", "Swing-Top Bin Supplier", "Published swing-top and pedal variants, finishes and enquiry guidance."),
            ("wholesale-hotel-guestroom-waste-bin-manufacturer.html", "Guestroom Waste Bins", "Compare covered series with the open-top and coated round ranges."),
        ],
        manual=[6],
        faqs=[
            ("Which swing-top capacities does E-Clean publish?",
             "The swing-top series includes 7L Black Ø200 × H250 mm, 7L Silver Ø200 × H250 mm, 10L Gold Ø200 × H310 mm, plus 10L Silver / Black and 15L Silver / Gold variants. Dimensions are not printed in the manual for the last two variants."),
            ("Does E-Clean supply pedal bins for hotels?",
             "Yes. The pedal series is offered in 5L and 12L in both Stainless and Black finishes. Dimensions are not printed in the manual for these pedal models; E-Clean provides them on enquiry."),
            ("Are these covered bins made of stainless steel?",
             "Yes. The swing-top and pedal series listed in the manual are stainless steel covered bins."),
            ("Can a hotel logo be added to swing-top or pedal bins?",
             "Logo and specifications are customizable on request. Send your logo artwork and the variants you need so E-Clean can confirm the customization scope."),
        ],
    ),
    dict(
        slug="slim-square-bins",
        series="Series 05 – 06 · Manual pp. 07–08",
        title="Hotel Slim &amp; Square Bins | Narrow Rectangular Series | E-Clean",
        desc="Slim rectangular bins 270 × 135 × 280 mm in eight finishes and square bins 265 × 180 × 300 mm in seven finishes. Guestroom and bathroom space-saving waste solutions from the E-Clean product manual.",
        keywords="hotel slim bin, narrow rectangular hotel bin, square hotel waste bin, hotel bathroom bin, guestroom rectangular bin, E-Clean",
        lead="Space-saving rectangular and square series for hotel guestrooms, vanity areas and bathrooms. Every dimension and finish below comes from the E-Clean product manual.",
        blocks=cat_blocks("slim-square-bins"),
        subseries=["Slim Bins — Narrow Rectangular Series", "Square Bins — Square Rectangular Series"],
        guides=[
            ("wholesale-hotel-guestroom-waste-bin-manufacturer.html", "Guestroom Waste Bins", "How slim and square bins fit alongside the round guestroom ranges."),
            ("oem-odm-hotel-guestroom-accessories-china.html", "OEM / ODM Guestroom Accessories", "Custom logo and specification options across E-Clean's own-manufactured lines."),
        ],
        manual=[7, 8],
        faqs=[
            ("What is the size of the E-Clean slim rectangular bin?",
             "The Slim Bin is 270 × 135 × 280 mm and is offered in eight finishes: Black, Green, Orange, White, Silver Grey, Brushed Steel, Brushed Gold and Wood Grain."),
            ("What is the size of the square bin series?",
             "The Square Bin is 265 × 180 × 300 mm. The manual lists Blue, Red, Black Matte, Orange, Green Glossy and Wood Grain among its finishes."),
            ("Are slim and square bins suitable for hotel bathrooms?",
             "Their narrow rectangular and square footprints are designed for guestroom and vanity placement where round bins take too much floor space. Confirm the exact finish and placement with E-Clean on enquiry."),
            ("Can these rectangular bins be customized with a hotel logo?",
             "Yes. Logo and specifications are customizable on request across E-Clean's own-manufactured bin series."),
        ],
    ),
    dict(
        slug="lobby-receptacles",
        series="Series 07 · Manual p. 09",
        title="Hotel Lobby Receptacles &amp; Environment Bins | Stainless Steel | E-Clean",
        desc="Round receptacle bins Ø250 × H610 mm in black coated, 201 stainless steel and titanium gold; rectangular round-opening 410 stainless steel bins 300 × 250 × 690 mm; and environment bins SX-33S, SX-34S and Small Round Bin.",
        keywords="hotel lobby receptacle, stainless steel hotel ash bin, lobby waste bin China, hotel public area bin, titanium gold receptacle, E-Clean",
        lead="Round, rectangular and environment receptacles for hotel lobbies and public areas. Published dimensions and finishes from the E-Clean product manual; custom logo and specifications on request.",
        blocks=cat_blocks("lobby-bins"),
        subseries=["Round Receptacle Bins", "Rectangular Round-Opening Bins", "Round Environment Bins"],
        guides=[
            ("stainless-steel-hotel-lobby-receptacle-bin.html", "Lobby Receptacle Supplier", "Detailed specifications and finishes for the lobby and public area ranges."),
            ("hotel-trash-can-supplier-china.html", "Hotel Trash Can Supplier", "Full E-Clean bin portfolio and how to build a consolidated order."),
        ],
        manual=[9],
        faqs=[
            ("What is the size of the round lobby receptacle series?",
             "All seven variants of the Round Receptacle Bin are Ø250 × H610 mm, covering Black (Rimless, Rubber Ring, standard), 201 stainless steel (Rimless, Rubber Ring, standard) and Titanium Gold. Each has a galvanized inner bucket."),
            ("What are the dimensions of the rectangular round-opening lobby bin?",
             "The Rectangular Round-Opening Bin is 300 × 250 × 690 mm, made from 410 stainless steel with a galvanized inner bucket, in Grey, Coffee Brown, Black Gold, Brushed Steel and Black."),
            ("What environment bin models does E-Clean list?",
             "Three public-area models: SX-33S Ø300 × H680 mm, SX-34S Ø250 × H680 mm and Small Round Bin Ø250 × H670 mm."),
            ("Can the lobby receptacles carry a custom hotel logo?",
             "Yes. Logo and specifications are customizable on request. Send your artwork and preferred finish with your enquiry."),
        ],
    ),
    dict(
        slug="human-figure-bins",
        series="Series 08 · Manual p. 10",
        title="Hotel Human-Figure &amp; Slant-Opening Bins | Stainless Steel | E-Clean",
        desc="Premium commercial human-figure bins with ashtray top and TRASH sign, slant-opening electroplated stainless steel bins 280 × 280 × 750 mm, and flip-top stainless steel bins in multiple sizes.",
        keywords="human figure hotel bin, slant opening hotel waste bin, stainless steel commercial bin, flip top hotel bin, hotel ashtray bin, E-Clean",
        lead="Premium commercial, slant-opening and flip-top waste series for high-traffic hotel areas. Specifications below follow the E-Clean product manual exactly.",
        blocks=cat_blocks("human-figure-bins"),
        subseries=["Premium Commercial Human-Figure Bins", "Slant-Opening Electroplated Bins", "Flip-top Stainless Steel Bins"],
        guides=[
            ("stainless-steel-hotel-lobby-receptacle-bin.html", "Lobby Receptacle Supplier", "Public-area and commercial stainless steel bin options."),
            ("hotel-trash-can-supplier-china.html", "Hotel Trash Can Supplier", "Full E-Clean bin portfolio and enquiry process."),
        ],
        manual=[10],
        faqs=[
            ("What finishes are available in the premium commercial human-figure bin?",
             "Silver White, Rose Gold and Dark Grey, with an ashtray top and TRASH sign. It is commercial stainless steel; dimensions are not printed in the manual for this sub-series."),
            ("What is the size of the slant-opening human-figure bin?",
             "The slant-opening series is 280 × 280 × 750 mm in electroplated stainless steel, with Rose Gold / Black Gold, Stainless / Rose Gold and Black / Rose Gold combinations."),
            ("Does E-Clean offer flip-top stainless steel bins?",
             "Yes. The manual lists a flip-top stainless steel series in multiple sizes; exact dimensions are provided on enquiry."),
            ("Can these commercial bins be branded with a hotel logo?",
             "Logo and specifications are customizable on request. Confirm the sub-series and artwork with E-Clean."),
        ],
    ),
    dict(
        slug="sorting-beverage-bins",
        series="Series 09 · Manual p. 11",
        title="Hotel Sorting &amp; Beverage Bins | Dual-Compartment &amp; 55L Colour Series | E-Clean",
        desc="Dual-compartment recycling bins in oval, square and round forms with Recyclable / Non-recyclable markings, plus colour-series beverage bins in 55L dark green, 35L white and 25L orange and accent colour bins.",
        keywords="hotel dual compartment recycling bin, hotel beverage bin 55L, hotel sorting bin, colour coded waste bin hotel, recycling station China, E-Clean",
        lead="Dual-compartment recycling and colour-coded beverage waste series for hotel public areas, restaurants and back-of-house. Published sizes and markings from the E-Clean product manual.",
        blocks=cat_blocks("sorting-bins"),
        subseries=["Dual-Compartment Sorting Bins", "Beverage Bins (Color Series)", "Accent Color Bins"],
        guides=[
            ("hotel-dual-compartment-recycling-bin-manufacturer.html", "Dual-Compartment Recycling Bins", "Oval, square and round sorting models and compartment inserts."),
            ("hotel-beverage-bin-55l-supplier.html", "Beverage Bins 55L / 35L / 25L", "Colour-series beverage bins, sizes and inner liner options."),
        ],
        manual=[11],
        faqs=[
            ("What dual-compartment sorting bins does E-Clean supply?",
             "Three forms: Oval Dual-Compartment (Orange / Dark Green, Recyclable / Non-recyclable markings), Square Dual-Compartment (Black / Grey, two-compartment insert) and Round Dual-Compartment (Black body / Grey inner, two-compartment insert). Dimensions are not printed in the manual for these models."),
            ("What are the sizes of the colour-series beverage bins?",
             "Large 55L Dark Green 380 × 910 mm with plastic inner liner, Medium 35L White 300 × 810 mm with plastic inner liner, and Small 25L Orange 250 × 750 mm with galvanized inner liner."),
            ("What are accent colour bins?",
             "Two contrast-rim models: Grey Square Bin with Yellow Trim and Blue Round Bin with Brown Trim. Dimensions are not printed in the manual for these models."),
            ("Can sorting labels or hotel logos be customized?",
             "Logo and specifications are customizable on request. Send your marking or artwork requirements with your enquiry."),
        ],
    ),
    dict(
        slug="resin-accessories",
        series="Series 10 · Manual p. 12",
        title="Hotel Resin Guestroom Accessories | Travertine &amp; Black-Trim | E-Clean",
        desc="Travertine-look off-white porous resin trays, holders, tissue boxes and organizers, plus the black resin with gold trim Black Trim Collection including drawer box, tissue boxes, tray and soap dispenser.",
        keywords="hotel resin guestroom accessories, travertine resin tissue box, black resin gold trim tray, resin hotel organizer, hotel amenity tray, E-Clean",
        lead="Coordinated resin guestroom accessories in two collections: off-white porous Travertine-look and black resin with gold trim. Custom logo and specifications on request.",
        blocks=[cat_blocks("guestroom-accessories")[0]],
        subseries=["Travertine Collection", "Black Trim Collection"],
        guides=[
            ("hotel-resin-tissue-box-supplier.html", "Resin Tissue Box Supplier", "Travertine and Black Trim tissue box and accessory options."),
            ("oem-odm-hotel-guestroom-accessories-china.html", "OEM / ODM Guestroom Accessories", "Custom logo options across resin, acrylic and leather lines."),
        ],
        manual=[12],
        faqs=[
            ("What pieces are in the Travertine Collection?",
             "Off-white porous resin pieces: Square Tray, Double Cup Tray, Square Holder, Rounded Tray, Rectangular Tray, Square Tissue Box, Long Tissue Box and Long Organizer."),
            ("What pieces are in the Black Trim Collection?",
             "Black resin with gold trim: Drawer Box, Round Tissue Box, Long Tray, Soap Dispenser and Long Tissue Box."),
            ("What is the Travertine Collection made from?",
             "Off-white porous resin. The Black Trim Collection uses black resin with gold trim."),
            ("Can E-Clean add a hotel logo to resin accessories?",
             "Yes. Logo and specifications are customizable on request; dimensions for individual pieces are provided on enquiry."),
        ],
    ),
    dict(
        slug="acrylic-organizers",
        series="Series 11 · Manual p. 13",
        title="Hotel Acrylic Guestroom Organizers | Matte Black &amp; Custom Logo | E-Clean",
        desc="Matte black acrylic desk and vanity organizers with published millimetre dimensions: back-panel holder, double compartment organizer, tissue box, rectangular tray, double cup drawer box and acrylic stand. Four colourways.",
        keywords="hotel acrylic organizer, matte black acrylic guestroom tray, custom logo hotel acrylic set, acrylic tissue box hotel, hotel desk organizer, E-Clean",
        lead="Coordinated desk and vanity organizers in matte black acrylic with four colourways: Black &amp; Gold, Teal Blue, Wood Grain and Red. Every dimension is from the E-Clean product manual.",
        blocks=[cat_blocks("guestroom-accessories")[1]],
        subseries=["Back-panel Holder", "Double Compartment Organizer", "Tissue Box", "Rectangular Tray", "Double Cup Drawer Box", "Acrylic Stand"],
        guides=[
            ("custom-logo-hotel-acrylic-guestroom-organizer.html", "Custom Logo Acrylic Organizers", "Published dimensions, colourways and logo customization guidance."),
            ("oem-odm-hotel-guestroom-accessories-china.html", "OEM / ODM Guestroom Accessories", "Custom logo options across the full guestroom accessory range."),
        ],
        manual=[13],
        faqs=[
            ("What sizes are published for E-Clean's acrylic organizers?",
             "Back-panel Holder 80 × 30 × 160 mm; Double Compartment Organizer 155 × 90 × 100 mm; Tissue Box 240 × 125 × 70 mm; Rectangular Tray 400 × 300 × 30 mm; Double Cup Drawer Box 300 × 90 × 180 mm; Acrylic Stand 17 × 6 × 13.9 cm."),
            ("What colourways are offered for the acrylic series?",
             "Four colourways: Black & Gold, Teal Blue, Wood Grain and Red."),
            ("Can the acrylic organizers carry a custom hotel logo?",
             "Yes. The acrylic series supports custom hotel logos; send your artwork and placement requirements with your enquiry."),
            ("Are these acrylic organizers suitable for guestroom desks and vanity tops?",
             "The series comprises coordinated desk and vanity organizers including trays, holders, a tissue box and a drawer box, intended for guestroom use."),
        ],
    ),
    dict(
        slug="leather-accessories",
        series="Series 12 – 13 · Manual pp. 14–15",
        title="Hotel PU Leather Tissue Boxes &amp; Organizers | Eight Finishes | E-Clean",
        desc="PU leather single tissue boxes in eight finishes with published dimensions, plus matching full sets, multi-compartment organizers and a hand-woven PU leather storage basket 40 × 25 × 21 cm. Custom logo on request.",
        keywords="hotel PU leather tissue box, leather guestroom organizer, woven leather storage basket hotel, custom logo leather tissue box, hotel leather accessories, E-Clean",
        lead="PU leather tissue boxes, matching sets, multi-compartment organizers and a hand-woven basket. Colourfast, moisture-resistant and scratch-resistant with soft rounded edge binding; custom logo on request.",
        blocks=cat_blocks("guestroom-accessories")[2:4],
        subseries=["PU Leather Single Tissue Boxes", "Leather Organizers &amp; Woven Basket"],
        guides=[
            ("hotel-pu-leather-tissue-box-wholesale.html", "PU Leather Tissue Box Wholesale", "All eight finishes with published dimensions and customization notes."),
            ("oem-odm-hotel-guestroom-accessories-china.html", "OEM / ODM Guestroom Accessories", "Custom logo and specification options across the guestroom lines."),
        ],
        manual=[14, 15],
        faqs=[
            ("How many finishes are offered for the PU leather tissue box?",
             "Eight: Cream Smooth 21 × 13 × 9.4 cm, Cream Stripe 21.2 × 13.2 × 9.4 cm, Grey Marble 21.2 × 13.2 × 9.4 cm, Black Cross Grain 21 × 13 × 9 cm, Sage Green 21.2 × 13.2 × 9.4 cm, Dark Green Stripe 21.2 × 13.2 × 9.4 cm, Orange Smooth 21 × 13.2 × 9.4 cm and Orange Stripe 21.2 × 13.2 × 9.4 cm."),
            ("What leather organizer sets does E-Clean supply?",
             "Matching Full Sets (Cream & Walnut Set / Grey Set), a Dark Grey Organizer 26 × 17 × 13 cm, Black 2-compartment 29 × 13 × 10 cm, Black Drawer Organizer 25 × 13.5 × 11 cm, Cream Organizer 25 × 13.6 × 10.2 cm, Orange Organizer 29.6 × 13.6 × 10.2 cm and Cement Grey Organizer 25 × 13.6 × 10.2 cm."),
            ("What is the size of the woven storage basket?",
             "The hand-woven PU leather tote basket is 40 × 25 × 21 cm."),
            ("What are the material properties and logo options?",
             "The PU leather is described as colourfast, moisture resistant, scratch-resistant and durable with soft rounded edge binding. Custom logo is available on request."),
        ],
    ),
]


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;")


def header():
    return """<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="../index.html"><span class="brand-mark">E</span><span>E-CLEAN<small>ONE STOP PURCHASE CENTER</small></span></a>
    <button class="menu-toggle" aria-label="Menu">☰</button>
    <nav class="nav">
      <a href="../index.html">Home</a>
      <a href="../catalogue.html" class="active">Products</a>
      <a href="../sourcing.html">One-Stop Sourcing</a>
      <a href="../guides/index.html">Buyer's Guides</a>
      <a href="../customization.html">Customization</a>
      <a href="../about.html">About</a>
      <a href="../contact.html">Contact</a>
      <a class="btn btn--gold btn--sm nav-cta" href="https://wa.me/8618666023051" target="_blank" rel="noopener">WhatsApp Us</a>
    </nav>
  </div>
</header>"""


def footer():
    return """<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <div class="brand"><span class="brand-mark">E</span><span>E-CLEAN<small>ONE STOP PURCHASE CENTER</small></span></div>
        <p>E-Clean (Guangzhou) Smart Home Supplies Co., Ltd. — one-stop hotel supplies supplier with own production of bins and guestroom accessories in resin, acrylic and PU leather.</p>
      </div>
      <div><h4>Explore</h4><ul><li><a href="../index.html">Home</a></li><li><a href="../catalogue.html">Product Catalogue</a></li>
          <li><a href="../sourcing.html">One-Stop Sourcing</a></li><li><a href="../guides/index.html">Buyer's Guides</a></li><li><a href="../customization.html">Customization</a></li><li><a href="../about.html">About Us</a></li><li><a href="../contact.html">Contact</a></li></ul></div>
      <div><h4>Categories</h4><ul><li><a href="guest-room-open-bins.html">Guest Room &amp; Open-Top Bins</a></li><li><a href="swing-top-pedal-bins.html">Swing-Top &amp; Pedal Bins</a></li><li><a href="slim-square-bins.html">Slim &amp; Square Bins</a></li><li><a href="lobby-receptacles.html">Lobby Receptacles</a></li><li><a href="human-figure-bins.html">Human-Figure Bins</a></li><li><a href="sorting-beverage-bins.html">Sorting &amp; Beverage</a></li><li><a href="resin-accessories.html">Resin Accessories</a></li><li><a href="acrylic-organizers.html">Acrylic Organizers</a></li><li><a href="leather-accessories.html">PU Leather Accessories</a></li></ul></div>
      <div><h4>Contact</h4><ul><li>Phone / WhatsApp: <a href="https://wa.me/8618666023051">+86 186 6602 3051</a></li><li>Email: <a href="mailto:totti@chinahotelsupplier.com">totti@chinahotelsupplier.com</a></li><li>No. 32, Longwan Industrial Zone, Shawan Subdistrict, Panyu District, Guangzhou, China</li></ul></div>
    </div>
    <div class="footer-bottom"><span>© 2026 E-Clean (Guangzhou) Smart Home Supplies Co., Ltd. All rights reserved.</span><span>Guangzhou · Qingyuan · Shaxi, Panyu</span></div>
  </div>
</footer>
<script src="../assets/js/main.js"></script>"""


def jsonld_blocks(c):
    url = BASE + "/categories/" + c["slug"] + ".html"
    crumb = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Product Catalogue", "item": BASE + "/catalogue.html"},
            {"@type": "ListItem", "position": 3, "name": html.unescape(c["h1"]), "item": url},
        ],
    }
    collection = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": html.unescape(c["h1"]),
        "description": html.unescape(c["desc"]),
        "url": url,
        "isPartOf": {"@type": "WebSite", "name": "E-Clean", "url": BASE + "/"},
        "about": {"@type": "Thing", "name": html.unescape(c["keywords"].split(",")[0].strip())},
        "mainEntity": {
            "@type": "ItemList",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": html.unescape(t)}
                for i, t in enumerate(c["subseries"])
            ],
        },
    }
    faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in c["faqs"]
        ],
    }
    return "\n".join(
        '<script type="application/ld+json">\n%s\n</script>' % json.dumps(d, ensure_ascii=False, indent=2)
        for d in (crumb, collection, faq)
    )


def render(c):
    url = BASE + "/categories/" + c["slug"] + ".html"
    blocks_html = "\n".join(
        b.replace('<div class="cat-block">', '<div class="cat-block" id="series-%d">' % (i + 1), 1)
         .replace('src="assets/', 'src="../assets/').replace('href="assets/', 'href="../assets/')
        for i, b in enumerate(c["blocks"])
    )
    toc = "".join(
        '<a class="swatch" href="#series-%d">%s</a>' % (i + 1, html.unescape(t))
        for i, t in enumerate(c["subseries"][:len(c["blocks"])])
    )
    guide_cards = "".join(
        '<a class="guide-card" href="../guides/%s"><span class="guide-tag">Buyer\'s Guide</span>'
        '<strong>%s</strong><span class="guide-desc">%s</span><span class="guide-arrow">Read guide →</span></a>'
        % (slug, esc(title), esc(desc))
        for slug, title, desc in c["guides"]
    )
    manual_thumbs = "".join(
        '<a href="../assets/book/page_%02d.webp" data-book-img="../assets/book/page_%02d.webp">'
        '<img src="../assets/book/page_%02d.webp" alt="E-Clean product manual page %d" loading="lazy"></a>'
        % (p, p, p, p)
        for p in c["manual"]
    )
    faq_html = "".join(
        "        <details>\n          <summary>%s</summary>\n          <p>%s</p>\n        </details>\n"
        % (esc(q), esc(a))
        for q, a in c["faqs"]
    )
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="keywords" content="%(keywords)s">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="%(url)s">
<meta property="og:type" content="website">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(url)s">
<meta property="og:image" content="https://chinahotelsupplier.com/assets/img/%(ogimg)s">
<meta property="og:site_name" content="E-Clean (Guangzhou) Smart Home Supplies Co., Ltd.">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="../assets/css/style.css">
%(jsonld)s
</head>
<body>

%(header)s

<main>
  <section class="page-hero">
    <div class="container">
      <div class="breadcrumb"><a href="../index.html">Home</a> / <a href="../catalogue.html">Product Catalogue</a> / %(h1_plain)s</div>
      <div class="eyebrow">%(series)s</div>
      <h1>%(h1)s</h1>
      <p class="lead">%(lead)s</p>
      <div class="qa-box"><strong>Quick answer:</strong> %(desc)s</div>
      <div class="swatches" style="margin-top:20px">%(toc)s
        <a class="swatch" href="../catalogue.html">Full Catalogue</a>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      %(blocks)s
      <div class="spec-notes"><strong>Specification note:</strong> All figures above are taken from the E-Clean (Guangzhou) Smart Home Supplies Co., Ltd. product manual. Where a dimension is not printed in the manual, it is marked "—" and available on enquiry. Logo and specifications are customizable on request; pricing, minimum order quantities and lead times are quoted against your list.</div>
    </div>
  </section>

  <section class="section section--cream">
    <div class="container">
      <div class="section-head"><div class="eyebrow">Sourcing Support</div><h2>Related Buyer's Guides</h2></div>
      <div class="guide-grid">%(guides)s</div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head"><div class="eyebrow">Source Document</div><h2>Original Manual Pages</h2><p class="lead">Click a page to view the full-size original. Every specification on this page is drawn from these pages.</p></div>
      <div class="book-grid">%(manual)s</div>
    </div>
  </section>

  <section class="section section--cream">
    <div class="container">
      <div class="section-head"><div class="eyebrow">Frequently Asked Questions</div><h2>%(h1_plain)s — FAQ</h2></div>
      <div class="faq">
%(faq)s      </div>
    </div>
  </section>

  <section class="cta-band">
    <div class="container cta-inner">
      <div>
        <div class="eyebrow">Need A Quote?</div>
        <h2>Send Us Your Model List</h2>
        <p>Include the series, quantity, finish or logo requirement and destination. E-Clean replies with specifications and pricing.</p>
      </div>
      <div style="display:flex;gap:12px;flex-wrap:wrap">
        <a class="btn btn--gold" href="../contact.html">Contact E-Clean →</a>
        <a class="btn btn--outline-light" href="https://wa.me/8618666023051" target="_blank" rel="noopener">WhatsApp +86 186 6602 3051</a>
      </div>
    </div>
  </section>
</main>

%(footer)s
</body>
</html>
""" % dict(
        title=c["title"], desc=c["desc"], keywords=c["keywords"], url=url,
        ogimg=c["ogimg"], jsonld=jsonld_blocks(c), header=header(), footer=footer(),
        h1=c["h1"], h1_plain=c["h1"], series=c["series"],
        lead=c["lead"], toc=toc, blocks=blocks_html, guides=guide_cards,
        manual=manual_thumbs, faq=faq_html,
    )


def main():
    out_dir = os.path.join(ROOT, "categories")
    os.makedirs(out_dir, exist_ok=True)
    # derive h1 from the page title (strip E-Clean suffix), keep &amp; for HTML
    for c in CATS:
        c["h1"] = c["title"].split(" | E-Clean")[0].strip()
        c["ogimg"] = re.search(r'src="assets/img/([^"]+)"', "\n".join(c["blocks"])).group(1)
        content = render(c)
        path = os.path.join(out_dir, c["slug"] + ".html")
        open(path, "w", encoding="utf-8").write(content)
        print("OK  %-28s  %-3d blocks  %s" % (c["slug"], len(c["blocks"]), c["h1"]))
    print("Generated %d category pages." % len(CATS))


if __name__ == "__main__":
    main()
