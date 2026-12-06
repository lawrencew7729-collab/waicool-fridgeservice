# WAI COOL REFRIGERATION SERVICE — fridgeservice.repair

Project archive. Last updated: 2026-12-06

---

## Identity

| Field | Value |
|---|---|
| Company | WAI COOL REFRIGERATION SERVICE |
| Chinese | 冰箱雪柜专业维修 |
| Domain | https://fridgeservice.repair |
| www | https://www.fridgeservice.repair → 308 redirect to apex |
| Phone | 018-244 9286 (WAI) |
| WhatsApp | https://wa.link/d617ui → wa.me/60182449286 (prefilled: "Hi, my fridge problem as below") |
| Email | waicool.9286@gmail.com |
| Facebook | https://www.facebook.com/waicoolrefigerationservice — "Wai Cool Refrigeration Service - 冰箱雪柜专业维修", **location shown on FB: Rawang** |
| Service area | Kuala Lumpur & Selangor |
| Business address | **NOT SUPPLIED, and the owner has confirmed WAI COOL is NOT at the PALAIS BUILDERS address** (2026-12-06). The owner lives in Rawang, so Rawang is the base — but the street address is still not published. Do not reuse PALAIS's Rawang address. |
| Base location | **Rawang** (owner-confirmed 2026-12-06). Stated on the site only as "our home base / based in Rawang" — no street address, no `PostalAddress` in schema. |
| Years in business | **NOT SUPPLIED** — no figure stated anywhere |

### Contact block

`018-244 9286` is the only contact. Displayed in header, hero yellow banner,
mid-page CTA and footer. Every WhatsApp CTA uses the owner-supplied short link
`https://wa.link/d617ui` (not a hand-built wa.me URL).

---

## Hosting & repo

| Item | Value |
|---|---|
| Local folder | `C:\Users\Lawrence PA\Desktop\waicool-fridgeservice` |
| GitHub | https://github.com/lawrencew7729-collab/waicool-fridgeservice (public) |
| Branch | `master` |
| Vercel project | `waicool-fridgeservice` |
| Project ID | `prj_i6CQxDrVhziZloex0TExZGvq1wfX` |
| Team ID | `team_zYcaTVVBfNNI7QeVpwABxkan` |
| Registrar | Vercel (Name.com backend), nameservers ns1/ns2.vercel-dns.com |
| Domain registered | 2026-12-06, expires 2027-12-06 |

### Deploy procedure

```bash
cd "C:\Users\Lawrence PA\Desktop\waicool-fridgeservice"
python build.py                          # regenerate all HTML from build.py
git add -A && git commit -m "..." && git push origin master
export VERCEL_TELEMETRY_DISABLED=1
npx vercel deploy --prod --yes
```

CLI deploy is the reliable path — run it after every push.

---

## Architecture

**Generator-based.** `build.py` is the single source of truth. It renders
`index.html` + 5 service pages + `sitemap.xml` + `robots.txt` + `llms.txt`.
Never hand-edit the generated HTML — edit `build.py` and re-run it.

- **CSS**: Tailwind CDN 3.4.17 (play CDN)
- **Icons**: Lucide 0.263.0 (CDN)
- **Font**: Poppins (Google Fonts)
- **Brand colours**: `#1a237e` deep blue primary, `#283593` gradient, `#facc15` yellow CTA banner
  (inherited from the sibling PALAIS BUILDERS site so the family looks consistent)
- **Images**: self-hosted in `assets/` (no external image host)

### Page map

| URL | File | Role |
|---|---|---|
| `/` | `index.html` | Home — "commercial fridge repair KL" + 30-photo gallery |
| `/fridge-repair-klang-valley/` | `fridge-repair-klang-valley/index.html` | Area hub — links out to all 10 districts |
| `/fridge-repair-rawang/` | `fridge-repair-rawang/index.html` | District page — **base town** |
| `/fridge-repair-sungai-buloh/` | `fridge-repair-sungai-buloh/index.html` | District page |
| `/fridge-repair-selayang/` | `fridge-repair-selayang/index.html` | District page — wholesale market focus |
| `/fridge-repair-shah-alam/` | `fridge-repair-shah-alam/index.html` | District page — Malay customer base, BM-first FAQ |
| `/fridge-repair-kepong/` | `fridge-repair-kepong/index.html` | District page |
| `/fridge-repair-cheras/` | `fridge-repair-cheras/index.html` | District page |
| `/fridge-repair-petaling-jaya/` | `fridge-repair-petaling-jaya/index.html` | District page |
| `/fridge-repair-subang-jaya/` | `fridge-repair-subang-jaya/index.html` | District page |
| `/fridge-repair-klang/` | `fridge-repair-klang/index.html` | District page |
| `/fridge-repair-puchong/` | `fridge-repair-puchong/index.html` | District page |
| `/commercial-fridge-repair/` | `commercial-fridge-repair/index.html` | Upright / 2-door / 4-door / undercounter |
| `/display-chiller-repair/` | `display-chiller-repair/index.html` | Cake showcases, beverage chillers, deli counters |
| `/chest-freezer-repair/` | `chest-freezer-repair/index.html` | Chest freezers, ice cream / gelato |
| `/fridge-gas-leak-repair/` | `fridge-gas-leak-repair/index.html` | Refrigerant leak + top-up |
| `/compressor-repair/` | `compressor-repair/index.html` | Compressor, thermostat, control, fan |

### File map

```
waicool-fridgeservice/
├── build.py                 (generator — the source of truth)
├── index.html               (generated)
├── <5 service dirs>/index.html
├── sitemap.xml robots.txt llms.txt   (generated)
├── PROJECT.md
└── assets/
    ├── logo.png             (560x556, transparent, cropped + quantised)
    ├── icon-512.png         (square, for og:image)
    ├── apple-touch-icon.png (180x180)
    ├── favicon-64.png
    ├── equipment-range.jpg  (owner's banner: display chiller, chest freezer, 4-door, etc.)
    └── whatsapp.png
```

---

## SEO strategy (as built)

### Why a keyword domain instead of the brand name

The brand domain was not obtainable, so the site owns `fridgeservice.repair` —
the domain itself carries "fridge service" + "repair". The brand name is still
carried prominently on every page (`WAI COOL` in H1/header/footer), so the site
builds brand recognition while the domain captures the category search.

### The 5 service pages are the real SEO asset — not extra domains

**Do not buy more domains pointing at this site.** Multiple domains serving the
same content is duplicate content / doorway-site territory and gets discounted
or penalised.

One domain + genuinely distinct service pages is the correct structure:

- each page targets a different long-tail query cluster
  (`four door chiller repair`, `cake showcase fogging`, `chest freezer not
  freezing`, `fridge gas leak`, `compressor replacement`)
- each page has unique body copy, its own symptom table, its own FAQ
- all 5 are linked from every page footer and from the home page cards

### District pages — how they must stay legitimate

Ten district pages plus a hub. URL pattern `/<service>-<district>/` so the
district name is in the slug.

Priority order (owner-specified 2026-12-06): **Rawang is the base and the most
important catchment**, then the northern ring — Sungai Buloh, Selayang, Kepong —
then Shah Alam (owner explicitly wants the Malay customer base here), then
Cheras / PJ / Subang / Klang / Puchong.

Each page is written against what actually breaks in that area:

| District | What the page is built around |
|---|---|
| Rawang | Base town; used cabinets bought second-hand and never serviced |
| Sungai Buloh | Old pekan shophouses (leaks, dust) vs newer Kwasa-side inverter units (boards, sensors) |
| Selayang | Wholesale volume — `Pasar Borong Selayang` traders, freezer banks, cold rooms, stock-loss urgency |
| Shah Alam | Factory canteens, kenduri catering freezers, warung beverage chillers; BM-first FAQ |
| Kepong | Shophouse back-lane ventilation, grease-packed industrial condensers |
| Cheras | Second-hand display chillers, bakery showcase fogging |
| Petaling Jaya | Newer inverter equipment (fault codes) vs older mechanical shoplots |
| Subang Jaya | Cafe / bubble tea glass-door chillers, airflow and presentation |
| Klang | Coastal salt air, seafood freezers, lids icing up |
| Puchong | Ageing 6–10 year equipment failing at once |

**Each district page has its own written body copy, not a city-name swap.** The
Kepong page talks about shophouse back-lane ventilation and grease-packed
condensers in the industrial area; the Klang page talks about salt air, seafood
freezers and lids icing up in coastal humidity; the PJ page splits newer
inverter equipment (fault codes, boards) from older mechanical shoplot cabinets.
That difference is deliberate — Google treats near-identical pages with swapped
place names as doorway pages and discounts the whole set.

**When adding a new district page, do not copy an existing one.** Write what is
actually different about the refrigeration in that area. If there is nothing
different to say, do not create the page.

**What district pages can and cannot win:**

| Query type | Who wins it |
|---|---|
| `fridge repair kepong` (explicit place name) | District pages — this is what they are for |
| `fridge repair near me` | Google Business Profile + the searcher's GPS, **not** the website |

A district page does not make the site rank for "near me". That query is
resolved by proximity to a verified GBP listing. Web pages support the GBP; they
cannot substitute for it.

### Malay content

Every page carries a Bahasa Malaysia paragraph directly under the English body
copy (`.my` field in `build.py`), plus at least one BM question in each FAQ set.
This targets `servis peti sejuk`, `peti sejuk tidak sejuk`, `tambah gas peti
sejuk` style queries. The BM copy is written per page, not machine-swapped.

### Layout rule: photos before text (owner-specified 2026-12-06)

The owner's instruction, and it governs every future edit:

- **Photos first, text after.** The client base is older shop owners who will not
  read a paragraph to find out what we do. Every service must be recognisable
  from a picture.
- **Service tiles carry their own photo.** The "What We Repair" cards each open
  with a real job photo (fridge / display chiller / chest freezer / gas / compressor),
  then the label, then one short line. Do not add multi-sentence descriptions back.
- **The equipment banner sits inside "What We Repair"**, above the tiles — the wide
  shot of every cabinet type tells the whole story in one image.
- **The long intro paragraphs sit BELOW the photo grid**, never above it.
- **The photo grid is 5 across on every screen size**, phone included. It
  deliberately mirrors the owner's original 5x6 contact sheet: the customer
  scrolls once and sees thirty jobs. Do not "improve" this to 2 columns on
  mobile — a 2-column grid was explicitly rejected as too much scrolling.
- Hero keeps only the H1 and the yellow phone banner on a phone; the eyebrow,
  slogan and sub-line are `hidden sm:block`.

### Job photo gallery

30 real on-site photos in `assets/jobs/job-01..30.jpg`, cropped from the owner's
contact sheet (5x6 grid, 1236x1482 source) and upscaled to 320x320. Alt text on
each one describes what is visible in that specific photo — no generic
"commercial fridge repair" repeated 30 times.

Home page shows all 30 ("All About Your Fridge"); each district page shows the
first 10 ("Recent Work").

### Pages are visible, not hidden

The service pages must stay crawlable and linked. Hiding pages from users while
serving them to Google is cloaking. They are simply not the hero offer on the
home page — the home page sells the overall service, the sub-pages catch the
specific problem searches.

### On-page

| Item | Value |
|---|---|
| Canonical | self-referencing on every page |
| Schema | one `@graph` per page: `LocalBusiness` + `WebSite` + `WebPage` (+ `BreadcrumbList` + `Service` + `FAQPage` on sub-pages) |
| FAQ | visible `<details>` accordion, schema generated from the same list — counts are asserted equal at build time |
| Malay keywords | footer line: *servis peti sejuk komersial, baiki chiller, freezer tidak sejuk, tambah gas peti sejuk*; intro line on home |
| Internal links | home → 5 services; every service → 3 related services; footer → all 5 |
| `llms.txt` | present, lists all 6 pages with descriptions |
| Sentry/analytics | none |

### Google Search Console

| Item | Status |
|---|---|
| Property | `fridgeservice.repair` — **Domain** property (covers apex + www + all subdomains) |
| Google account | lawrencew7729@gmail.com (same account as roofleakingkl.com) |
| Verification | **DNS TXT at Vercel apex**, verified 2026-12-06 |
| TXT value | `google-site-verification=t4L9AfZ6InmAkDqxBYOZQtJlvkUqmcOjAWOJf5Nkehw` |
| DNS record uid | `rec_f13660c5a86d3db1a7cecbb3` |
| Sitemap | `https://fridgeservice.repair/sitemap.xml` — submitted 2026-12-06, 1 of 1 |
| Home indexing | Requested 2026-12-06 (priority crawl queue) |
| Index state at request | `Discovered - currently not indexed`, `Last crawl: N/A` |

> **There is no HTML meta tag for this property and none is needed.** Domain
> properties verify by DNS only. Do not go looking for a `google-site-verification`
> meta tag in the HTML — if someone adds one it is redundant, not required.
>
> **Do not delete the TXT record** from Vercel DNS. Removing it drops ownership
> after Google's periodic re-check.

To inspect or re-add the record:

```bash
TOKEN=$(python -c "import json;print(json.load(open(r'%APPDATA%\xdg.data\com.vercel.cli\auth.json'))['token'])")
curl -s "https://api.vercel.com/v4/domains/fridgeservice.repair/records?teamId=team_zYcaTVVBfNNI7QeVpwABxkan" \
  -H "Authorization: Bearer $TOKEN"
```

### Facts deliberately NOT published (do not add without owner confirmation)

| Field | Why omitted |
|---|---|
| Business address | Not supplied. Also omitted from schema — a wrong address misplaces the map pin. |
| Years in business | Not supplied. The sibling PALAIS site says 17 years; that figure has **not** been confirmed for WAI COOL. |
| Repair prices | Not supplied. Site says "quoted after inspection". |
| Opening hours | Not supplied. `openingHoursSpecification` deliberately absent from schema. |
| Warranty period | Written as "stated on your invoice" — no number invented. |
| Customer reviews / rating | None invented; no `aggregateRating`. |

---

## Expected indexing timeline

`Discovered` (2026-12-06) → `Crawled - currently not indexed` (hours to ~3 days)
→ `Indexed`. Nothing needs to be done during the wait; re-requesting does not
move the page up the queue (GSC says so explicitly in the request dialog).

## TODO / not done

| Item | Owner | Note |
|---|---|---|
| ~~Google Search Console property~~ | DONE 2026-12-06 | Domain property, verified via DNS TXT (see below) |
| ~~Submit sitemap in GSC~~ | DONE 2026-12-06 | `https://fridgeservice.repair/sitemap.xml` — 1 of 1, status submitted |
| ~~Request indexing (home)~~ | DONE 2026-12-06 | "Indexing requested" — priority crawl queue |
| Request indexing for the 5 service pages | Lawrence | Optional; they are already discovered via the sitemap. Do a few per day max — Google rate-limits requests. |
| Google Business Profile | Lawrence | Biggest ranking lever for local service search |
| Confirm service area (is it only KL/Selangor, or also Negeri Sembilan?) | Lawrence / WAI | Currently stated as KL & Selangor |
| Business address (if there is a workshop) | WAI | Needed for GBP anyway |
| Years in business | WAI | Only if true — do not copy PALAIS's 17 |
| Repair price list | WAI | Optional; adds trust and long-tail value |
| Confirm cold room / walk-in chiller is in scope | WAI | Not claimed on the site until confirmed |
| Real job photos | WAI | Current imagery is the owner's advertising banner |

---

## Gotchas learned

1. **`loading="lazy"` images report `naturalWidth === 0`** until scrolled into
   view — expected, not a broken image. Scroll before asserting in tests.
   (Same pitfall as the PALAIS site.)
2. **The owner's banner image is 865px wide and has its own logo + phone number
   burned in.** It is capped at `max-w-2xl` so it stays sharp, but it is a
   stop-gap until real job photos arrive.
3. **`vercel domains add` does not set the www redirect.** Adding
   `www.<domain>` to a project gives it a 200, not a 308. To mirror the PALAIS
   setup, PATCH the project domain:
   ```bash
   curl -X PATCH "https://api.vercel.com/v9/projects/<projectId>/domains/www.<domain>?teamId=<teamId>" \
     -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
     -d '{"redirect":"<domain>","redirectStatusCode":308}'
   ```
   CLI auth token lives at
   `%APPDATA%\xdg.data\com.vercel.cli\auth.json` (`token` field).
4. **A freshly bought Vercel domain needs ~1–2 minutes** before the apex
   resolves; `curl` returns 000 in the interim. Do not treat it as a failure.
5. **Sibling site relationship.** `fridgeservice.repair` (WAI COOL) shares a
   phone network with PALAIS BUILDERS (`roofleakingkl.com`, Mr Lim
   011-1083 8688) and the two `aircondservice*` sites. Those other two aircond
   domains are NOT hosted on this Vercel account — they are GoDaddy + mschosting.
