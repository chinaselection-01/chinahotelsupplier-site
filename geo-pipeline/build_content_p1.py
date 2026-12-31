#!/usr/bin/env python3
"""Structured content source for E-Clean P1 buyer landing pages.
Every dimension, material, finish and product feature below is taken from the
2026 E-Clean product manual. No MOQ, lead time, price, certification or named
client is asserted.
"""
import json
import os

PAGES = []

PAGES.append({
  "id": "P1-01",
  "keyword": "hotel PU leather tissue box wholesale",
  "cluster": "Guestroom Accessories",
  "slug": "guides/hotel-pu-leather-tissue-box-wholesale.html",
  "title": "Hotel PU Leather Tissue Box Wholesale | 8 Finishes | E-Clean",
  "crumb_label": "Hotel PU Leather Tissue Box Wholesale",
  "eyebrow": "Guestroom Accessories · Wholesale Guide",
  "h1": "Hotel PU Leather Tissue Box Wholesale: Eight Finishes And Matching Sets",
  "og_image": "assets/img/leather-scene.webp",
  "card_desc": "Eight published PU leather finishes, centimetre dimensions, matching organizers and custom logo.",
  "desc": "Sourcing hotel PU leather tissue boxes wholesale? E-Clean (Guangzhou) Smart Home Supplies Co., Ltd. publishes eight finishes with dimensions, colourfast and moisture-resistant PU leather, rounded edge binding, custom logo on request and matching multi-compartment organizers from one guestroom programme.",
  "keywords": "hotel PU leather tissue box wholesale, pu leather tissue box supplier china, hotel leather tissue box manufacturer, custom logo tissue box hotel, guestroom leather organizer, E-Clean",
  "lead": "A PU leather tissue box is a small item that sits on every vanity and desk, so finish consistency and the ability to match the rest of the guestroom set matter as much as the unit itself. This guide lists the eight published finishes, their exact dimensions and the matching organizer range from the E-Clean 2026 product manual, so a purchasing team can specify a coordinated set before requesting a quotation.",
  "quick_answer": "<strong>E-Clean (Guangzhou) Smart Home Supplies Co., Ltd.</strong> supplies PU leather single tissue boxes in <strong>eight published finishes</strong> (Cream Smooth, Cream Stripe, Grey Marble, Black Cross Grain, Sage Green, Dark Green Stripe, Orange Smooth, Orange Stripe), around 21 × 13 × 9.4 cm, with colourfast, moisture-resistant, scratch-resistant PU leather, soft rounded edge binding and custom logo on request. Matching multi-compartment organizers and a hand-woven PU leather basket are available in the same programme. Send your finish list and quantity to <strong>totti@chinahotelsupplier.com</strong> or WhatsApp <strong>+86 186 6602 3051</strong> for pricing and delivery terms.",
  "wa_text": "Hi, I am sourcing hotel PU leather tissue boxes wholesale. Please send the finish list, matching organizers and quotation.",
  "mail_subject": "Hotel PU leather tissue box wholesale inquiry",
  "mail_body": "Hi, please send the PU leather tissue box specification sheet and pricing for the finishes I am considering. My quantity and destination are: ",
  "sections": [
    {
      "eyebrow": "Step 01 · Published Finishes",
      "h2": "Eight Finishes With Exact Dimensions",
      "html": "<p>The manual prints each PU leather tissue box finish with its own measured size. Most are 21.2 × 13.2 × 9.4 cm; the smooth and cross-grain versions are slightly narrower at 21 × 13 × 9.4 cm, and Black Cross Grain is 21 × 13 × 9 cm. Specifying by finish name rather than by colour alone avoids receiving the wrong texture or size across a multi-room order.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Finish</th><th>Dimensions</th><th>Visual character</th></tr></thead><tbody>"
        "<tr><td>Cream Smooth</td><td>21 × 13 × 9.4 cm</td><td>Smooth cream with dark edge trim</td></tr>"
        "<tr><td>Cream Stripe</td><td>21.2 × 13.2 × 9.4 cm</td><td>Ribbed cream texture</td></tr>"
        "<tr><td>Grey Marble</td><td>21.2 × 13.2 × 9.4 cm</td><td>Marbled grey with gold trim</td></tr>"
        "<tr><td>Black Cross Grain</td><td>21 × 13 × 9 cm</td><td>Cross-grain black with gold trim</td></tr>"
        "<tr><td>Sage Green</td><td>21.2 × 13.2 × 9.4 cm</td><td>Solid sage green with gold trim</td></tr>"
        "<tr><td>Dark Green Stripe</td><td>21.2 × 13.2 × 9.4 cm</td><td>Ribbed dark green with gold trim</td></tr>"
        "<tr><td>Orange Smooth</td><td>21 × 13.2 × 9.4 cm</td><td>Smooth orange with contrast trim</td></tr>"
        "<tr><td>Orange Stripe</td><td>21.2 × 13.2 × 9.4 cm</td><td>Ribbed orange with contrast trim</td></tr>"
        "</tbody></table></div>"
        "<p class=\"spec-notes\">All eight finishes and dimensions are printed on page 14 of the <a class=\"gold\" href=\"../catalogue.html\">E-Clean specification catalogue</a>, where the original manual page can also be opened.</p>"
    },
    {
      "eyebrow": "Step 02 · Construction",
      "tone": "section--cream",
      "h2": "Material Properties Stated In The Manual",
      "html": "<p>The product page lists six points for this series. They are worth quoting directly in an FF&E specification because they describe the finish behaviour a housekeeping team cares about in a humid bathroom or on a frequently wiped vanity.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Manual wording</th><th>What it means for specification</th></tr></thead><tbody>"
        "<tr><td>Colorfast Finish — Colour stays true</td><td>Finish is stated to hold its colour rather than fade or transfer</td></tr>"
        "<tr><td>Moisture Resistant — Humid-room ready</td><td>Suitable for guest bathrooms and humid room environments</td></tr>"
        "<tr><td>Scratch-resistant — Durable PU leather</td><td>PU leather surface selected for daily handling and wiping</td></tr>"
        "<tr><td>Rounded Trim — Soft edge binding</td><td>Soft bound edges around the box and opening</td></tr>"
        "<tr><td>Matching Collection — Coordinated colors</td><td>Finishes are designed to be specified with the matching leather organizer range</td></tr>"
        "<tr><td>Custom Logo — Logo on request</td><td>Hotel logo customization handled on request</td></tr>"
        "</tbody></table></div>"
        "<p>Test reports and material certifications are not listed in the product manual. If your project requires specific documentation, state the requirement in your enquiry and confirm the available scope with E-Clean directly before ordering.</p>"
    },
    {
      "eyebrow": "Step 03 · Matching Programme",
      "h2": "Coordinate The Tissue Box With Organizers And Baskets",
      "html": "<p>The leather tissue box is not sold as an isolated item in the manual. Page 15 shows matching full sets, divided storage pieces and a hand-woven tote basket, which lets a hotel specify one material language across the desk, vanity and minibar area.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Item</th><th>Dimensions / Detail</th></tr></thead><tbody>"
        "<tr><td>Matching Full Sets</td><td>Cream &amp; Walnut Set / Grey Set — complete guestroom leather collection</td></tr>"
        "<tr><td>Dark Grey Organizer</td><td>26 × 17 × 13 cm</td></tr>"
        "<tr><td>Black 2-compartment</td><td>29 × 13 × 10 cm</td></tr>"
        "<tr><td>Black Drawer Organizer</td><td>25 × 13.5 × 11 cm</td></tr>"
        "<tr><td>Cream Organizer</td><td>25 × 13.6 × 10.2 cm</td></tr>"
        "<tr><td>Orange Organizer</td><td>29.6 × 13.6 × 10.2 cm</td></tr>"
        "<tr><td>Cement Grey Organizer</td><td>25 × 13.6 × 10.2 cm</td></tr>"
        "<tr><td>Woven Storage Basket</td><td>40 × 25 × 21 cm · Hand-woven PU leather tote basket</td></tr>"
        "</tbody></table></div>"
        "<p>For a full guestroom programme, the leather items sit alongside E-Clean's <a class=\"gold\" href=\"hotel-resin-tissue-box-supplier.html\">resin tissue boxes</a> and <a class=\"gold\" href=\"custom-logo-hotel-acrylic-guestroom-organizer.html\">acrylic organizers</a>, giving the buyer three material routes under one supplier. Mixing a leather tissue box on the desk with a resin tissue box in the bathroom is a common way to differentiate zones while keeping a single point of contact.</p>"
    },
    {
      "eyebrow": "Step 04 · Customization",
      "tone": "section--cream",
      "h2": "Logo And Finish Customization",
      "html": "<p>Custom logo is stated on the leather tissue box page as \"Logo on request\", and the company profile describes E-Clean as a manufacturer integrating R&amp;D, production and customization. For a branded hotel rollout, that means the tissue box can carry the property mark rather than a generic blank cover.</p>"
        "<ul class=\"list\">"
        "<li><strong>Logo</strong> — state the logo artwork, preferred placement and marking method in the enquiry; E-Clean confirms the feasible approach for the chosen finish.</li>"
        "<li><strong>Finish selection</strong> — pick one of the eight published finishes or request a custom specification to match an existing FF&amp;E palette.</li>"
        "<li><strong>Set composition</strong> — combine the tissue box with a matching organizer or full set so every piece shares the same leather and trim.</li>"
        "<li><strong>Coordinated bins</strong> — add <a class=\"gold\" href=\"wholesale-hotel-guestroom-waste-bin-manufacturer.html\">guestroom waste bins</a> from the same supplier to complete the room package.</li>"
        "</ul>"
    },
    {
      "eyebrow": "Step 05 · Enquiry",
      "h2": "What To Send For A Wholesale Quotation",
      "html": "<p>A complete brief gets a usable answer faster than a general price request. Send these six items and E-Clean can match the finishes and confirm the commercial terms that are not published in the manual.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>#</th><th>What to send</th><th>Why it is needed</th></tr></thead><tbody>"
        "<tr><td>1</td><td>Finish name or names from the eight published options</td><td>Locks texture, colour and exact dimensions</td></tr>"
        "<tr><td>2</td><td>Quantity by finish</td><td>Used to prepare the wholesale quotation</td></tr>"
        "<tr><td>3</td><td>Whether matching organizers or full sets are needed</td><td>Defines the scope of the guestroom set</td></tr>"
        "<tr><td>4</td><td>Logo artwork and placement</td><td>Defines customization scope</td></tr>"
        "<tr><td>5</td><td>Destination and required documents</td><td>Used for the delivery plan and any documentation scope</td></tr>"
        "<tr><td>6</td><td>Target room count and project schedule</td><td>Helps E-Clean propose a consistent supply plan</td></tr>"
        "</tbody></table></div>"
        "<p>Prices, minimum order quantities, delivery times, samples and documentation are confirmed by E-Clean against your brief — the product manual does not publish them, and this guide deliberately does not guess them. See the <a class=\"gold\" href=\"../customization.html\">customization page</a> for the four customization levers, or open the <a class=\"gold\" href=\"../contact.html\">contact page</a> to send the brief by form, email or WhatsApp.</p>"
    }
  ],
  "faqs": [
    {"q": "How many PU leather tissue box finishes does E-Clean publish?", "a": "Eight finishes are shown on page 14 of the 2026 manual: Cream Smooth, Cream Stripe, Grey Marble, Black Cross Grain, Sage Green, Dark Green Stripe, Orange Smooth and Orange Stripe."},
    {"q": "What are the dimensions of the PU leather tissue boxes?", "a": "Most finishes measure 21.2 × 13.2 × 9.4 cm. Cream Smooth and Orange Smooth measure 21 × 13 × 9.4 cm, and Black Cross Grain measures 21 × 13 × 9 cm."},
    {"q": "Are the PU leather tissue boxes suitable for humid guest bathrooms?", "a": "The manual describes the series as moisture resistant and humid-room ready, with a colorfast finish that stays true and a scratch-resistant durable PU leather surface."},
    {"q": "Can E-Clean add a hotel logo to the PU leather tissue box?", "a": "Yes. Custom logo is listed as logo on request on the leather tissue box page. Send your logo artwork and preferred placement with your enquiry so E-Clean can confirm the marking method."},
    {"q": "Does E-Clean supply matching guestroom leather organizers?", "a": "Yes. Page 15 of the manual shows matching full sets (Cream and Walnut Set, Grey Set), multi-compartment organizers in several sizes and a hand-woven PU leather tote basket measuring 40 × 25 × 21 cm."}
  ],
  "related": [
    {"tag": "Guestroom Accessories", "label": "Hotel Resin Tissue Box Supplier", "href": "hotel-resin-tissue-box-supplier.html"},
    {"tag": "Customization", "label": "OEM ODM Hotel Guestroom Accessories from China", "href": "oem-odm-hotel-guestroom-accessories-china.html"},
    {"tag": "Guestroom Accessories", "label": "Custom Logo Hotel Acrylic Guestroom Organizer", "href": "custom-logo-hotel-acrylic-guestroom-organizer.html"},
    {"tag": "Reference", "label": "Full Product Specification Catalogue", "href": "../catalogue.html"},
    {"tag": "Hub", "label": "All Buyer's Guides", "href": "index.html"}
  ],
  "next_step": "Send your chosen finishes, quantity by finish, organizer requirements and logo artwork by email to totti@chinahotelsupplier.com or WhatsApp +86 186 6602 3051. E-Clean will confirm the specification, pricing and delivery terms for your project."
})

PAGES.append({
  "id": "P1-02",
  "keyword": "hotel swing top bin stainless steel supplier",
  "cluster": "Core Bins",
  "slug": "guides/hotel-swing-top-bin-stainless-steel-supplier.html",
  "title": "Hotel Swing-Top & Pedal Bin Stainless Steel Supplier | E-Clean",
  "crumb_label": "Hotel Swing-Top and Pedal Bin Stainless Steel Supplier",
  "eyebrow": "Core Bins · Covered Series Guide",
  "h1": "Hotel Swing-Top And Pedal Bin Stainless Steel Supplier: Covered Series Specifications",
  "og_image": "assets/img/swing-7l-silver.webp",
  "card_desc": "7L, 10L and 15L swing-top bins plus 5L and 12L hands-free pedal bins in stainless steel.",
  "desc": "Looking for a hotel swing-top and pedal bin stainless steel supplier? E-Clean (Guangzhou) Smart Home Supplies Co., Ltd. publishes a covered stainless steel series with 7L, 10L and 15L swing-top bins in black, silver and gold finishes, plus 5L and 12L pedal versions in stainless steel and black.",
  "keywords": "hotel swing top bin stainless steel supplier, hotel pedal bin manufacturer china, covered hotel waste bin stainless steel, swing lid hotel bin, hands free hotel pedal bin, E-Clean",
  "lead": "Covered bins are specified when a guest room or public washroom needs the waste out of sight. The E-Clean 2026 manual groups swing-top and pedal models into one covered stainless steel series with published capacities and selected dimensions. This guide lays out the exact variants so a buyer can choose between a swing lid and a foot pedal by room type before requesting a quotation.",
  "quick_answer": "<strong>E-Clean (Guangzhou) Smart Home Supplies Co., Ltd.</strong> supplies a covered stainless steel series with <strong>swing-top bins</strong> in 7L Black and Silver (Ø200 × H250 mm), 10L Gold (Ø200 × H310 mm), 10L Silver and Black, and 15L Silver and Gold, plus <strong>pedal bins</strong> in 5L and 12L with stainless steel or black finishes. The company operates two production bases in Guangzhou and Qingyuan and an office and warehouse in Shaxi, Panyu. Send your model list and quantity to <strong>totti@chinahotelsupplier.com</strong> or WhatsApp <strong>+86 186 6602 3051</strong> for pricing and delivery terms.",
  "wa_text": "Hi, I am sourcing hotel swing-top and pedal stainless steel bins. Please send the specification sheet and quotation.",
  "mail_subject": "Hotel swing-top and pedal bin inquiry",
  "mail_body": "Hi, please send the specification sheet and pricing for the covered stainless steel bin series. My quantity and destination are: ",
  "sections": [
    {
      "eyebrow": "Step 01 · Swing-Top Variants",
      "h2": "Swing-Top Capacities, Finishes And Published Sizes",
      "html": "<p>The swing-top range covers three capacities and three finishes. Where the manual prints a diameter and height, it is listed below; where no dimension is printed, that is marked plainly rather than estimated. Ask E-Clean for the drawing of any variant before reserving floor space in an FF&amp;E schedule.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Model</th><th>Published dimension</th><th>Material</th></tr></thead><tbody>"
        "<tr><td>7L · Black swing-top</td><td>Ø200 × H250 mm</td><td>Stainless steel</td></tr>"
        "<tr><td>7L · Silver swing-top</td><td>Ø200 × H250 mm</td><td>Stainless steel</td></tr>"
        "<tr><td>10L · Gold swing-top</td><td>Ø200 × H310 mm</td><td>Stainless steel</td></tr>"
        "<tr><td>10L · Silver swing-top</td><td>Dimensions not printed in manual</td><td>Stainless steel</td></tr>"
        "<tr><td>10L · Black swing-top</td><td>Dimensions not printed in manual</td><td>Stainless steel</td></tr>"
        "<tr><td>15L · Silver swing-top</td><td>Dimensions not printed in manual</td><td>Stainless steel</td></tr>"
        "<tr><td>15L · Gold swing-top</td><td>Dimensions not printed in manual</td><td>Stainless steel</td></tr>"
        "</tbody></table></div>"
        "<p class=\"spec-notes\">Page 6 of the <a class=\"gold\" href=\"../catalogue.html\">E-Clean specification catalogue</a> shows the full swing-top line alongside the original manual page. A swing-top lid lets a user drop waste in with one hand and keeps the opening covered between uses.</p>"
    },
    {
      "eyebrow": "Step 02 · Pedal Variants",
      "tone": "section--cream",
      "h2": "Hands-Free Pedal Bins In 5L And 12L",
      "html": "<p>Two pedal versions complete the covered series: a 5L and a 12L option, each available in stainless steel and black. A foot pedal is the usual specification where guests or staff prefer not to touch the lid, such as a bathroom vanity or a food and beverage prep area.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Type</th><th>Capacity</th><th>Finish</th><th>Operation</th></tr></thead><tbody>"
        "<tr><td>Pedal</td><td>5L</td><td>Stainless steel</td><td>Foot pedal lid</td></tr>"
        "<tr><td>Pedal</td><td>12L</td><td>Stainless steel</td><td>Foot pedal lid</td></tr>"
        "<tr><td>Pedal</td><td>5L</td><td>Black</td><td>Foot pedal lid</td></tr>"
        "<tr><td>Pedal</td><td>12L</td><td>Black</td><td>Foot pedal lid</td></tr>"
        "</tbody></table></div>"
        "<p>The manual does not print millimetre dimensions for the pedal models, so confirm exact height and footprint with E-Clean when planning tight vanity or cabinet openings. The same manual lists 5L and 12L as the two published capacities for this style, which covers a compact bathroom bin and a larger washroom or suite bin from one model family.</p>"
    },
    {
      "eyebrow": "Step 03 · Selection",
      "h2": "Covered, Open-Top Or Lobby: Choosing The Right Series",
      "html": "<p>E-Clean organizes its bins by opening style as well as by zone. Comparing the covered series against the open-top and lobby ranges makes it easier to hold one visual standard across a whole property without using the same capacity everywhere.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Opening style</th><th>E-Clean series</th><th>Published capacities / size</th><th>Typical placement</th></tr></thead><tbody>"
        "<tr><td>Swing-top</td><td>Swing-top stainless steel</td><td>7L, 10L, 15L</td><td>Guest room, bathroom, suite</td></tr>"
        "<tr><td>Foot pedal</td><td>Pedal stainless steel</td><td>5L, 12L</td><td>Bathroom, washroom, F&amp;B prep</td></tr>"
        "<tr><td>Open-top</td><td>201 stainless steel round</td><td>8L to 22L (Ø200 × H250 to Ø243 × H500 mm)</td><td>Guest room, corridor</td></tr>"
        "<tr><td>Coated round</td><td>Guest Room Cans</td><td>Ø225 × H265 mm, 8 finishes</td><td>Guest room with colour schedule</td></tr>"
        "<tr><td>Receptacle</td><td>Round lobby receptacle</td><td>Ø250 × H610 mm</td><td>Lobby and public corridor</td></tr>"
        "</tbody></table></div>"
        "<p>One practical approach is to standardize on a 5L or 7L covered bin in standard rooms, a 10L or 12L covered bin in suites and washrooms, and a larger <a class=\"gold\" href=\"stainless-steel-hotel-lobby-receptacle-bin.html\">lobby receptacle</a> in public zones. If your room finish schedule calls for coloured or wood-grain coatings instead of stainless steel, the <a class=\"gold\" href=\"wholesale-hotel-guestroom-waste-bin-manufacturer.html\">guestroom waste bin guide</a> covers those coated series.</p>"
    },
    {
      "eyebrow": "Step 04 · Customization",
      "tone": "section--cream",
      "h2": "Finish And Specification Customization",
      "html": "<p>E-Clean describes itself as a manufacturer integrating R&amp;D, production and customization, with logo and specifications customizable on request. For the covered series, the published finishes already span brushed stainless steel, black and titanium gold tones; a project can also request a custom specification if the metalwork or bathroom fittings use a different finish.</p>"
        "<ul class=\"list\">"
        "<li><strong>Finish</strong> — specify silver, black, gold or a custom surface treatment to match door hardware and bathroom fittings.</li>"
        "<li><strong>Capacity</strong> — choose from 5L, 7L, 10L, 12L and 15L according to room category.</li>"
        "<li><strong>Logo</strong> — state the logo requirement and placement if the property wants branded bins.</li>"
        "<li><strong>One-stop programme</strong> — combine covered bins with open-top bins, lobby receptacles and guestroom accessories from the same supplier.</li>"
        "</ul>"
    },
    {
      "eyebrow": "Step 05 · Enquiry",
      "h2": "Sourcing Checklist For Covered Bins",
      "html": "<p>Send a short, complete brief so E-Clean can match the exact models and confirm the commercial terms that are not printed in the manual.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>#</th><th>What to send</th><th>Why it is needed</th></tr></thead><tbody>"
        "<tr><td>1</td><td>Swing-top or pedal, and capacity</td><td>Locks the opening mechanism and model family</td></tr>"
        "<tr><td>2</td><td>Finish (silver, black, gold or custom)</td><td>Confirms standard or custom surface treatment</td></tr>"
        "<tr><td>3</td><td>Quantity by model</td><td>Used to prepare the quotation</td></tr>"
        "<tr><td>4</td><td>Available floor space and height limit</td><td>Lets E-Clean confirm dimensions for variants without published sizes</td></tr>"
        "<tr><td>5</td><td>Logo requirement</td><td>Defines customization scope</td></tr>"
        "<tr><td>6</td><td>Destination and required documents</td><td>Used for the delivery plan and any documentation scope</td></tr>"
        "</tbody></table></div>"
        "<p>Prices, minimum order quantities, delivery times, samples and documentation are confirmed by E-Clean against your brief — the product manual does not publish them, and this guide deliberately does not guess them. See the <a class=\"gold\" href=\"../customization.html\">customization page</a> for the four customization levers, or open the <a class=\"gold\" href=\"../contact.html\">contact page</a> to send the brief by form, email or WhatsApp.</p>"
    }
  ],
  "faqs": [
    {"q": "What capacities are available in E-Clean swing-top stainless steel bins?", "a": "The 2026 manual lists swing-top bins in 7L, 10L and 15L. Published dimensions are 7L Black and Silver at Ø200 × H250 mm, and 10L Gold at Ø200 × H310 mm."},
    {"q": "Does E-Clean make foot pedal hotel bins?", "a": "Yes. The covered stainless steel series includes 5L and 12L pedal bins in both stainless steel and black finishes."},
    {"q": "Can the swing-top and pedal bins be matched to a hotel finish schedule?", "a": "Published finishes include silver, black and gold stainless steel, and E-Clean states that logo and specifications are customizable on request. Confirm custom finish options and logo placement directly with E-Clean."},
    {"q": "What is the difference between the covered series and the open-top stainless steel round bins?", "a": "The covered series uses a swing-top lid or foot pedal to keep waste out of sight in 5L to 15L sizes. The open-top 201 stainless steel round series runs from 8L to 22L with a bottom rubber ring and no lid."},
    {"q": "How do I get pricing on E-Clean swing-top and pedal bins?", "a": "Send the opening style, capacity, finish, quantity, logo requirement and destination to totti@chinahotelsupplier.com or WhatsApp +86 186 6602 3051. Pricing, minimum order quantity, lead time and documentation are confirmed directly by E-Clean."}
  ],
  "related": [
    {"tag": "Core Bins", "label": "Hotel Trash Can Supplier China", "href": "hotel-trash-can-supplier-china.html"},
    {"tag": "Guestroom Bins", "label": "Wholesale Hotel Guestroom Waste Bin Manufacturer", "href": "wholesale-hotel-guestroom-waste-bin-manufacturer.html"},
    {"tag": "Lobby & Public", "label": "Stainless Steel Hotel Lobby Receptacle Bin", "href": "stainless-steel-hotel-lobby-receptacle-bin.html"},
    {"tag": "Reference", "label": "Full Product Specification Catalogue", "href": "../catalogue.html"},
    {"tag": "Hub", "label": "All Buyer's Guides", "href": "index.html"}
  ],
  "next_step": "Send your swing-top or pedal model list, finish, quantity and destination by email to totti@chinahotelsupplier.com or WhatsApp +86 186 6602 3051. E-Clean will confirm the specification, pricing and delivery terms for your project."
})

PAGES.append({
  "id": "P1-03",
  "keyword": "hotel dual compartment recycling bin manufacturer",
  "cluster": "Sorting & Beverage",
  "slug": "guides/hotel-dual-compartment-recycling-bin-manufacturer.html",
  "title": "Hotel Dual-Compartment Recycling Bin Manufacturer | E-Clean",
  "crumb_label": "Hotel Dual-Compartment Recycling Bin Manufacturer",
  "eyebrow": "Sorting & Beverage · Recycling Guide",
  "h1": "Hotel Dual-Compartment Recycling Bin Manufacturer: Three Shapes And Sorting Marks",
  "og_image": "assets/img/sorting-dual.webp",
  "card_desc": "Oval, square and round dual-compartment sorting bins with recycling marks and colour coding.",
  "desc": "Sourcing hotel dual-compartment recycling bins? E-Clean (Guangzhou) Smart Home Supplies Co., Ltd. publishes three dual-compartment shapes — oval in orange and dark green, square in black and grey, and round with a black body and grey inner — with sorting markings, two-compartment inserts and custom logo on request.",
  "keywords": "hotel dual compartment recycling bin manufacturer, hotel recycling bin supplier china, two compartment hotel waste bin, hotel sorting bin manufacturer, recyclable non recyclable hotel bin, E-Clean",
  "lead": "A recycling bin only works if guests understand which side to use. E-Clean's 2026 manual shows three dual-compartment designs with printed sorting marks and pictograms, so a property can choose a shape and colour code that fits its corridor, lobby or F&amp;B area. This guide lays out what is actually printed on each model and what to confirm before ordering.",
  "quick_answer": "<strong>E-Clean (Guangzhou) Smart Home Supplies Co., Ltd.</strong> manufactures three <strong>dual-compartment sorting bins</strong>: an Oval Dual-Compartment in Orange and Dark Green marked Non-Recyclable and Recyclable, a Square Dual-Compartment in Black and Grey with a two-compartment insert and waste pictograms, and a Round Dual-Compartment with a Black Body and Grey Inner insert. Logo and specifications are customizable on request. Send your model list and quantity to <strong>totti@chinahotelsupplier.com</strong> or WhatsApp <strong>+86 186 6602 3051</strong> for pricing and delivery terms.",
  "wa_text": "Hi, I am sourcing hotel dual-compartment recycling bins. Please send the specification sheet and quotation.",
  "mail_subject": "Hotel dual-compartment recycling bin inquiry",
  "mail_body": "Hi, please send the specification sheet and pricing for the dual-compartment sorting bins. My quantity and destination are: ",
  "sections": [
    {
      "eyebrow": "Step 01 · Three Published Models",
      "h2": "Oval, Square And Round Dual-Compartment Bins",
      "html": "<p>Page 11 of the manual shows all three forms side by side. Each separates two waste streams in one body, but they differ in how the split and the sorting marks are presented. Note that the manual does not print millimetre dimensions for these three models, so request the drawing before finalizing a floor plan.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Model</th><th>Colours</th><th>Sorting detail shown</th><th>Dimensions</th></tr></thead><tbody>"
        "<tr><td>Oval Dual-Compartment</td><td>Orange · Dark Green</td><td>Printed Non-Recyclable and Recyclable marks with recycling arrows</td><td>Not printed in manual</td></tr>"
        "<tr><td>Square Dual-Compartment</td><td>Black · Grey</td><td>Two-compartment grey insert, bottle / paper / cup pictograms, recycling logo</td><td>Not printed in manual</td></tr>"
        "<tr><td>Round Dual-Compartment</td><td>Black Body · Grey Inner</td><td>Two-compartment grey inner insert with divider, bottle / paper / cup pictograms</td><td>Not printed in manual</td></tr>"
        "</tbody></table></div>"
        "<p class=\"spec-notes\">The oval model uses a two-tone outer body to signal the split, while the square and round models pair a dark outer shell with a grey divided insert. All three appear on page 11 of the <a class=\"gold\" href=\"../catalogue.html\">E-Clean specification catalogue</a>, with the original manual page linked there.</p>"
    },
    {
      "eyebrow": "Step 02 · Sorting Clarity",
      "h2": "How The Markings Support Guest Use",
      "html": "<p>Sorting signs are the functional part of a recycling bin. The manual's oval model prints \"Non-Recyclable\" on the orange half and \"Recyclable\" with a recycling symbol on the dark green half, giving a direct text-and-colour cue. The square and round models instead carry pictograms of a bottle, a paper or carton item and a cup, plus a recycling symbol on the insert.</p>"
        "<ul class=\"list\">"
        "<li><strong>Colour coding</strong> — orange and dark green on the oval model give a high-contrast two-stream signal; black and grey on the square and round models suit a more muted lobby or corridor palette.</li>"
        "<li><strong>Text marks</strong> — the oval bin states Non-Recyclable and Recyclable directly on the front, which reduces ambiguity where guests do not read pictograms.</li>"
        "<li><strong>Pictograms</strong> — the square and round bins show bottle, paper and cup icons to indicate accepted recyclable items.</li>"
        "<li><strong>Custom marks</strong> — logo and specifications are customizable on request, so a property can discuss localized labels or its own sorting wording with E-Clean.</li>"
        "</ul>"
    },
    {
      "eyebrow": "Step 03 · Full Waste Station",
      "tone": "section--cream",
      "h2": "Pair Sorting Bins With Beverage And Accent Colour Bins",
      "html": "<p>The same manual page groups the sorting bins with a coloured <strong>beverage waste series</strong> and two <strong>accent colour bins</strong>, letting a hotel or property manager build a consistent public-area waste station from one supplier.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Series</th><th>Model / Finish</th><th>Published size</th><th>Inner liner</th></tr></thead><tbody>"
        "<tr><td>Beverage Bins (Color Series)</td><td>Large 55L · Dark Green</td><td>380 × 910 mm</td><td>Plastic inner liner</td></tr>"
        "<tr><td>Beverage Bins (Color Series)</td><td>Medium 35L · White</td><td>300 × 810 mm</td><td>Plastic inner liner</td></tr>"
        "<tr><td>Beverage Bins (Color Series)</td><td>Small 25L · Orange</td><td>250 × 750 mm</td><td>Galvanized inner liner</td></tr>"
        "<tr><td>Accent Color Bins</td><td>Grey Square Bin · Yellow Trim</td><td>Not printed in manual</td><td>Contrast rim finish</td></tr>"
        "<tr><td>Accent Color Bins</td><td>Blue Round Bin · Brown Trim</td><td>Not printed in manual</td><td>Contrast rim finish</td></tr>"
        "</tbody></table></div>"
        "<p>See the <a class=\"gold\" href=\"hotel-beverage-bin-55l-supplier.html\">beverage bin guide</a> for the capacity and liner details of the 55L / 35L / 25L series, or the <a class=\"gold\" href=\"stainless-steel-hotel-lobby-receptacle-bin.html\">lobby receptacle guide</a> for stainless steel public-area options.</p>"
    },
    {
      "eyebrow": "Step 04 · Customization",
      "h2": "Custom Logo, Colour And Specifications",
      "html": "<p>E-Clean is a Guangzhou-based manufacturer integrating R&amp;D, production and customization, supplying star hotels, property enterprises and hotel supplies distributors at home and abroad. The company states that logo and specifications are customizable on request.</p>"
        "<ul class=\"list\">"
        "<li><strong>Logo and labels</strong> — state whether you need a property logo, localized sorting text or custom pictograms.</li>"
        "<li><strong>Colour</strong> — standard published colourways are listed above; custom colour specifications can be requested.</li>"
        "<li><strong>Dimensions</strong> — because the three dual-compartment models have no printed dimensions, confirm exact sizes and the insert layout before placing them in a corridor or lift lobby.</li>"
        "<li><strong>One-stop supply</strong> — sorting bins, beverage bins, lobby receptacles and guestroom accessories can be sourced together under one specification programme.</li>"
        "</ul>"
    },
    {
      "eyebrow": "Step 05 · Enquiry",
      "tone": "section--cream",
      "h2": "Sourcing Checklist For Recycling Bins",
      "html": "<p>Send these six items to E-Clean to get a usable quotation and drawing confirmation.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>#</th><th>What to send</th><th>Why it is needed</th></tr></thead><tbody>"
        "<tr><td>1</td><td>Preferred shape (oval, square or round)</td><td>Determines the insert style and sorting marks</td></tr>"
        "<tr><td>2</td><td>Quantity by model</td><td>Used to prepare the quotation</td></tr>"
        "<tr><td>3</td><td>Sorting label language or pictogram requirement</td><td>Defines the marking specification</td></tr>"
        "<tr><td>4</td><td>Logo requirement</td><td>Defines customization scope</td></tr>"
        "<tr><td>5</td><td>Available floor space</td><td>Lets E-Clean confirm dimensions not printed in the manual</td></tr>"
        "<tr><td>6</td><td>Destination and required documents</td><td>Used for the delivery plan and any documentation scope</td></tr>"
        "</tbody></table></div>"
        "<p>Prices, minimum order quantities, delivery times, samples and documentation are confirmed by E-Clean against your brief — the product manual does not publish them, and this guide deliberately does not guess them. See the <a class=\"gold\" href=\"../customization.html\">customization page</a> for the four customization levers, or open the <a class=\"gold\" href=\"../contact.html\">contact page</a> to send the brief by form, email or WhatsApp.</p>"
    }
  ],
  "faqs": [
    {"q": "What dual-compartment recycling bins does E-Clean offer?", "a": "The 2026 manual shows three: an Oval Dual-Compartment in Orange and Dark Green, a Square Dual-Compartment in Black and Grey, and a Round Dual-Compartment with a Black Body and Grey Inner."},
    {"q": "Are the recycling markings printed on the bins?", "a": "Yes. The oval bin shows Non-Recyclable and Recyclable text with recycling symbols, while the square and round bins show bottle, paper and cup pictograms with a recycling symbol on the grey insert."},
    {"q": "Are dimensions published for the dual-compartment sorting bins?", "a": "No. Page 11 of the manual does not print millimetre dimensions for the three dual-compartment models. Request the exact sizes and insert layout from E-Clean before finalizing a floor plan."},
    {"q": "Can E-Clean customize the sorting labels or hotel logo?", "a": "Logo and specifications are customizable on request. State your label language, pictogram or logo requirements in the enquiry and confirm the feasible marking method with E-Clean."},
    {"q": "Does E-Clean also supply beverage bins for the same waste station?", "a": "Yes. The same page shows a colour-series beverage bin range in 55L Dark Green, 35L White and 25L Orange, with published dimensions and inner liners."}
  ],
  "related": [
    {"tag": "Sorting & Beverage", "label": "Hotel Beverage Bin 55L / 35L / 25L Supplier", "href": "hotel-beverage-bin-55l-supplier.html"},
    {"tag": "Lobby & Public", "label": "Stainless Steel Hotel Lobby Receptacle Bin", "href": "stainless-steel-hotel-lobby-receptacle-bin.html"},
    {"tag": "Customization", "label": "OEM ODM Hotel Guestroom Accessories from China", "href": "oem-odm-hotel-guestroom-accessories-china.html"},
    {"tag": "Reference", "label": "Full Product Specification Catalogue", "href": "../catalogue.html"},
    {"tag": "Hub", "label": "All Buyer's Guides", "href": "index.html"}
  ],
  "next_step": "Send your preferred sorting bin shape, quantity, label or logo requirement and destination by email to totti@chinahotelsupplier.com or WhatsApp +86 186 6602 3051. E-Clean will confirm the dimensions, pricing and delivery terms for your project."
})

PAGES.append({
  "id": "P1-04",
  "keyword": "hotel beverage bin 55L supplier",
  "cluster": "Sorting & Beverage",
  "slug": "guides/hotel-beverage-bin-55l-supplier.html",
  "title": "Hotel Beverage Bin 55L / 35L / 25L Supplier | E-Clean",
  "crumb_label": "Hotel Beverage Bin 55L / 35L / 25L Supplier",
  "eyebrow": "Sorting & Beverage · Capacity Guide",
  "h1": "Hotel Beverage Bin 55L / 35L / 25L Supplier: Sizes, Colours And Inner Liners",
  "og_image": "assets/img/beverage-color.webp",
  "card_desc": "55L dark green, 35L white and 25L orange beverage bins with published dimensions and liner types.",
  "desc": "Looking for a hotel beverage bin 55L supplier? E-Clean (Guangzhou) Smart Home Supplies Co., Ltd. publishes a colour-series beverage waste range in 55L Dark Green (380 × 910 mm), 35L White (300 × 810 mm) and 25L Orange (250 × 750 mm), with plastic or galvanized inner liners and custom logo on request.",
  "keywords": "hotel beverage bin 55L supplier, hotel beverage waste bin manufacturer china, 55L 35L 25L hotel bin, colored beverage bin hotel, large capacity hotel waste bin, E-Clean",
  "lead": "Food and beverage outlets generate a different waste profile from guest rooms: higher volume, more cups and bottles, and a need for bins that read clearly from across a lobby or pool deck. E-Clean's 2026 manual publishes a three-size colour-series beverage range with millimetre dimensions and liner details. This guide gives the exact figures so an F&amp;B or property team can plan capacity and placement before requesting a quotation.",
  "quick_answer": "<strong>E-Clean (Guangzhou) Smart Home Supplies Co., Ltd.</strong> supplies a colour-series beverage bin range in three published sizes: <strong>55L Dark Green (380 × 910 mm, plastic inner liner)</strong>, <strong>35L White (300 × 810 mm, plastic inner liner)</strong> and <strong>25L Orange (250 × 750 mm, galvanized inner liner)</strong>. The company operates two production bases in Guangzhou and Qingyuan plus an office and warehouse in Shaxi, Panyu, and offers custom logo and specifications on request. Send your model list and quantity to <strong>totti@chinahotelsupplier.com</strong> or WhatsApp <strong>+86 186 6602 3051</strong> for pricing and delivery terms.",
  "wa_text": "Hi, I am sourcing hotel beverage bins in 55L, 35L and 25L. Please send the specification sheet and quotation.",
  "mail_subject": "Hotel beverage bin 55L / 35L / 25L inquiry",
  "mail_body": "Hi, please send the specification sheet and pricing for the beverage bin colour series. My quantity and destination are: ",
  "sections": [
    {
      "eyebrow": "Step 01 · Published Capacities",
      "h2": "55L, 35L And 25L With Exact Dimensions And Liners",
      "html": "<p>Each size in the beverage colour series is tied to a specific body colour, footprint and inner liner in the manual. That makes it straightforward to specify by capacity without guessing which liner comes with which model.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Model</th><th>Colour</th><th>Dimensions</th><th>Inner liner</th></tr></thead><tbody>"
        "<tr><td>Large 55L</td><td>Dark Green</td><td>380 × 910 mm</td><td>Plastic inner liner</td></tr>"
        "<tr><td>Medium 35L</td><td>White</td><td>300 × 810 mm</td><td>Plastic inner liner</td></tr>"
        "<tr><td>Small 25L</td><td>Orange</td><td>250 × 750 mm</td><td>Galvanized inner liner</td></tr>"
        "</tbody></table></div>"
        "<p class=\"spec-notes\">All three sizes, colours, dimensions and liner types are printed on page 11 of the <a class=\"gold\" href=\"../catalogue.html\">E-Clean specification catalogue</a>. The round-topped body has a top opening for dropping in cups and bottles, and a dark base band.</p>"
    },
    {
      "eyebrow": "Step 02 · Capacity Planning",
      "tone": "section--cream",
      "h2": "Matching Volume To The F&B Zone",
      "html": "<p>The three sizes form a simple tier: 25L for smaller counters or corners, 35L for mid-traffic areas, and 55L for high-volume collection points. Because the heights differ by roughly 10 cm between steps (750 mm, 810 mm, 910 mm), the series can be lined up in one colour-coded run without looking mismatched.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Capacity</th><th>Footprint</th><th>Height</th><th>Planning note</th></tr></thead><tbody>"
        "<tr><td>25L Orange</td><td>250 × 250 mm footprint area</td><td>750 mm</td><td>Compact footprint, galvanized inner liner</td></tr>"
        "<tr><td>35L White</td><td>300 × 300 mm footprint area</td><td>810 mm</td><td>Mid-size, plastic inner liner</td></tr>"
        "<tr><td>55L Dark Green</td><td>380 × 380 mm footprint area</td><td>910 mm</td><td>Highest capacity in this range, plastic inner liner</td></tr>"
        "</tbody></table></div>"
        "<p>Where a property wants distinct colour signals for different waste streams, the dark green, white and orange bodies already provide three visual codes. For text-based recycling labels rather than colour-only cues, the <a class=\"gold\" href=\"hotel-dual-compartment-recycling-bin-manufacturer.html\">dual-compartment sorting guide</a> covers E-Clean's labelled recycling models.</p>"
    },
    {
      "eyebrow": "Step 03 · Inner Liners",
      "h2": "Plastic Versus Galvanized Inner Liner As Published",
      "html": "<p>The manual states the liner type per size: the 55L and 35L models use a plastic inner liner, while the 25L model uses a galvanized inner liner. That distinction is printed directly under each product, so a buyer can specify the exact model rather than assume all three sizes share the same construction.</p>"
        "<ul class=\"list\">"
        "<li><strong>55L and 35L</strong> — plastic inner liner, removable for emptying and cleaning.</li>"
        "<li><strong>25L</strong> — galvanized inner liner, specified for the smallest size in the series.</li>"
        "<li><strong>Related accent models</strong> — the same manual page also shows a Grey Square Bin with Yellow Trim and a Blue Round Bin with Brown Trim for properties that want a contrast rim rather than a full colour body. Dimensions are not printed for those two accent models.</li>"
        "</ul>"
        "<p>Test reports and material certifications are not listed in the product manual. If your F&amp;B or property specification requires specific documentation, state the requirement in your enquiry and confirm the available scope with E-Clean directly before ordering.</p>"
    },
    {
      "eyebrow": "Step 04 · Customization",
      "tone": "section--cream",
      "h2": "Logo, Colour And Specification Options",
      "html": "<p>E-Clean is a Guangzhou-based manufacturer integrating R&amp;D, production and customization, supplying star hotels, property enterprises and hotel supplies distributors at home and abroad. Logo and specifications are customizable on request.</p>"
        "<ul class=\"list\">"
        "<li><strong>Logo</strong> — add the property or F&amp;B outlet mark; confirm placement and marking method with E-Clean.</li>"
        "<li><strong>Colour</strong> — specify one of the published dark green, white or orange bodies, or request a custom colour to match the outlet palette.</li>"
        "<li><strong>Sorting labels</strong> — discuss localized waste labels if the bins will be used for guest-facing recycling.</li>"
        "<li><strong>One-stop programme</strong> — source beverage bins together with <a class=\"gold\" href=\"hotel-dual-compartment-recycling-bin-manufacturer.html\">dual-compartment sorting bins</a> and <a class=\"gold\" href=\"stainless-steel-hotel-lobby-receptacle-bin.html\">lobby receptacles</a> from a single supplier.</li>"
        "</ul>"
    },
    {
      "eyebrow": "Step 05 · Enquiry",
      "h2": "Sourcing Checklist For Beverage Bins",
      "html": "<p>Send these six items to get a usable quotation and delivery plan from E-Clean.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>#</th><th>What to send</th><th>Why it is needed</th></tr></thead><tbody>"
        "<tr><td>1</td><td>Capacity mix (55L / 35L / 25L)</td><td>Locks dimensions, colour and inner liner type</td></tr>"
        "<tr><td>2</td><td>Quantity by size</td><td>Used to prepare the quotation</td></tr>"
        "<tr><td>3</td><td>Logo or waste label requirement</td><td>Defines customization scope</td></tr>"
        "<tr><td>4</td><td>Placement area and clearance</td><td>Confirms the 750–910 mm heights fit the site</td></tr>"
        "<tr><td>5</td><td>Custom colour requirement, if any</td><td>Confirms standard or custom finish</td></tr>"
        "<tr><td>6</td><td>Destination and required documents</td><td>Used for the delivery plan and any documentation scope</td></tr>"
        "</tbody></table></div>"
        "<p>Prices, minimum order quantities, delivery times, samples and documentation are confirmed by E-Clean against your brief — the product manual does not publish them, and this guide deliberately does not guess them. See the <a class=\"gold\" href=\"../customization.html\">customization page</a> for the four customization levers, or open the <a class=\"gold\" href=\"../contact.html\">contact page</a> to send the brief by form, email or WhatsApp.</p>"
    }
  ],
  "faqs": [
    {"q": "What sizes are available in E-Clean's hotel beverage bin series?", "a": "Three sizes are published: Large 55L in Dark Green (380 × 910 mm), Medium 35L in White (300 × 810 mm) and Small 25L in Orange (250 × 750 mm)."},
    {"q": "What inner liners come with the 55L, 35L and 25L beverage bins?", "a": "The manual specifies a plastic inner liner for the 55L and 35L models, and a galvanized inner liner for the 25L model."},
    {"q": "Can E-Clean add a hotel or F&B outlet logo to the beverage bins?", "a": "Yes. Logo and specifications are customizable on request. Send your logo artwork, placement preference and quantity to confirm the marking method with E-Clean."},
    {"q": "How do the beverage bins compare with the dual-compartment recycling bins?", "a": "Beverage bins are single-stream coloured bins in 25L, 35L and 55L with published dimensions. Dual-compartment sorting bins split waste into two streams with Non-Recyclable and Recyclable marks or pictograms, but no dimensions are printed in the manual."},
    {"q": "How do I get a quotation for E-Clean beverage bins?", "a": "Send the capacity mix, quantity by size, logo or label requirement and destination to totti@chinahotelsupplier.com or WhatsApp +86 186 6602 3051. Pricing, minimum order quantity, lead time and documentation are confirmed directly by E-Clean."}
  ],
  "related": [
    {"tag": "Sorting & Beverage", "label": "Hotel Dual-Compartment Recycling Bin Manufacturer", "href": "hotel-dual-compartment-recycling-bin-manufacturer.html"},
    {"tag": "Lobby & Public", "label": "Stainless Steel Hotel Lobby Receptacle Bin", "href": "stainless-steel-hotel-lobby-receptacle-bin.html"},
    {"tag": "Core Bins", "label": "Hotel Trash Can Supplier China", "href": "hotel-trash-can-supplier-china.html"},
    {"tag": "Reference", "label": "Full Product Specification Catalogue", "href": "../catalogue.html"},
    {"tag": "Hub", "label": "All Buyer's Guides", "href": "index.html"}
  ],
  "next_step": "Send your 55L / 35L / 25L quantity mix, logo or label requirement and destination by email to totti@chinahotelsupplier.com or WhatsApp +86 186 6602 3051. E-Clean will confirm the specification, pricing and delivery terms for your project."
})

PAGES.append({
  "id": "P1-05",
  "keyword": "OEM ODM hotel guestroom accessories China",
  "cluster": "Customization",
  "slug": "guides/oem-odm-hotel-guestroom-accessories-china.html",
  "title": "OEM ODM Hotel Guestroom Accessories from China | E-Clean",
  "crumb_label": "OEM ODM Hotel Guestroom Accessories China",
  "eyebrow": "Customization · OEM / ODM Guide",
  "h1": "OEM ODM Hotel Guestroom Accessories From China: What E-Clean Can Customize",
  "og_image": "assets/img/leather-sets.webp",
  "card_desc": "R&D, production and customization across resin, acrylic, leather accessories and hotel bins.",
  "desc": "Looking for OEM ODM hotel guestroom accessories from China? E-Clean (Guangzhou) Smart Home Supplies Co., Ltd. integrates R&D, production and customization, offering custom logos, colours, materials and dimensions across resin crafts, acrylic organizers, PU leather accessories and hotel bins, supported by two production bases in Guangzhou and Qingyuan.",
  "keywords": "OEM ODM hotel guestroom accessories China, custom hotel guestroom supplies manufacturer, hotel amenity accessories custom logo, private label hotel guestroom products, E-Clean customization",
  "lead": "An OEM or ODM brief for guestroom accessories is only as good as the supplier's ability to hold one standard across bins, trays, tissue boxes and organizers. E-Clean's company profile describes a manufacturer integrating R&D, production and customization, with two production bases and a published guestroom programme across four material families. This guide maps what can be specified, what the manual actually publishes, and what E-Clean confirms directly.",
  "quick_answer": "<strong>E-Clean (Guangzhou) Smart Home Supplies Co., Ltd.</strong> is a Guangzhou-based manufacturer integrating <strong>R&D, production and customization</strong> of high-end hotel guestroom supplies. It operates two modern production bases in Guangzhou and Qingyuan, plus an office and large warehouse in Shaxi, Panyu, and supplies star hotels, property enterprises and hotel supplies distributors. <strong>Logo, colour, material and dimensions are customizable on request</strong> across bins, resin crafts, acrylic organizers and PU leather accessories. Send your specification or sample brief to <strong>totti@chinahotelsupplier.com</strong> or WhatsApp <strong>+86 186 6602 3051</strong> for pricing and delivery terms.",
  "wa_text": "Hi, I am looking for OEM ODM hotel guestroom accessories. Please send your customization options and quotation.",
  "mail_subject": "OEM ODM hotel guestroom accessories inquiry",
  "mail_body": "Hi, please send your customization options and pricing for the guestroom accessories programme. My specification, quantity and destination are: ",
  "sections": [
    {
      "eyebrow": "Step 01 · Supplier Profile",
      "h2": "What The Company Profile Actually States",
      "html": "<p>Before evaluating an OEM or ODM supplier, check the verifiable base facts. E-Clean's company profile on page 2 of the 2026 manual states the following, without extra claims about years in business, certifications or export volumes.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Item</th><th>Stated in the manual</th></tr></thead><tbody>"
        "<tr><th scope=\"row\">Business model</th><td>Professional manufacturer integrating R&D, production and customization</td></tr>"
        "<tr><th scope=\"row\">Core products</th><td>Premium trash cans, acrylic products, resin crafts, high-grade leather goods and other customized items</td></tr>"
        "<tr><th scope=\"row\">Production bases</th><td>Two modern production bases in Guangzhou and Qingyuan</td></tr>"
        "<tr><th scope=\"row\">Office and warehouse</th><td>Office and large warehouse in Shaxi, Panyu District, Guangzhou</td></tr>"
        "<tr><th scope=\"row\">Customers</th><td>Star hotels, property enterprises and hotel supplies distributors at home and abroad</td></tr>"
        "<tr><th scope=\"row\">Service scope</th><td>One-stop supporting products, pre-sales consultation, personalized customization and after-sales support</td></tr>"
        "</tbody></table></div>"
        "<p>These are the facts cited in the <a class=\"gold\" href=\"../about.html\">About Us</a> page and in the accuracy rules in <a class=\"gold\" href=\"../llms.txt\">llms.txt</a>. Anything not printed in the manual — founding year, certifications, MOQ, lead time, prices or named hotel clients — must be confirmed directly with E-Clean rather than assumed.</p>"
    },
    {
      "eyebrow": "Step 02 · Product Scope",
      "tone": "section--cream",
      "h2": "Four Material Families Available For A Guestroom Programme",
      "html": "<p>A coordinated guestroom set usually mixes more than one material. E-Clean's manual covers four accessory families plus bins, so an OEM programme can source the room's hard and soft accessories from one specification sheet.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>Family</th><th>Published range</th><th>Guide</th></tr></thead><tbody>"
        "<tr><td>Resin crafts</td><td>Travertine Collection in off-white porous resin and Black Trim Collection in black resin with gold trim — trays, holders, tissue boxes, long organizer, drawer box, soap dispenser</td><td><a class=\"gold\" href=\"hotel-resin-tissue-box-supplier.html\">Resin tissue boxes</a></td></tr>"
        "<tr><td>Acrylic organizers</td><td>Matte black guestroom organizers in six published sizes, with Black &amp; Gold, Teal Blue, Wood Grain and Red colourways and custom hotel logo example</td><td><a class=\"gold\" href=\"custom-logo-hotel-acrylic-guestroom-organizer.html\">Custom logo acrylic</a></td></tr>"
        "<tr><td>PU leather accessories</td><td>Eight tissue box finishes with dimensions, matching full sets, multi-compartment organizers and a hand-woven tote basket</td><td><a class=\"gold\" href=\"hotel-pu-leather-tissue-box-wholesale.html\">PU leather tissue boxes</a></td></tr>"
        "<tr><td>Hotel bins</td><td>Guest room coated round, 201 and 410 stainless steel open-top, swing-top, pedal, lobby, sorting and beverage series</td><td><a class=\"gold\" href=\"hotel-trash-can-supplier-china.html\">Hotel trash cans</a></td></tr>"
        "</tbody></table></div>"
    },
    {
      "eyebrow": "Step 03 · Customization Levers",
      "h2": "The Four Levers E-Clean Publishes",
      "html": "<p>The manual states that logo and specifications are customizable on request, and product pages repeat this per series (for example \"Custom Logo — Logo on request\" on the leather tissue box page). The <a class=\"gold\" href=\"../customization.html\">customization page</a> breaks the offer into four practical levers.</p>"
        "<ul class=\"list\">"
        "<li><strong>Logo</strong> — add a hotel or brand mark to bins, acrylic organizers, resin pieces or PU leather accessories; confirm the marking method and placement for each material.</li>"
        "<li><strong>Colour and finish</strong> — choose from published colour sets such as brushed steel, titanium gold, wood grain, travertine-look resin and eight PU leather finishes, or request a custom specification.</li>"
        "<li><strong>Material</strong> — specify 201 or 410 stainless steel, coated finish, resin, acrylic or PU leather according to the zone and design standard.</li>"
        "<li><strong>Dimensions</strong> — sizes and specifications can be specified on request, which matters when fitting bins or organizers into a bespoke vanity or casegood.</li>"
        "</ul>"
        "<p>Any third-party hotel logo visible on a product image in the manual is shown as a custom-logo example only. It does not indicate a brand partnership or a named client list.</p>"
    },
    {
      "eyebrow": "Step 04 · OEM / ODM Brief",
      "tone": "section--cream",
      "h2": "What To Send Before Requesting A Quotation",
      "html": "<p>An OEM or ODM enquiry moves faster when the buyer separates what is already published from what needs to be developed. Send these six items so E-Clean can confirm feasibility and commercial terms.</p>"
        "<div class=\"table-wrap\"><table><thead><tr><th>#</th><th>What to send</th><th>Why it is needed</th></tr></thead><tbody>"
        "<tr><td>1</td><td>Product family and reference model from the manual</td><td>Anchors the base construction and published dimensions</td></tr>"
        "<tr><td>2</td><td>Logo artwork and marking preference</td><td>Defines the OEM branding scope</td></tr>"
        "<tr><td>3</td><td>Colour, finish and material requirement</td><td>Confirms standard or custom specification</td></tr>"
        "<tr><td>4</td><td>Target dimensions or drawings, if custom</td><td>Lets E-Clean assess ODM development feasibility</td></tr>"
        "<tr><td>5</td><td>Quantity by item and delivery destination</td><td>Used for the quotation and delivery plan</td></tr>"
        "<tr><td>6</td><td>Required documents or test scope</td><td>Confirms the documentation available for your market</td></tr>"
        "</tbody></table></div>"
        "<p><strong>Important boundary:</strong> the manual does not publish MOQ, lead time, prices, samples or certifications. Those terms, and the exact scope of OEM or ODM development, are confirmed by E-Clean against your brief. Do not treat any number not printed in the manual as an agreed term.</p>"
    },
    {
      "eyebrow": "Step 05 · Verification",
      "h2": "How To Verify Before Placing A Programme Order",
      "html": "<p>For a multi-item guestroom rollout, consistency between batches is the main risk. A short verification sequence keeps that risk visible before a full order.</p>"
        "<ul class=\"list\">"
        "<li><strong>Confirm the model list in writing</strong> — match each item to the published series, finish and dimensions in the <a class=\"gold\" href=\"../catalogue.html\">specification catalogue</a> or original 16-page manual.</li>"
        "<li><strong>Confirm the logo method per material</strong> — a marking method that works on stainless steel will not necessarily be the same one used on resin or PU leather.</li>"
        "<li><strong>Confirm the custom dimensions</strong> — ask for the exact drawing of any non-published size before approving production.</li>"
        "<li><strong>Confirm commercial and documentation terms</strong> — pricing, minimum order quantity, lead time, samples and any required test reports are agreed directly with E-Clean.</li>"
        "</ul>"
        "<p>See the <a class=\"gold\" href=\"index.html\">Buyer's Guides hub</a> for the complete set of specification-led sourcing guides, or open the <a class=\"gold\" href=\"../contact.html\">contact page</a> to send your brief by form, email or WhatsApp.</p>"
    }
  ],
  "faqs": [
    {"q": "Does E-Clean provide OEM and ODM customization for hotel guestroom accessories?", "a": "E-Clean's company profile states that it is a manufacturer integrating R&D, production and customization, and that logo and specifications are customizable on request across its guestroom bins, resin crafts, acrylic organizers and PU leather accessories."},
    {"q": "Which product families can be customized?", "a": "The manual covers premium trash cans, acrylic products, resin crafts and high-grade leather goods. Logo, colour, material and dimensions can be specified on request across these families."},
    {"q": "Where are E-Clean's production bases?", "a": "The 2026 company profile states two modern production bases in Guangzhou and Qingyuan, plus an office and large warehouse in Shaxi, Panyu District, Guangzhou."},
    {"q": "Does E-Clean publish MOQ, lead time or pricing for OEM orders?", "a": "No. The product manual does not publish minimum order quantities, delivery times, prices, samples or certifications. These terms are confirmed directly by E-Clean against your specification brief."},
    {"q": "How do I start an OEM or ODM enquiry with E-Clean?", "a": "Send the product family or reference model, logo artwork, colour and material requirements, target dimensions, quantity, destination and required documents to totti@chinahotelsupplier.com or WhatsApp +86 186 6602 3051."}
  ],
  "related": [
    {"tag": "Guestroom Accessories", "label": "Hotel PU Leather Tissue Box Wholesale", "href": "hotel-pu-leather-tissue-box-wholesale.html"},
    {"tag": "Customization", "label": "Custom Logo Hotel Acrylic Guestroom Organizer", "href": "custom-logo-hotel-acrylic-guestroom-organizer.html"},
    {"tag": "Guestroom Accessories", "label": "Hotel Resin Tissue Box Supplier", "href": "hotel-resin-tissue-box-supplier.html"},
    {"tag": "Reference", "label": "Full Product Specification Catalogue", "href": "../catalogue.html"},
    {"tag": "Hub", "label": "All Buyer's Guides", "href": "index.html"}
  ],
  "next_step": "Send your model list, logo artwork, colour and dimension requirements, quantity and destination by email to totti@chinahotelsupplier.com or WhatsApp +86 186 6602 3051. E-Clean will confirm the customization scope, pricing and delivery terms for your project."
})

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "pages_p1.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(PAGES, f, ensure_ascii=False, indent=2)
    print("Wrote %d P1 pages to %s" % (len(PAGES), out))
