# -*- coding: utf-8 -*-
"""
WAI COOL REFRIGERATION SERVICE — fridgeservice.repair
Static site generator. Single source of truth for content + schema so the
visible FAQ and the FAQPage markup can never drift.
"""
import os, json, html

BRAND = "WAI COOL REFRIGERATION SERVICE"
SHORT = "WAI COOL"
TEL_DISPLAY = "018-244 9286"
TEL_TEL = "tel:0182449286"
WA = "https://wa.link/d617ui"
EMAIL = "waicool.9286@gmail.com"
DOMAIN = "https://fridgeservice.repair"
FB = "https://www.facebook.com/waicoolrefigerationservice"
AREA = "Klang Valley &mdash; Kuala Lumpur &amp; Selangor"
AREA_TXT = "Kuala Lumpur & Selangor"
NAVY = "#1a237e"
NAVY2 = "#283593"
YELLOW = "#facc15"
OUT = os.path.dirname(os.path.abspath(__file__))

HAND_SVG = '''<svg class="hand-svg" viewBox="0 0 512 512" fill="#2563eb" xmlns="http://www.w3.org/2000/svg"><path d="M480 96c17.7 0 32 14.3 32 32s-14.3 32-32 32l-208 0 0-64 208 0zM320 288c17.7 0 32 14.3 32 32s-14.3 32-32 32l-64 0c-17.7 0-32-14.3-32-32s14.3-32 32-32l64 0zm64-64c0 17.7-14.3 32-32 32l-48 0c-17.7 0-32-14.3-32-32s14.3-32 32-32l48 0c17.7 0 32 14.3 32 32zM288 384c17.7 0 32 14.3 32 32s-14.3 32-32 32l-64 0c-17.7 0-32-14.3-32-32s14.3-32 32-32l64 0zm-88-96l.6 0c-5.4 9.4-8.6 20.3-8.6 32c0 13.2 4 25.4 10.8 35.6C177.9 364.3 160 388.1 160 416c0 11.7 3.1 22.6 8.6 32l-8.6 0C71.6 448 0 376.4 0 288l0-61.7c0-42.4 16.9-83.1 46.9-113.1l11.6-11.6C82.5 77.5 115.1 64 149 64l27 0c35.3 0 64 28.7 64 64l0 88c0 22.1-17.9 40-40 40s-40-17.9-40-40l0-56c0-8.8-7.2-16-16-16s-16 7.2-16 16l0 56c0 39.8 32.2 72 72 72z"/></svg>'''

# ---------------------------------------------------------------- contact block
def contact_banner(compact=False):
    return f'''<div class="bg-yellow-400 text-[#1a237e] py-8 px-6 mb-6 shadow-lg w-full rounded-xl">
     <div class="flex flex-col items-center justify-center">
      <p class="sales-name text-lg font-extrabold mb-1">(WAI)</p>
      <div class="flex items-center gap-3">
       <span class="animate-point inline-flex items-center">{HAND_SVG}</span>
       <a href="{TEL_TEL}" class="font-bold text-5xl banner-phone text-[#1a237e] hover:underline">{TEL_DISPLAY}</a>
      </div>
      <a href="{WA}" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 mt-3 hover:opacity-70 transition">
       <img src="/assets/whatsapp.png" alt="WhatsApp WAI COOL - {TEL_DISPLAY}" style="width:48px;height:48px;" class="banner-wa">
      </a>
      <p class="cta-label mt-1">Tap to Call / WhatsApp WAI</p>
      <p class="text-sm font-semibold mt-3">{EMAIL}</p>
     </div>
    </div>'''

# ---------------------------------------------------------------- page data
PAGES = []

# ---- HOME
PAGES.append(dict(
    slug="", out="index.html",
    title="Commercial Fridge Repair KL & Selangor | Chiller &amp; Freezer Service | WAI COOL",
    desc="WAI COOL REFRIGERATION SERVICE - commercial fridge, display chiller and chest freezer repair across Klang Valley (Kuala Lumpur &amp; Selangor) - Kepong, Cheras, Petaling Jaya, Subang Jaya, Klang and Puchong. Gas leak repair, compressor replacement, on-site. Call 018-244 9286 (WAI).",
    og_title="Commercial Fridge &amp; Chiller Repair KL &amp; Selangor | WAI COOL",
    h1=None,
    hero_eyebrow="Commercial Refrigeration Specialist",
    hero_h2="Commercial Fridge &amp; Chiller Repair in Klang Valley",
    hero_slogan="Your stock stays cold. Your business stays open.",
    hero_sub="On-site repair for restaurants, cafes, bakeries, shops and supermarkets",
    nav_active="",
    faq=[
        ("Do you repair commercial fridges on site?",
         "Yes. Most commercial fridge, display chiller and chest freezer faults are repaired on site at your premises. We bring the common parts — gas, thermostats, fan motors and contactors — so a large share of jobs are finished in one visit."),
        ("What areas do you cover?",
         "We are based in Rawang and cover Klang Valley — Rawang, Sungai Buloh, Selayang, Kepong, Shah Alam, Cheras, Petaling Jaya, Subang Jaya, Klang and Puchong, plus the surrounding areas named on each district page. Message us on WhatsApp with your location and we will confirm."),
        ("How much does commercial fridge repair cost?",
         "It depends on the fault — a gas leak, a failed compressor and a broken thermostat are very different jobs. We inspect first and quote before any work starts, so you know the number before you agree to it."),
        ("Do you repair or replace the compressor?",
         "Both. We test the compressor under load and check the windings before recommending anything. If a replacement is the honest answer we will say so, and if a repair will hold we will repair it."),
        ("Can you fix a fridge that is running but not cold?",
         "That is the most common call we get. Usually it is low refrigerant from a leak, a dirty or failed condenser fan, a stuck thermostat or a door gasket that no longer seals. We pressure-test the system to find out which one it is rather than guessing."),
        ("Do you service display chillers and cake showcases?",
         "Yes — curved glass cake showcases, beverage glass-door chillers, deli counters and open display units. These usually fail on airflow, door gaskets or defrost control, and all three are repairable on site."),
        ("Do you offer maintenance contracts for restaurants and cafes?",
         "Yes. Regular servicing — coil cleaning, gasket checks, gas pressure and temperature logging — is far cheaper than losing a weekend of stock. We can set up a schedule that suits your outlet."),
        ("Do you work on chest freezers and ice cream freezers?",
         "Yes. Chest freezers, ice cream cabinets and gelato display freezers are all part of what we do, including defrost faults and lid gasket replacement."),
        ("What brands do you service?",
         "We service the commercial refrigeration brands commonly used in Malaysia. Send us a photo of the unit and its nameplate on WhatsApp and we will confirm before we come."),
        ("Do you give a warranty on repairs?",
         "Yes, our repair work carries a warranty. The exact period depends on the part and the job — we state it on the invoice so it is in writing, not a verbal promise."),
    ],
    sections=[
        dict(kind="cards", id="services",
             h3="What We Repair",
             lead="Tap the picture that matches your problem.",
             banner=True,
             cards=[
                ("/commercial-fridge-repair/", "refrigerator", "Commercial Fridge Repair",
                 "Two-door, four-door and undercounter kitchen fridges.", "job-21.jpg"),
                ("/display-chiller-repair/", "store", "Display Chiller &amp; Showcase Repair",
                 "Cake showcases, beverage glass-door chillers, deli counters.", "job-04.jpg"),
                ("/chest-freezer-repair/", "package", "Chest Freezer Repair",
                 "Chest freezers, ice cream and gelato display freezers.", "job-24.jpg"),
                ("/fridge-gas-leak-repair/", "wind", "Gas Leak &amp; Refrigerant Top-Up",
                 "Running but not cold. We find the leak, not just top up gas.", "job-06.jpg"),
                ("/compressor-repair/", "settings", "Compressor &amp; Control Repair",
                 "Compressor, thermostat, defrost timer, control board, fan motor.", "job-15.jpg"),
             ]),
        dict(kind="gallery", id="gallery",
             h3="All About Your Fridge — Real Jobs, Real Repairs",
             lead="These are our own on-site photos, not stock images. Compressor swaps, gas leaks, control boards, display chillers, chest freezers — the actual work, in shops and kitchens around Klang Valley.",
             note="Photos taken on the job. Customer premises are not named."),
        dict(kind="intro", id="company-intro",
             paras=[
                "When a commercial fridge goes down, the clock starts immediately. Milk, meat, seafood, cakes, chilled drinks — every hour of lost temperature is money off your bottom line. WAI COOL REFRIGERATION SERVICE exists for exactly that problem: fast, honest on-site repair of commercial refrigeration in Kuala Lumpur and Selangor.",
                "We work on the equipment that keeps a business running — upright stainless steel fridges, four-door kitchen chillers, curved glass cake showcases, beverage glass-door chillers, chest freezers and ice cream cabinets. Restaurants, cafes, bakeries, catering kitchens, mini markets and provision shops.",
                "No sales pitch, no upselling of a new unit when a repair will do. We find the actual fault, tell you what it costs, and fix it.",
             ],
             my="Khidmat pembaikan peti sejuk komersial, chiller dan freezer di Kuala Lumpur dan Selangor. Datang ke premis anda, periksa dahulu, sebut harga sebelum kerja bermula."),
        dict(kind="why", id="why-us",
             h3="Why Businesses Call Us Back",
             items=[
                ("On-site, not workshop", "Your fridge does not travel. We come to your premises with the common parts already in the van."),
                ("Quoted before work starts", "You get the price before we open anything up. No surprise invoice at the end."),
                ("We find the fault, not the symptom", "A warm fridge can be gas, airflow, thermostat or gasket. We test instead of guessing, so the same fault does not come back next month."),
                ("Repair first, replace only when honest", "If a compressor is genuinely gone we will tell you. If it will hold, we repair it."),
                ("Written warranty", "The warranty period is stated on your invoice, not promised verbally."),
             ]),
        dict(kind="area_grid", id="areas",
             h3="Service Areas — Klang Valley",
             more_href="/fridge-repair-klang-valley/",
             more_text="See all Klang Valley coverage",
             areas=[
                 ("fridge-repair-rawang", "Rawang", "Our base — Bandar Tasik Puteri, Country Homes, Kundang, Bukit Beruntung"),
                 ("fridge-repair-sungai-buloh", "Sungai Buloh", "Pekan Sungai Buloh, Bandar Baru, Bukit Rahman Putra, Kwasa Damansara"),
                 ("fridge-repair-selayang", "Selayang", "Pasar Borong Selayang, Selayang Baru, Batu Caves, Gombak"),
                 ("fridge-repair-kepong", "Kepong", "Kepong Baru, Jinjang, Metro Prima, Menjalara, Kepong Industrial"),
                 ("fridge-repair-shah-alam", "Shah Alam", "Seksyen 7, 13, 15, 22, 25, 26, Kota Kemuning, Setia Alam"),
                 ("fridge-repair-cheras", "Cheras", "Taman Connaught, Tun Hussein Onn, Mahkota Cheras, Sri Petaling"),
                 ("fridge-repair-petaling-jaya", "Petaling Jaya", "SS2, Damansara Utama, Kota Damansara, Section 13 &amp; 14"),
                 ("fridge-repair-subang-jaya", "Subang Jaya", "SS15, USJ, Taipan, Bandar Sunway, Putra Heights"),
                 ("fridge-repair-klang", "Klang", "Bukit Tinggi, Bandar Botanic, Setia Alam, Meru, Port Klang"),
                 ("fridge-repair-puchong", "Puchong", "Puchong Jaya, Puchong Utama, Kinrara, Bukit Puchong"),
             ]),
        dict(kind="links", id="more-areas",
             h3="Also Covered",
             lead="Smaller areas inside the districts above — and if you are on the edge of the valley, just ask.",
             areas=["Ampang","Setapak","Wangsa Maju","Batu Caves","Gombak","Kundang","Bukit Beruntung","Batang Kali","Seri Kembangan","Balakong","Kajang","Serdang","Bukit Jalil","Sri Petaling","Damansara","Kota Kemuning"]),
    ],
))

# ---- service pages
PAGES.append(dict(
    slug="commercial-fridge-repair/", out="commercial-fridge-repair/index.html",
    title="Commercial Fridge Repair KL &amp; Selangor | 2-Door &amp; 4-Door Chiller | WAI COOL",
    desc="Commercial fridge repair in Kuala Lumpur and Selangor — upright stainless steel, two-door and four-door kitchen chillers, undercounter units. On-site diagnosis, quoted before work. Call 018-244 9286 (WAI).",
    og_title="Commercial Fridge Repair KL &amp; Selangor | WAI COOL",
    hero_eyebrow="Service",
    hero_h2="Commercial Fridge Repair — KL &amp; Selangor",
    hero_slogan="Stainless steel, two-door, four-door, undercounter.",
    hero_sub="On-site repair for restaurant and shop kitchens",
    nav_active="commercial-fridge-repair",
    crumb=[("Home","/"),("Commercial Fridge Repair",None)],
    faq=[
        ("My four-door kitchen fridge is running but the temperature is rising. What is usually wrong?",
         "In a four-door kitchen chiller the usual suspects are a refrigerant leak, a condenser coil packed with kitchen grease, a failed evaporator fan, or one door gasket that has stopped sealing and is letting warm air in on that side. We check all four before touching anything."),
        ("Can you repair an undercounter chiller at a small cafe?",
         "Yes. Undercounter units are tighter to work in but the faults are the same — gas, thermostat, fan motor or gasket. We bring the parts that fit the common sizes."),
        ("How long does a commercial fridge repair take?",
         "A gas top-up with leak repair, a fan motor or a thermostat is typically a single visit. A compressor replacement takes longer because the system has to be evacuated and recharged properly. We tell you which one you are facing before we start."),
        ("Is it worth repairing an old commercial fridge?",
         "Often yes. A stainless steel cabinet with a good body and working doors is usually worth a compressor or a coil repair — far cheaper than a new unit. We will say plainly when a cabinet is too far gone to be worth it."),
    ],
    sections=[
        dict(kind="intro", id="page-intro",
             paras=[
                "The commercial fridge is the one piece of equipment a kitchen cannot work around. When it fails you cannot cook, you cannot store, and you cannot serve. We repair upright stainless steel units, two-door and four-door kitchen chillers, and undercounter chillers across Kuala Lumpur and Selangor.",
                "Kitchen fridges fail differently from domestic ones. They run in a hot, greasy, humid environment, the doors open hundreds of times a shift, and the condenser coil sits right where the cooking oil lands. That is why grease-packed condensers and failed door gaskets cause more commercial fridge failures than any electrical fault.",
             ]),
        dict(kind="symptoms", id="symptoms",
             h3="Symptoms We Get Called For",
             rows=[
                ("Running but not cold","Leaking refrigerant, blocked condenser, failed evaporator fan","Pressure test, coil clean, fan check"),
                ("Warm on one side only","Failed door gasket, blocked air return on that compartment","Gasket replacement, airflow correction"),
                ("Tripping the power supply","Failing compressor, shorted fan motor, water in electrics","Insulation and winding test"),
                ("Icing up inside","Defrost fault, timer, heater or door left ajar","Defrost circuit test"),
                ("Loud knocking or rattling","Fan blade obstruction, loose compressor mounts, worn bearings","Mechanical inspection"),
                ("Condensation and water on the floor","Blocked drain line, failed gasket, level issue","Drain clear and re-seal"),
             ]),
        dict(kind="text", id="what-we-check",
             h3="What We Actually Check",
             paras=[
                "We do not top up gas and leave. A commercial fridge that is low on refrigerant is leaking somewhere, and the leak has to be found — usually at a flare joint, a brazed connection, or a corroded evaporator. We pressure-test the circuit, locate the leak, repair it, then evacuate and recharge to the correct weight.",
                "Alongside the refrigerant circuit we check the condenser coil for grease, the evaporator fan for airflow, all door gaskets for sealing, the thermostat and defrost control, and the drain line. A fridge returned to you without those five checks is a fridge that will fail again in two months.",
             ]),
        dict(kind="cta_mid", id="cta"),
        dict(kind="related", id="related",
             h3="Related Services",
             cards=[
                ("/fridge-gas-leak-repair/","wind","Gas Leak &amp; Top-Up","If the fridge is running but not cold, start here."),
                ("/compressor-repair/","settings","Compressor &amp; Control","When the diagnosis points at the heart of the system."),
                ("/display-chiller-repair/","store","Display Chiller Repair","Showcases, beverage chillers and deli counters."),
             ]),
    ],
))

PAGES.append(dict(
    slug="display-chiller-repair/", out="display-chiller-repair/index.html",
    title="Display Chiller &amp; Cake Showcase Repair KL Selangor | WAI COOL",
    desc="Display chiller repair in KL and Selangor — curved glass cake showcases, beverage glass-door chillers, deli counters and open display units. Fogging, warm shelves, failed lights. Call 018-244 9286.",
    og_title="Display Chiller &amp; Cake Showcase Repair | WAI COOL",
    hero_eyebrow="Service",
    hero_h2="Display Chiller &amp; Showcase Repair",
    hero_slogan="If your cakes are sweating, the showcase is the problem.",
    hero_sub="Cake showcases, beverage chillers, deli counters, open displays",
    nav_active="display-chiller-repair",
    crumb=[("Home","/"),("Display Chiller &amp; Showcase Repair",None)],
    faq=[
        ("My cake showcase has water droplets on the glass. Is that a fault?",
         "Usually yes. Condensation on showcase glass means the humidity inside the cabinet is not being controlled — commonly a failed anti-fog heater, a worn door gasket, or the unit running too long because the coil is dirty. It is repairable and worth fixing early, because constant moisture damages the cabinet and the product."),
        ("The bottom shelf of my display chiller stays warm while the top is cold.",
         "That is almost always airflow. The evaporator fan is weak or blocked, or product has been stacked past the air return. We check fan operation and correct the airflow rather than turning the thermostat down, which only freezes the top shelf."),
        ("Do you replace glass-door gaskets on beverage chillers?",
         "Yes. A gasket that no longer seals is one of the most common reasons a glass-door chiller runs constantly and still feels warm. It is a cheap repair relative to the electricity it wastes."),
        ("Can you repair the lighting inside a display chiller?",
         "Yes. Showcase lighting is usually an LED strip or a small fluorescent tube with its own driver. We repair the lighting circuit while we are there, since a dark showcase sells nothing."),
    ],
    sections=[
        dict(kind="intro", id="page-intro",
             paras=[
                "A display chiller is a selling tool, not just a fridge. Fogged glass, warm shelves, a dim cabinet or water pooling at the base all cost you sales before a customer even looks at the product. We repair curved glass cake showcases, beverage glass-door chillers, deli counters and open display units across Kuala Lumpur and Selangor.",
                "Showcase refrigeration is different from a kitchen fridge: the glass area is large, the cabinet is opened constantly, and the anti-condensation system has to work continuously in Malaysian humidity. Most of the faults we see come from that system — not from the compressor.",
             ]),
        dict(kind="symptoms", id="symptoms",
             h3="Symptoms We Get Called For",
             rows=[
                ("Fogging or water on the glass","Failed anti-fog heater, worn gasket, dirty coil","Heater and gasket test"),
                ("Top shelf cold, bottom shelf warm","Weak evaporator fan, blocked air return","Airflow correction"),
                ("Cabinet runs non-stop, still warm","Gasket leak, low gas, condenser blockage","Pressure and seal test"),
                ("Lights not working","LED driver, tube, or wiring fault","Lighting circuit repair"),
                ("Water pooling at the base","Blocked drain, cracked drain pan","Drain clear and re-seal"),
                ("Ice forming at the back panel","Defrost fault or door left open","Defrost circuit check"),
             ]),
        dict(kind="text", id="what-we-check",
             h3="What We Check On A Showcase",
             paras=[
                "We check the anti-condensation heater and its control first, because fogging is the complaint we hear most and it is rarely a refrigeration fault. Then the door gaskets — a showcase gasket that has gone hard is the single biggest cause of a cabinet that runs all day and never gets properly cold.",
                "From there: evaporator fan and airflow path, condenser coil condition, refrigerant pressure, defrost operation, drain line, and the lighting circuit. A showcase returned to you with cold glass, even temperature and working lights is a showcase that sells.",
             ]),
        dict(kind="cta_mid", id="cta"),
        dict(kind="related", id="related",
             h3="Related Services",
             cards=[
                ("/commercial-fridge-repair/","refrigerator","Commercial Fridge Repair","Kitchen and undercounter chillers."),
                ("/chest-freezer-repair/","package","Chest Freezer Repair","Chest freezers and ice cream cabinets."),
                ("/fridge-gas-leak-repair/","wind","Gas Leak &amp; Top-Up","Running but not cold — find the leak first."),
             ]),
    ],
))

PAGES.append(dict(
    slug="chest-freezer-repair/", out="chest-freezer-repair/index.html",
    title="Chest Freezer &amp; Ice Cream Freezer Repair KL Selangor | WAI COOL",
    desc="Chest freezer repair in KL and Selangor — chest freezers, ice cream cabinets, gelato display freezers. Not freezing, icing up, running non-stop. On-site repair. Call 018-244 9286 (WAI).",
    og_title="Chest Freezer &amp; Ice Cream Freezer Repair | WAI COOL",
    hero_eyebrow="Service",
    hero_h2="Chest Freezer &amp; Ice Cream Freezer Repair",
    hero_slogan="A freezer that is only 'a bit cold' is already failing.",
    hero_sub="Chest freezers, ice cream cabinets, gelato displays",
    nav_active="chest-freezer-repair",
    crumb=[("Home","/"),("Chest Freezer Repair",None)],
    faq=[
        ("My chest freezer is cold but the ice cream is soft. What does that mean?",
         "It means the cabinet is holding around -5°C to -10°C instead of -18°C or lower. That is a refrigeration fault, not a setting — usually low refrigerant from a leak, a failing compressor, or a lid gasket that no longer seals. Soft ice cream is an early warning, and it is cheaper to fix now than after a full stock loss."),
        ("The freezer is icing up heavily around the lid. Why?",
         "Warm, humid air is getting in. In Malaysian humidity a worn lid gasket or a warped lid will do this within weeks. We replace the gasket and check the lid alignment; if the icing returns afterwards it usually means the defrost or thermostat side needs attention."),
        ("Is it normal for a chest freezer to run all the time?",
         "No. A freezer that never cycles off is working too hard — dirty condenser, weak compressor, bad gasket, or a thermostat that has failed closed. Left alone it will eventually cook the compressor."),
        ("Can you repair an ice cream display freezer at a shop?",
         "Yes. Curved-glass ice cream and gelato display freezers are repaired on site, including glass fogging, temperature faults and lighting."),
    ],
    sections=[
        dict(kind="intro", id="page-intro",
             paras=[
                "Freezers fail quietly. Unlike a fridge, which announces itself by going warm, a freezer can lose ten degrees and still feel cold to the hand — while the product inside is already degrading. We repair chest freezers, ice cream cabinets and gelato display freezers across Kuala Lumpur and Selangor.",
                "The three faults we see most are a leaking refrigerant circuit, a lid gasket that has stopped sealing in the humidity, and a condenser coil packed with dust and lint. All three are repairable, and all three get worse and more expensive the longer they are left.",
             ]),
        dict(kind="symptoms", id="symptoms",
             h3="Symptoms We Get Called For",
             rows=[
                ("Not freezing, only cold","Low refrigerant, weak compressor","Pressure test, compressor load test"),
                ("Heavy ice build-up","Lid gasket leak, defrost fault","Gasket replacement, defrost check"),
                ("Running non-stop","Dirty condenser, bad thermostat, gasket leak","Coil clean, control test"),
                ("Compressor hot and cutting out","Overload, blocked condenser, failing winding","Electrical and thermal test"),
                ("Water or ice at the bottom","Blocked drain on defrost models","Drain clear"),
                ("Freezer trips the breaker","Shorted compressor or fan, water in electrics","Insulation test"),
             ]),
        dict(kind="text", id="what-we-check",
             h3="What We Check On A Freezer",
             paras=[
                "We start with actual temperature and pull-down behaviour, because that tells us whether the system is short of refrigerant or simply struggling to reject heat. Then the condenser coil, the lid gasket seal, the thermostat and defrost control, and the compressor under load.",
                "We do not simply turn the thermostat to maximum — that hides the fault and forces the compressor to run until it fails. If the circuit is leaking we find and repair the leak before recharging, otherwise you will be calling us again in a month.",
             ]),
        dict(kind="cta_mid", id="cta"),
        dict(kind="related", id="related",
             h3="Related Services",
             cards=[
                ("/fridge-gas-leak-repair/","wind","Gas Leak &amp; Top-Up","The most common cause of 'not cold enough'."),
                ("/compressor-repair/","settings","Compressor &amp; Control","When the compressor is the problem."),
                ("/commercial-fridge-repair/","refrigerator","Commercial Fridge Repair","Upright and undercounter chillers."),
             ]),
    ],
))

PAGES.append(dict(
    slug="fridge-gas-leak-repair/", out="fridge-gas-leak-repair/index.html",
    title="Fridge Gas Leak Repair &amp; Refrigerant Top-Up KL Selangor | WAI COOL",
    desc="Fridge and freezer gas leak repair in KL and Selangor. Pressure testing, leak detection, evacuation and correct refrigerant recharge. Running but not cold? Call 018-244 9286 (WAI).",
    og_title="Fridge Gas Leak Repair &amp; Refrigerant Top-Up | WAI COOL",
    hero_eyebrow="Service",
    hero_h2="Fridge Gas Leak Repair &amp; Refrigerant Top-Up",
    hero_slogan="Topping up a leaking system only buys you weeks.",
    hero_sub="Pressure testing, leak detection, evacuation, correct recharge",
    nav_active="fridge-gas-leak-repair",
    crumb=[("Home","/"),("Fridge Gas Leak Repair",None)],
    faq=[
        ("Can you just top up the gas without finding the leak?",
         "We can, but you should know what you are buying. A sealed refrigeration circuit never consumes refrigerant — if it is low, gas has escaped somewhere. A top-up without a leak repair gets the unit cold again for a few weeks and then you are back where you started, with a second call-out fee. We find the leak first."),
        ("How do you find a refrigerant leak?",
         "Pressure testing the circuit with nitrogen, then checking the usual leak points — flare joints, brazed connections, valve cores and the evaporator. For hard-to-reach leaks we use electronic detection and soap testing on the joints under pressure."),
        ("How do I know if my fridge has a gas leak?",
         "The classic signs are a fridge that runs continuously but never reaches temperature, the evaporator frosting only at the start of the coil, warm pipes where they should be cold, and a slow decline over weeks rather than a sudden stop. A sudden total stop is more often electrical."),
        ("Is the refrigerant dangerous?",
         "The refrigerants used in commercial equipment are handled with proper recovery and charging equipment, and the system is evacuated before recharge. We do not vent refrigerant to atmosphere — it is recovered, and the system is leak-tested before it is refilled."),
    ],
    sections=[
        dict(kind="intro", id="page-intro",
             paras=[
                "'Fridge not cold, probably need gas' is the most common sentence we hear, and it is half right. Yes, low refrigerant is the usual reason a commercial fridge stops cooling — but refrigerant is not fuel. It does not get used up. If the level has dropped, there is a hole in the circuit, and the only repair that lasts is finding it.",
                "We pressure-test, locate the leak, repair it, evacuate the system properly, and recharge to the correct weight for that unit. Across Kuala Lumpur and Selangor, on commercial fridges, display chillers and freezers.",
             ]),
        dict(kind="symptoms", id="symptoms",
             h3="Signs Of A Refrigerant Leak",
             rows=[
                ("Runs non-stop, never reaches temperature","Low charge from a slow leak","Pressure test and leak detection"),
                ("Evaporator frosts only at one end","Partial charge, restricted circuit","Coil and circuit inspection"),
                ("Cooling gets weaker week by week","Progressive leak","Locate and repair leak"),
                ("Oil residue at a joint","Leak at flare or braze point","Joint repair and re-braze"),
                ("Compressor very hot","Low charge causing poor cooling of the compressor","Charge and load test"),
                ("Sudden total loss of cooling","Major leak or electrical fault","Diagnose before assuming gas"),
             ]),
        dict(kind="text", id="what-we-check",
             h3="How We Do It Properly",
             paras=[
                "A correct gas repair has an order: confirm the fault, pressure-test the circuit, locate the leak, repair it, evacuate the system with a vacuum pump to remove moisture and air, then charge by weight to the figure on the unit's nameplate. Skipping the evacuation step is what causes repeat failures and iced-up capillary tubes.",
                "We also check why the leak happened. Vibration at a flare joint, corrosion on an evaporator in a wet kitchen, or a poorly supported pipe run will all leak again unless the underlying cause is dealt with.",
             ]),
        dict(kind="cta_mid", id="cta"),
        dict(kind="related", id="related",
             h3="Related Services",
             cards=[
                ("/commercial-fridge-repair/","refrigerator","Commercial Fridge Repair","Full diagnosis of the whole cabinet."),
                ("/compressor-repair/","settings","Compressor &amp; Control","If the compressor is also affected."),
                ("/chest-freezer-repair/","package","Chest Freezer Repair","Freezers that are not freezing."),
             ]),
    ],
))

PAGES.append(dict(
    slug="compressor-repair/", out="compressor-repair/index.html",
    title="Fridge Compressor Repair &amp; Replacement KL Selangor | WAI COOL",
    desc="Commercial fridge compressor repair and replacement in KL and Selangor. Compressor testing under load, thermostat, defrost timer, control board and fan motor faults. Call 018-244 9286 (WAI).",
    og_title="Fridge Compressor Repair &amp; Replacement | WAI COOL",
    hero_eyebrow="Service",
    hero_h2="Compressor, Thermostat &amp; Control Repair",
    hero_slogan="Test it properly before you condemn it.",
    hero_sub="Compressor, thermostat, defrost control, fan motor, control board",
    nav_active="compressor-repair",
    crumb=[("Home","/"),("Compressor Repair",None)],
    faq=[
        ("How do I know if my fridge compressor has failed?",
         "The honest answer is that you cannot tell from the outside. A compressor that is hot and silent, one that trips the breaker, and one that hums and cuts out can all look the same from the front of the cabinet — and two of those three are fixable without replacing the compressor. We test windings, insulation and running current under load before recommending replacement."),
        ("Do you replace the compressor or repair it?",
         "Commercial hermetic compressors are replaced, not repaired — they are sealed units. What we do first is prove the compressor is actually the fault. A failed start capacitor, a stuck relay or a blocked capillary can imitate a dead compressor very convincingly."),
        ("My fridge keeps cutting out and restarting. Is that the compressor?",
         "Sometimes, but often it is the thermostat, a dirty condenser causing high-pressure cut-out, or a failing start relay. Cutting out is a symptom that needs measuring, not a diagnosis."),
        ("Can you replace a fridge thermostat?",
         "Yes. Mechanical and electronic thermostats, defrost timers and control boards are all replaced on site as part of a repair."),
    ],
    sections=[
        dict(kind="intro", id="page-intro",
             paras=[
                "Condemning a compressor is the most expensive call in refrigeration repair, so it should be the last conclusion, not the first. We test the compressor properly — winding resistance, insulation to earth, and running current under load — before anyone talks about replacement.",
                "Plenty of 'dead compressor' jobs turn out to be a failed start capacitor, a stuck relay, a thermostat that never closes, or a condenser so blocked the system cuts out on high pressure. Those are all cheaper repairs. We test across Kuala Lumpur and Selangor on commercial fridges, display chillers and freezers.",
             ]),
        dict(kind="symptoms", id="symptoms",
             h3="Symptoms We Get Called For",
             rows=[
                ("Hums then clicks off","Start relay or capacitor, or seized compressor","Relay, capacitor and current test"),
                ("Completely silent, warm cabinet","No power, thermostat open, or compressor open circuit","Continuity and supply test"),
                ("Trips the breaker","Insulation breakdown or shorted winding","Insulation resistance test"),
                ("Runs but no cooling at all","Compressor not pumping, or total loss of charge","Pump-down and pressure test"),
                ("Cuts out after a few minutes","High pressure from blocked condenser or overcharge","Pressure reading and coil check"),
                ("Temperature swings","Thermostat or control board fault","Control circuit test"),
             ]),
        dict(kind="text", id="what-we-check",
             h3="Testing Before Replacing",
             paras=[
                "Three measurements decide it: winding resistance across the terminals, insulation resistance to earth, and running current compared with the nameplate figure. Together they separate a dead compressor from a healthy compressor with a bad start circuit.",
                "If replacement is genuinely needed, the system is evacuated, the old unit removed with the refrigerant recovered, the new compressor fitted with a new filter drier, the circuit pressure-tested, evacuated and charged to the correct weight. That sequence is the difference between a repair that lasts years and one that fails in months.",
             ]),
        dict(kind="cta_mid", id="cta"),
        dict(kind="related", id="related",
             h3="Related Services",
             cards=[
                ("/fridge-gas-leak-repair/","wind","Gas Leak &amp; Top-Up","Test the charge before condemning the compressor."),
                ("/commercial-fridge-repair/","refrigerator","Commercial Fridge Repair","Whole-cabinet diagnosis."),
                ("/display-chiller-repair/","store","Display Chiller Repair","Showcase and beverage chiller faults."),
             ]),
    ],
))


# ---------------------------------------------------------------- job gallery
# 30 real on-site photos, cropped from the owner's contact sheet (assets/jobs/).
# Alt text describes what is actually visible — no invented claims.
JOBS = [
    ("job-01.jpg", "Glass door beverage chiller repair at a shop - compressor and piping being serviced"),
    ("job-02.jpg", "Commercial fridge compressor and condenser fan being replaced on site"),
    ("job-03.jpg", "Outdoor condensing unit repair for a commercial refrigerator"),
    ("job-04.jpg", "Three door glass display chiller being repaired at a restaurant"),
    ("job-05.jpg", "Undercounter chiller compressor serviced with refrigerant charging equipment"),
    ("job-06.jpg", "Counter chiller compressor and gas charging on a kitchen worktop"),
    ("job-07.jpg", "Commercial fridge condensing unit and fan motor replacement"),
    ("job-08.jpg", "Back of a commercial refrigerator with copper pipework being re-brazed"),
    ("job-09.jpg", "Empty stainless steel commercial fridge cabinet after evaporator repair"),
    ("job-10.jpg", "Control box rewiring on a commercial refrigerator"),
    ("job-11.jpg", "Refrigerator control board and PCB replacement"),
    ("job-12.jpg", "Glass door commercial fridge with the door seal being checked"),
    ("job-13.jpg", "Base of an upright commercial fridge - compressor and drain line access"),
    ("job-14.jpg", "Two replacement compressors and tools laid out before fitting"),
    ("job-15.jpg", "Twin compressor replacement prepared for a commercial refrigeration unit"),
    ("job-16.jpg", "Two door stainless steel glass chiller serviced at a shop front"),
    ("job-17.jpg", "Copper refrigeration pipe run removed for leak repair"),
    ("job-18.jpg", "Evaporator coil inside a commercial fridge being cleaned and tested"),
    ("job-19.jpg", "Chiller cabinet interior with evaporator panel removed for repair"),
    ("job-20.jpg", "Dirty condenser coil and fan on a commercial fridge - the usual cause of overheating"),
    ("job-21.jpg", "Refrigerator base panel removed to reach the compressor"),
    ("job-22.jpg", "Domestic style fridge door gasket and shelf repair"),
    ("job-23.jpg", "Double door refrigerator lit up and running after repair"),
    ("job-24.jpg", "Chest freezer compressor repair at a shop"),
    ("job-25.jpg", "Condenser coil assembly for a chest freezer being repaired"),
    ("job-26.jpg", "Stainless steel chiller with the electrical control box open"),
    ("job-27.jpg", "Compressor and fan motor replacement with tool kit on site"),
    ("job-28.jpg", "Two refrigeration control boards being diagnosed"),
    ("job-29.jpg", "Gold frame glass door display freezer serviced at a retail shop"),
    ("job-30.jpg", "Side condenser fan replacement on a commercial refrigerator"),
]


# ---------------------------------------------------------------- area pages
# One page per district, each with its own copy. Do NOT template-swap the city
# name into identical paragraphs — Google treats that as a doorway page.
AREAS = [
    dict(
        slug="fridge-repair-rawang", name="Rawang",
        subs=["Bandar Tasik Puteri", "Country Homes", "Anggun City", "Kundang", "Bukit Beruntung", "Batang Kali", "Taman Bersatu", "Pekan Rawang"],
        intro=[
            "Rawang is our home base, so this is the area we can reach fastest and know best. The shoplots around Pekan Rawang and the newer commercial rows in Bandar Tasik Puteri, Country Homes and Anggun City are typical of the town: a mix of kopitiam, bakery, mini market, workshop canteen and small factory kitchens, each running one or two commercial cabinets.",
            "What we see most in Rawang is equipment that was bought used and never serviced. A second-hand display chiller arrives with a hard gasket and a condenser nobody has cleaned, works for a season, and then stops holding temperature right when the shop is busiest. Because we are based here, we can come back and check it properly instead of fixing it once and disappearing.",
            "We also cover the northern stretch — Kundang, Bukit Beruntung, Batang Kali and the industrial units along the Rawang bypass — where a compressor that fails on a Friday can cost a whole weekend of stock.",
        ],
        bm="Kami berpangkalan di Rawang. Servis pembaikan peti sejuk komersial, chiller pamer dan chest freezer untuk kedai di Rawang, Bandar Tasik Puteri, Country Homes, Kundang dan Bukit Beruntung. Datang ke premis, periksa dahulu, sebut harga sebelum kerja.",
        faq=[
            ("Are you based in Rawang?",
             "Yes, Rawang is our base. That means shorter travel time and we can come back to check a repair rather than doing a one-off visit and disappearing."),
            ("Do you cover Bandar Tasik Puteri and Country Homes?",
             "Yes — Rawang town, Bandar Tasik Puteri, Country Homes, Anggun City, Taman Bersatu, and north to Kundang, Bukit Beruntung and Batang Kali."),
            ("My shop bought a used display chiller and it stopped cooling after a few months. Can it be saved?",
             "Usually yes. Used cabinets typically need a gasket, a condenser clean and a correct refrigerant charge. We look for the leak first rather than just topping up gas, because a used unit that lost gas will lose it again."),
            ("Ada servis di Rawang untuk peti sejuk kedai?",
             "Ada, dan kami berpangkalan di Rawang. Hubungi WhatsApp dengan gambar unit dan lokasi untuk pengesahan."),
        ],
    ),
    dict(
        slug="fridge-repair-sungai-buloh", name="Sungai Buloh",
        subs=["Pekan Sungai Buloh", "Kwasa Damansara", "Bukit Rahman Putra", "Bandar Baru Sungai Buloh", "Kampung Baru Sungai Buloh", "Subang Bestari", "Kota Damansara (north)"],
        intro=[
            "Sungai Buloh is a long, spread-out town, and the refrigeration follows the split. Along the old Pekan Sungai Buloh shophouses you find older grocery shops, coffee shops and provision stores running cabinets that have been in service for a decade or more. Towards Bandar Baru Sungai Buloh, Subang Bestari and the Kwasa Damansara side, the premises are newer and the equipment is more likely to be an inverter unit with a control board than a simple mechanical fridge.",
            "That means two different kinds of call. An older provision shop on the old side is usually a refrigerant leak, a worn door gasket or a condenser packed with dust from the main road. A newer unit on the Kwasa side is more often an electrical fault — a sensor, a board, a fan motor.",
            "We repair both on site, and because Sungai Buloh sits between Rawang and Petaling Jaya, it is a short run for us either way.",
        ],
        bm="Servis pembaikan peti sejuk komersial di Sungai Buloh, Bandar Baru Sungai Buloh, Bukit Rahman Putra dan Subang Bestari. Kami baiki peti sejuk kedai runcit, chiller minuman dan chest freezer. Pemeriksaan dan sebut harga di premis anda.",
        faq=[
            ("Do you cover the old Pekan Sungai Buloh shophouses?",
             "Yes — Pekan Sungai Buloh, Kampung Baru Sungai Buloh, Bandar Baru Sungai Buloh and Bukit Rahman Putra are all covered."),
            ("My provision shop fridge in Sungai Buloh has been repaired twice and still goes warm. Why?",
             "Usually because the leak was never located and only the gas was topped up. A sealed circuit does not consume refrigerant — if it drops again, gas is escaping and has to be found."),
            ("Do you handle the newer inverter chillers around Kwasa Damansara?",
             "Yes. Newer units fail on sensors, boards and fan motors more often than on gas, so we read the fault code and test the circuit rather than assuming it needs a top-up."),
            ("Boleh datang ke Sungai Buloh hari yang sama?",
             "Hantar mesej WhatsApp dengan lokasi dan jenis kerosakan. Kami akan maklumkan slot terawal yang ada."),
        ],
    ),
    dict(
        slug="fridge-repair-selayang", name="Selayang",
        subs=["Pasar Borong Selayang", "Selayang Baru", "Selayang Jaya", "Batu Caves", "Taman Selayang", "Gombak", "Rawang (south)"],
        intro=[
            "Selayang is a wholesale town, and that changes what a freezer has to survive. Around Pasar Borong Selayang the traders handle frozen seafood, meat and produce at volume — chest freezers and cold rooms run loaded and opened constantly, often in premises with poor ventilation and a floor that stays wet.",
            "The failures we see here are volume failures. A freezer that is fine in a cafe fails in a wholesale store because it never gets a chance to cycle off, its condenser is blocked with debris, and eventually the compressor gives up. When a cold room or a bank of chest freezers goes down in Selayang, the loss is measured in thousands of ringgit of stock, not in one cabinet.",
            "We treat those calls as urgent for exactly that reason, and we pressure-test before charging — because a wholesale unit that is low on gas is leaking, and a second failure the following week costs far more than finding it properly the first time.",
        ],
        bm="Pembaikan peti sejuk komersial dan freezer untuk peniaga borong di Selayang, termasuk kawasan Pasar Borong Selayang, Selayang Baru dan Selayang Jaya. Kami baiki freezer yang tidak beku, chiller yang tidak sejuk dan kebocoran gas. Sebut harga sebelum kerja.",
        faq=[
            ("Do you service the freezer units used by traders at Pasar Borong Selayang?",
             "Yes. Wholesale freezers run harder than most — loaded, opened constantly, often in wet premises — so we prioritise the condenser and compressor condition rather than only checking the gas."),
            ("One of my chest freezers in Selayang is only 'a bit cold'. Is that urgent?",
             "Yes. A freezer holding -5°C instead of -18°C is already failing, and the stock inside is degrading before it looks spoiled to you. It is cheaper to fix now than after a full stock loss."),
            ("Do you cover Batu Caves and Gombak as well?",
             "Yes — Selayang, Selayang Baru, Selayang Jaya, Taman Selayang, Batu Caves, Gombak and south Rawang."),
            ("Freezer saya di Selayang tidak cukup sejuk. Boleh periksa hari ini?",
             "Hantar WhatsApp dengan gambar unit dan lokasi. Kami utamakan kes borong kerana risiko kerugian stok yang besar."),
        ],
    ),
    dict(
        slug="fridge-repair-shah-alam", name="Shah Alam",
        subs=["Seksyen 7", "Seksyen 13", "Seksyen 15", "Seksyen 22", "Seksyen 25", "Seksyen 26", "Kota Kemuning", "Setia Alam", "Bukit Jelutong"],
        intro=[
            "Shah Alam is where most of our Malay customers are, and the equipment there is different in character. Factory canteens in the industrial sections run large upright chillers that must stay cold through three shift changes. Kenduri and catering kitchens run banks of chest freezers holding raw material for events booked weeks ahead. Warung and nasi kandar shops run beverage glass-door chillers that have to look clean and work hard at the same time.",
            "Catering is the one we worry about most. A caterer holding frozen chicken and beef for a 500-pax event cannot absorb a freezer failure overnight, and by the time the temperature is visibly wrong the stock is already compromised. We would rather be called when the freezer is 'a bit cold' than after the event.",
            "We cover the whole of Shah Alam, from Seksyen 7 and Seksyen 13 through the industrial sections to Kota Kemuning, Bukit Jelutong and Setia Alam, and we are happy to work in Bahasa Malaysia.",
        ],
        bm="Kami menyediakan perkhidmatan pembaikan peti sejuk komersial di seluruh Shah Alam — Seksyen 7, 13, 15, 22, 25, 26, Kota Kemuning, Bukit Jelutong dan Setia Alam. Kami membaiki peti sejuk kafeteria kilang, chiller minuman warung, dan chest freezer untuk katering kenduri. Boleh berurusan dalam Bahasa Malaysia.",
        faq=[
            ("Do you speak Bahasa Malaysia?",
             "Yes. Kami boleh berurusan dalam Bahasa Malaysia sepenuhnya — daripada panggilan pertama sehingga sebut harga dan kerja siap."),
            ("Can you repair the freezers used by kenduri caterers in Shah Alam?",
             "Yes, and we treat catering freezers as urgent. A unit that is only partly cold is already a risk to stock booked for an event, so we would rather come early than after the loss."),
            ("Do you service factory canteen chillers in the Shah Alam industrial sections?",
             "Yes — Seksyen 15, 22, 25 and 26 industrial area canteens, including the large upright chillers that run through shift changes without stopping."),
            ("Berapa kos untuk baiki peti sejuk di Shah Alam?",
             "Kos bergantung pada kerosakan — kebocoran gas, pemampat atau papan kawalan adalah kerja yang berbeza. Kami periksa dahulu dan beri sebut harga sebelum kerja bermula."),
        ],
    ),
    dict(
        slug="fridge-repair-kepong", name="Kepong",
        subs=["Kepong Baru", "Jinjang", "Metro Prima", "Bandar Menjalara", "Sri Damansara", "Desa ParkCity", "Kepong Industrial Area"],
        intro=[
            "Kepong is a working commercial district in the north of Kuala Lumpur, and it shows in the refrigeration we get called out to. The shoplots along Kepong Baru and Metro Prima run old glass-door beverage chillers that have been in service for years, the food courts run chest freezers at full load all day, and the industrial units off Kepong Industrial Area run four-door kitchen chillers that never get a proper cleaning.",
            "That mix matters. A display chiller in a busy drinks shop fails on gaskets and airflow. A chest freezer in a food court fails on a packed condenser. A four-door kitchen chiller fails on grease. We carry the parts for all three and repair on site rather than pulling your cabinet out of the shop.",
            "Kepong also has a lot of shophouse premises where the refrigeration sits in a tight back lane with poor ventilation — we see overheating-related compressor failures here more than in newer commercial centres, simply because the unit has nowhere to reject heat.",
        ],
        bm="Kami membaiki peti sejuk komersial di Kepong, Jinjang, Metro Prima, Bandar Menjalara dan kawasan sekitarnya. Juruteknik datang ke premis anda, periksa dahulu, dan beri sebut harga sebelum kerja bermula. Kami uruskan peti sejuk pamer, chiller dapur, chest freezer dan pembaikan kebocoran gas.",
        faq=[
            ("Do you cover Kepong, Jinjang and Metro Prima?",
             "Yes — Kepong and the surrounding shoplot areas including Jinjang, Metro Prima, Bandar Menjalara and Sri Damansara. Message us on WhatsApp with your address and we will confirm the slot."),
            ("My shop in Kepong has an old glass-door drinks chiller that keeps fogging up. Can it be repaired?",
             "Usually yes. Fogging on an older glass-door unit is normally the door gasket gone hard or the anti-condensation heater failed — both are repairable on site and cheaper than replacing a working cabinet."),
            ("Do you service the four-door kitchen fridges in Kepong Industrial Area?",
             "Yes, including the grease-packed condenser problem those units get. A condenser that has never been cleaned forces the compressor to run hot, which is why so many of them fail early."),
            ("Berapa lama untuk datang ke Kepong?",
             "Hubungi kami di WhatsApp dengan lokasi anda. Kami akan maklumkan slot terawal yang ada pada hari tersebut."),
        ],
    ),
    dict(
        slug="fridge-repair-cheras", name="Cheras",
        subs=["Cheras Selatan", "Taman Connaught", "Cheras Perdana", "Bandar Tun Hussein Onn", "Mahkota Cheras", "Alam Damai", "Sri Petaling"],
        intro=[
            "Cheras is one of the densest residential and commercial belts in Kuala Lumpur, and the refrigeration load follows the population. Kopitiam, bakery, mini market, chap fan shop, dessert shop — most of these run at least one display chiller and one chest freezer, often both bought second-hand.",
            "Second-hand cabinets are where most of our Cheras calls start. A used display chiller sold without a service history usually arrives with a tired gasket, a condenser that has never been cleaned, and a refrigerant charge that is already slightly low. It works for a few months and then stops holding temperature during the busiest part of the day.",
            "We repair on site across Cheras, from Taman Connaught through Bandar Tun Hussein Onn and Mahkota Cheras. For bakery and cake shops we treat the showcase as a priority, because fogged glass costs sales immediately even when the cabinet is technically still cooling.",
        ],
        bm="Perkhidmatan pembaikan peti sejuk komersial untuk kedai makan, kedai kek, mini market dan kedai runcit di seluruh Cheras. Kami baiki peti sejuk pamer yang berkabus, chiller yang tidak sejuk, dan chest freezer yang tidak beku. Harga disebut dahulu sebelum kerja dijalankan.",
        faq=[
            ("Can you repair a second-hand display chiller I bought in Cheras?",
             "Yes, and it is usually worth it. Used cabinets normally need a gasket, a condenser clean and a correct refrigerant charge — far less than the price of a new showcase."),
            ("My bakery showcase in Taman Connaught fogs up every morning. Is that fixable?",
             "Yes. Morning fogging is the classic sign of a failed anti-condensation heater or a gasket that no longer seals. We check both, plus the drain, in one visit."),
            ("Do you cover Bandar Tun Hussein Onn and Mahkota Cheras?",
             "Yes, the whole Cheras belt including Cheras Selatan, Cheras Perdana, Alam Damai and Sri Petaling."),
            ("Ada servis untuk peti sejuk pamer kek yang berkabus?",
             "Ada. Kabus pada kaca biasanya disebabkan elemen anti-kabus rosak atau getah pintu tidak rapat lagi. Kedua-duanya boleh dibaiki di premis anda."),
        ],
    ),
    dict(
        slug="fridge-repair-petaling-jaya", name="Petaling Jaya",
        subs=["SS2", "Damansara Utama", "Kota Damansara", "Section 13", "Section 14", "Taman Megah", "Sea Park", "Kelana Jaya"],
        intro=[
            "Petaling Jaya splits into two very different refrigeration problems. In the commercial and office areas — Section 13, Section 14, Kelana Jaya — the equipment is usually newer, better specified, and the faults are electrical: control boards, sensors, inverter compressors. In the older shoplot food areas like SS2, Sea Park and Taman Megah, it is the opposite: solid old cabinets with mechanical faults, worn gaskets and condensers nobody has cleaned in years.",
            "That difference changes how we diagnose. An inverter unit throwing a fault code needs the board read and the sensor values checked, not a gas top-up. An old mechanical cabinet that stopped cooling usually needs the circuit pressure-tested and the gasket replaced before anything else.",
            "We work across PJ on site, including cake shops and bakeries around SS2 and Damansara Utama where the display showcase is the main selling surface.",
        ],
        bm="Pembaikan peti sejuk komersial di Petaling Jaya termasuk SS2, Damansara Utama, Kota Damansara, Section 13, Taman Megah dan Kelana Jaya. Kami baiki chiller pamer, peti sejuk dapur empat pintu, dan freezer. Juruteknik datang ke premis, bukan anda yang hantar unit ke bengkel.",
        faq=[
            ("My fridge in PJ shows a fault code on the control panel. Can you diagnose it?",
             "Yes. On newer inverter units a fault code points to a sensor, board or compressor drive — we read the code and test the actual circuit rather than guessing from the display."),
            ("Do you repair the old display chillers in SS2 and Sea Park shoplots?",
             "Yes. Those older mechanical cabinets are usually a gasket, thermostat or refrigerant leak — all repairable, and worth repairing because the cabinet body outlasts modern units."),
            ("Do you cover Kota Damansara and Damansara Utama?",
             "Yes, and the rest of PJ including Section 13, Section 14, Taman Megah and Kelana Jaya."),
            ("Peti sejuk saya keluar kod error. Boleh periksa?",
             "Boleh. Kami akan baca kod tersebut dan uji litar sebenar — sensor, papan kawalan atau pemampat — sebelum cadangkan pembaikan."),
        ],
    ),
    dict(
        slug="fridge-repair-subang-jaya", name="Subang Jaya",
        subs=["SS15", "USJ", "Bandar Sunway", "Putra Heights", "Subang Permai", "USJ Taipan"],
        intro=[
            "Subang Jaya runs on food and beverage. The SS15 and Taipan commercial areas, plus Bandar Sunway next door, are packed with cafes, bubble tea shops, dessert outlets and restaurants — and almost every one of them depends on a glass-door beverage chiller and a display cabinet that has to look right, not just run cold.",
            "The pattern we see most here is a cabinet that is still cooling but no longer presentable: condensation on the glass, warm bottom shelves, lighting half dead. In a cafe that is a sales problem before it is a refrigeration problem, so we treat airflow, gaskets and lighting as part of the same repair.",
            "We also cover the USJ residential shoplots and Putra Heights, where smaller outlets run undercounter chillers and chest freezers where the fault is usually gas or a condenser that has never been cleaned.",
        ],
        bm="Servis pembaikan peti sejuk untuk kafe, kedai minuman dan restoran di Subang Jaya, Bandar Sunway, USJ dan Putra Heights. Kami baiki peti sejuk pamer yang berkabus, chiller minuman, dan freezer yang tidak sejuk. Datang ke premis anda.",
        faq=[
            ("Do you repair the glass-door beverage chillers used in SS15 cafes?",
             "Yes, and those are usually a gasket, airflow or lighting fault rather than a compressor. We check all three because a cabinet that looks wrong loses sales even while it is cooling."),
            ("My bubble tea shop chiller has a warm bottom shelf. What causes that?",
             "Almost always airflow — a weak evaporator fan or product stacked past the air return. Turning the thermostat down only freezes the top shelf and makes it worse."),
            ("Do you cover Bandar Sunway and Putra Heights?",
             "Yes. Subang Jaya, USJ, SS15, Taipan, Bandar Sunway, Putra Heights and Subang Permai."),
            ("Boleh baiki peti sejuk pamer di kedai saya di USJ?",
             "Boleh. Kami periksa kaca berkabus, suhu rak bawah dan lampu dalam satu lawatan."),
        ],
    ),
    dict(
        slug="fridge-repair-klang", name="Klang",
        subs=["Bukit Tinggi", "Bandar Botanic", "Setia Alam", "Meru", "Kapar", "Port Klang", "Taman Sentosa"],
        intro=[
            "Klang is a port and industrial city, and its refrigeration reflects that. Cold storage, seafood traders, provision shops and wet-market suppliers around Port Klang and Meru put far harder hours on a freezer than a cafe ever will — doors open constantly, ambient humidity is high, and the equipment is often running at maximum capacity for twelve hours a day.",
            "That environment produces a particular failure pattern: condenser coils clogged with salt air and dust, chest freezers that ice up around the lid because the gasket has gone, and compressors that fail from running non-stop rather than from any single electrical fault.",
            "We repair across Klang including Bukit Tinggi, Bandar Botanic, Setia Alam and Taman Sentosa, on site, with the leak testing and charging equipment needed for a proper gas repair rather than a top-up.",
        ],
        bm="Pembaikan peti sejuk komersial dan freezer di Klang, Bukit Tinggi, Bandar Botanic, Setia Alam, Meru dan Port Klang. Kami baiki freezer yang tidak beku, chiller yang tidak sejuk dan kebocoran gas. Pemeriksaan di premis anda.",
        faq=[
            ("My chest freezer in Port Klang ices up around the lid every few weeks. Why?",
             "Warm humid air is getting past the lid gasket. In coastal Klang that happens fast. We replace the gasket and check the lid alignment; if it returns, the defrost side needs checking."),
            ("Do you handle seafood and cold storage freezers in Klang?",
             "Yes. Those units run harder than most, so we prioritise condenser condition and compressor loading rather than just topping up gas."),
            ("Do you cover Setia Alam, Meru and Kapar?",
             "Yes — Klang island and the surrounding areas including Bukit Tinggi, Bandar Botanic, Setia Alam, Meru, Kapar and Taman Sentosa."),
            ("Freezer saya di Klang tidak cukup sejuk. Boleh datang periksa?",
             "Boleh. Kami uji tekanan gas dan keadaan kondenser terlebih dahulu, kerana kedua-duanya punca biasa di kawasan ini."),
        ],
    ),
    dict(
        slug="fridge-repair-puchong", name="Puchong",
        subs=["Bandar Puchong Jaya", "Puchong Utama", "Pusat Bandar Puchong", "Taman Kinrara", "Bandar Bukit Puchong", "Puchong Permai"],
        intro=[
            "Puchong grew fast, and a lot of its commercial refrigeration was installed at the same time and is now failing at the same time. The shoplots along Bandar Puchong Jaya and Puchong Utama are full of bakeries, cafe chains, steamboat restaurants and grocery outlets running equipment that is now six to ten years old.",
            "At that age the failures cluster: door gaskets harden and stop sealing, condenser coils are blocked from never being cleaned, and the first refrigerant leaks appear at the flare joints. None of those are terminal — but left alone they turn into a burnt compressor, which is where the expensive bill comes from.",
            "We repair on site across Puchong, including Taman Kinrara, Bandar Bukit Puchong and Puchong Permai, on fridges, display chillers and freezers.",
        ],
        bm="Servis pembaikan peti sejuk komersial di Puchong, Bandar Puchong Jaya, Puchong Utama, Taman Kinrara dan Bandar Bukit Puchong. Kami baiki chiller pamer, peti sejuk dapur dan chest freezer. Sebut harga diberikan sebelum kerja.",
        faq=[
            ("My Puchong shop fridge is about eight years old and no longer cold enough. Repair or replace?",
             "Usually repair. At that age the common faults are gaskets, a blocked condenser and a slow refrigerant leak — all fixable. A cabinet only stops being worth repairing when the body or the evaporator is corroded through."),
            ("Do you cover Taman Kinrara and Bandar Bukit Puchong?",
             "Yes, all of Puchong including Puchong Jaya, Puchong Utama, Pusat Bandar Puchong, Kinrara and Puchong Permai."),
            ("Can you service a steamboat restaurant's display chiller on a weekend?",
             "Message us on WhatsApp with your location and the fault. We will tell you the earliest slot available — we do not promise a time we cannot keep."),
            ("Peti sejuk lama saya sudah tidak sejuk. Masih boleh dibaiki?",
             "Biasanya boleh. Punca biasa ialah getah pintu, kondenser kotor dan kebocoran gas perlahan. Kami periksa dahulu sebelum cadangkan penggantian."),
        ],
    ),
]

for a in AREAS:
    PAGES.append(dict(
        slug=a["slug"] + "/", out=a["slug"] + "/index.html",
        title=f"Fridge Repair {a['name']} | Commercial Chiller &amp; Freezer Service | WAI COOL",
        desc=f"Commercial fridge, display chiller and chest freezer repair in {a['name']}. On-site service, gas leak repair, compressor replacement. Quoted before work. Call 018-244 9286 (WAI).",
        og_title=f"Fridge Repair {a['name']} | WAI COOL",
        hero_eyebrow=f"Service Area — {a['name']}",
        hero_h2=f"Fridge Repair in {a['name']}",
        hero_slogan="We come to your premises. We quote before we start.",
        hero_sub=f"Commercial fridges, display chillers and freezers across {a['name']}",
        nav_active=a["slug"],
        crumb=[("Home", "/"), ("Fridge Repair " + a["name"], None)],
        faq=a["faq"],
        sections=[
            dict(kind="intro", id="page-intro", paras=a["intro"], my=a["bm"]),
            dict(kind="links_sub", id="covered", h3=f"Areas We Cover In {a['name']}", subs=a["subs"]),
            dict(kind="cards_small", id="what", h3="What We Repair Here",
                 cards=[
                     ("/commercial-fridge-repair/", "refrigerator", "Commercial Fridge Repair", "Two-door, four-door and undercounter kitchen fridges.", "job-21.jpg"),
                     ("/display-chiller-repair/", "store", "Display Chiller Repair", "Cake showcases, beverage glass-door chillers.", "job-04.jpg"),
                     ("/chest-freezer-repair/", "package", "Chest Freezer Repair", "Chest freezers and ice cream cabinets.", "job-24.jpg"),
                     ("/fridge-gas-leak-repair/", "wind", "Gas Leak &amp; Top-Up", "Leak detection and correct recharge.", "job-06.jpg"),
                     ("/compressor-repair/", "settings", "Compressor Repair", "Testing, replacement, control faults.", "job-15.jpg"),
                 ]),
            dict(kind="cta_mid", id="cta"),
            dict(kind="imgs_strip", id="jobs", h3=f"Recent Work",
                 note="Photos taken on the job. Customer premises are not named."),
        ],
    ))

# area hub page
PAGES.append(dict(
    slug="fridge-repair-klang-valley/", out="fridge-repair-klang-valley/index.html",
    title="Fridge Repair Klang Valley | Commercial Chiller &amp; Freezer Service | WAI COOL",
    desc="Commercial fridge, display chiller and chest freezer repair across Klang Valley — Kuala Lumpur, Kepong, Cheras, Petaling Jaya, Subang Jaya, Klang and Puchong. On-site. Call 018-244 9286 (WAI).",
    og_title="Fridge Repair Klang Valley | WAI COOL",
    hero_eyebrow="Service Area",
    hero_h2="Commercial Fridge Repair Across Klang Valley",
    hero_slogan="Kuala Lumpur, Selangor — we come to you.",
    hero_sub="Pick your area below",
    nav_active="fridge-repair-klang-valley",
    crumb=[("Home", "/"), ("Fridge Repair Klang Valley", None)],
    faq=[
        ("Which areas of Klang Valley do you cover?",
         "Kuala Lumpur and Selangor — specifically Kepong, Cheras, Petaling Jaya, Subang Jaya, Klang and Puchong, plus the surrounding shoplot areas named on each district page. Message us on WhatsApp with your address if you are unsure."),
        ("Do you charge for travel within Klang Valley?",
         "We inspect and quote before any work starts. Tell us your location on WhatsApp and we will confirm the arrangement for your area before we come."),
        ("Do you come to my shop, or do I need to send the fridge to a workshop?",
         "We come to you. Commercial fridges, display chillers and chest freezers are repaired on site at your premises."),
        ("Kawasan mana yang anda liputi?",
         "Kuala Lumpur dan Selangor — Kepong, Cheras, Petaling Jaya, Subang Jaya, Klang dan Puchong. Hubungi WhatsApp dengan alamat anda untuk pengesahan."),
    ],
    sections=[
        dict(kind="intro", id="page-intro",
             paras=[
                "Commercial refrigeration is a Klang Valley problem more than anywhere else in Malaysia: dense shoplots, cafes and kitchens running equipment hard, in heat and humidity, on cabinets that are often a decade old. We repair fridges, display chillers and freezers on site across the valley — from our base in Rawang down through Sungai Buloh, Selayang and Kepong, west to Shah Alam and Klang, and south through Petaling Jaya, Subang Jaya, Puchong and Cheras.",
                "Choose your district below. Each page explains what we actually find in that area — because a chest freezer in Port Klang and a cake showcase in SS2 fail for completely different reasons.",
             ],
             my="Khidmat pembaikan peti sejuk komersial di seluruh Lembah Klang. Juruteknik datang ke premis anda, memeriksa kerosakan, dan memberi sebut harga sebelum kerja dimulakan."),
        dict(kind="area_grid", id="districts", h3="Choose Your Area",
             areas=[
                 ("fridge-repair-rawang", "Rawang", "Our base — Bandar Tasik Puteri, Country Homes, Kundang, Bukit Beruntung"),
                 ("fridge-repair-sungai-buloh", "Sungai Buloh", "Pekan Sungai Buloh, Bandar Baru, Bukit Rahman Putra, Kwasa Damansara"),
                 ("fridge-repair-selayang", "Selayang", "Pasar Borong Selayang, Selayang Baru, Selayang Jaya, Batu Caves, Gombak"),
                 ("fridge-repair-kepong", "Kepong", "Kepong Baru, Jinjang, Metro Prima, Menjalara, Sri Damansara"),
                 ("fridge-repair-shah-alam", "Shah Alam", "Seksyen 7, 13, 15, 22, 25, 26, Kota Kemuning, Bukit Jelutong"),
                 ("fridge-repair-cheras", "Cheras", "Taman Connaught, Tun Hussein Onn, Mahkota Cheras, Sri Petaling"),
                 ("fridge-repair-petaling-jaya", "Petaling Jaya", "SS2, Damansara Utama, Kota Damansara, Section 13, Kelana Jaya"),
                 ("fridge-repair-subang-jaya", "Subang Jaya", "SS15, USJ, Bandar Sunway, Putra Heights"),
                 ("fridge-repair-klang", "Klang", "Bukit Tinggi, Bandar Botanic, Setia Alam, Meru, Port Klang"),
                 ("fridge-repair-puchong", "Puchong", "Puchong Jaya, Puchong Utama, Kinrara, Bukit Puchong"),
             ]),
        dict(kind="cta_mid", id="cta"),
    ],
))


ALL_SERVICES = [
    ("commercial-fridge-repair", "/commercial-fridge-repair/", "Commercial Fridge Repair"),
    ("display-chiller-repair", "/display-chiller-repair/", "Display Chiller Repair"),
    ("chest-freezer-repair", "/chest-freezer-repair/", "Chest Freezer Repair"),
    ("fridge-gas-leak-repair", "/fridge-gas-leak-repair/", "Gas Leak &amp; Top-Up"),
    ("compressor-repair", "/compressor-repair/", "Compressor Repair"),
]

# ---------------------------------------------------------------- schema
def build_schema(p):
    url = DOMAIN + "/" + p["slug"]
    graph = [
        {
            "@type": "LocalBusiness",
            "@id": DOMAIN + "/#business",
            "name": BRAND,
            "url": DOMAIN + "/",
            "telephone": "+60182449286",
            "email": EMAIL,
            "sameAs": [FB],
            "description": "Commercial refrigeration repair in Kuala Lumpur and Selangor — commercial fridges, display chillers, chest freezers, gas leak repair and compressor replacement.",
            "areaServed": [
                {"@type": "City", "name": "Kuala Lumpur"},
                {"@type": "State", "name": "Selangor"},
                {"@type": "City", "name": "Cheras"},
                {"@type": "City", "name": "Ampang"},
                {"@type": "City", "name": "Puchong"},
                {"@type": "City", "name": "Subang Jaya"},
                {"@type": "City", "name": "Petaling Jaya"},
                {"@type": "City", "name": "Shah Alam"},
                {"@type": "City", "name": "Klang"},
                {"@type": "City", "name": "Kajang"},
            ],
            "knowsAbout": ["Commercial fridge repair", "Display chiller repair", "Chest freezer repair", "Refrigerant leak repair", "Compressor replacement"],
        },
        {
            "@type": "WebPage",
            "@id": url + "#page",
            "url": url,
            "name": html.unescape(p["title"]),
            "description": html.unescape(p["desc"]),
            "isPartOf": {"@id": DOMAIN + "/#website"},
            "about": {"@id": DOMAIN + "/#business"},
            "inLanguage": "en-MY",
        },
        {
            "@type": "WebSite",
            "@id": DOMAIN + "/#website",
            "url": DOMAIN + "/",
            "name": SHORT,
            "publisher": {"@id": DOMAIN + "/#business"},
        },
    ]
    if p["slug"]:
        crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"}]
        for i, (name, href) in enumerate(p["crumb"][1:], start=2):
            crumbs.append({"@type": "ListItem", "position": i, "name": html.unescape(name),
                           "item": DOMAIN + "/" + p["slug"]})
        graph.append({"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": crumbs})
        graph.append({
            "@type": "Service",
            "@id": url + "#service",
            "name": html.unescape(p["crumb"][-1][0]),
            "serviceType": html.unescape(p["crumb"][-1][0]),
            "provider": {"@id": DOMAIN + "/#business"},
            "areaServed": {"@type": "State", "name": "Kuala Lumpur and Selangor"},
            "url": url,
        })
    if p["faq"]:
        graph.append({
            "@type": "FAQPage",
            "@id": url + "#faq",
            "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in p["faq"]
            ],
        })
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- render
HEAD_CSS = """
    * { font-family: 'Poppins', sans-serif; }
    body { box-sizing: border-box; }
    .hand-svg { display: block; width: 38px; height: 38px; }
    @keyframes point-pulse {
      0%, 100% { transform: translateX(0); opacity: 1; }
      50% { transform: translateX(4px); opacity: 0.8; }
    }
    @keyframes slogan-fade {
      0%, 100% { opacity: 0.8; }
      50% { opacity: 1; transform: scale(1.02); }
    }
    .animate-point { display: inline-block; animation: point-pulse 1.2s ease-in-out infinite; }
    .slogan-animate { animation: slogan-fade 2s ease-in-out infinite; }
    .cta-label { font-size: 13px; font-weight: 700; letter-spacing: 0.5px; }
    @media (max-width: 600px) {
      .header-inner { flex-wrap: nowrap !important; gap: 6px !important; }
      .header-logo { width: 64px !important; height: 64px !important; }
      .header-phone-num { font-size: 15px !important; }
      .header-sub { display: none !important; }
      .header-cta-label { font-size: 10px !important; margin-top: 2px !important; }
      .header-wrap { padding-left: 12px !important; padding-right: 12px !important; }
      .header-company { font-size: 14px !important; line-height: 1.1 !important; }
      .header-address { font-size: 10px !important; margin-top: 1px !important; }
      .banner-phone { font-size: 26px !important; }
      .banner-wa { width: 32px !important; height: 32px !important; }
      .hero-title { font-size: 22px !important; }
      .sales-name { font-size: 15px !important; }
    }
    .banner-phone a { white-space: nowrap; }
    .header-phone-wrapper { flex-shrink: 0; }
"""


def header():
    return f'''<header class="bg-white text-gray-800 py-4 px-6 shadow-sm border-b border-gray-200 header-wrap">
    <div class="max-w-4xl mx-auto flex items-center justify-between header-inner">
     <a href="/" class="flex items-center gap-4">
      <img src="/assets/logo.png" alt="WAI COOL Refrigeration Service - commercial fridge repair KL" class="w-28 h-28 sm:w-36 sm:h-36 object-contain header-logo">
      <div>
       <p class="text-xl font-extrabold text-[#1a237e] header-company" id="company-name">WAI COOL</p>
       <p class="text-xs sm:text-sm font-semibold text-gray-700 tracking-wide header-address">REFRIGERATION SERVICE</p>
       <p class="text-xs text-gray-500 mt-1 header-sub">Commercial Fridge &bull; Chiller &bull; Freezer</p>
       <p class="text-xs text-gray-500 mt-1 header-sub">Serving Klang Valley</p>
      </div>
     </a>
     <div class="header-phone-wrapper text-right">
      <a href="{TEL_TEL}" class="flex items-center gap-2 justify-end">
       <i data-lucide="phone" style="width:18px;height:18px;color:#1a237e"></i>
       <span class="font-extrabold text-lg sm:text-2xl text-[#1a237e] header-phone-num">{TEL_DISPLAY}</span>
      </a>
      <p class="text-xs text-gray-500 mt-1 header-cta-label">Call / WhatsApp WAI</p>
      <a href="{FB}" target="_blank" rel="noopener noreferrer" class="inline-flex items-center gap-1 text-xs text-[#1877F2] font-semibold mt-1 header-cta-label"><svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M22 12.06C22 6.5 17.52 2 12 2S2 6.5 2 12.06c0 5.02 3.66 9.18 8.44 9.94v-7.03H7.9v-2.91h2.54V9.85c0-2.52 1.49-3.91 3.77-3.91 1.09 0 2.24.2 2.24.2v2.46h-1.26c-1.24 0-1.63.78-1.63 1.57v1.89h2.78l-.45 2.91h-2.33V22c4.78-.76 8.44-4.92 8.44-9.94z"/></svg> Facebook</a>
     </div>
    </div>
   </header>'''


def render_section(s):
    k = s["kind"]
    sid = s.get("id", "")
    if k == "intro":
        ps = "".join(f'<p class="mb-4">{t}</p>' for t in s["paras"])
        my = f'<p class="text-gray-600 italic mt-4">{s["my"]}</p>' if s.get("my") else ""
        return f'''<section class="bg-gray-50 px-6 py-10">
    <div class="max-w-4xl mx-auto">
     <div id="{sid}" class="text-gray-700 leading-relaxed text-sm sm:text-base">{ps}{my}</div>
    </div>
   </section>'''

    if k == "cards":
        cards = ""
        for href, icon, title, body, photo in s["cards"]:
            cards += f'''<a href="{href}" class="block rounded-xl bg-white border border-gray-200 hover:border-[#1a237e] hover:shadow-md transition overflow-hidden">
       <img src="/assets/jobs/{photo}" alt="{title} - WAI COOL on-site job photo" width="320" height="320" loading="lazy" class="w-full h-40 sm:h-48 object-cover">
       <div class="p-4">
       <div class="flex items-center gap-2 mb-2"><i data-lucide="{icon}" style="width:22px;height:22px;color:#1a237e"></i><p class="font-bold text-[#1a237e] text-base">{title}</p></div>
       <p class="text-gray-600 text-sm leading-relaxed">{body}</p>
       <p class="text-[#1a237e] text-xs font-bold mt-3">Read more &rarr;</p>
       </div>
      </a>'''
        banner = ""
        if s.get("banner"):
            banner = f'''<div class="mb-6 rounded-xl overflow-hidden shadow-lg bg-white max-w-2xl mx-auto">
      <img src="/assets/equipment-range.jpg" alt="Commercial refrigeration equipment WAI COOL repairs - display chiller, chest freezer, four door stainless steel fridge" class="w-full h-auto" loading="lazy">
     </div>'''
        return f'''<section class="max-w-4xl mx-auto px-6 py-10">
    <h3 class="text-2xl font-bold text-[#1a237e] mb-3">{s["h3"]}</h3>
    <p class="text-gray-600 text-sm mb-6">{s["lead"]}</p>
    {banner}
    <div id="{sid}" class="grid grid-cols-1 sm:grid-cols-2 gap-4">{cards}</div>
   </section>'''

    if k == "gallery":
        tiles = "".join(
            f'<figure class="rounded-lg overflow-hidden bg-gray-200 aspect-square">'
            f'<img src="/assets/jobs/{f}" alt="{alt}" width="320" height="320" loading="lazy" class="w-full h-full object-cover"></figure>'
            for f, alt in JOBS)
        return f'''<section class="bg-white px-6 py-10">
    <div class="max-w-5xl mx-auto">
     <h3 class="text-2xl font-bold text-[#1a237e] mb-3">{s["h3"]}</h3>
     <p class="text-gray-600 text-sm mb-6">{s["lead"]}</p>
     <div id="{sid}" class="grid grid-cols-5 gap-1 sm:gap-2">{tiles}</div>
     <p class="text-gray-500 text-xs mt-4 italic">{s["note"]}</p>
    </div>
   </section>'''

    if k == "equipment":
        return f'''<section class="bg-gray-50 px-6 py-10">
    <div class="max-w-4xl mx-auto">
     <h3 class="text-2xl font-bold text-[#1a237e] mb-3">{s["h3"]}</h3>
     <p class="text-gray-600 text-sm mb-6">{s["lead"]}</p>
     <div id="{sid}" class="rounded-xl overflow-hidden shadow-lg bg-white max-w-2xl mx-auto">
      <img src="/assets/equipment-range.jpg" alt="Commercial refrigeration equipment we repair - display chiller, chest freezer, four door stainless steel fridge" class="w-full h-auto" loading="lazy">
     </div>
     <div class="grid grid-cols-2 sm:grid-cols-3 gap-2 mt-6 text-sm text-gray-700">
      <p class="bg-white rounded-lg px-3 py-2 border border-gray-200">Curved glass cake showcase</p>
      <p class="bg-white rounded-lg px-3 py-2 border border-gray-200">Beverage glass-door chiller</p>
      <p class="bg-white rounded-lg px-3 py-2 border border-gray-200">Four-door stainless steel chiller</p>
      <p class="bg-white rounded-lg px-3 py-2 border border-gray-200">Two-door upright fridge</p>
      <p class="bg-white rounded-lg px-3 py-2 border border-gray-200">Chest freezer</p>
      <p class="bg-white rounded-lg px-3 py-2 border border-gray-200">Ice cream / gelato freezer</p>
     </div>
    </div>
   </section>'''

    if k == "why":
        items = "".join(f'''<div class="bg-gray-50 rounded-xl p-5 border border-gray-200">
      <p class="font-bold text-[#1a237e] mb-2 flex items-center gap-2"><i data-lucide="check-circle" style="width:18px;height:18px;color:#1a237e"></i>{t}</p>
      <p class="text-gray-600 text-sm leading-relaxed">{b}</p>
     </div>''' for t, b in s["items"])
        return f'''<section class="max-w-4xl mx-auto px-6 py-10">
    <h3 class="text-2xl font-bold text-[#1a237e] mb-6">{s["h3"]}</h3>
    <div id="{sid}" class="grid grid-cols-1 sm:grid-cols-2 gap-4">{items}</div>
   </section>'''

    if k == "symptoms":
        rows = "".join(f'''<tr class="border-b border-gray-200">
      <td class="py-3 pr-3 font-semibold text-[#1a237e] align-top text-sm">{a}</td>
      <td class="py-3 pr-3 text-gray-700 align-top text-sm">{b}</td>
      <td class="py-3 text-gray-600 align-top text-sm">{c}</td>
     </tr>''' for a, b, c in s["rows"])
        return f'''<section class="bg-gray-50 px-6 py-10">
    <div class="max-w-4xl mx-auto">
     <h3 class="text-2xl font-bold text-[#1a237e] mb-6">{s["h3"]}</h3>
     <div id="{sid}" class="overflow-x-auto">
      <table class="w-full text-left">
       <thead><tr class="border-b-2 border-[#1a237e]"><th class="py-2 pr-3 text-xs uppercase tracking-wide text-gray-500">Symptom</th><th class="py-2 pr-3 text-xs uppercase tracking-wide text-gray-500">Usual cause</th><th class="py-2 text-xs uppercase tracking-wide text-gray-500">What we do</th></tr></thead>
       <tbody>{rows}</tbody>
      </table>
     </div>
     <p class="text-xs text-gray-500 mt-4 italic">This table is a guide to what we commonly find, not a diagnosis. The same symptom can come from more than one fault.</p>
    </div>
   </section>'''

    if k == "text":
        ps = "".join(f'<p class="mb-4">{t}</p>' for t in s["paras"])
        return f'''<section class="max-w-4xl mx-auto px-6 py-10">
    <h3 class="text-2xl font-bold text-[#1a237e] mb-6">{s["h3"]}</h3>
    <div id="{sid}" class="text-gray-700 leading-relaxed text-sm sm:text-base">{ps}</div>
   </section>'''

    if k == "cta_mid":
        return f'''<section class="px-6 py-6">
    <div class="max-w-4xl mx-auto bg-[#1a237e] rounded-xl px-6 py-8 text-center" id="{sid}">
     <p class="text-white font-bold text-xl mb-2">Not sure what is wrong with your unit?</p>
     <p class="text-blue-200 text-sm mb-5">Send a photo of the cabinet and the nameplate on WhatsApp. We will tell you what we think before you commit to anything.</p>
     <a href="{WA}" target="_blank" rel="noopener noreferrer" class="inline-flex items-center gap-2 bg-yellow-400 text-[#1a237e] font-bold px-7 py-3 rounded-full hover:bg-yellow-300 transition"><i data-lucide="message-circle" style="width:18px;height:18px"></i> WhatsApp {TEL_DISPLAY}</a>
     <p class="text-blue-200 text-xs mt-3">or call <a href="{TEL_TEL}" class="underline font-bold">{TEL_DISPLAY}</a></p>
    </div>
   </section>'''

    if k == "related":
        cards = ""
        for href, icon, title, body in s["cards"]:
            cards += f'''<a href="{href}" class="block rounded-xl bg-white p-5 border border-gray-200 hover:border-[#1a237e] hover:shadow-md transition">
       <div class="flex items-center gap-2 mb-2"><i data-lucide="{icon}" style="width:20px;height:20px;color:#1a237e"></i><p class="font-bold text-[#1a237e] text-sm">{title}</p></div>
       <p class="text-gray-600 text-xs leading-relaxed">{body}</p>
      </a>'''
        return f'''<section class="bg-gray-100 px-6 py-10">
    <div class="max-w-4xl mx-auto">
     <h3 class="text-xl font-bold text-[#1a237e] mb-5">{s["h3"]}</h3>
     <div id="{sid}" class="grid grid-cols-1 sm:grid-cols-3 gap-4">{cards}</div>
    </div>
   </section>'''

    if k == "links_sub":
        chips = "".join(f'<span class="bg-white rounded-lg px-3 py-2 border border-gray-200 text-sm">{x}</span>' for x in s["subs"])
        return f'''<section class="bg-gray-50 px-6 py-8">
    <div class="max-w-4xl mx-auto">
     <h3 class="text-xl font-bold text-[#1a237e] mb-3">{s["h3"]}</h3>
     <div id="{sid}" class="grid grid-cols-2 sm:grid-cols-3 gap-2 text-gray-700">{chips}</div>
     <p class="text-gray-500 text-xs mt-3">Outside these areas? Message us on WhatsApp and we will confirm.</p>
    </div>
   </section>'''

    if k == "cards_small":
        cards = "".join(
            f'<a href="{h}" class="block rounded-lg bg-white border border-gray-200 hover:border-[#1a237e] hover:shadow transition overflow-hidden">'
            f'<img src="/assets/jobs/{ph}" alt="{t} - WAI COOL job photo" width="320" height="320" loading="lazy" class="w-full h-24 object-cover">'
            f'<div class="p-3"><div class="flex items-center gap-2 mb-1"><i data-lucide="{ic}" style="width:16px;height:16px;color:#1a237e"></i>'
            f'<p class="font-bold text-[#1a237e] text-xs sm:text-sm">{t}</p></div>'
            f'<p class="text-gray-600 text-xs leading-relaxed">{b}</p></div></a>'
            for h, ic, t, b, ph in s["cards"])
        return f'''<section class="max-w-4xl mx-auto px-6 py-10">
    <h3 class="text-2xl font-bold text-[#1a237e] mb-5">{s["h3"]}</h3>
    <div id="{sid}" class="grid grid-cols-1 sm:grid-cols-2 gap-3">{cards}</div>
   </section>'''

    if k == "imgs_strip":
        pick = JOBS[:10]
        tiles = "".join(
            f'<figure class="rounded-lg overflow-hidden bg-gray-200 aspect-square">'
            f'<img src="/assets/jobs/{f}" alt="{alt}" width="320" height="320" loading="lazy" class="w-full h-full object-cover"></figure>'
            for f, alt in pick)
        return f'''<section class="bg-gray-50 px-6 py-10">
    <div class="max-w-4xl mx-auto">
     <h3 class="text-xl font-bold text-[#1a237e] mb-4">{s["h3"]}</h3>
     <div id="{sid}" class="grid grid-cols-3 sm:grid-cols-5 gap-2">{tiles}</div>
     <p class="text-gray-500 text-xs mt-3 italic">{s["note"]}</p>
    </div>
   </section>'''

    if k == "area_grid":
        items = "".join(
            f'<a href="/{slug}/" class="block rounded-xl bg-gray-50 p-5 border border-gray-200 hover:border-[#1a237e] hover:shadow-md transition">'
            f'<div class="flex items-center justify-between mb-1"><p class="font-bold text-[#1a237e] text-lg">{name}</p>'
            f'<i data-lucide="arrow-right" style="width:18px;height:18px;color:#1a237e"></i></div>'
            f'<p class="text-gray-600 text-xs leading-relaxed">{sub}</p></a>'
            for slug, name, sub in s["areas"])
        more = ""
        if s.get("more_href"):
            more = (f'<p class="mt-5 text-sm"><a href="{s["more_href"]}" class="font-bold text-[#1a237e] underline">'
                    f'{s["more_text"]} &rarr;</a></p>')
        return f'''<section class="max-w-4xl mx-auto px-6 py-10">
    <h3 class="text-2xl font-bold text-[#1a237e] mb-5">{s["h3"]}</h3>
    <div id="{sid}" class="grid grid-cols-1 sm:grid-cols-2 gap-4">{items}</div>
    {more}
   </section>'''

    if k == "links":
        chips = "".join(f'<span class="bg-white rounded-lg px-3 py-2 border border-gray-200 text-sm">{a}</span>' for a in s["areas"])
        return f'''<section class="max-w-4xl mx-auto px-6 py-10">
    <h3 class="text-2xl font-bold text-[#1a237e] mb-3">{s["h3"]}</h3>
    <p class="text-gray-600 text-sm mb-5">{s["lead"]}</p>
    <div id="{sid}" class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-gray-700">{chips}</div>
    <p class="text-gray-500 text-sm mt-4">Outside these areas? Message us on WhatsApp &mdash; we cover most of {AREA_TXT}.</p>
   </section>'''

    raise ValueError("bad section kind " + k)


def faq_html(p):
    if not p["faq"]:
        return ""
    items = "".join(f'''<details class="border border-gray-200 rounded-lg bg-white mb-2">
      <summary class="cursor-pointer px-4 py-3 font-semibold text-[#1a237e] text-sm sm:text-base">{q}</summary>
      <div class="px-4 pb-4 text-gray-700 text-sm leading-relaxed">{a}</div>
     </details>''' for q, a in p["faq"])
    return f'''<section class="bg-gray-50 px-6 py-10">
    <div class="max-w-4xl mx-auto">
     <h3 class="text-2xl font-bold text-[#1a237e] mb-6" id="faq">Frequently Asked Questions</h3>
     {items}
    </div>
   </section>'''


def footer():
    svc = "".join(f'<a href="{h}" class="hover:underline">{t}</a>' for _, h, t in ALL_SERVICES)
    area_links = ('<a href="/fridge-repair-klang-valley/" class="hover:underline font-bold">Klang Valley</a>'
                  + "".join(
        f'<a href="/{a["slug"]}/" class="hover:underline">Fridge Repair {a["name"]}</a>'
        for a in AREAS))
    return f'''<footer class="bg-[#1a237e] text-white py-10 px-6 text-center">
    <p class="font-bold text-lg mb-1" id="footer-company">WAI COOL REFRIGERATION SERVICE</p>
    <p class="text-blue-200 text-xs mb-3">Commercial Fridge &bull; Display Chiller &bull; Chest Freezer &bull; Gas Leak &bull; Compressor</p>
    <div class="text-blue-200 text-xs mb-4 flex flex-wrap items-center justify-center gap-x-3 gap-y-2">{svc}</div>
    <div class="text-blue-200 text-xs mb-4 flex flex-wrap items-center justify-center gap-x-3 gap-y-2">{area_links}</div>
    <p class="text-blue-200 text-sm mb-2">Serving {AREA}</p>
    <p class="text-blue-200 text-xs mb-4">Cheras &bull; Ampang &bull; Puchong &bull; Subang Jaya &bull; Petaling Jaya &bull; Shah Alam &bull; Klang &bull; Kajang &bull; Seri Kembangan &bull; Balakong</p>
    <p class="text-blue-200 text-xs mb-4 italic">Servis peti sejuk komersial &bull; Baiki chiller &bull; Freezer tidak sejuk &bull; Tambah gas peti sejuk</p>
    <div class="flex flex-col sm:flex-row items-center justify-center gap-3">
     <a href="{TEL_TEL}" class="inline-block bg-yellow-400 text-[#1a237e] font-bold px-6 py-3 rounded-full hover:bg-yellow-300 transition"><span class="flex items-center gap-2"><i data-lucide="phone" style="width:18px;height:18px"></i> WAI: {TEL_DISPLAY}</span></a>
     <a href="{WA}" target="_blank" rel="noopener noreferrer" class="inline-block bg-green-500 text-white font-bold px-6 py-3 rounded-full hover:bg-green-400 transition"><span class="flex items-center gap-2"><i data-lucide="message-circle" style="width:18px;height:18px"></i> WhatsApp Us</span></a>
     <a href="{FB}" target="_blank" rel="noopener noreferrer" class="inline-block bg-[#1877F2] text-white font-bold px-6 py-3 rounded-full hover:bg-[#3b8bf5] transition"><span class="flex items-center gap-2"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M22 12.06C22 6.5 17.52 2 12 2S2 6.5 2 12.06c0 5.02 3.66 9.18 8.44 9.94v-7.03H7.9v-2.91h2.54V9.85c0-2.52 1.49-3.91 3.77-3.91 1.09 0 2.24.2 2.24.2v2.46h-1.26c-1.24 0-1.63.78-1.63 1.57v1.89h2.78l-.45 2.91h-2.33V22c4.78-.76 8.44-4.92 8.44-9.94z"/></svg> Facebook</span></a>
    </div>
    <p class="text-blue-200 text-xs mt-4"><a href="{FB}" target="_blank" rel="noopener noreferrer" class="underline">Wai Cool Refrigeration Service — 冰箱雪柜专业维修 on Facebook</a></p>
    <p class="text-blue-300 text-xs mt-5">{EMAIL}</p>
   </footer>'''


def crumb_html(p):
    if not p.get("crumb"):
        return ""
    parts = []
    for name, href in p["crumb"]:
        if href:
            parts.append(f'<a href="{href}" class="hover:underline">{name}</a>')
        else:
            parts.append(f'<span class="text-blue-200">{name}</span>')
    return '<nav class="text-xs text-blue-200 mb-4" aria-label="Breadcrumb">' + ' <span class="opacity-60">/</span> '.join(parts) + '</nav>'


def render_page(p):
    url = DOMAIN + "/" + p["slug"]
    sections = "".join(render_section(s) for s in p["sections"])
    h1 = p.get("h1") or html.unescape(p["hero_h2"])
    return f'''<!doctype html>
<html lang="en">
 <head>
  <meta charset="utf-8">
<!-- # Google Search Console: property verified 2026-12-06 as a Domain property via DNS TXT record
       (google-site-verification=t4L9AfZ6InmAkDqxBYOZQtJlvkUqmcOjAWOJf5Nkehw at the Vercel DNS apex).
       No HTML meta tag is needed for Domain properties — do NOT add one. -->
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{p["title"]}</title>
  <meta name="description" content="{p["desc"]}">
  <link rel="canonical" href="{url}">
  <meta property="og:title" content="{p["og_title"]}">
  <meta property="og:description" content="{p["desc"]}">
  <meta property="og:url" content="{url}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="en_MY">
  <meta property="og:image" content="{DOMAIN}/assets/icon-512.png">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="{NAVY}">
  <link rel="icon" href="/assets/favicon-64.png" sizes="64x64" type="image/png">
  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <script type="application/ld+json">
{build_schema(p)}
  </script>
  <script src="https://cdn.tailwindcss.com/3.4.17"></script>
  <script src="https://cdn.jsdelivr.net/npm/lucide@0.263.0/dist/umd/lucide.min.js"></script>
  <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800&amp;display=swap" rel="stylesheet">
  <style>{HEAD_CSS}</style>
 </head>
 <body>
  <div id="app" class="w-full bg-white">
   {header()}
   <section class="bg-gradient-to-br from-[#1a237e] to-[#283593] text-white py-6 sm:py-10 px-6 text-center">
    {crumb_html(p)}
    <p class="text-yellow-300 font-semibold text-sm uppercase tracking-widest mb-2 hidden sm:block">{p["hero_eyebrow"]}</p>
    <h1 class="text-xl sm:text-4xl font-extrabold mb-3 hero-title max-w-3xl mx-auto">{p["hero_h2"]}</h1>
    <p class="text-blue-200 text-sm sm:text-lg italic font-semibold mb-4 slogan-animate hidden sm:block">{p["hero_slogan"]}</p>
    <div class="max-w-2xl mx-auto">{contact_banner()}</div>
    <p class="text-blue-200 text-xs sm:text-sm font-bold mt-3">Fridge &bull; Display Chiller &bull; Chest Freezer &bull; Gas &bull; Compressor</p>
   </section>
   {sections}
   {faq_html(p)}
   {footer()}
  </div>
  <script>lucide.createIcons();</script>
 </body>
</html>
'''


def write_support_files():
    urls = [(DOMAIN + "/" + p["slug"], "1.0") for p in PAGES]
    today = "2026-12-06"
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u, pri in urls:
        sm += f"  <url><loc>{u}</loc><lastmod>{today}</lastmod><priorrt>{pri}</priorrt><changefreq>monthly</changefreq></url>\n"
    sm = sm.replace("priorrt", "priority") + "</urlset>\n"
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write(sm)

    robots = f"""User-agent: *
Allow: /

Sitemap: {DOMAIN}/sitemap.xml
"""
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(robots)

    lines = [f"# {BRAND}", "",
             "> On-site commercial refrigeration repair in Kuala Lumpur and Selangor, Malaysia — commercial fridges, display chillers, chest freezers, refrigerant leak repair and compressor replacement.", "",
             "Contact: 018-244 9286 (WAI). WhatsApp: https://wa.link/d617ui. Email: waicool.9286@gmail.com", "",
             "## Pages", ""]
    for p in PAGES:
        u = DOMAIN + "/" + p["slug"]
        lines.append(f"- [{html.unescape(p['title'])}]({u}): {html.unescape(p['desc'])}")
    lines += ["", "## Notes", "",
              "- Prices are quoted after inspection; this site does not publish fixed repair prices.",
              "- Service area is Kuala Lumpur and Selangor. Confirm coverage by phone before travelling.",
              "- No customer reviews or ratings are published on this site."]
    with open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    for p in PAGES:
        path = os.path.join(OUT, p["out"])
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(render_page(p))
        print("wrote", p["out"], os.path.getsize(path), "bytes")
    write_support_files()
    print("wrote sitemap.xml robots.txt llms.txt")
