#!/usr/bin/env python3
"""Builds the Buona Fortuna Pizza demo: index.html, menu.html, delivery.html.

Edit the data below (menu, specials, hours), then run:  python3 tools/build.py
Menu prices were typed from photos of the printed take-out menu (Dec 2026).
"""
import html
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
NOINDEX = True                      # demo: keep out of Google until launch
VER = "3"                           # bump to refresh cached CSS/JS

PHONE = "(631) 567-9600"
TEL = "+16315679600"
ADDRESS = "876 Church St, Bohemia, NY 11716"
MAPS = "https://www.google.com/maps/dir/?api=1&destination=876+Church+St+Bohemia+NY+11716"
SLICE = ("https://slicelife.com/restaurants/ny/bohemia/11716/"
         "buona-fortuna-pizza-inc-876-church-st-bohemia/menu")

# Hours from the old website (2016). UNVERIFIED: confirm with John.
HOURS = [("Monday – Thursday", "11 AM – 10 PM"),
         ("Friday – Saturday", "11 AM – 11 PM"),
         ("Sunday", "12 PM – 10 PM")]

def photo(pid, w):
    return f"https://images.unsplash.com/{pid}?auto=format&fit=crop&w={w}&q=70"

PIZZA = "photo-1651978595428-7c4f175219d0"
SLICE_PHOTO = "photo-1651978595416-f665fd4014ac"
PASTA = "photo-1635264685671-739e75e73e0f"

SPECIALS = [
    ("Tuesday", "Small Pie", "", "9.99"),
    ("Wednesday", "Hero Bargain", "Buy 2 heros, get one FREE (equal or lesser value)", ""),
    ("Thursday", "Entrée Deal", "Any baked pasta entrée with bread", "12.95"),
    ("Friday", "Family Package", "Large cheese pie, baked ziti, small salad & a hero", "45.00"),
    ("Saturday", "Sicilian or Grandma Pie", "", "18.99"),
    ("Sunday", "Large Pie & Chicken Wings", "", "26.99"),
]
COMBOS = [
    ("Chicken Parmesan & Rigatoni alla Vodka", "30.99"),
    ("Eggplant Parmesan & Rigatoni alla Vodka", "30.99"),
]

# (section id, title, note, items) ; item = (name, description, price)
MENU = [
 ("pizza", "Pizza", "", [
  ("Small Pie", "", "14.95"),
  ("Neapolitan", "", "18.95"),
  ("Sicilian", "", "22.95"),
  ("Large “Everything” Pie", "", "27.95"),
  ("Large ½ “Everything” Pie", "", "23.95"),
  ("Sicilian “Everything”", "", "29.95"),
  ("Sicilian ½ “Everything”", "", "25.95"),
  ("Deep Dish Pizza", "", "22.95"),
  ("White Pie", "18\" pie topped with extra mozzarella, spotted with whole-milk ricotta & grated romano", "22.95"),
  ("Eggplant Pie with Marinara & Ricotta", "Crispy round pie topped with fresh battered eggplant & mozzarella, served over marinara & ricotta", "29.00"),
  ("Grilled Chicken Pie with Spinach & Ricotta", "", "29.00"),
  ("Chicken Parmigiana Pie", "Tender fried chicken cutlet pieces topped with tomato sauce & mozzarella", "29.00"),
  ("Buffalo Chicken Pie", "Crispy round pie topped with “Louisiana style” spiced chicken & mozzarella", "29.00"),
  ("Chicken Bacon Ranch", "", "29.00"),
  ("Chicken Francaise", "", "29.00"),
  ("Chicken Marsala", "", "29.00"),
  ("Philly Cheesesteak", "", "29.00"),
  ("Stuffed Meat Pizza", "Classic Italian-style sausage, pepperoni, meatballs & ham between two thin layers of dough", "29.00"),
  ("Grandma Pie", "Extra-thin pan pizza with mozzarella, spotted with garlic & San Marzano crushed plum tomato sauce", "22.95"),
  ("Baked Ziti Pie", "", "29.00"),
  ("Gluten-Free Pizza (10\")", "", "11.95"),
  ("Hawaiian", "Ham & pineapple", "25.95"),
 ]),
 ("slices", "Pizza by the Slice", "", [
  ("Regular Slice", "", "3.00"), ("Grandma Slice", "", "4.00"),
  ("Sicilian Slice", "", "4.00"), ("Buffalo Chicken", "", "5.00"),
  ("White Slice", "", "5.00"), ("Chicken Parmigiana", "", "5.00"),
  ("Chicken Bacon Ranch", "", "5.00"), ("Eggplant Slice", "", "5.00"),
  ("White Slice with Broccoli or Spinach", "", "5.00"), ("Salad Slice", "", "5.00"),
  ("Everything", "", "5.00"), ("Baked Ziti", "", "5.00"), ("Stuffed Slice", "", "7.00"),
 ]),
 ("appetizers", "Appetizers", "", [
  ("Fried Calamari", "Golden fried, with a side of marinara", "18.95"),
  ("Baked Clams (6)", "Whole clams stuffed with Italian seasoned bread crumbs", "14.95"),
  ("Mozzarella Sticks (6)", "With a side of tomato sauce", "8.95"),
  ("Mozzarella & Tomato", "Homemade mozzarella layered with fresh sliced tomato & basil, virgin olive oil & aged balsamic", "14.95"),
  ("Chicken Wings", "", "12.95"),
  ("Stuffed Mushrooms", "Fresh mushrooms stuffed with Italian seasoned bread crumbs", "11.95"),
  ("French Fries", "", "7.95"),
  ("Chicken Fingers", "With a side of honey mustard", "8.95"),
  ("Zucchini Sticks", "", "8.95"),
  ("Garlic Bread with Cheese", "", "4.50"),
  ("Garlic Knots", "", "6 for 4.00 · dozen 8.00"),
  ("Pinwheels", "Spinach, ricotta & mozzarella", "4.00"),
  ("Pepperoni Pinwheel", "", "4.00"),
  ("Rice Ball", "", "6.95"),
  ("Fried Ravioli", "", "12.95"),
 ]),
 ("salads", "Salads", "Small / Large", [
  ("Tossed Garden Salad", "", "7.50 / 9.50"),
  ("Greek Salad", "", "8.50 / 10.50"),
  ("Grilled Chicken Salad", "", "9.50 / 13.50"),
  ("Caesar Salad", "Romaine, homemade garlic croutons, aged parmesan & Caesar dressing", "7.50 / 9.50"),
  ("Chicken Caesar Salad", "", "9.50 / 14.50"),
  ("Antipasto Salad", "Salami, provolone, mozzarella, tomato, roasted pepper, olives, pepperoncini & ham", "9.50 / 13.50"),
  ("Chicken Wrap", "", "10.95"),
 ]),
 ("soups", "Soups", "", [
  ("Pasta Fagioli", "", "6.95"), ("Tortellini Spinach", "", "6.95"),
 ]),
 ("pasta", "Pasta", "Gluten-free pasta available", [
  ("Pasta with Tomato Sauce", "", "10.95"),
  ("Pasta Marinara", "“Old World style” garlic & herb plum tomato sauce", "11.95"),
  ("Pasta with Meat Sauce", "“Southern Italian style” hearty ground meat sauce", "14.95"),
  ("Pasta with Meatballs", "", "14.95"),
  ("Pasta with Sausages", "", "14.95"),
  ("Pasta with Garlic & Oil", "", "13.95"),
  ("Pasta with Garlic & Oil with Broccoli", "", "15.95"),
  ("Pasta Primavera", "Fresh garden vegetables sautéed in a light basil marinara with a touch of cream", "16.95"),
  ("Rigatoni alla Vodka", "", "16.95"),
  ("Ziti Bolognese", "", "16.95"),
  ("Fettuccine Alfredo", "Classic creamy alfredo cheese sauce", "17.95"),
  ("Fettuccine Alfredo with Broccoli", "", "19.95"),
  ("Tortellini Alfredo or alla Vodka", "", "21.95"),
 ]),
 ("baked", "Baked Dishes", "Served with bread", [
  ("Baked Ziti", "", "14.95"), ("Baked Stuffed Shells", "", "14.95"),
  ("Baked Cheese Ravioli", "", "14.95"), ("Baked Homemade Lasagna", "", "14.95"),
  ("Manicotti", "", "14.95"),
 ]),
 ("entrees", "Entrées", "Served with a tossed salad or pasta with tomato sauce · gluten-free pasta available", [
  ("Chicken Parmigiana", "", "19.95"),
  ("Veal Parmigiana", "", "20.95"),
  ("Eggplant Parmigiana", "", "18.95"),
  ("Veal Francese", "Fresh egg-battered veal in a classic white wine, lemon & butter sauce", "21.95"),
  ("Chicken Francese", "Fresh egg-battered chicken in a classic white wine, lemon & butter sauce", "19.95"),
  ("Chicken Marsala", "Tender medallions sautéed with fresh mushrooms in marsala wine sauce", "19.95"),
  ("Veal Marsala", "Tender medallions sautéed with fresh mushrooms in marsala wine sauce", "21.95"),
  ("Eggplant Rollatini", "Battered eggplant rolled with seasoned ricotta, baked “parmigiana” style", "19.95"),
  ("Chicken Sorrentino", "", "21.95"),
  ("Chicken, Broccoli, Tomato & Garlic", "", "20.95"),
  ("Pasta Carbonara", "Prosciutto, onion, peas & bacon", "21.95"),
  ("Chicken Florentino", "Chicken, spinach & mozzarella in a creamy pink sauce over penne", "21.95"),
  ("Chicken Cacciatore", "Chicken breast with mushrooms, onions & bell peppers in marinara", "21.95"),
 ]),
 ("seafood", "Seafood", "Served with pasta · gluten-free pasta available", [
  ("Shrimp Francese", "", "21.95"), ("Shrimp Parmigiana", "", "21.95"),
  ("Shrimp Scampi", "", "21.95"),
  ("Shrimp Marinara", "Sautéed shrimp in a classic marinara", "21.95"),
  ("Calamari Marinara", "Fresh calamari in a traditional garlic & herb plum tomato sauce", "20.95"),
  ("Mussels Marinara", "", "19.95"),
  ("White Clam Combo with Shrimp & Scallops", "", "24.95"),
  ("Linguine with Red or White Clam Sauce", "", "19.95"),
  ("Calamari, Shrimp & Clam Fra Diavolo", "", "24.95"),
 ]),
 ("heros", "Heros", "", [
  ("Eggplant Hero", "", "11.95"), ("Sausage & Peppers Hero", "", "11.95"),
  ("Peppers & Egg Hero", "", "11.95"), ("Meatball Hero", "", "11.95"),
  ("Potato & Egg Hero", "", "11.95"), ("Chicken Cutlet Hero", "", "11.95"),
  ("Veal Cutlet Hero", "", "13.95"), ("Shrimp Hero", "", "13.95"),
  ("Meatball & Sausage Hero", "", "11.95"),
  ("Fresh Mozzarella, Tomato & Basil Hero", "", "11.95"),
  ("Philly Cheese Steak Hero", "", "12.95"), ("Italian Hero", "", "11.95"),
 ]),
 ("paninis", "Paninis & Grill", "", [
  ("Grilled Chicken Panini", "With fresh mozzarella & roasted peppers", "11.95"),
  ("Eggplant Panini", "With fresh mozzarella & roasted peppers", "11.95"),
  ("Our Giant Cheeseburger", "Served with French fries", "13.95"),
  ("Shell Steak on Garlic Bread", "With mozzarella cheese", "13.95"),
 ]),
 ("calzones", "Pizza Pops & Calzones", "", [
  ("Sausage, Pepper & Onion Pop", "", "8.95"), ("Pepperoni Pop", "", "8.95"),
  ("Eggplant Pop", "", "8.95"), ("Broccoli Pop", "", "8.95"),
  ("Chicken Pop", "", "8.95"), ("Stromboli", "", "8.95"),
  ("Spinach Pop", "", "8.95"), ("Ham & Cheese Pop", "", "8.95"),
  ("Plain Calzone", "", "8.95"), ("Ham Calzone", "", "9.95"),
 ]),
 ("sides", "Side Orders", "", [
  ("Fresh Italian Sausage (4)", "", "8.95"), ("Homemade Meatballs (3)", "", "8.95"),
  ("Spinach", "", "7.95"), ("Broccoli", "", "7.95"),
  ("Sautéed Spinach with Broccoli & Mushrooms", "", "13.95"), ("Grilled Chicken", "", "9.95"),
 ]),
 ("kids", "Children’s Menu", "", [
  ("Baked Ziti", "", "7.99"),
  ("Spaghetti or Ziti in Tomato Sauce", "", "6.99"),
  ("…with a Meatball or Sausage", "", "7.99"),
 ]),
 ("desserts", "Desserts", "", [
  ("Cannoli", "", "4.00"), ("Gelato", "", "6.99"),
  ("Zeppoli", "Fridays & Saturdays", "1.00 each"),
 ]),
]

TOPPINGS = ("Meatball, sausage, pepperoni, bacon, ham, mushroom, broccoli, eggplant, "
            "tomato, olives, fresh garlic, extra cheese")

CATERING = [
 ("Pasta", [("Baked Ziti", "50", "100"), ("Stuffed Shells", "50", "100"),
            ("Baked Ravioli", "50", "100"), ("Lasagna", "60", "120"),
            ("Penne Primavera", "50", "100"), ("Rigatoni alla Vodka", "50", "100")]),
 ("Chicken", [("Chicken Parmigiana", "60", "120"), ("Chicken Francese", "60", "120"),
              ("Chicken with Broccoli & Tomato", "60", "120"), ("Chicken Marsala", "60", "120"),
              ("Chicken Wings (Hot, Mild, BBQ)", "60", "120")]),
 ("Veal", [("Veal Marsala", "65", "130"), ("Veal Parmigiana", "65", "130"),
           ("Veal Rollatine", "65", "130")]),
 ("Seafood", [("Mussels Marinara", "50", "100"), ("Calamari Marinara", "60", "120")]),
 ("More", [("Sausage & Peppers", "50", "100"), ("Eggplant Rollatine", "55", "110"),
           ("Eggplant Parmigiana", "50", "100")]),
 ("Salads & Sides", [("Greek Salad", "30", "60"), ("Tossed Salad", "25", "50"),
                     ("Sautéed Broccoli", "30", "60"), ("Mixed Vegetables", "30", "60"),
                     ("Stuffed Mushrooms", "30", "60")]),
]

APPS = [
 ("Slice", "Order pizza & more online for pickup or delivery.", SLICE, "Order on Slice"),
 ("DoorDash", "Search “Buona Fortuna Pizza” in the DoorDash app.", "https://www.doordash.com/", "Open DoorDash"),
 ("Uber Eats", "Search “Buona Fortuna Pizza” in the Uber Eats app.", "https://www.ubereats.com/", "Open Uber Eats"),
 ("Grubhub", "Search “Buona Fortuna Pizza” in the Grubhub app.", "https://www.grubhub.com/", "Open Grubhub"),
]

e = lambda s: html.escape(s, quote=True)


def money(p):
    if any(c.isalpha() for c in p) or "/" in p:
        return e(p)
    return "$" + e(p)


def head(title, desc, page):
    robots = '<meta name="robots" content="noindex, nofollow">\n' if NOINDEX else ""
    csp = ("default-src 'self'; img-src 'self' data: https://images.unsplash.com; "
           "style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; "
           "script-src 'self'; connect-src 'self'; base-uri 'self'; form-action 'none'; "
           "object-src 'none'; upgrade-insecure-requests")
    nav = [("index.html", "Home"), ("menu.html", "Menu"), ("delivery.html", "Delivery")]
    links = "".join(
        f'<a href="{h}"{" class=\"on\" aria-current=\"page\"" if h == page else ""}>{t}</a>'
        for h, t in nav)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{csp}">
<meta name="referrer" content="strict-origin-when-cross-origin">
{robots}<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css?v={VER}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="ribbon"><div class="wrap"><span>Dine in · Take out · We deliver</span><a href="tel:{TEL}">{PHONE}</a></div></div>
<header class="top"><div class="wrap bar">
  <a class="brand" href="index.html" aria-label="Buona Fortuna Pizza home"><img src="assets/img/logo.png" alt="Buona Fortuna Pizza" width="607" height="477"></a>
  <nav class="nav" aria-label="Main">{links}</nav>
  <a class="btn btn-red call" href="tel:{TEL}"><span class="ico" aria-hidden="true">☎</span> Call to order</a>
</div></header>
<main id="main">
"""


def foot():
    hours = "".join(f"<li><span>{e(d)}</span><b>{e(t)}</b></li>" for d, t in HOURS)
    return f"""</main>
<footer class="foot">
  <div class="wrap cols">
    <div>
      <img class="flogo" src="assets/img/logo.png" alt="" width="607" height="477">
      <p>Pizza, pasta, heros & catering, made fresh on Church Street in Bohemia.</p>
    </div>
    <div>
      <h3>Visit</h3>
      <p>{e(ADDRESS)}<br><a href="{MAPS}" target="_blank" rel="noopener noreferrer">Get directions</a></p>
      <p><a class="big" href="tel:{TEL}">{PHONE}</a></p>
    </div>
    <div>
      <h3>Hours</h3>
      <ul class="hours">{hours}</ul>
    </div>
  </div>
  <div class="wrap legal">© Buona Fortuna Pizza · Bohemia, NY · Prices subject to change</div>
</footer>
<div class="dock"><a href="tel:{TEL}">☎ Call</a><a href="delivery.html" class="d2">Order delivery</a></div>
<script src="assets/js/site.js?v={VER}" defer></script>
</body>
</html>
"""


def specials_block():
    cards = []
    for day, name, desc, price in SPECIALS:
        p = (f'<div class="price"><sup>$</sup>{price.split(".")[0]}<sup>{price.split(".")[1]}</sup>'
             f'<small>plus tax</small></div>') if price else '<div class="price free">FREE</div>'
        d = f"<p>{e(desc)}</p>" if desc else ""
        cards.append(f'<article class="coupon"><span class="day">{day}</span><h3>{e(name)}</h3>{d}{p}</article>')
    combos = "".join(
        f'<article class="coupon combo"><span class="day">Tue – Thu</span><h3>{e(n)}</h3>'
        f'<p>½ tray combo</p><div class="price"><sup>$</sup>{p.split(".")[0]}<sup>{p.split(".")[1]}</sup>'
        f'<small>plus tax</small></div></article>' for n, p in COMBOS)
    return "".join(cards) + combos


def build_home():
    hours = "".join(f"<li><span>{e(d)}</span><b>{e(t)}</b></li>" for d, t in HOURS)
    body = f"""
<section class="hero" aria-label="Welcome">
  <div class="wrap hero-in">
    <p class="kicker">Bohemia, Long Island</p>
    <h1>Real New York pizza, made fresh on Church Street.</h1>
    <p class="lead">Pies, slices, pasta, heros and family-style catering from your neighborhood pizzeria. Dine in, take out, or have it delivered.</p>
    <div class="ctas">
      <a class="btn btn-red" href="menu.html">See the menu</a>
      <a class="btn btn-light" href="delivery.html">Order delivery</a>
    </div>
    <ul class="chips"><li>Dine in</li><li>Take out</li><li>Delivery</li><li>Catering</li></ul>
  </div>
</section>

<section class="band specials" id="specials">
  <div class="wrap">
    <div class="sec-head">
      <p class="kicker red">Every week</p>
      <h2>Daily specials</h2>
      <p class="sub">No coupon needed. Just ask when you order.</p>
    </div>
    <div class="coupons">{specials_block()}</div>
  </div>
</section>

<section class="band story">
  <div class="wrap two">
    <figure class="photo tilt"><span class="img img-slice" role="img" aria-label="A slice of pizza"></span></figure>
    <div>
      <p class="kicker green">Our story</p>
      <h2>People first. Then great food at a fair price.</h2>
      <p>Owner John Balbi came up through the restaurant business, learning the business from the ground up before becoming an owner. Buona Fortuna was built on one simple rule: take care of people first, then give them great food at a fair price.</p>
      <p>Today it's a neighborhood favorite for families across the Connetquot school district, whether it's a slice after practice, a Friday family package or trays for the whole party.</p>
      <a class="btn btn-dark" href="menu.html">Browse the full menu</a>
    </div>
  </div>
</section>

<section class="band favs">
  <div class="wrap">
    <div class="sec-head"><p class="kicker red">From our kitchen</p><h2>Something for everyone</h2></div>
    <div class="cards3">
      <a class="fav" href="menu.html#pizza"><span class="img img-pizza"></span><span class="fav-b"><b>Pizza & slices</b><span>Neapolitan, Sicilian, Grandma, specialty pies & gluten-free</span></span></a>
      <a class="fav" href="menu.html#pasta"><span class="img img-pasta"></span><span class="fav-b"><b>Pasta & entrées</b><span>Vodka, parm, francese, marsala, seafood & baked classics</span></span></a>
      <a class="fav" href="menu.html#heros"><span class="img img-hero"></span><span class="fav-b"><b>Heros & paninis</b><span>Chicken cutlet, meatball, sausage & peppers, Philly & more</span></span></a>
    </div>
  </div>
</section>

<section class="band catering">
  <div class="wrap two">
    <div>
      <p class="kicker gold">Catering</p>
      <h2>Feeding a crowd? We've got trays.</h2>
      <p>Everything on our menu is available for catering. Half trays feed 6–8 and full trays feed 12–14, from baked ziti and chicken parm to sausage & peppers.</p>
      <ul class="ticks">
        <li>Half trays from $25, full trays from $50</li>
        <li>3-foot party heros: cold $16 / hot $20 per foot</li>
        <li>Call for the full catering menu</li>
      </ul>
      <div class="ctas"><a class="btn btn-gold" href="tel:{TEL}">Call {PHONE}</a><a class="btn btn-outline-light" href="menu.html#catering">See catering prices</a></div>
    </div>
    <figure class="photo"><span class="img img-pasta2" role="img" aria-label="A plate of spaghetti and meatballs"></span></figure>
  </div>
</section>

<section class="band visit">
  <div class="wrap visit-grid">
    <div class="vcard">
      <h3>Find us</h3>
      <p class="addr">{e(ADDRESS)}</p>
      <a class="btn btn-dark" href="{MAPS}" target="_blank" rel="noopener noreferrer">Get directions</a>
    </div>
    <div class="vcard">
      <h3>Hours</h3>
      <ul class="hours">{hours}</ul>
    </div>
    <div class="vcard accent">
      <h3>Call to order</h3>
      <a class="phone" href="tel:{TEL}">{PHONE}</a>
      <p>Pickup, delivery or catering</p>
    </div>
  </div>
</section>
"""
    return (head("Buona Fortuna Pizza | Pizza, Pasta & Catering in Bohemia, NY",
                 "Neighborhood pizzeria on Church St in Bohemia, NY: pizza, slices, pasta, heros, daily specials, catering and delivery. Call (631) 567-9600.",
                 "index.html") + body + foot())


def build_menu():
    chips = "".join(f'<a href="#{sid}">{e(t)}</a>' for sid, t, _, _ in MENU) + '<a href="#catering">Catering</a>'
    secs = []
    for sid, title, note, items in MENU:
        rows = []
        for n, d, p in items:
            desc = f'<span class="desc">{e(d)}</span>' if d else ""
            rows.append(f'<li><div class="line"><span class="n">{e(n)}</span><span class="dots" aria-hidden="true"></span>'
                        f'<span class="p">{money(p)}</span></div>{desc}</li>')
        nt = f'<p class="note">{e(note)}</p>' if note else ""
        extra = ""
        if sid == "pizza":
            extra = (f'<div class="toppings"><b>Toppings $4.00</b> · chicken $6.00 · toppings on a half pie are half price'
                     f'<br><span>{e(TOPPINGS)}</span></div>')
        secs.append(f'<section class="msec" id="{sid}"><div class="mhead"><h2>{e(title)}</h2>{nt}</div>'
                    f'<ul class="items">{"".join(rows)}</ul>{extra}</section>')
    cat = []
    for group, items in CATERING:
        rows = "".join(f"<tr><td>{e(n)}</td><td>${h}</td><td>${f}</td></tr>" for n, h, f in items)
        cat.append(f'<div class="cgroup"><h3>{e(group)}</h3><table><thead><tr><th scope="col"><span class="sr">Dish</span></th>'
                   f'<th scope="col">½ tray</th><th scope="col">Full</th></tr></thead><tbody>{rows}</tbody></table></div>')
    body = f"""
<section class="phead">
  <div class="wrap">
    <p class="kicker gold">Dine in · Take out · Delivery</p>
    <h1>Our menu</h1>
    <p class="lead">Call <a href="tel:{TEL}">{PHONE}</a> to order, or see <a href="delivery.html">delivery options</a>.</p>
  </div>
</section>
<nav class="mchips" aria-label="Menu sections"><div class="wrap scroller">{chips}</div></nav>
<div class="wrap menu-wrap">
  <aside class="mspecial">
    <b>Daily specials, no coupon needed</b>
    <span>Tue small pie $9.99 · Wed buy 2 heros get 1 free · Thu baked pasta entrée $12.95 · Fri family package $45 · Sat Sicilian or Grandma $18.99 · Sun large pie & wings $26.99</span>
    <a href="index.html#specials">Details</a>
  </aside>
  <div class="mgrid">{"".join(secs)}</div>
  <section class="msec catering-sec" id="catering">
    <div class="mhead"><h2>Catering</h2><p class="note">Half trays feed 6–8 · full trays feed 12–14 · everything on the menu is available for catering. Call for the full catering menu.</p></div>
    <div class="cgrid">{"".join(cat)}</div>
    <div class="party"><b>3-foot party heros</b><span>Cold $16 per foot · Hot $20 per foot</span></div>
  </section>
  <p class="fine">Consuming raw or undercooked meats, seafood, shellfish or eggs may increase your risk of foodborne illness, especially if you have certain medical conditions. Prices subject to change; delivery app prices may differ.</p>
</div>
"""
    return (head("Menu | Buona Fortuna Pizza, Bohemia NY",
                 "Full menu for Buona Fortuna Pizza in Bohemia, NY: pizza, slices, pasta, entrées, seafood, heros, calzones and catering trays.",
                 "menu.html") + body + foot())


def build_delivery():
    apps = "".join(
        f'<article class="app app-{n.lower().replace(" ", "")}"><h3>{e(n)}</h3><p>{e(d)}</p>'
        f'<a class="btn btn-app" href="{u}" target="_blank" rel="noopener noreferrer">{e(b)} <span aria-hidden="true">↗</span></a></article>'
        for n, d, u, b in APPS)
    body = f"""
<section class="phead">
  <div class="wrap">
    <p class="kicker gold">Hungry? We'll bring it to you.</p>
    <h1>Delivery options</h1>
    <p class="lead">Order straight from us, or use your favorite delivery app.</p>
  </div>
</section>
<div class="wrap deliv">
  <section class="inhouse">
    <div class="badge">Best way to order</div>
    <h2>Delivery from our shop</h2>
    <p>Call us and we'll deliver right from the kitchen on Church Street. Ask about our delivery area when you call.</p>
    <a class="phone" href="tel:{TEL}">{PHONE}</a>
    <div class="ctas"><a class="btn btn-red" href="tel:{TEL}">☎ Call to order</a><a class="btn btn-ghost" href="menu.html">View the menu</a></div>
  </section>
  <section>
    <div class="sec-head left"><p class="kicker red">Prefer an app?</p><h2>Find us on</h2></div>
    <div class="apps">{apps}</div>
    <p class="fine">Prices, fees and specials on delivery apps may differ from our in-store menu.</p>
  </section>
  <section class="pickup">
    <div><h2>Picking up?</h2><p>Call ahead and your order will be ready when you get here.</p></div>
    <a class="btn btn-dark" href="{MAPS}" target="_blank" rel="noopener noreferrer">Directions to {e(ADDRESS.split(",")[0])}</a>
  </section>
</div>
"""
    return (head("Delivery | Buona Fortuna Pizza, Bohemia NY",
                 "Get Buona Fortuna Pizza delivered in Bohemia, NY: order direct at (631) 567-9600 or on Slice, DoorDash, Uber Eats and Grubhub.",
                 "delivery.html") + body + foot())


def main():
    for name, fn in (("index.html", build_home), ("menu.html", build_menu), ("delivery.html", build_delivery)):
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
            f.write(fn())
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write("User-agent: *\nDisallow: /\n" if NOINDEX else "User-agent: *\nAllow: /\n")
    print("built index.html, menu.html, delivery.html")


if __name__ == "__main__":
    main()
