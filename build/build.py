"""Builds the Service Operator HQ landing page: soh-site/index.html.
Kit facts come from the Gumroad listing files in service-kits-listings/ and the live store (checked Dec 23, 2026).
To add a kit when it goes live on Gumroad: move it from SOON to LIVE with its slug and blurb, add its image, run again."""
import html, pathlib

STORE = "https://serviceoperatorhq.gumroad.com"
UTM = "?utm_source=serviceoperatorhq.com&utm_medium=website&utm_campaign=site"

# Live on Gumroad, $39 USD each (store checked Dec 28, 2026: all 14 live)
SOON = []  # kits built but not on Gumroad yet; shown as Coming soon
LIVE = [
    ("trades", "trades-business-kit", "Trades",
     "For handymen, small contractors and property maintenance companies.",
     "Quote, schedule your crew, invoice and track profit on every job."),
    ("cleaning", "cleaning-business-kit", "Cleaning",
     "Standard, deep, move-in / move-out, post-construction, Airbnb turnover, office.",
     "Add-ons priced by time. Weekly and every-2-weeks clients fill the team schedule."),
    ("lawn-snow", "lawn-snow-business-kit", "Lawn & Snow",
     "Mowing, cleanups, aeration, mulch, snow plowing, shovelling and salting.",
     "Keep your snow route and your mowing regulars on one crew schedule."),
    ("pressure-washing", "pressure-washing-business-kit", "Pressure & Soft Washing",
     "Driveways, house washes, roofs, decks, gutters, storefronts, fleet.",
     "Square-foot helper gives crew hours, chemical and a price per square foot."),
    ("window-cleaning", "window-cleaning-business-kit", "Window Cleaning",
     "Homes, storefront routes, screens and tracks, gutters, low-rise.",
     "Quote by the pane. Storefront routes land on each crew's schedule."),
    ("house-painting", "house-painting-business-kit", "House Painting",
     "Interior, exterior, cabinets, deck and fence stain, tenant turnovers.",
     "Paint estimator turns wall area and coats into gallons and painter hours."),
    ("mobile-auto-detailing", "mobile-detailing-business-kit", "Mobile Auto Detailing",
     "Full details, interiors, maintenance washes, coatings, fleet and dealer prep.",
     "Quote packages by vehicle size. Maintenance clients land on each van's schedule."),
    ("dog-walking-pet-sitting", "dog-walking-pet-sitting-business-kit", "Dog Walking & Pet Sitting",
     "Walks, drop-ins and overnights.",
     "Price every walk, visit and overnight. Daily regulars fill each walker's day."),
    ("plumbing", "plumbing-business-kit", "Plumbing",
     "Drains, water heaters, leaks, sump and sewer, emergency calls, backflow testing.",
     "Quote from a flat-rate price book and charge properly for after-hours calls."),
    ("hvac", "hvac-business-kit", "HVAC",
     "Tune-ups, maintenance agreements, repairs, furnace, AC and heat pump installs.",
     "Spring and fall maintenance agreements land on each tech's schedule."),
    ("carpet-upholstery", "carpet-upholstery-cleaning-business-kit", "Carpet & Upholstery",
     "Carpet, upholstery, area rugs, pet odour, rental turnovers, water extraction.",
     "Quote by the room, step, piece or square foot. Schedule your trucks."),
    ("pest-control", "pest-control-business-kit", "Pest Control",
     "General pest, ants, wasps, rodents, bed bugs, quarterly home plans, commercial.",
     "Price treatments and plans the same way. A 17th tab logs every product application."),
    ("electrical", "electrical-contractor-business-kit", "Electrical",
     "Service calls, pot lights, new circuits, panel upgrades, EV chargers, reno wiring.",
     "Quote from your own flat-rate price book. Track permits and inspections in one place."),
    ("junk-removal", "junk-removal-business-kit", "Junk Removal",
     "Household junk, cleanouts, construction debris, hot tub and shed removal.",
     "Quote by the truck load and see what dump fees eat from each job."),
]

FEATURES = [
    ("f-quote", "Quote without underquoting",
     "Pick labour, materials and add-ons from your own price book. A profit check, which never prints, "
     "turns the quote red when the price drops below your target margin."),
    ("f-schedule", "Repeat work schedules itself",
     "Put weekly, monthly and yearly clients on the Recurring tab and they land on each crew's week. "
     "Double-bookings get flagged."),
    ("f-invoice", "Invoice from the quote",
     "Type the job number and the quote lines fill in. Save as PDF and send. "
     "Collections shows every unpaid invoice, how late it is and who to call."),
    ("f-dashboard", "Know your profit every month",
     "The Dashboard shows billed, profit and margin by month from your Job Log, "
     "and which kinds of jobs pay best."),
]

TABS = [
    ("Quote it", "Settings, Price Book, Clients, Quote"),
    ("Book it", "Job Log, Bookings, Recurring, Crew Schedule, Today (phone view)"),
    ("Do it", "Work Order, Timesheets"),
    ("Get paid", "Invoice, Collections"),
    ("Know your numbers", "Expenses & Tax, Dashboard"),
]

FAQ = [
    ("Do I need Excel?",
     "No. Every kit is an Excel file (.xlsx) that also works in Google Sheets. In Google Sheets, go to File, then Import, and upload the file."),
    ("Can I use it on my phone?",
     "Yes. The Today tab lists one day's visits in a single column, made for the Excel and Google Sheets phone apps."),
    ("Is there a monthly fee?",
     "No. You pay $39 USD once through Gumroad and download the files right away. Updates are free."),
    ("What do I get?",
     "Two files: a BLANK kit to run your business on, and a DEMO filled in with an example company so you can see how every tab works."),
    ("How long does setup take?",
     "About 10 minutes. Open Start Here, fill in Settings with your rates, tax, crews and workers, check your prices, and you're ready to quote."),
    ("My jobs aren't on the list. Will it still work?",
     "Each kit comes with job types already set up for that trade. Rename them or add your own."),
    ("Does it handle tax and payroll?",
     "It works out estimates: tax collected and paid, hours, overtime and estimated pay. Check your local rules with your accountant."),
    ("What if I get stuck?",
     "Reply to your receipt email and I'll help."),
]

e = html.escape


def kit_card(img, slug, name, who, what):
    url = f"{STORE}/l/{slug}{UTM}"
    return f"""      <article class="kit">
        <a href="{url}"><img src="img/kit-{img}.webp" width="560" height="560" loading="lazy" alt="{e(name)} Business Kit cover showing the kit's dashboard"></a>
        <div class="kit-body">
          <h3>{e(name)} Business Kit</h3>
          <p class="who">{e(who)}</p>
          <p>{e(what)}</p>
          <a class="btn" href="{url}">See the {e(name)} kit, $39</a>
        </div>
      </article>"""


def soon_card(img, name, who, what):
    return f"""      <article class="kit is-soon">
        <div class="pic"><img src="img/kit-{img}.webp" width="560" height="560" loading="lazy" alt="{e(name)} Business Kit cover showing the kit's dashboard"><span class="badge">Coming soon</span></div>
        <div class="kit-body">
          <h3>{e(name)} Business Kit</h3>
          <p class="who">{e(who)}</p>
          <p>{e(what)}</p>
          <span class="btn off">Coming soon, $39</span>
        </div>
      </article>"""


def feature(img, title, text):
    return f"""      <figure class="feat">
        <img src="img/{img}.webp" width="1200" height="675" loading="lazy" alt="{e(title)}: screen from a demo kit">
        <figcaption><h3>{e(title)}</h3><p>{e(text)}</p></figcaption>
      </figure>"""


def faq(q, a):
    return f"""      <details><summary>{e(q)}</summary><p>{e(a)}</p></details>"""


page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Service Operator HQ</title>
<meta name="claude:search" content="A one-page website for a small seller of spreadsheet business kits for service trades. It shows each trade's kit with a link to buy it, what is inside every kit, how setup works, who built them and common questions. Navy and orange storefront layout with screenshots of the spreadsheets, like a small product landing page.">
<meta name="description" content="Spreadsheet business kits for 14 service trades, from cleaning, lawn and snow and painting to plumbing, HVAC and electrical. Quotes with a profit check, crew scheduling, invoices and profit per job. $39 USD once, no monthly fee. Excel and Google Sheets.">
<meta property="og:title" content="Service Operator HQ: business kits for service crews">
<meta property="og:description" content="Quotes, crew scheduling, invoices and profit per job in one spreadsheet. Pick the kit for your trade. $39 USD once.">
<meta property="og:type" content="website">
<!-- Meta Pixel goes here once Jamie has the pixel ID (see 16_ad_test_plan_v2.md). Add a privacy note to the footer at the same time. -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--navy:#16324f;--navy2:#0f2338;--orange:#f2a541;--teal:#1f7a7a;
--bg:light-dark(#ffffff,#0d1a29);--alt:light-dark(#eef3f6,#132538);--ink:light-dark(#14212f,#e8eef4);--soft:light-dark(#4a5a6a,#aab8c6);--line:light-dark(#d6dfe6,#24384d)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
html{{scroll-padding-top:72px;scroll-behavior:smooth}}
@media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16.5px/1.55 Inter,system-ui,-apple-system,"Segoe UI",Arial,sans-serif;overflow-x:clip}}
img{{max-width:100%;height:auto;display:block}}
a{{color:inherit}}
h1,h2,h3{{line-height:1.08;margin:0 0 .5em;font-weight:800;letter-spacing:-.01em}}
h1{{font-size:clamp(34px,5.4vw,54px)}}
h2{{font-size:clamp(28px,3.8vw,40px)}}
h3{{font-size:19px;line-height:1.25}}
.wrap{{max-width:1240px;margin:0 auto;padding:0 clamp(16px,4vw,40px)}}
.band{{padding:clamp(56px,8vw,96px) 0}}
.alt{{background:var(--alt)}}
.dark{{background:var(--navy);color:#fff}}
.dark .soft{{color:#c9d6e3}}
.soft{{color:var(--soft)}}
.lead{{font-size:clamp(17px,1.8vw,20px);max-width:62ch}}
.btn{{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:10px 20px;border-radius:10px;background:var(--orange);color:#16324f;font-weight:800;text-decoration:none;border:2px solid var(--orange)}}
.btn:hover{{filter:brightness(1.06)}}
.btn.ghost{{background:transparent;color:#fff;border-color:#ffffff66}}
a:focus-visible,summary:focus-visible{{outline:3px solid var(--orange);outline-offset:3px}}

header{{position:sticky;top:0;z-index:10;background:var(--navy);color:#fff;border-bottom:1px solid #ffffff1f}}
header .wrap{{display:flex;align-items:center;gap:16px;min-height:64px;flex-wrap:wrap}}
.logo{{font-weight:800;font-size:20px;text-decoration:none;margin-right:auto}}
.logo b{{color:var(--orange)}}
nav{{display:flex;gap:20px;flex-wrap:wrap}}
nav a{{text-decoration:none;color:#dbe5ee;font-weight:600;font-size:15px;padding:10px 0}}
nav a:hover{{color:#fff}}
@media(max-width:720px){{nav{{display:none}}}}

.hero{{background:var(--navy);color:#fff;border-bottom:8px solid var(--orange)}}
.hero .wrap{{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr);gap:clamp(24px,5vw,64px);align-items:center;padding-top:clamp(40px,6vw,72px)}}
.hero h1 span{{color:var(--orange)}}
.hero .lead{{color:#dbe5ee;margin:0 0 28px}}
.cta{{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:28px}}
.facts{{display:flex;flex-wrap:wrap;gap:8px 22px;padding:0;margin:0 0 clamp(40px,6vw,72px);list-style:none;color:#dbe5ee;font-weight:600;font-size:15px}}
.facts li::before{{content:"";display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--orange);margin-right:8px;vertical-align:middle}}
.phone{{align-self:end;justify-self:center;width:min(100%,360px)}}
@media(max-width:820px){{.hero .wrap{{grid-template-columns:1fr}}.phone{{width:min(78%,300px)}}}}

.kits{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:24px;margin-top:32px}}
.kit{{background:var(--bg);border:1px solid var(--line);border-radius:14px;overflow:hidden;display:flex;flex-direction:column}}
.kit img{{aspect-ratio:1;width:100%;object-fit:cover}}
.kit-body{{padding:20px;display:flex;flex-direction:column;gap:6px;flex:1}}
.kit-body p{{margin:0}}
.kit .who{{color:var(--soft);font-size:15px}}
.kit .btn{{margin-top:auto;align-self:flex-start;margin-top:14px}}
.pic{{position:relative}}
.badge{{position:absolute;top:14px;right:14px;background:var(--orange);color:var(--navy);font-weight:800;font-size:14px;padding:6px 12px;border-radius:999px}}
.btn.off{{background:transparent;color:var(--soft);border-color:var(--line);cursor:default}}

.feats{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(24px,4vw,40px);margin-top:36px}}
.feat{{margin:0}}
.feat img{{border-radius:12px;box-shadow:0 10px 30px #0000002e}}
.feat figcaption{{padding-top:16px}}
.feat p{{margin:0;color:var(--soft)}}
@media(max-width:760px){{.feats{{grid-template-columns:1fr}}}}

.tabs{{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;margin-top:28px}}
.tabs div{{background:var(--bg);border-radius:12px;padding:18px;border-top:5px solid var(--teal)}}
.tabs div:nth-child(4){{border-top-color:var(--orange)}}
.tabs b{{display:block;margin-bottom:6px}}
.tabs span{{color:var(--soft);font-size:15px}}
@media(max-width:980px){{.tabs{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media(max-width:520px){{.tabs{{grid-template-columns:1fr}}}}

.steps{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:28px;padding:0;list-style:none;counter-reset:s}}
.steps li{{counter-increment:s;padding-left:56px;position:relative}}
.steps li::before{{content:counter(s);position:absolute;left:0;top:0;width:40px;height:40px;border-radius:50%;background:var(--orange);color:var(--navy);font-weight:800;display:grid;place-items:center}}
.steps p{{margin:0;color:var(--soft)}}
.dark .steps p{{color:#c9d6e3}}
@media(max-width:760px){{.steps{{grid-template-columns:1fr}}}}

.about{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,5vw,64px);align-items:start}}
.about p{{margin:0 0 1em;max-width:60ch}}
.why{{list-style:none;padding:0;margin:0;display:grid;gap:14px}}
.why li{{background:var(--alt);border-radius:12px;padding:16px 18px}}
.why b{{display:block}}
.why span{{color:var(--soft);font-size:15px}}
@media(max-width:820px){{.about{{grid-template-columns:1fr}}}}

.faq{{max-width:820px;margin-top:24px}}
details{{border-bottom:1px solid var(--line)}}
summary{{cursor:pointer;font-weight:600;font-size:17px;padding:18px 0;list-style-position:outside}}
details p{{margin:0 0 18px;color:var(--soft)}}

.final{{text-align:center}}
.final .lead{{margin:0 auto 24px;color:#dbe5ee}}
footer{{background:var(--navy2);color:#aebccb;font-size:14px;padding:28px 0;border-top:6px solid var(--orange)}}
footer .wrap{{display:flex;gap:12px 24px;flex-wrap:wrap;justify-content:space-between}}
footer a{{color:#dbe5ee}}
</style>
</head>
<body>
<header>
  <div class="wrap">
    <a class="logo" href="#top">Service Operator <b>HQ</b></a>
    <nav aria-label="Sections">
      <a href="#kits">Kits</a><a href="#inside">What's inside</a><a href="#about">Who built it</a><a href="#faq">Questions</a>
    </nav>
    <a class="btn" href="#kits">Pick your trade</a>
  </div>
</header>

<main id="top">
<section class="hero">
  <div class="wrap">
    <div>
      <h1>Run your service business from <span>one spreadsheet</span></h1>
      <p class="lead">Quotes with a profit check, crew scheduling, invoices and profit on every job. Each kit is set up for one trade, so you start with your own job types instead of a blank sheet.</p>
      <div class="cta">
        <a class="btn" href="#kits">Find the kit for your trade</a>
        <a class="btn ghost" href="{STORE}/{UTM}">Browse the store</a>
      </div>
      <ul class="facts">
        <li>$39 USD once</li><li>No monthly fee</li><li>Excel + Google Sheets</li><li>Instant download</li>
      </ul>
    </div>
    <img class="phone" src="img/hero-phone.webp" width="480" height="883" alt="The kit's Today tab on a phone, listing one day's visits with time, client, address, phone and team">
  </div>
</section>

<section class="band alt" id="kits">
  <div class="wrap">
    <h2>Pick the kit for your trade</h2>
    <p class="lead soft">14 trades, one price. Each kit has the same core tabs, with prices, job types and quote helpers set up for that kind of work. All 14 are ready to download now.</p>
    <div class="kits">
{chr(10).join(kit_card(*k) for k in LIVE)}
{chr(10).join(soon_card(*k) for k in SOON)}
    </div>
  </div>
</section>

<section class="band" id="inside">
  <div class="wrap">
    <h2>What every kit does</h2>
    <p class="lead soft">Type a job number once. It fills in the quote, booking, work order and invoice, so you never retype a client's address.</p>
    <div class="feats">
{chr(10).join(feature(*f) for f in FEATURES)}
    </div>
  </div>
</section>

<section class="band alt">
  <div class="wrap">
    <h2>16 tabs, from first call to paid</h2>
    <p class="lead soft">Start Here walks you through setup. The rest follow a job from quote to payment. Some kits add a tab for their trade, like the Pest Control application log.</p>
    <div class="tabs">
{chr(10).join(f'      <div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in TABS)}
    </div>
  </div>
</section>

<section class="band dark">
  <div class="wrap">
    <h2>Up and quoting in about 10 minutes</h2>
    <ol class="steps">
      <li><h3>Buy and download</h3><p>Pay once on Gumroad. You get a BLANK kit and a DEMO filled in with an example company.</p></li>
      <li><h3>Fill in Settings</h3><p>Open Start Here. Add your rates, tax, crews and workers, then check the prices in the Price Book.</p></li>
      <li><h3>Quote your first job</h3><p>Start the job in the Job Log, build the quote, and watch the profit check before you send it.</p></li>
    </ol>
  </div>
</section>

<section class="band" id="about">
  <div class="wrap about">
    <div>
      <h2>Built by someone who's done the work</h2>
      <p>I've spent about 25 years in the trades. These kits are what I'd want running a small crew: a quote I can trust, a schedule I can check from the truck, and a clear answer to which jobs actually make money.</p>
      <p>I built them with AI assistance, and every formula is tested. If something doesn't make sense once you've bought a kit, reply to your receipt email and I'll help.</p>
    </div>
    <ul class="why">
      <li><b>No app, no login</b><span>It's your file. It opens in Excel or Google Sheets and keeps working if you stop paying for things.</span></li>
      <li><b>Pay once</b><span>$39 USD per kit, with free updates. No subscription.</span></li>
      <li><b>Made for your trade</b><span>Job types and quote helpers fit the work: by the pane, by the square foot, by wall area and coats.</span></li>
    </ul>
  </div>
</section>

<section class="band alt" id="faq">
  <div class="wrap">
    <h2>Questions</h2>
    <div class="faq">
{chr(10).join(faq(*f) for f in FAQ)}
    </div>
  </div>
</section>

<section class="band dark final">
  <div class="wrap">
    <h2>Find the kit for your trade</h2>
    <p class="lead">Quotes, scheduling, invoices and profit in one file. $39 USD once.</p>
    <a class="btn" href="#kits">See the kits</a>
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <span>&copy; 2026 Service Operator HQ. Kits are sold and delivered through Gumroad.</span>
    <span>Tax, overtime and pay figures in the kits are estimates. Check local rules with your accountant.</span>
    <a href="{STORE}/{UTM}">Store</a>
  </div>
</footer>
</body>
</html>
"""

out = pathlib.Path(__file__).resolve().parent.parent / "index.html"
out.write_text(page, encoding="utf-8")
print("wrote", out, len(page), "bytes")
