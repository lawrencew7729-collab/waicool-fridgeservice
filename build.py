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
AREA = "Kuala Lumpur &amp; Selangor"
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
    desc="WAI COOL REFRIGERATION SERVICE - commercial fridge, display chiller and chest freezer repair in Kuala Lumpur and Selangor. Gas leak repair, compressor replacement, on-site service. Call 018-244 9286 (WAI).",
    og_title="Commercial Fridge &amp; Chiller Repair KL &amp; Selangor | WAI COOL",
    h1=None,
    hero_eyebrow="Commercial Refrigeration Specialist",
    hero_h2="Commercial Fridge &amp; Chiller Repair That Keeps Your Business Cold.",
    hero_slogan="Your stock stays cold. Your business stays open.",
    hero_sub="On-site repair for restaurants, cafes, bakeries, shops and supermarkets",
    nav_active="",
    faq=[
        ("Do you repair commercial fridges on site?",
         "Yes. Most commercial fridge, display chiller and chest freezer faults are repaired on site at your premises. We bring the common parts — gas, thermostats, fan motors and contactors — so a large share of jobs are finished in one visit."),
        ("What areas do you cover?",
         "We cover Kuala Lumpur and Selangor, including Cheras, Ampang, Puchong, Subang Jaya, Petaling Jaya, Shah Alam, Klang, Kajang, Seri Kembangan and Balakong. Message us on WhatsApp with your location and we will confirm."),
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
        dict(kind="intro", id="company-intro",
             paras=[
                "When a commercial fridge goes down, the clock starts immediately. Milk, meat, seafood, cakes, chilled drinks — every hour of lost temperature is money off your bottom line. WAI COOL REFRIGERATION SERVICE exists for exactly that problem: fast, honest on-site repair of commercial refrigeration in Kuala Lumpur and Selangor.",
                "We work on the equipment that keeps a business running — upright stainless steel fridges, four-door kitchen chillers, curved glass cake showcases, beverage glass-door chillers, chest freezers and ice cream cabinets. Restaurants, cafes, bakeries, catering kitchens, mini markets and provision shops.",
                "No sales pitch, no upselling of a new unit when a repair will do. We find the actual fault, tell you what it costs, and fix it.",
             ],
             my="Khidmat pembaikan peti sejuk komersial, chiller dan freezer di Kuala Lumpur dan Selangor. Datang ke premis anda, periksa dahulu, sebut harga sebelum kerja bermula."),
        dict(kind="cards", id="services",
             h3="What We Repair",
             lead="Every category below has its own page with the symptoms, causes and what we actually check. Tap the one that matches your problem.",
             cards=[
                ("/commercial-fridge-repair/", "refrigerator", "Commercial Fridge Repair",
                 "Upright stainless steel units, two-door and four-door kitchen fridges, undercounter chillers. The workhorse of your kitchen, and the one that hurts most when it stops."),
                ("/display-chiller-repair/", "store", "Display Chiller &amp; Showcase Repair",
                 "Curved glass cake showcases, beverage glass-door chillers, deli counters and open display units. Fogging, warm shelves and failed lighting."),
                ("/chest-freezer-repair/", "package", "Chest Freezer Repair",
                 "Chest freezers, ice cream cabinets and gelato display freezers. Not freezing, icing up, or running non-stop."),
                ("/fridge-gas-leak-repair/", "wind", "Gas Leak &amp; Refrigerant Top-Up",
                 "Running but not cold is usually gas. We pressure-test and leak-detect the circuit first, because topping up a leaking system just buys you a few weeks."),
                ("/compressor-repair/", "settings", "Compressor &amp; Control Repair",
                 "Compressor testing and replacement, thermostat, defrost timer, control board and fan motor faults."),
             ]),
        dict(kind="equipment", id="equipment",
             h3="Equipment We Service",
             lead="If it is commercial refrigeration and it plugs into a wall, it is probably on this list."),
        dict(kind="why", id="why-us",
             h3="Why Businesses Call Us Back",
             items=[
                ("On-site, not workshop", "Your fridge does not travel. We come to your premises with the common parts already in the van."),
                ("Quoted before work starts", "You get the price before we open anything up. No surprise invoice at the end."),
                ("We find the fault, not the symptom", "A warm fridge can be gas, airflow, thermostat or gasket. We test instead of guessing, so the same fault does not come back next month."),
                ("Repair first, replace only when honest", "If a compressor is genuinely gone we will tell you. If it will hold, we repair it."),
                ("Written warranty", "The warranty period is stated on your invoice, not promised verbally."),
             ]),
        dict(kind="links", id="areas",
             h3="Service Areas",
             lead="Commercial fridge repair across Kuala Lumpur and Selangor.",
             areas=["Cheras","Ampang","Puchong","Subang Jaya","Petaling Jaya","Shah Alam","Klang","Kajang","Seri Kembangan","Balakong","Sri Petaling","Bukit Jalil","Damansara","Kepong","Setapak","Rawang"]),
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
       <p class="text-xs text-gray-500 mt-1 header-sub">Serving {AREA}</p>
      </div>
     </a>
     <div class="header-phone-wrapper text-right">
      <a href="{TEL_TEL}" class="flex items-center gap-2 justify-end">
       <i data-lucide="phone" style="width:18px;height:18px;color:#1a237e"></i>
       <span class="font-extrabold text-lg sm:text-2xl text-[#1a237e] header-phone-num">{TEL_DISPLAY}</span>
      </a>
      <p class="text-xs text-gray-500 mt-1 header-cta-label">Call / WhatsApp WAI</p>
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
        for href, icon, title, body in s["cards"]:
            cards += f'''<a href="{href}" class="block rounded-xl bg-gray-50 p-5 border border-gray-200 hover:border-[#1a237e] hover:shadow-md transition">
       <div class="flex items-center gap-2 mb-2"><i data-lucide="{icon}" style="width:22px;height:22px;color:#1a237e"></i><p class="font-bold text-[#1a237e] text-base">{title}</p></div>
       <p class="text-gray-600 text-sm leading-relaxed">{body}</p>
       <p class="text-[#1a237e] text-xs font-bold mt-3">Read more &rarr;</p>
      </a>'''
        return f'''<section class="max-w-4xl mx-auto px-6 py-10">
    <h3 class="text-2xl font-bold text-[#1a237e] mb-3">{s["h3"]}</h3>
    <p class="text-gray-600 text-sm mb-6">{s["lead"]}</p>
    <div id="{sid}" class="grid grid-cols-1 sm:grid-cols-2 gap-4">{cards}</div>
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
    return f'''<footer class="bg-[#1a237e] text-white py-10 px-6 text-center">
    <p class="font-bold text-lg mb-1" id="footer-company">WAI COOL REFRIGERATION SERVICE</p>
    <p class="text-blue-200 text-xs mb-3">Commercial Fridge &bull; Display Chiller &bull; Chest Freezer &bull; Gas Leak &bull; Compressor</p>
    <div class="text-blue-200 text-xs mb-4 flex flex-wrap items-center justify-center gap-x-3 gap-y-2">{svc}</div>
    <p class="text-blue-200 text-sm mb-2">Serving {AREA}</p>
    <p class="text-blue-200 text-xs mb-4">Cheras &bull; Ampang &bull; Puchong &bull; Subang Jaya &bull; Petaling Jaya &bull; Shah Alam &bull; Klang &bull; Kajang &bull; Seri Kembangan &bull; Balakong</p>
    <p class="text-blue-200 text-xs mb-4 italic">Servis peti sejuk komersial &bull; Baiki chiller &bull; Freezer tidak sejuk &bull; Tambah gas peti sejuk</p>
    <div class="flex flex-col sm:flex-row items-center justify-center gap-3">
     <a href="{TEL_TEL}" class="inline-block bg-yellow-400 text-[#1a237e] font-bold px-6 py-3 rounded-full hover:bg-yellow-300 transition"><span class="flex items-center gap-2"><i data-lucide="phone" style="width:18px;height:18px"></i> WAI: {TEL_DISPLAY}</span></a>
     <a href="{WA}" target="_blank" rel="noopener noreferrer" class="inline-block bg-green-500 text-white font-bold px-6 py-3 rounded-full hover:bg-green-400 transition"><span class="flex items-center gap-2"><i data-lucide="message-circle" style="width:18px;height:18px"></i> WhatsApp Us</span></a>
    </div>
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
   <section class="bg-gradient-to-br from-[#1a237e] to-[#283593] text-white py-10 px-6 text-center">
    {crumb_html(p)}
    <p class="text-yellow-300 font-semibold text-sm uppercase tracking-widest mb-3">{p["hero_eyebrow"]}</p>
    <h1 class="text-2xl sm:text-4xl font-extrabold mb-4 hero-title max-w-3xl mx-auto">{p["hero_h2"]}</h1>
    <p class="text-blue-200 text-base sm:text-lg italic font-semibold mb-5 slogan-animate">{p["hero_slogan"]}</p>
    <p class="text-white text-sm sm:text-base font-bold mb-6">{p["hero_sub"]}</p>
    <div class="max-w-2xl mx-auto">{contact_banner()}</div>
    <p class="text-blue-200 text-sm font-bold">Fridge &bull; Display Chiller &bull; Chest Freezer &bull; Gas &bull; Compressor</p>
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
