#!/usr/bin/env python3
"""Structured content source for E-Clean P0 buyer landing pages.
Every dimension, material and finish below is taken from the 2026 E-Clean product manual.
No MOQ, lead time, price, certification or named client is asserted.
"""
import json
import os

PAGES = []

PAGES.append({
  "id": "P0-01",
  "keyword": "hotel trash can supplier china",
  "cluster": "Core Bins",
  "slug": "guides/hotel-trash-can-supplier-china.html",
  "title": "Hotel Trash Can Supplier China | Specifications & Finishes | E-Clean",
  "crumb_label": "Hotel Trash Can Supplier China",
  "eyebrow": "Core Bins · Sourcing Guide",
  "h1": "Hotel Trash Can Supplier in China: How to Specify Bins for a Hotel Project",
  "og_image": "assets/img/hero-bins.webp",
  "card_desc": "Match bin capacity, stainless steel grade, coating and finish to each hotel zone.",
  "desc": "Looking for a hotel trash can supplier in China? E-Clean (Guangzhou) Smart Home Supplies Co., Ltd. offers 13 series of hotel bins and guestroom accessories from two production bases in Guangzhou and Qingyuan, with published dimensions, 201 and 410 stainless steel options, custom logos and finishes on request.",
  "keywords": "hotel trash can supplier china, hotel waste bin manufacturer, china hotel bin supplier, stainless steel hotel trash can, custom hotel waste bin, E-Clean",
  "lead": "A hotel bin specification is decided by zone, capacity, construction and finish — not by a single catalogue photo. This guide pulls the exact dimensions, materials and colour options from the E-Clean 2026 product manual so a purchasing team can shortlist models before requesting a quotation.",
  "quick_answer": "<strong>E-Clean (Guangzhou) Smart Home Supplies Co., Ltd.</strong> is a Guangzhou-based hotel trash can manufacturer with two production bases in Guangzhou and Qingyuan and an office and large warehouse in Shaxi, Panyu. Its 2026 manual covers guest room round bins, 201 and 410 stainless steel open-top, swing-top, pedal, lobby, sorting and beverage bins, plus resin, acrylic and leather guestroom accessories. Logo, colour, material and dimensions are customizable on request. Send your model list and quantity to <strong>totti@chinahotelsupplier.com</strong> or WhatsApp <strong>+86 186 6602 3051</strong> for pricing and delivery terms.",
  "wa_text": "Hi, I am sourcing hotel trash cans from China. Please send the specification sheet and quotation for my project.",
  "mail_subject": "Hotel trash can sourcing inquiry",
  "mail_body": "Hi, please send the specification sheet and pricing for the hotel bin series I am considering. My project quantity and destination are: ",
  "sections": [
    {
      "eyebrow": "Step 01 · Zone Planning",
      "h2": "Match The Bin To The Hotel Zone First",
      "html": "<p>Start with where the bin will sit. A guest room needs a compact, quiet container that matches the room's finish schedule; a lobby needs a taller receptacle that handles ash and high foot traffic; a food and beverage area needs larger capacity and clear colour coding. E-Clean's manual organizes its bin series along those same zones, which makes it possible to build a consistent specification across a whole property from one supplier.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Hotel zone</th><th>E-Clean series</th><th>Published size</th><th>Construction highlight</th></tr></thead><tbody>"
        "<tr><td>Guest room</td><td>Guest Room Cans · coated-finish round</td><td>Ø225 × H265 mm</td><td>Inner plastic bucket, outer coated finish, silent bottom strip, 8 colours</td></tr>"
        "<tr><td>Guest room / bath</td><td>Stainless Steel Round Bins · open-top</td><td>8L–22L (Ø200 × H250 to Ø243 × H500 mm)</td><td>201 stainless steel, bottom rubber ring</td></tr>"
        "<tr><td>Lobby &amp; corridor</td><td>Round Receptacle Bins</td><td>Ø250 × H610 mm</td><td>201 stainless steel / black coated / titanium gold, galvanized inner bucket</td></tr>"
        "<tr><td>Lobby &amp; corridor</td><td>Rectangular Round-Opening Bins</td><td>300 × 250 × 690 mm</td><td>410 stainless steel, galvanized inner bucket, 5 finishes</td></tr>"
        "<tr><td>Food &amp; beverage</td><td>Colour-Series Beverage Bins</td><td>25L / 35L / 55L</td><td>Plastic inner liner (55L, 35L) or galvanized inner liner (25L)</td></tr>"
        "<tr><td>Public &amp; commercial</td><td>Human-Figure &amp; Slant-Opening Bins</td><td>Slant-opening 280 × 280 × 750 mm</td><td>Ashtray top, electroplated stainless steel options</td></tr>"
        "</tbody></table></div>"
        "<p class=\"spec-notes\">Every figure above is printed in the <a class=\"gold\" href=\"../catalogue.html\">E-Clean specification catalogue</a> and in the original 16-page manual linked at the bottom of that page. Where a series has more than one variant, the table shows the shared published dimension.</p>"
    },
    {
      "eyebrow": "Step 02 · Material",
      "tone": "section--cream",
      "h2": "Materials And Construction Stated In The Manual",
      "html": "<p>Buyers comparing a Chinese hotel trash can supplier usually want to know what the body and inner bucket are made of, not just how the bin looks. E-Clean publishes the material and liner details per series, so you can specify by construction rather than by appearance alone.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Material / build</th><th>Series where used</th><th>Detail in the manual</th></tr></thead><tbody>"
        "<tr><td>201 stainless steel</td><td>Open-top round bins; round receptacle bins</td><td>Bottom rubber ring on open-top round bins; galvanized inner bucket on round receptacles</td></tr>"
        "<tr><td>410 stainless steel</td><td>Rectangular round-opening lobby bins</td><td>Galvanized inner bucket, 300 × 250 × 690 mm</td></tr>"
        "<tr><td>Coated finish + inner plastic bucket</td><td>Guest Room Cans</td><td>Silent bottom strip, Ø225 × H265 mm, 8 colours</td></tr>"
        "<tr><td>Electroplated stainless steel</td><td>Slant-opening commercial bins</td><td>280 × 280 × 750 mm, Rose Gold / Black Gold combinations</td></tr>"
        "<tr><td>Off-white porous resin</td><td>Travertine guestroom collection</td><td>Trays, holders, tissue boxes and long organizer</td></tr>"
        "<tr><td>Black resin with gold trim</td><td>Black Trim guestroom collection</td><td>Drawer box, tissue boxes, long tray, soap dispenser</td></tr>"
        "<tr><td>PU leather / matte black acrylic</td><td>Guestroom accessories</td><td>Tissue boxes, organizers, trays and woven storage basket</td></tr>"
        "</tbody></table></div>"
        "<p>The silent bottom strip on Guest Room Cans and the bottom rubber ring on open-top stainless steel round bins are small details that matter in a guest room, where placing a bin on a hard floor should not make noise or scratch the surface. For public-area receptacles, a galvanized inner bucket is specified across the lobby and rectangular round-opening series.</p>"
        "<p>Test reports and material certifications are not listed in the product manual. If your project requires specific documentation, state the requirement in your enquiry and confirm the available scope with E-Clean directly before ordering.</p>"
    },
    {
      "eyebrow": "Step 03 · Dimensions",
      "h2": "Capacity And Dimensions For Specification",
      "html": "<p>Once the material is settled, lock the dimensions. The manual gives millimetre-level measurements for the main series, which lets an FF&E schedule reserve the right floor footprint before samples arrive.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Series</th><th>Size / capacity</th><th>Finishes</th></tr></thead><tbody>"
        "<tr><td>Guest Room Cans · coated round</td><td>Ø225 × H265 mm</td><td>Black, White, Grey, Gold, Orange, Blue, Brushed Steel, Wood Grain</td></tr>"
        "<tr><td>201 stainless steel open-top round</td><td>8L Ø200 × H250; 10L Ø225 × H265; 15L Ø243 × H330; 18L Ø243 × H400; 22L Ø243 × H500 mm</td><td>Stainless steel</td></tr>"
        "<tr><td>Ribbed vertical-stripe round</td><td>10L Ø225 × H255; 15L Ø245 × H300 mm</td><td>Orange, Off-white, Green, Charcoal, Galaxy Grey, Mint Green</td></tr>"
        "<tr><td>Slim narrow rectangular</td><td>270 × 135 × 280 mm</td><td>8 finishes</td></tr>"
        "<tr><td>Square rectangular</td><td>265 × 180 × 300 mm</td><td>7 finishes</td></tr>"
        "<tr><td>Round receptacle</td><td>Ø250 × H610 mm</td><td>Black coated, 201 stainless steel, titanium gold (7 variants)</td></tr>"
        "<tr><td>Environment bins</td><td>SX-33S Ø300 × H680; SX-34S Ø250 × H680; Small Round Ø250 × H670 mm</td><td>Public-area series</td></tr>"
        "<tr><td>Beverage colour series</td><td>55L 380 × 910; 35L 300 × 810; 25L 250 × 750 mm</td><td>Dark Green, White, Orange</td></tr>"
        "</tbody></table></div>"
        "<p>A practical way to use this table is to reserve 8L–10L for compact guest rooms, 15L–22L for suites or public corridors, and the 25L–55L beverage bins for food and beverage outlets. Slim and square rectangular bins solve the problem of tight bedside or vanity spaces where a round footprint wastes room.</p>"
    },
    {
      "eyebrow": "Step 04 · Customization",
      "tone": "section--cream",
      "h2": "Finish Schedules And Custom Logo",
      "html": "<p>Hotel projects rarely buy one finish for every room. E-Clean's guest room round bin alone comes in eight finishes, and the slim, square, stainless steel lobby and acrylic accessory ranges each carry their own colour sets, so a purchasing team can align bins with furniture, metalwork and bathroom fittings.</p>"
        "<ul class=\"list\">"
        "<li><strong>Logo customization</strong> — logo and specifications are customizable on request across the guestroom accessory ranges; confirm the marking method and placement with E-Clean for your model.</li>"
        "<li><strong>Colour and finish</strong> — choose from published standard finishes such as brushed steel, titanium gold, wood grain, matte black and travertine-look resin, or request a custom specification.</li>"
        "<li><strong>Dimensions and material</strong> — sizes, colours and surface treatments can be specified on request.</li>"
        "<li><strong>One-stop supporting products</strong> — bins, trays, holders, tissue boxes, soap dispensers and baskets can be sourced together for a coordinated guestroom programme.</li>"
        "</ul>"
        "<p>Any third-party hotel logo visible on a product image in the manual is shown as a custom-logo example only. It does not indicate a brand partnership or a named client list.</p>"
    },
    {
      "eyebrow": "Step 05 · Enquiry",
      "h2": "Sourcing Checklist Before You Request A Quote",
      "html": "<p>A short, complete brief gets a usable answer faster than a general price request. Send these six items to E-Clean and the team can match models from the manual and confirm the commercial terms that are not published in it.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>#</th><th>What to send</th><th>Why it is needed</th></tr></thead><tbody>"
        "<tr><td>1</td><td>Series or model number</td><td>Locks capacity, dimensions and material construction</td></tr>"
        "<tr><td>2</td><td>Quantity by model</td><td>Used to prepare the quotation</td></tr>"
        "<tr><td>3</td><td>Hotel zone and opening style</td><td>Distinguishes open-top, swing-top, pedal and ashtray-top models</td></tr>"
        "<tr><td>4</td><td>Finish or colour schedule</td><td>Confirms standard or custom surface treatment</td></tr>"
        "<tr><td>5</td><td>Logo requirement</td><td>Defines customization scope</td></tr>"
        "<tr><td>6</td><td>Destination and required documents</td><td>Used for the delivery plan and any test-report scope</td></tr>"
        "</tbody></table></div>"
        "<p>Prices, minimum order quantities, delivery times, samples and documentation are confirmed by E-Clean against your brief — the product manual does not publish them, and this guide deliberately does not guess them. See the <a class=\"gold\" href=\"../customization.html\">customization page</a> for the four customization levers, or open the <a class=\"gold\" href=\"../contact.html\">contact page</a> to send the brief by form, email or WhatsApp.</p>"
    }
  ],
  "faqs": [
    {"q": "What types of hotel trash cans does E-Clean manufacture?", "a": "E-Clean's 2026 manual covers Guest Room Cans (coated-finish round bins), 201 stainless steel open-top round bins from 8L to 22L, ribbed vertical-stripe bins, swing-top and pedal covered bins, slim and square rectangular bins, lobby round receptacles, rectangular round-opening bins, round environment bins, human-figure commercial bins, dual-compartment sorting bins and colour-series beverage bins."},
    {"q": "Which stainless steel grades are used in E-Clean hotel bins?", "a": "The manual specifies 201 stainless steel for the open-top round bins and round receptacle bins, and 410 stainless steel for the rectangular round-opening lobby bins. Guest Room Cans use an inner plastic bucket with an outer coated finish and a silent bottom strip."},
    {"q": "Can E-Clean customize logo, colour and dimensions?", "a": "Yes. Logo and specifications are customizable on request. E-Clean integrates R&D, production and customization, and provides pre-sales consultation, personalized customization and after-sales support. Confirm the exact logo method and custom dimensions in your enquiry."},
    {"q": "What sizes are available for hotel guestroom bins?", "a": "Guest Room Cans are Ø225 × H265 mm in eight finishes. Slim bins are 270 × 135 × 280 mm and square bins are 265 × 180 × 300 mm. Stainless steel open-top round bins come in 8L (Ø200 × H250 mm), 10L (Ø225 × H265 mm), 15L (Ø243 × H330 mm), 18L (Ø243 × H400 mm) and 22L (Ø243 × H500 mm)."},
    {"q": "How do I get a quotation from E-Clean?", "a": "Send the series or model, quantity, finish or logo requirement and destination to totti@chinahotelsupplier.com or WhatsApp +86 186 6602 3051. Pricing, minimum order quantity, lead time and documentation are confirmed directly by E-Clean against your specification."}
  ],
  "related": [
    {"tag": "Guestroom Bins", "label": "Wholesale Hotel Guestroom Waste Bin Manufacturer", "href": "wholesale-hotel-guestroom-waste-bin-manufacturer.html"},
    {"tag": "Lobby & Public", "label": "Stainless Steel Hotel Lobby Receptacle Bin", "href": "stainless-steel-hotel-lobby-receptacle-bin.html"},
    {"tag": "Reference", "label": "Full Product Specification Catalogue", "href": "../catalogue.html"},
    {"tag": "Service", "label": "Customization Options", "href": "../customization.html"},
    {"tag": "Hub", "label": "All Buyer's Guides", "href": "index.html"}
  ],
  "next_step": "Send your series or model list, quantity, finish or logo requirement and destination by email to totti@chinahotelsupplier.com or WhatsApp +86 186 6602 3051. E-Clean will confirm the specification, pricing and delivery terms for your project."
})

PAGES.append({
  "id": "P0-02",
  "keyword": "wholesale hotel guestroom waste bin manufacturer",
  "cluster": "Guestroom Bins",
  "slug": "guides/wholesale-hotel-guestroom-waste-bin-manufacturer.html",
  "title": "Wholesale Hotel Guestroom Waste Bin Manufacturer | E-Clean",
  "crumb_label": "Wholesale Hotel Guestroom Waste Bin Manufacturer",
  "eyebrow": "Guestroom Bins · Sourcing Guide",
  "h1": "Wholesale Hotel Guestroom Waste Bin Manufacturer: Sizes, Finishes And Build",
  "og_image": "assets/img/guestroom-gold.webp",
  "card_desc": "Guestroom bin capacities, millimetre dimensions, silent-bottom construction and coordinated finishes.",
  "desc": "Source guestroom waste bins direct from E-Clean (Guangzhou) Smart Home Supplies Co., Ltd. Coated round bins Ø225 × H265 mm, 201 stainless steel open-top 8L–22L, ribbed, slim, square, swing-top and pedal series, with custom logo and finishes on request.",
  "keywords": "wholesale hotel guestroom waste bin manufacturer, hotel guest room trash can, guestroom bin supplier China, coated guest room bin, stainless steel hotel bedroom bin, E-Clean",
  "lead": "The guestroom bin is one of the most repeated items in a hotel FF&E list, so getting its size, opening style and finish right matters across every room. This guide compares the guestroom-suitable series in the E-Clean 2026 manual side by side, using only published specifications.",
  "quick_answer": "<strong>E-Clean (Guangzhou) Smart Home Supplies Co., Ltd.</strong> manufactures guestroom waste bins in coated-finish round (Ø225 × H265 mm, 8 colours), 201 stainless steel open-top (8L to 22L), ribbed (10L and 15L), slim (270 × 135 × 280 mm), square (265 × 180 × 300 mm), swing-top (7L, 10L, 15L) and pedal (5L, 12L) versions. Guest Room Cans use an inner plastic bucket with a silent bottom strip. Logo and specifications are customizable on request — contact <strong>totti@chinahotelsupplier.com</strong> or WhatsApp <strong>+86 186 6602 3051</strong>.",
  "wa_text": "Hi, I need a quotation for wholesale hotel guestroom waste bins. Please send sizes, finishes and pricing.",
  "mail_subject": "Guestroom waste bin wholesale inquiry",
  "mail_body": "Hi, please send the guestroom bin specification sheet and pricing. Series / quantity / finish / destination: ",
  "sections": [
    {
      "eyebrow": "Comparison",
      "h2": "Guestroom Bin Series Side By Side",
      "html": "<p>Not every guestroom uses the same bin. Some properties specify an open-top coated bin to match the room palette; others prefer a covered swing-top or hands-free pedal model. E-Clean publishes seven guestroom-relevant series, and the table below puts their capacity, dimensions, opening style and construction in one place.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Series</th><th>Size / capacity</th><th>Opening</th><th>Material &amp; detail</th></tr></thead><tbody>"
        "<tr><td>Guest Room Cans · coated round</td><td>Ø225 × H265 mm</td><td>Open-top</td><td>Inner plastic bucket, outer coated finish, silent bottom strip, 8 colours</td></tr>"
        "<tr><td>Stainless Steel Round Bins</td><td>8L / 10L / 15L / 18L / 22L</td><td>Open-top</td><td>201 stainless steel, bottom rubber ring</td></tr>"
        "<tr><td>Ribbed Bins · vertical stripe</td><td>10L Ø225 × H255; 15L Ø245 × H300 mm</td><td>Open-top</td><td>Vertical-stripe round series, 6 colours</td></tr>"
        "<tr><td>Slim Bins · narrow rectangular</td><td>270 × 135 × 280 mm</td><td>Open-top</td><td>Narrow rectangular series, 8 finishes</td></tr>"
        "<tr><td>Square Bins · square rectangular</td><td>265 × 180 × 300 mm</td><td>Open-top</td><td>Square rectangular series, 7 finishes</td></tr>"
        "<tr><td>Swing-top covered stainless steel</td><td>7L Ø200 × H250; 10L Ø200 × H310; 15L</td><td>Swing lid</td><td>Stainless steel, silver / black / gold options</td></tr>"
        "<tr><td>Pedal covered series</td><td>5L / 12L</td><td>Hands-free pedal</td><td>Stainless or black finish</td></tr>"
        "</tbody></table></div>"
        "<p>For a new build or renovation, the most common decision is between an open-top and a covered bin. Open-top models are simpler to use and clean; covered swing-top and pedal models hide waste and reduce odour, which suits higher-grade rooms or suites. E-Clean supplies both, so a single project can mix them by room type without changing supplier.</p>"
    },
    {
      "eyebrow": "Construction Details",
      "tone": "section--cream",
      "h2": "Quiet Bottoms, Inner Buckets And Floor Protection",
      "html": "<p>Guestroom bins sit on wood, tile or stone floors, and housekeeping staff move them daily. Two construction details in the manual are worth paying attention to when you specify a model for wholesale.</p>"
        "<ul class=\"list\">"
        "<li><strong>Silent bottom strip</strong> — specified on the coated-finish Guest Room Cans, alongside an inner plastic bucket and outer coated finish. It reduces the noise of setting the bin down and protects the floor surface.</li>"
        "<li><strong>Bottom rubber ring</strong> — specified on the 201 stainless steel open-top round bins across all five capacities from 8L to 22L.</li>"
        "<li><strong>Inner plastic bucket</strong> — the coated Guest Room Cans use a removable plastic liner bucket, which makes housekeeping emptying straightforward.</li>"
        "<li><strong>Covered options</strong> — swing-top and pedal series give properties a hands-free or concealed-waste option in stainless steel, silver, black and gold finishes.</li>"
        "</ul>"
        "<p>These details are why a specification sheet beats a product photo: two bins of the same diameter can differ in liner system, bottom protection and cleaning workflow. Ask for the exact construction when you request samples or pricing.</p>"
    },
    {
      "eyebrow": "Finish Schedule",
      "h2": "Coordinating Bins With The Guestroom Palette",
      "html": "<p>Guest Room Cans are offered in eight standard finishes: Black, White, Grey, Gold, Orange, Blue, Brushed Steel and Wood Grain. Slim bins carry eight finishes including Brushed Gold and Silver Grey; square bins carry seven including Black Matte, Green Glossy and Red. This range lets a designer match the bin to door hardware, desk metalwork or bathroom accessories without switching to a custom finish on every item.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Series</th><th>Published finish count</th><th>Example finishes</th></tr></thead><tbody>"
        "<tr><td>Guest Room Cans · coated round</td><td>8</td><td>Black, White, Grey, Gold, Orange, Blue, Brushed Steel, Wood Grain</td></tr>"
        "<tr><td>Slim narrow rectangular</td><td>8</td><td>Black, Green, Orange, White, Silver Grey, Brushed Steel, Brushed Gold, Wood Grain</td></tr>"
        "<tr><td>Square rectangular</td><td>7</td><td>Blue, Red, Black Matte, Orange, Green Glossy, Wood Grain</td></tr>"
        "<tr><td>Ribbed vertical-stripe round</td><td>6</td><td>Orange, Off-white, Green, Charcoal, Galaxy Grey, Mint Green</td></tr>"
        "<tr><td>Beverage colour series</td><td>3 main colours</td><td>Dark Green 55L, White 35L, Orange 25L</td></tr>"
        "</tbody></table></div>"
        "<p>If the room also uses resin trays, acrylic organizers or PU leather tissue boxes, E-Clean supplies those in coordinated sets as well — see the <a class=\"gold\" href=\"custom-logo-hotel-acrylic-guestroom-organizer.html\">acrylic organizer guide</a> and the <a class=\"gold\" href=\"hotel-resin-tissue-box-supplier.html\">resin tissue box guide</a> for their published dimensions and colourways.</p>"
    },
    {
      "eyebrow": "Ordering Brief",
      "tone": "section--cream",
      "h2": "What To Put In A Wholesale Guestroom Bin Enquiry",
      "html": "<p>A guestroom order usually covers several hundred rooms and multiple finishes, so a tidy brief avoids rounds of back-and-forth. Send the following to E-Clean and the sales team can map each line to a published model and confirm the commercial terms:</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Field</th><th>Example</th></tr></thead><tbody>"
        "<tr><td>Model or series</td><td>Guest Room Cans coated round, or 15L open-top 201 stainless steel</td></tr>"
        "<tr><td>Quantity by finish</td><td>Count per colour so the finish schedule is unambiguous</td></tr>"
        "<tr><td>Opening style</td><td>Open-top, swing-top or pedal</td></tr>"
        "<tr><td>Logo</td><td>State whether a hotel logo is required and where it should appear</td></tr>"
        "<tr><td>Room type</td><td>Standard room, suite, bathroom or vanity</td></tr>"
        "<tr><td>Destination &amp; documents</td><td>Delivery location and any documentation your project requires</td></tr>"
        "</tbody></table></div>"
        "<p>E-Clean confirms pricing, minimum order quantity, lead time and documentation directly against your brief. None of these commercial terms is published in the 2026 product manual, so treat any figure that is not confirmed by E-Clean as unverified. The full <a class=\"gold\" href=\"../catalogue.html\">specification catalogue</a> and the <a class=\"gold\" href=\"../contact.html\">contact page</a> are the fastest route to a firm answer.</p>"
    }
  ],
  "faqs": [
    {"q": "What sizes of hotel guestroom waste bins does E-Clean offer?", "a": "Guest Room Cans are Ø225 × H265 mm. Slim bins are 270 × 135 × 280 mm and square bins are 265 × 180 × 300 mm. Open-top stainless steel round bins come in 8L (Ø200 × H250 mm), 10L (Ø225 × H265 mm), 15L (Ø243 × H330 mm), 18L (Ø243 × H400 mm) and 22L (Ø243 × H500 mm). Swing-top covered bins are offered in 7L, 10L and 15L, and pedal bins in 5L and 12L."},
    {"q": "What is the difference between Guest Room Cans and stainless steel open-top bins?", "a": "Guest Room Cans have an inner plastic bucket, an outer coated finish and a silent bottom strip, and come in eight colours. The open-top round series is 201 stainless steel with a bottom rubber ring, offered in five capacities from 8L to 22L."},
    {"q": "Can guestroom bins carry a hotel logo?", "a": "Logo and specifications are customizable on request. E-Clean integrates R&D, production and customization; send your logo artwork and placement requirement with your model list so the customization scope can be confirmed."},
    {"q": "Does E-Clean supply covered and hands-free guestroom bins?", "a": "Yes. The covered stainless steel series includes swing-top bins in 7L, 10L and 15L and hands-free pedal bins in 5L and 12L, with silver, black and gold options."},
    {"q": "How do I request a wholesale quotation for guestroom bins?", "a": "Send your model list, quantity by finish, opening style, logo requirement and destination to totti@chinahotelsupplier.com or WhatsApp +86 186 6602 3051. Pricing, minimum order quantity and lead time are confirmed by E-Clean against your brief."}
  ],
  "related": [
    {"tag": "Core Bins", "label": "Hotel Trash Can Supplier China", "href": "hotel-trash-can-supplier-china.html"},
    {"tag": "Guestroom Accessories", "label": "Custom Logo Hotel Acrylic Guestroom Organizer", "href": "custom-logo-hotel-acrylic-guestroom-organizer.html"},
    {"tag": "Reference", "label": "Full Product Specification Catalogue", "href": "../catalogue.html"},
    {"tag": "Hub", "label": "All Buyer's Guides", "href": "index.html"}
  ],
  "next_step": "Send your guestroom bin model list, quantity by finish, logo requirement and destination by email to totti@chinahotelsupplier.com or WhatsApp +86 186 6602 3051. E-Clean will return the specification sheet and pricing."
})

PAGES.append({
  "id": "P0-03",
  "keyword": "custom logo hotel acrylic guestroom organizer",
  "cluster": "Guestroom Accessories",
  "slug": "guides/custom-logo-hotel-acrylic-guestroom-organizer.html",
  "title": "Custom Logo Hotel Acrylic Guestroom Organizer | E-Clean",
  "crumb_label": "Custom Logo Hotel Acrylic Guestroom Organizer",
  "eyebrow": "Guestroom Accessories · Sourcing Guide",
  "h1": "Custom Logo Hotel Acrylic Guestroom Organizers: Sizes, Colourways And Specification",
  "og_image": "assets/img/acrylic-scene.webp",
  "card_desc": "Six published organizer sizes, four colourways and custom-logo options for desks and vanities.",
  "desc": "E-Clean (Guangzhou) Smart Home Supplies Co., Ltd. supplies custom logo hotel acrylic guestroom organizers: back-panel holder, double compartment organizer, tissue box, rectangular tray, double cup drawer box and acrylic stand, in four colourways with logo customization on request.",
  "keywords": "custom logo hotel acrylic guestroom organizer, hotel acrylic organizer supplier, hotel desk organizer custom logo, acrylic tissue box hotel, hotel amenity tray manufacturer, E-Clean",
  "lead": "Acrylic organizers sit on the desk and vanity where guests notice details first. E-Clean's matte black acrylic programme covers six pieces with published dimensions and four colourways, with custom logo available on request. This guide lists every piece so you can specify a complete set rather than one-off items.",
  "quick_answer": "<strong>E-Clean (Guangzhou) Smart Home Supplies Co., Ltd.</strong> offers a coordinated matte black acrylic guestroom organizer programme in six published sizes — Back-panel Holder 80 × 30 × 160 mm, Double Compartment Organizer 155 × 90 × 100 mm, Tissue Box 240 × 125 × 70 mm, Rectangular Tray 400 × 300 × 30 mm, Double Cup Drawer Box 300 × 90 × 180 mm and Acrylic Stand 17 × 6 × 13.9 cm — in Black &amp; Gold, Teal Blue, Wood Grain and Red. Custom logo and specifications are on request. Contact <strong>totti@chinahotelsupplier.com</strong> or WhatsApp <strong>+86 186 6602 3051</strong>.",
  "wa_text": "Hi, I am interested in custom logo hotel acrylic guestroom organizers. Please send the specification sheet and pricing.",
  "mail_subject": "Custom logo acrylic guestroom organizer inquiry",
  "mail_body": "Hi, please send the acrylic organizer specification sheet, logo options and pricing. Quantity / colourway / destination: ",
  "sections": [
    {
      "eyebrow": "Published Sizes",
      "h2": "Six Acrylic Pieces With Exact Dimensions",
      "html": "<p>The acrylic series is designed as a coordinated desk and vanity set. Every piece has a published measurement in the 2026 product manual, which helps you check counter space and plan how the items sit together before approving samples.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Item</th><th>Dimensions</th><th>Typical placement</th></tr></thead><tbody>"
        "<tr><td>Back-panel Holder</td><td>80 × 30 × 160 mm</td><td>Desk or vanity, upright card / notice holder</td></tr>"
        "<tr><td>Double Compartment Organizer</td><td>155 × 90 × 100 mm</td><td>Desk stationery and amenity storage</td></tr>"
        "<tr><td>Tissue Box</td><td>240 × 125 × 70 mm</td><td>Desk or vanity top</td></tr>"
        "<tr><td>Rectangular Tray</td><td>400 × 300 × 30 mm</td><td>Vanity or dresser tray for amenities</td></tr>"
        "<tr><td>Double Cup Drawer Box</td><td>300 × 90 × 180 mm</td><td>Cup and drawer storage unit</td></tr>"
        "<tr><td>Acrylic Stand</td><td>17 × 6 × 13.9 cm</td><td>Countertop display stand</td></tr>"
        "</tbody></table></div>"
        "<p>Because the sizes are published, an interior designer can lay out a full guestroom set against the furniture drawing and decide which pieces belong in the standard room versus the suite. All six items are listed in the <a class=\"gold\" href=\"../catalogue.html#guestroom-accessories\">guestroom accessories section</a> of the catalogue.</p>"
    },
    {
      "eyebrow": "Colourways",
      "tone": "section--cream",
      "h2": "Four Colourways And How They Match Other Materials",
      "html": "<p>The acrylic programme is shown in four colourways: <strong>Black &amp; Gold</strong>, <strong>Teal Blue</strong>, <strong>Wood Grain</strong> and <strong>Red</strong>. Matte black with gold trim reads as a contemporary luxury finish and pairs naturally with E-Clean's black-resin-with-gold-trim collection; Wood Grain echoes the wood-grain guestroom bin finish; Teal Blue and Red give properties a bolder accent option.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Acrylic colourway</th><th>Natural pairing in the E-Clean range</th></tr></thead><tbody>"
        "<tr><td>Black &amp; Gold</td><td>Black Trim resin collection, titanium gold lobby receptacles, gold Guest Room Cans</td></tr>"
        "<tr><td>Teal Blue</td><td>Brushed steel and silver swing-top bins, blue square bins</td></tr>"
        "<tr><td>Wood Grain</td><td>Wood-grain Guest Room Cans and slim bins, Cream &amp; Walnut leather set</td></tr>"
        "<tr><td>Red</td><td>Red square bins, warm accent rooms</td></tr>"
        "</tbody></table></div>"
        "<p>Coordinating the acrylic set with bins and leather accessories from the same supplier keeps the finish schedule consistent across the room and simplifies purchasing. Note that any hotel logo visible on a product page in the manual is presented as a custom-logo example, not as a named client partnership.</p>"
    },
    {
      "eyebrow": "Custom Logo",
      "h2": "How To Specify A Custom Logo On Acrylic Organizers",
      "html": "<p>E-Clean's core service is customization — logo and specifications on request, backed by R&amp;D, production and customization under one roof. For a hotel or brand programme, the logo is usually the element that turns a standard organizer into a property-specific item.</p>"
        "<ul class=\"list\">"
        "<li><strong>Send the artwork</strong> — provide the hotel or brand logo in a clean digital file with your enquiry.</li>"
        "<li><strong>Confirm the piece and placement</strong> — state which of the six organizers carries the logo and where on the piece it should sit.</li>"
        "<li><strong>Confirm the colourway</strong> — specify Black &amp; Gold, Teal Blue, Wood Grain, Red, or another finish requirement.</li>"
        "<li><strong>Ask E-Clean to confirm the marking method</strong> — the product manual states that logo customization is available, but does not fix one marking technique for every acrylic item. Confirm the exact method and appearance before production.</li>"
        "</ul>"
        "<p>See the <a class=\"gold\" href=\"../customization.html\">customization page</a> for E-Clean's four customization levers — logo, colour and finish, dimensions, and material and construction — and the pre-sales to after-sales workflow.</p>"
    },
    {
      "eyebrow": "Purchase Checklist",
      "tone": "section--cream",
      "h2": "What To Send For An Acrylic Organizer Quote",
      "html": "<p>An acrylic set order typically mixes several pieces across a property's room count. Give E-Clean a line-by-line brief so each size and colourway is quoted accurately.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Field</th><th>What to specify</th></tr></thead><tbody>"
        "<tr><td>Pieces per room</td><td>Which of the six items are included in the standard room set</td></tr>"
        "<tr><td>Colourway</td><td>Black &amp; Gold, Teal Blue, Wood Grain, Red, or custom</td></tr>"
        "<tr><td>Logo</td><td>Artwork, piece to mark, and placement</td></tr>"
        "<tr><td>Room count / quantity</td><td>Total quantity per piece</td></tr>"
        "<tr><td>Related items</td><td>Whether resin or PU leather accessories are needed from the same supplier</td></tr>"
        "<tr><td>Destination &amp; documents</td><td>Delivery location and any documentation your project requires</td></tr>"
        "</tbody></table></div>"
        "<p>Pricing, minimum order quantities, lead time and samples are confirmed directly by E-Clean against this brief; they are not published in the product manual. Send the list by email to <strong>totti@chinahotelsupplier.com</strong> or on WhatsApp to <strong>+86 186 6602 3051</strong>, or use the <a class=\"gold\" href=\"../contact.html\">enquiry form</a>.</p>"
    }
  ],
  "faqs": [
    {"q": "What pieces are in E-Clean's hotel acrylic guestroom organizer range?", "a": "The range includes a Back-panel Holder (80 × 30 × 160 mm), Double Compartment Organizer (155 × 90 × 100 mm), Tissue Box (240 × 125 × 70 mm), Rectangular Tray (400 × 300 × 30 mm), Double Cup Drawer Box (300 × 90 × 180 mm) and Acrylic Stand (17 × 6 × 13.9 cm)."},
    {"q": "What colourways are available for the acrylic organizers?", "a": "The matte black acrylic guestroom organizer programme is shown in four colourways: Black & Gold, Teal Blue, Wood Grain and Red."},
    {"q": "Can E-Clean add a custom hotel logo to acrylic organizers?", "a": "Yes. Logo and specifications are customizable on request. Send your logo artwork, the piece you want marked and the placement with your enquiry, and confirm the exact marking method with E-Clean before production."},
    {"q": "Can acrylic organizers be coordinated with other guestroom accessories?", "a": "Yes. E-Clean also supplies travertine-look and black-trim resin crafts, PU leather tissue boxes in eight finishes, multi-compartment leather organizers and a hand-woven PU leather storage basket, so a whole guestroom accessory set can be sourced from one supplier."},
    {"q": "How do I get pricing for custom logo acrylic organizers?", "a": "Send the list of pieces, quantities, colourway, logo artwork and destination to totti@chinahotelsupplier.com or WhatsApp +86 186 6602 3051. Pricing, minimum order quantity and lead time are confirmed directly by E-Clean."}
  ],
  "related": [
    {"tag": "Guestroom Accessories", "label": "Hotel Resin Tissue Box Supplier", "href": "hotel-resin-tissue-box-supplier.html"},
    {"tag": "Guestroom Bins", "label": "Wholesale Hotel Guestroom Waste Bin Manufacturer", "href": "wholesale-hotel-guestroom-waste-bin-manufacturer.html"},
    {"tag": "Service", "label": "Customization Options", "href": "../customization.html"},
    {"tag": "Hub", "label": "All Buyer's Guides", "href": "index.html"}
  ],
  "next_step": "Send your piece list, quantities, colourway, logo artwork and destination by email to totti@chinahotelsupplier.com or WhatsApp +86 186 6602 3051. E-Clean will confirm the customization scope and pricing."
})

PAGES.append({
  "id": "P0-04",
  "keyword": "hotel resin tissue box supplier",
  "cluster": "Guestroom Accessories",
  "slug": "guides/hotel-resin-tissue-box-supplier.html",
  "title": "Hotel Resin Tissue Box Supplier | Travertine &amp; Black-Trim Series | E-Clean",
  "crumb_label": "Hotel Resin Tissue Box Supplier",
  "eyebrow": "Guestroom Accessories · Sourcing Guide",
  "h1": "Hotel Resin Tissue Box Supplier: Travertine-Look And Black-Trim Collections",
  "og_image": "assets/img/resin-travertine.webp",
  "card_desc": "Off-white porous resin and black resin with gold trim tissue boxes, trays and holders.",
  "desc": "E-Clean (Guangzhou) Smart Home Supplies Co., Ltd. supplies hotel resin tissue boxes and coordinated guestroom accessories: the off-white porous Travertine Collection and the black resin with gold trim Black Trim Collection, with custom logo and specifications on request.",
  "keywords": "hotel resin tissue box supplier, travertine resin tissue box hotel, black resin tissue box gold trim, hotel resin guestroom accessories, resin tray supplier China, E-Clean",
  "lead": "Resin tissue boxes and trays are a common finishing touch in upscale guestrooms, where a stone-like look is wanted without stone weight or cost. E-Clean's 2026 manual defines two resin collections with clear material descriptions and matching pieces. This guide lists the tissue boxes and their companion items so you can specify a full set.",
  "quick_answer": "<strong>E-Clean (Guangzhou) Smart Home Supplies Co., Ltd.</strong> makes two hotel resin guestroom collections: the <strong>Travertine Collection</strong> in off-white porous resin (Square Tissue Box, Long Tissue Box, Square Tray, Double Cup Tray, Square Holder, Rounded Tray, Rectangular Tray and Long Organizer) and the <strong>Black Trim Collection</strong> in black resin with gold trim (Round Tissue Box, Long Tissue Box, Drawer Box, Long Tray and Soap Dispenser). Logo and specifications are customizable on request — contact <strong>totti@chinahotelsupplier.com</strong> or WhatsApp <strong>+86 186 6602 3051</strong>.",
  "wa_text": "Hi, I am sourcing hotel resin tissue boxes and guestroom accessories. Please send the specification sheet and pricing.",
  "mail_subject": "Hotel resin tissue box sourcing inquiry",
  "mail_body": "Hi, please send the resin guestroom accessory specification sheet and pricing. Collection / quantity / logo / destination: ",
  "sections": [
    {
      "eyebrow": "Two Collections",
      "h2": "Travertine-Look And Black-Trim Resin, Side By Side",
      "html": "<p>The resin programme splits into two distinct looks. The Travertine Collection uses off-white porous resin for a stone-like, understated finish; the Black Trim Collection uses black resin with gold trim for a darker, high-contrast vanity look. Both include tissue boxes plus matching trays, holders and dispensers, so a property can build a coordinated set within one collection.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Collection</th><th>Material stated in the manual</th><th>Tissue boxes</th><th>Companion pieces</th></tr></thead><tbody>"
        "<tr><td>Travertine Collection</td><td>Off-white porous resin</td><td>Square Tissue Box; Long Tissue Box</td><td>Square Tray, Double Cup Tray, Square Holder, Rounded Tray, Rectangular Tray, Long Organizer</td></tr>"
        "<tr><td>Black Trim Collection</td><td>Black resin with gold trim</td><td>Round Tissue Box; Long Tissue Box</td><td>Drawer Box, Long Tray, Soap Dispenser</td></tr>"
        "</tbody></table></div>"
        "<p>Each collection is listed piece by piece in the <a class=\"gold\" href=\"../catalogue.html#guestroom-accessories\">resin crafts section</a> of the catalogue, and the original manual pages are linked at the bottom of that page for visual reference.</p>"
    },
    {
      "eyebrow": "Full Item List",
      "tone": "section--cream",
      "h2": "Every Resin Piece In The 2026 Manual",
      "html": "<p>When sourcing tissue boxes, it is worth checking the full companion list at the same time. A vanity set that combines a tissue box, tray and soap dispenser from the same mould and finish reads as one designed programme rather than mismatched accessories.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Travertine Collection · off-white porous resin</th><th>Black Trim Collection · black resin with gold trim</th></tr></thead><tbody>"
        "<tr><td>Square Tray</td><td>Drawer Box</td></tr>"
        "<tr><td>Double Cup Tray</td><td>Tissue Box · Round</td></tr>"
        "<tr><td>Square Holder</td><td>Long Tray</td></tr>"
        "<tr><td>Rounded Tray</td><td>Soap Dispenser</td></tr>"
        "<tr><td>Rectangular Tray</td><td>Tissue Box · Long</td></tr>"
        "<tr><td>Tissue Box · Square</td><td>—</td></tr>"
        "<tr><td>Tissue Box · Long</td><td>—</td></tr>"
        "<tr><td>Long Organizer</td><td>—</td></tr>"
        "</tbody></table></div>"
        "<p>The two tissue-box shapes in each collection (Square and Long in Travertine; Round and Long in Black Trim) let a hotel choose the form that fits the vanity or bedside dimensions. Detailed millimetre dimensions for individual resin pieces are not printed in the manual; request the current dimension drawing for the exact items you plan to order.</p>"
    },
    {
      "eyebrow": "Specification",
      "h2": "How Resin Fits With Acrylic And Leather Accessories",
      "html": "<p>Resin is often specified alongside acrylic organizers and PU leather tissue boxes. E-Clean supplies all three material families, which gives a designer a practical way to balance cost, look and durability across room categories.</p>"
        "<ul class=\"list\">"
        "<li><strong>Travertine-look resin</strong> — off-white porous resin with a stone-like appearance, for suites and properties using a warm, natural palette.</li>"
        "<li><strong>Black resin with gold trim</strong> — coordinated with the Black &amp; Gold acrylic colourway and titanium gold or gold metal finishes.</li>"
        "<li><strong>Matte black acrylic</strong> — six published organizer sizes in four colourways, detailed in the <a class=\"gold\" href=\"custom-logo-hotel-acrylic-guestroom-organizer.html\">acrylic organizer guide</a>.</li>"
        "<li><strong>PU leather tissue boxes</strong> — eight finishes around 21 × 13 × 9.4 cm with custom logo on request, detailed in the <a class=\"gold\" href=\"../catalogue.html#guestroom-accessories\">guestroom accessories catalogue</a>.</li>"
        "</ul>"
        "<p>Specifying all three from one supplier reduces the number of accounts a project has to manage and keeps the finish schedule consistent across rooms, desks and vanities.</p>"
    },
    {
      "eyebrow": "Enquiry",
      "tone": "section--cream",
      "h2": "What To Send When Requesting A Resin Quote",
      "html": "<p>Because individual resin dimensions are not printed in the manual, a clear item list is especially useful for this category. Send the following to E-Clean and ask for the matching dimension sheet and quotation:</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Field</th><th>Example</th></tr></thead><tbody>"
        "<tr><td>Collection</td><td>Travertine Collection or Black Trim Collection</td></tr>"
        "<tr><td>Tissue box shape</td><td>Square, Long or Round, depending on collection</td></tr>"
        "<tr><td>Companion items</td><td>Trays, holder, drawer box or soap dispenser</td></tr>"
        "<tr><td>Logo requirement</td><td>Whether a custom logo is needed and its placement</td></tr>"
        "<tr><td>Quantity and destination</td><td>Room count, total pieces and delivery location</td></tr>"
        "</tbody></table></div>"
        "<p>E-Clean confirms dimensions, pricing, minimum order quantity, lead time and documentation directly against your brief. Those commercial terms are not published in the product manual. Email <strong>totti@chinahotelsupplier.com</strong>, message WhatsApp <strong>+86 186 6602 3051</strong>, or use the <a class=\"gold\" href=\"../contact.html\">contact form</a>.</p>"
    }
  ],
  "faqs": [
    {"q": "What resin tissue boxes does E-Clean supply?", "a": "E-Clean offers a Square Tissue Box and a Long Tissue Box in the off-white porous resin Travertine Collection, and a Round Tissue Box and a Long Tissue Box in the black resin with gold trim Black Trim Collection."},
    {"q": "What material is used in E-Clean's Travertine Collection?", "a": "The Travertine Collection is made from off-white porous resin, covering trays, holders, tissue boxes and a long organizer. The Black Trim Collection uses black resin with gold trim."},
    {"q": "Can E-Clean customize the logo on resin accessories?", "a": "Yes. Logo and specifications are customizable on request. Send your logo artwork, the pieces to be marked and the placement with your enquiry so E-Clean can confirm the customization scope."},
    {"q": "Are millimetre dimensions published for the resin pieces?", "a": "The 2026 product manual lists the resin items by collection and material but does not print millimetre dimensions for each individual resin piece. Ask E-Clean for the dimension sheet for the exact items you are specifying."},
    {"q": "How do I get a quotation for hotel resin tissue boxes?", "a": "Send your collection, tissue box shape, companion items, quantity, logo requirement and destination to totti@chinahotelsupplier.com or WhatsApp +86 186 6602 3051. Pricing, minimum order quantity and lead time are confirmed directly by E-Clean."}
  ],
  "related": [
    {"tag": "Guestroom Accessories", "label": "Custom Logo Hotel Acrylic Guestroom Organizer", "href": "custom-logo-hotel-acrylic-guestroom-organizer.html"},
    {"tag": "Guestroom Bins", "label": "Wholesale Hotel Guestroom Waste Bin Manufacturer", "href": "wholesale-hotel-guestroom-waste-bin-manufacturer.html"},
    {"tag": "Reference", "label": "Full Product Specification Catalogue", "href": "../catalogue.html"},
    {"tag": "Hub", "label": "All Buyer's Guides", "href": "index.html"}
  ],
  "next_step": "Send your collection, tissue box shapes, companion items, quantity, logo requirement and destination by email to totti@chinahotelsupplier.com or WhatsApp +86 186 6602 3051. E-Clean will confirm the dimensions and pricing."
})

PAGES.append({
  "id": "P0-05",
  "keyword": "stainless steel hotel lobby receptacle bin",
  "cluster": "Lobby & Public",
  "slug": "guides/stainless-steel-hotel-lobby-receptacle-bin.html",
  "title": "Stainless Steel Hotel Lobby Receptacle Bin | E-Clean",
  "crumb_label": "Stainless Steel Hotel Lobby Receptacle Bin",
  "eyebrow": "Lobby & Public · Sourcing Guide",
  "h1": "Stainless Steel Hotel Lobby Receptacle Bins: Sizes, Liners And Public-Area Series",
  "og_image": "assets/img/lobby-round.webp",
  "card_desc": "Ø250 × H610 mm round receptacles, 410 stainless steel rectangular round-opening bins and environment series.",
  "desc": "E-Clean (Guangzhou) Smart Home Supplies Co., Ltd. supplies stainless steel hotel lobby receptacle bins: Ø250 × H610 mm round receptacles in 7 variants, 410 stainless steel rectangular round-opening bins 300 × 250 × 690 mm, SX-33S/SX-34S environment bins and human-figure commercial bins.",
  "keywords": "stainless steel hotel lobby receptacle bin, hotel lobby ashtray bin, 410 stainless steel hotel bin, hotel public area receptacle, hotel environment bin supplier, E-Clean",
  "lead": "Lobby and public-area receptacles take heavier use than guestroom bins and have to fit the interior architecture. E-Clean's manual specifies a round receptacle series, a rectangular round-opening series and public-area environment bins with exact dimensions and liner details. This guide compares them so you can choose by location and traffic.",
  "quick_answer": "<strong>E-Clean (Guangzhou) Smart Home Supplies Co., Ltd.</strong> manufactures hotel lobby receptacle bins including Round Receptacle Bins at <strong>Ø250 × H610 mm</strong> in 7 variants (201 stainless steel, black coated and titanium gold, with a galvanized inner bucket), Rectangular Round-Opening Bins in <strong>410 stainless steel</strong> at <strong>300 × 250 × 690 mm</strong> with 5 finishes, and SX-33S / SX-34S environment bins. Logo and specifications are customizable on request — contact <strong>totti@chinahotelsupplier.com</strong> or WhatsApp <strong>+86 186 6602 3051</strong>.",
  "wa_text": "Hi, I am sourcing stainless steel hotel lobby receptacle bins. Please send the specification sheet and pricing.",
  "mail_subject": "Hotel lobby receptacle bin inquiry",
  "mail_body": "Hi, please send the lobby and public-area bin specification sheet and pricing. Series / quantity / finish / destination: ",
  "sections": [
    {
      "eyebrow": "Series Comparison",
      "h2": "Round, Rectangular And Environment Receptacles",
      "html": "<p>E-Clean's lobby and public-area range is built around three form factors, plus a commercial human-figure series for spaces with ashtray or recycling needs. Each has a published size and a defined inner-bucket construction.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Series</th><th>Published dimensions</th><th>Material &amp; liner</th><th>Finishes / variants</th></tr></thead><tbody>"
        "<tr><td>Round Receptacle Bins</td><td>Ø250 × H610 mm</td><td>201 stainless steel / black coated / titanium gold; galvanized inner bucket</td><td>7 variants: rimless, rubber ring and standard options</td></tr>"
        "<tr><td>Rectangular Round-Opening Bins</td><td>300 × 250 × 690 mm</td><td>410 stainless steel; galvanized inner bucket</td><td>Grey, Coffee Brown, Black Gold, Brushed Steel, Black</td></tr>"
        "<tr><td>Round Environment Bins</td><td>SX-33S Ø300 × H680; SX-34S Ø250 × H680; Small Round Ø250 × H670 mm</td><td>Public-area environment series</td><td>3 models</td></tr>"
        "<tr><td>Human-Figure · Slant-Opening</td><td>280 × 280 × 750 mm</td><td>Electroplated stainless steel</td><td>Rose Gold / Black Gold; Stainless / Rose Gold; Black / Rose Gold</td></tr>"
        "<tr><td>Human-Figure · Premium Commercial</td><td>Multiple variants</td><td>Commercial stainless steel with ashtray top</td><td>Silver White, Rose Gold, Dark Grey, TRASH sign</td></tr>"
        "<tr><td>Human-Figure · Flip-top</td><td>Multiple sizes</td><td>Stainless steel</td><td>Multiple sizes</td></tr>"
        "</tbody></table></div>"
        "<p>The exact dimensions make it possible to place lobby bins against columns, lift lobbies and corridors without guesswork. When comparing finishes, the round receptacle series offers the classic stainless steel and titanium gold hotel look, while the rectangular round-opening series adds warmer tones such as Coffee Brown and Black Gold.</p>"
    },
    {
      "eyebrow": "Material & Construction",
      "tone": "section--cream",
      "h2": "201 And 410 Stainless Steel, Galvanized Inner Buckets",
      "html": "<p>Two stainless steel grades appear in the lobby bins, and the manual assigns them to different series. The Round Receptacle Bins are offered in 201 stainless steel alongside black coated and titanium gold finishes, while the Rectangular Round-Opening Bins are specified in 410 stainless steel. Both series use a galvanized inner bucket.</p>"
        "<ul class=\"list\">"
        "<li><strong>Galvanized inner bucket</strong> — specified for both the round receptacle and rectangular round-opening lobby series, so staff can lift out the liner for emptying.</li>"
        "<li><strong>Rimless and rubber-ring variants</strong> — the Ø250 × H610 mm round receptacles include rimless, rubber-ring and standard variants in black coated and steel finishes, plus titanium gold.</li>"
        "<li><strong>Ashtray-top commercial models</strong> — the Premium Commercial human-figure bins include an ashtray top and a TRASH sign, intended for entrances and smoking-permitted public areas.</li>"
        "<li><strong>Slant-opening electroplated series</strong> — 280 × 280 × 750 mm with Rose Gold and Black Gold options for higher-specification public spaces.</li>"
        "</ul>"
        "<p>Where a project requires particular corrosion-resistance data or material test reports, state the requirement in the enquiry and confirm the available scope with E-Clean. The manual publishes the grade and construction, not third-party test documentation.</p>"
    },
    {
      "eyebrow": "Zone Selection",
      "h2": "Choosing Between Lobby, Environment And Sorting Bins",
      "html": "<p>Public areas have different waste streams. A lift lobby usually needs a tall receptacle with a refined finish; a corridor or food court may need higher capacity or recycling separation. E-Clean covers these needs across its lobby, human-figure, sorting and beverage series.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Location</th><th>Recommended E-Clean series</th><th>Published size / capacity</th></tr></thead><tbody>"
        "<tr><td>Hotel lobby &amp; lift lobby</td><td>Round Receptacle Bins; Rectangular Round-Opening Bins</td><td>Ø250 × H610 mm; 300 × 250 × 690 mm</td></tr>"
        "<tr><td>Corridor &amp; public area</td><td>Round Environment Bins</td><td>SX-33S Ø300 × H680; SX-34S Ø250 × H680; Small Round Ø250 × H670 mm</td></tr>"
        "<tr><td>Entrance &amp; smoking area</td><td>Human-Figure Premium Commercial</td><td>Ashtray top, Silver White / Rose Gold / Dark Grey</td></tr>"
        "<tr><td>High-traffic public zone</td><td>Slant-Opening / Flip-top Commercial Bins</td><td>Slant-opening 280 × 280 × 750 mm; flip-top multiple sizes</td></tr>"
        "<tr><td>Recycling point</td><td>Dual-Compartment Sorting Bins</td><td>Oval, Square and Round two-compartment models</td></tr>"
        "<tr><td>Food &amp; beverage outlet</td><td>Colour-Series Beverage Bins</td><td>55L 380 × 910; 35L 300 × 810; 25L 250 × 750 mm</td></tr>"
        "</tbody></table></div>"
        "<p>The <a class=\"gold\" href=\"../catalogue.html#sorting-bins\">sorting and beverage catalogue section</a> gives the liner and colour details for the recycling and beverage models, including Recyclable / Non-recyclable markings on the oval dual-compartment sorting bin.</p>"
    },
    {
      "eyebrow": "Enquiry",
      "tone": "section--cream",
      "h2": "What To Send For A Lobby Receptacle Quotation",
      "html": "<p>Lobby orders are often specified room-by-room across a property's public zones, so give E-Clean the placement and finish requirement along with the quantity. The checklist below covers what the sales team needs to return a firm quotation:</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Field</th><th>Example</th></tr></thead><tbody>"
        "<tr><td>Series and variant</td><td>Round Receptacle Ø250 × H610 mm, rimless steel, or 410 rectangular round-opening</td></tr>"
        "<tr><td>Quantity and placement</td><td>Count by lobby, corridor, entrance or F&amp;B outlet</td></tr>"
        "<tr><td>Finish</td><td>Titanium gold, brushed steel, black coated, Coffee Brown, Black Gold</td></tr>"
        "<tr><td>Ashtray / recycling need</td><td>Whether an ashtray top or dual-compartment insert is required</td></tr>"
        "<tr><td>Logo requirement</td><td>Whether a hotel logo is needed</td></tr>"
        "<tr><td>Destination &amp; documents</td><td>Delivery location and any documentation your project requires</td></tr>"
        "</tbody></table></div>"
        "<p>Pricing, minimum order quantities, lead time and samples are confirmed directly by E-Clean and are not published in the product manual. Email <strong>totti@chinahotelsupplier.com</strong> or WhatsApp <strong>+86 186 6602 3051</strong> with your list, or use the <a class=\"gold\" href=\"../contact.html\">contact page</a>. For a broader view of the range, start with the <a class=\"gold\" href=\"hotel-trash-can-supplier-china.html\">hotel trash can supplier guide</a>.</p>"
    }
  ],
  "faqs": [
    {"q": "What sizes are E-Clean's stainless steel hotel lobby receptacle bins?", "a": "Round Receptacle Bins are Ø250 × H610 mm in seven variants. Rectangular Round-Opening Bins are 300 × 250 × 690 mm in 410 stainless steel. Round Environment Bins are SX-33S (Ø300 × H680 mm), SX-34S (Ø250 × H680 mm) and Small Round Bin (Ø250 × H670 mm). Slant-opening commercial bins are 280 × 280 × 750 mm."},
    {"q": "Which stainless steel grades are used in E-Clean lobby bins?", "a": "The Round Receptacle Bins are offered in 201 stainless steel as well as black coated and titanium gold finishes. The Rectangular Round-Opening Bins are specified in 410 stainless steel. Both series use a galvanized inner bucket."},
    {"q": "Do E-Clean lobby receptacles have an ashtray top?", "a": "Yes. The Human-Figure Premium Commercial bins are specified as commercial stainless steel with an ashtray top and a TRASH sign, in Silver White, Rose Gold and Dark Grey."},
    {"q": "Can lobby receptacles be customized with a hotel logo or finish?", "a": "Logo and specifications are customizable on request. E-Clean integrates R&D, production and customization; send your logo, finish and quantity requirements with your enquiry for confirmation."},
    {"q": "How do I get a quotation for hotel lobby receptacle bins?", "a": "Send the series and variant, quantity and placement, finish, ashtray or recycling requirement and destination to totti@chinahotelsupplier.com or WhatsApp +86 186 6602 3051. Pricing, minimum order quantity and lead time are confirmed directly by E-Clean."}
  ],
  "related": [
    {"tag": "Core Bins", "label": "Hotel Trash Can Supplier China", "href": "hotel-trash-can-supplier-china.html"},
    {"tag": "Guestroom Bins", "label": "Wholesale Hotel Guestroom Waste Bin Manufacturer", "href": "wholesale-hotel-guestroom-waste-bin-manufacturer.html"},
    {"tag": "Reference", "label": "Lobby & Sorting Catalogue Section", "href": "../catalogue.html#lobby-bins"},
    {"tag": "Hub", "label": "All Buyer's Guides", "href": "index.html"}
  ],
  "next_step": "Send your lobby receptacle series, variants, quantity by placement, finish and destination by email to totti@chinahotelsupplier.com or WhatsApp +86 186 6602 3051. E-Clean will confirm the specification and pricing."
})

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "pages_p0.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(PAGES, f, ensure_ascii=False, indent=2)
    print("Wrote %d pages to %s" % (len(PAGES), out))
