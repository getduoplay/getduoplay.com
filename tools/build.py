#!/usr/bin/env python3
"""Builds getduoplay.com: index.html, support/index.html, privacy/index.html.
Shared header and footer live here; page texts are in EN and NL side by side (.l-en / .l-nl).
Run: python3 website/tools/build.py"""
import os, re, subprocess, sys
from pathlib import Path

# Built twice: English at /, Dutch at /nl/ (each page in one language, so search engines see real pages)
LANG = os.environ.get('DP_LANG')
if not LANG:
    for l in ('nl', 'en'):  # Dutch first, so the English run's sitemap sees the latest Dutch pages
        subprocess.run([sys.executable, __file__], env={**os.environ, 'DP_LANG': l}, check=True)
    sys.exit(0)
LP = '/' if LANG == 'en' else '/nl/'   # root of this language
CUR_PATH = ''                          # path of the page being built (set by head)

SITE = Path(__file__).resolve().parent.parent
import hashlib
def _v(name):
    return hashlib.sha1((SITE / 'assets' / name).read_bytes()).hexdigest()[:8]
VCSS, VJS = _v('site.css'), _v('site.js')
WEBSTORE = SITE.parent / 'webstore'
OUT = SITE if LANG == 'en' else SITE / 'nl'
OUT.mkdir(exist_ok=True)
STORE = 'https://chromewebstore.google.com/detail/dcbmbckjdffkmjcbmlkfncogaeiaokho'
MAIL = 'help@getduoplay.com'
# Google Analytics 4 for the website (measurement ID of the getduoplay.com web stream). None = no tracking, no cookie bar.
GA_ID = 'GTM-MPTQX4SJ'   # Google tag of the getduoplay.com property (own account)

def both(en, nl, tag='span'):
    return en if LANG == 'en' else nl

def pick(x):
    return x if isinstance(x, str) else (x[0] if LANG == 'en' else x[1])

CHROME = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5"/><path d="M12 8.5h8.5M8.97 13.75 4.7 6.35M15.03 13.75l-4.26 7.38"/></svg>'

def analytics():
    # Consent Mode: nothing is stored until the visitor clicks Accept in the cookie bar
    if not GA_ID:
        return ''
    return (f'<script async src="https://www.googletagmanager.com/gtm.js?id={GA_ID}"></script>\n'
            "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
            # Europe (EU/EEA, UK, Switzerland): nothing until "Accept". Elsewhere statistics are allowed by default;
            # ads stay off everywhere. The cookie bar still lets every visitor decline.
            "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'});"
            "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',"
            "region:['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE','IS','LI','NO','GB','CH']});"
            "try{if(localStorage.getItem('consent')==='granted')gtag('consent','update',{analytics_storage:'granted'})}catch(e){}"
            "gtag('js',new Date());</script>\n")

def cookiebar():
    if not GA_ID:
        return ''
    return f'''<div class="consent" id="consent" hidden role="dialog" aria-label="Cookies">
  <p>{both("We use cookies for anonymous visitor statistics, only if you agree. The DuoPlay extension itself doesn't track you.","We gebruiken cookies voor anonieme bezoekersstatistieken, alleen als je dat goed vindt. De DuoPlay-extensie zelf volgt je niet.")} <a href="{LP}privacy/#website">{both("More","Meer")}</a></p>
  <div class="consent-actions"><button type="button" class="copybtn" data-consent="denied">{both("Decline","Weigeren")}</button><button type="button" class="btn primary small" data-consent="granted">{both("Accept","Accepteren")}</button></div>
</div>
'''

def head(title, desc, prefix, path=''):
    global CUR_PATH
    CUR_PATH = path
    title, desc = pick(title), pick(desc)
    here = 'https://getduoplay.com' + LP + path
    redirect = ("<script>(function(){try{if(!localStorage.getItem('lang')&&(navigator.language||'').toLowerCase().indexOf('nl')===0)"
                "location.replace('/nl'+location.pathname+location.search+location.hash)}catch(e){}})()</script>") if LANG == 'en' else ''
    return f'''<!doctype html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0f0e17">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://getduoplay.com/img/og.jpg">
<meta property="og:url" content="{here}">
<link rel="canonical" href="{here}">
<link rel="alternate" hreflang="en" href="https://getduoplay.com/{path}">
<link rel="alternate" hreflang="nl" href="https://getduoplay.com/nl/{path}">
<link rel="alternate" hreflang="x-default" href="https://getduoplay.com/{path}">
<meta name="twitter:card" content="summary_large_image">
{analytics()}<link rel="preload" href="/assets/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={VCSS}">
{redirect}
</head>
<body>'''

def header(prefix, home=False):
    nav = (f'<a href="#how">{both("How it works","Hoe het werkt")}</a><a href="#services">{both("Services","Diensten")}</a>' if home
           else f'<a href="{LP}">{both("Home","Home")}</a>')
    return f'''<header class="top"><div class="wrap">
  <a class="brand" href="{LP}"><img src="/img/logo.svg" alt="" width="30" height="30">DuoPlay</a>
  <nav class="nav" aria-label="Main">{nav}<a href="{LP}support/">{both("Support","Support")}</a></nav>
  <div class="lang" role="group" aria-label="Language"><a href="/{CUR_PATH}" data-lang="en"{' aria-current="true"' if LANG == 'en' else ''}>EN</a><a href="/nl/{CUR_PATH}" data-lang="nl"{' aria-current="true"' if LANG == 'nl' else ''}>NL</a></div>
  <a class="btn primary small" href="{STORE}" rel="noopener">{CHROME}{both("Add to Chrome","Toevoegen")}</a>
</div></header>'''

def footer(prefix):
    return f'''<footer><div class="wrap">
  <a href="{LP}support/">{both("Support","Support")}</a>
  <a href="{LP}privacy/">{both("Privacy","Privacy")}</a>
  <a href="{LP}guides/watch-netflix-together-long-distance/">{both("Guides","Uitleg")}</a>
  <a href="{STORE}" rel="noopener">Chrome Web Store</a>
  <span>{MAIL}</span>
  {('<button type="button" class="linkbtn" data-consent-open>' + both("Cookie settings","Cookie-instellingen") + '</button>') if GA_ID else ''}
  <span class="copy">© 2026 DuoPlay</span>
</div></footer>
{cookiebar()}<script src="/assets/site.js?v={VJS}" defer></script>
</body>
</html>
'''

# ------------------------------------------------------------------ homepage
BIG = ['Netflix', 'YouTube', 'Prime Video', 'Disney+', 'HBO Max', 'Videoland', 'NPO Start', 'SkyShowtime', 'Viaplay', 'Apple TV+']
names = ''.join(f'<li>{n}</li>' for n in BIG) + f'<li class="more">{both("+ 60 more", "+ 60 meer")}</li>'

ICON = {
  'free': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12v8H4v-8M2 7h20v5H2zM12 22V7M12 7H7.5a2.5 2.5 0 1 1 0-5C11 2 12 7 12 7zM12 7h4.5a2.5 2.5 0 1 0 0-5C13 2 12 7 12 7z"/></svg>',
  'lock': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>',
  'user': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>',
}

home = head(('DuoPlay: Watch Party with Video Chat', 'DuoPlay – Samen kijken op afstand met videobellen'), ('Watch Netflix, Disney+, YouTube, Videoland and more together, perfectly in sync, with video chat. Free Chrome extension, no account.', 'Kijk samen Netflix, Videoland, NPO Start, Disney+ en meer, precies gelijk en met videobellen. Gratis Chrome-extensie, geen account.'), '') + header('', home=True) + f'''
<main>
<section class="hero"><div class="wrap">
  <span class="pill"><i></i>{both("Free Chrome extension","Gratis Chrome-extensie")}</span>
  <h1>{both("Two screens. <em>One experience.</em>","Twee schermen. <em>Eén beleving.</em>")}</h1>
  <p class="lead">{both("Watch films and series together, perfectly in sync, with video chat right beside the picture. Wherever you both are.",
                        "Kijk samen films en series, precies gelijk, met videobellen direct naast het beeld. Waar jullie ook zijn.")}</p>
  <div class="cta">
    <a class="btn primary" href="{STORE}" rel="noopener">{CHROME}{both("Add to Chrome, it's free","Toevoegen aan Chrome, gratis")}</a>
    <small>{both("Also works in Edge, Brave and Arc","Werkt ook in Edge, Brave en Arc")}</small>
  </div>
  <div class="shot">
    <img src="img/hero.webp" srcset="img/hero-800.webp 800w, img/hero.webp 1600w" sizes="(max-width: 1100px) 100vw, 1080px"
      width="1600" height="610" fetchpriority="high"
      alt="Two laptops playing the same episode at the same moment, each with the other person on video"
      data-alt-nl="Twee laptops die dezelfde aflevering op hetzelfde moment afspelen, elk met de ander in beeld">
  </div>
</div></section>

<section class="services" id="services"><div class="wrap">
  <p class="eyebrow">{both("Works with the services you already use","Werkt met de diensten die je al gebruikt")}</p>
  <ul class="names">{names}</ul>
  <p class="fine">{both("Each of you watches on your own account. DuoPlay isn't affiliated with these services.",
                        "Ieder kijkt op een eigen account. DuoPlay is niet verbonden aan deze diensten.")}</p>
</div></section>

<section class="band" id="how"><div class="wrap">
  <h2>{both("Watching together takes a minute","Samen kijken regel je in een minuut")}</h2>
  <p class="sub">{both("No accounts, nothing to set up. Just a short code.","Geen accounts, niets in te stellen. Alleen een korte code.")}</p>
  <ol class="steps">
    <li><h3>{both("Open DuoPlay","Open DuoPlay")}</h3><p>{both("Click the DuoPlay icon on the film or episode you want to watch.","Klik op het DuoPlay-icoon bij de film of aflevering die je wilt kijken.")}</p></li>
    <li><h3>{both("Share your code","Deel je code")}</h3><p>{both("Send the room code to your friend. They enter it, and you see each other.","Stuur de kamercode naar de ander. Die vult hem in en jullie zien elkaar.")}</p></li>
    <li><h3>{both("Watch in sync","Kijk tegelijk")}</h3><p>{both("Play, pause or skip and it happens on both screens. DuoPlay even brings your friend to the right episode.","Afspelen, pauzeren of doorspoelen gebeurt op beide schermen. DuoPlay brengt de ander zelfs naar de juiste aflevering.")}</p></li>
  </ol>
</div></section>

<section class="trust"><div class="wrap">
  <h2>{both("Simple, private and free","Simpel, privé en gratis")}</h2>
  <ul class="points">
    <li>{ICON['user']}<b>{both("No account needed","Geen account nodig")}</b><span>{both("Install, share a code and start watching.","Installeren, code delen en kijken.")}</span></li>
    <li>{ICON['lock']}<b>{both("Private by design","Privé vanaf de basis")}</b><span>{both("Video and chat go straight between you two. The extension has no tracking and no ads.","Beeld en chat gaan rechtstreeks tussen jullie twee. De extensie volgt je niet en heeft geen advertenties.")} <a href="{LP}privacy/">{both("Privacy","Privacy")}</a></span></li>
    <li>{ICON['free']}<b>{both("Free","Gratis")}</b><span>{both("DuoPlay itself costs nothing. You only need your own streaming subscription.","DuoPlay zelf kost niets. Je hebt alleen je eigen streamingabonnement nodig.")}</span></li>
  </ul>
</div></section>

<section class="closing"><div class="wrap"><div class="card">
  <h2>{both("Ready for movie night?","Klaar voor filmavond?")}</h2>
  <p class="sub">{both("Add DuoPlay to Chrome and send your first code in a minute.","Voeg DuoPlay toe aan Chrome en stuur binnen een minuut je eerste code.")}</p>
  <div class="cta"><a class="btn primary" href="{STORE}" rel="noopener">{CHROME}{both("Add to Chrome, it's free","Toevoegen aan Chrome, gratis")}</a></div>
</div></div></section>
</main>
''' + footer('')
import json as _json
_ld = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "DuoPlay",
       "applicationCategory": "EntertainmentApplication", "operatingSystem": "Chrome, Edge, Brave, Arc",
       "description": pick(("Watch Netflix, Disney+, YouTube, Videoland and more together, perfectly in sync, with video chat.",
                            "Kijk samen Netflix, Videoland, NPO Start, Disney+ en meer, precies gelijk en met videobellen.")),
       "url": "https://getduoplay.com" + LP, "downloadUrl": STORE, "inLanguage": LANG,
       "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
       "publisher": {"@type": "Organization", "name": "DuoPlay", "email": MAIL, "url": "https://getduoplay.com/"}}
home = home.replace('</head>', '<script type="application/ld+json">' + _json.dumps(_ld, ensure_ascii=False) + '</script>\n</head>', 1)
(OUT / 'index.html').write_text(home)

# ------------------------------------------------------------------ support + privacy (texts from the existing pages)
def articles(path):
    src = (WEBSTORE / path).read_text()
    out = {}
    for lang in ('en', 'nl'):
        m = re.search(rf'<article lang="{lang}"[^>]*>(.*?)</article>', src, re.S)
        out[lang] = m.group(1)
    return out

def restyle(html):
    html = re.sub(r'<div style="display:grid;gap:6px">\s*<h1>(.*?)</h1>\s*<p class="meta">(.*?)</p>\s*</div>', r'<h1>\1</h1><p class="meta">\2</p>', html, flags=re.S)
    html = html.replace('<section>', '').replace('</section>', '')
    html = re.sub(r'<p class="foot">.*?</p>', '', html, flags=re.S)
    html = html.replace('https://claude.ai/artifact/JxMTEnicp8D8keRpMhPpGu', LP + 'support/').replace('https://claude.ai/artifact/PV2ndcxfQdWend8GkmZHWQ', LP + 'privacy/')
    html = re.sub(r'(support/|privacy/)#(en|nl)', r'\1', html)
    html = html.replace(' target="_blank" rel="noopener"', '')
    # copy button from site.js
    html = re.sub(r'<button class="copy" type="button" id="copy-(en|nl)" data-done="[^"]*">([^<]*)</button>',
                  rf'<button class="copybtn" type="button" data-copy="{MAIL}">\2</button>', html)
    html = html.replace('<a class="mail" href="mailto:help@getduoplay.com?subject=DuoPlay">help@getduoplay.com</a>',
                        '<a class="btn primary small" href="mailto:help@getduoplay.com?subject=DuoPlay">help@getduoplay.com</a>')
    html = html.replace('about 70 more', 'about 60 more').replace('zo’n 70 andere', 'zo’n 60 andere')
    return html

for name, title, desc in (('support', ('DuoPlay Support', 'DuoPlay hulp en support'), ('Help with DuoPlay: answers to common questions and how to contact us.', 'Hulp bij DuoPlay: antwoorden op veelgestelde vragen en contact.')),
                          ('privacy', ('DuoPlay Privacy', 'DuoPlay privacy'), ('How DuoPlay handles your data: no accounts, no tracking, peer-to-peer.', 'Hoe DuoPlay met je gegevens omgaat: geen accounts, geen tracking, peer-to-peer.'))):
    a = articles(f'{name}.html')
    body = f'<main class="wrap"><div class="doc">{restyle(a[LANG])}</div></main>'
    (OUT / name).mkdir(exist_ok=True)
    page = head(title, desc, '../', f'{name}/') + header('../') + body + footer('../')
    if name == 'support':
        qa = re.findall(r'<details><summary>(.*?)</summary>(.*?)</details>', a[LANG], re.S)
        strip = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).replace(' .', '.').replace(' ,', ',').strip()
        import json as _j
        ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": LANG,
              "mainEntity": [{"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(an)}} for q, an in qa]}
        page = page.replace('</head>', '<script type="application/ld+json">' + _j.dumps(ld, ensure_ascii=False) + '</script>\n</head>', 1)
    (OUT / name / 'index.html').write_text(page)

# ------------------------------------------------------------------ how-to pages (search landing pages)
GUIDES = [
  ('videoland-samen-kijken',
   ('Watch Videoland together while apart', 'Videoland samen kijken op afstand'),
   ('Watch Videoland in sync with your partner or friends on two screens, with video chat beside the picture. Free, no account.',
    'Kijk Videoland precies gelijk met je partner of vrienden, ieder op een eigen scherm, met videobellen naast het beeld. Gratis, zonder account.'),
   ('Videoland has no watch party feature of its own. With DuoPlay you each open the same series on your own Videoland account, and play, pause and skip stay in sync on both screens, with video chat right beside it.',
    'Videoland heeft zelf geen functie om samen te kijken. Met DuoPlay opent ieder dezelfde serie op een eigen Videoland-account, en blijven afspelen, pauzeren en doorspoelen gelijk op beide schermen, met videobellen ernaast.'),
   ('Both of you need a Videoland subscription; DuoPlay doesn\'t share the video itself.', 'Jullie hebben allebei een Videoland-abonnement nodig; DuoPlay deelt het beeld zelf niet.')),
  ('npo-start-samen-kijken',
   ('Watch NPO Start together while apart', 'NPO Start samen kijken op afstand'),
   ('Watch NPO Start series and programmes in sync on two screens, with video chat. Free Chrome extension.',
    'Kijk series en programma\'s op NPO Start precies gelijk op twee schermen, met videobellen. Gratis Chrome-extensie.'),
   ('Watching a Dutch series with family abroad or your partner in another city? DuoPlay keeps NPO Start in sync on both screens and puts your video call right next to the picture.',
    'Een Nederlandse serie kijken met familie in het buitenland of je partner in een andere stad? DuoPlay houdt NPO Start gelijk op beide schermen en zet jullie videogesprek direct naast het beeld.'),
   ('Free programmes work for everyone; for NPO Plus content you each need your own NPO Plus account.', 'Gratis programma\'s werken voor iedereen; voor NPO Plus heeft ieder een eigen NPO Plus-account nodig.')),
  ('watch-netflix-together-long-distance',
   ('How to watch Netflix together long distance', 'Netflix samen kijken met een relatie op afstand'),
   ('Watch Netflix in sync with your long-distance partner, with video chat beside the picture. Free, takes a minute to set up.',
    'Kijk Netflix precies gelijk met je partner op afstand, met videobellen naast het beeld. Gratis en in een minuut geregeld.'),
   ('Movie night doesn\'t have to stop when you live apart. With DuoPlay you both open the same film or episode on Netflix and watch it at exactly the same moment, while you see and hear each other in the sidebar.',
    'Filmavond hoeft niet te stoppen als je niet bij elkaar woont. Met DuoPlay openen jullie dezelfde film of aflevering op Netflix en kijken jullie op precies hetzelfde moment, terwijl jullie elkaar zien en horen in de zijbalk.'),
   ('Each of you needs your own Netflix account. Use headphones, so your partner doesn\'t hear the film twice through your microphone.', 'Ieder heeft een eigen Netflix-account nodig. Gebruik een koptelefoon, zodat de ander de film niet dubbel hoort via je microfoon.')),
  ('teleparty-alternative',
   ('A Teleparty alternative with video chat', 'Een Teleparty-alternatief met videobellen'),
   ('Looking for a Netflix Party or Teleparty alternative? DuoPlay syncs Netflix, YouTube, Videoland, NPO Start and more, with HD video chat built in.',
    'Op zoek naar een Netflix Party- of Teleparty-alternatief? DuoPlay synct Netflix, YouTube, Videoland, NPO Start en meer, met videobellen in HD.'),
   ('DuoPlay is built for watching with one other person: you see each other on video right beside the film, it follows you to the next episode automatically, and it works on Dutch and Belgian services like Videoland, NPO Start, NLZIET and VTM GO as well as Netflix, Disney+ and YouTube.',
    'DuoPlay is gemaakt om met z\'n tweeën te kijken: jullie zien elkaar in beeld direct naast de film, het gaat vanzelf mee naar de volgende aflevering en het werkt met Nederlandse en Belgische diensten zoals Videoland, NPO Start, NLZIET en VTM GO, naast Netflix, Disney+ en YouTube.'),
   ('No account needed, free, and video and chat go straight between you two.', 'Geen account nodig, gratis, en beeld en chat gaan rechtstreeks tussen jullie twee.')),
  ('disney-plus-samen-kijken',
   ('Watch Disney+ together while apart', 'Disney+ samen kijken op afstand'),
   ('Host a Disney+ watch party for two: play, pause and skip in sync, with video chat beside the film. Free.',
    'Kijk Disney+ samen op afstand: afspelen, pauzeren en doorspoelen precies gelijk, met videobellen naast de film. Gratis.'),
   ('Marvel night, a Pixar classic or the next episode of your series: with DuoPlay you each open the same title on Disney+ and watch at exactly the same moment, while you see and hear each other.',
    'Een Marvel-avond, een Pixar-klassieker of de volgende aflevering van je serie: met DuoPlay opent ieder dezelfde titel op Disney+ en kijken jullie op precies hetzelfde moment, terwijl jullie elkaar zien en horen.'),
   ('Each of you needs your own Disney+ account.', 'Ieder heeft een eigen Disney+-account nodig.')),
  ('prime-video-watch-party',
   ('Prime Video watch party with video chat', 'Prime Video samen kijken met videobellen'),
   ('Watch Amazon Prime Video together in sync on two screens, with video chat built in. Free Chrome extension.',
    'Kijk Amazon Prime Video samen, precies gelijk op twee schermen, met videobellen erbij. Gratis Chrome-extensie.'),
   ('Prime Video films and series stay in sync on both screens with DuoPlay, and your video call sits next to the picture instead of in another window.',
    'Met DuoPlay blijven films en series op Prime Video gelijk op beide schermen, en staat jullie videogesprek naast het beeld in plaats van in een ander venster.'),
   ('Each of you needs your own Prime Video account.', 'Ieder heeft een eigen Prime Video-account nodig.')),
  ('youtube-samen-kijken',
   ('Watch YouTube together with video chat', 'YouTube samen kijken met videobellen'),
   ('Watch YouTube videos together in sync with a friend, with video chat beside the video. Free, no account.',
    'Kijk YouTube-video\'s samen en precies gelijk met een vriend, met videobellen naast de video. Gratis, zonder account.'),
   ('Music videos, a long documentary or a livestream replay: DuoPlay keeps YouTube in sync on both screens, follows along to the next video, and can skip ads for you.',
    'Muziekvideo\'s, een lange documentaire of een terugkijk-livestream: DuoPlay houdt YouTube gelijk op beide schermen, gaat mee naar de volgende video en kan advertenties voor je overslaan.'),
   ('YouTube works without a subscription. When one of you gets an ad, the other waits automatically.', 'YouTube werkt zonder abonnement. Krijgt een van jullie een advertentie, dan wacht de ander vanzelf.')),
  ('film-kijken-met-vrienden-op-afstand',
   ('Watch a film with friends far away', 'Film kijken met vrienden op afstand'),
   ('Movie night with friends who live far away: watch the same film in sync, with video chat beside the picture.',
    'Filmavond met vrienden die ver weg wonen: kijk dezelfde film precies gelijk, met videobellen naast het beeld.'),
   ('Moved to another city or abroad? DuoPlay turns a video call into a real movie night: you each pick the same film on your own streaming service, and it plays, pauses and skips at the same moment on both screens.',
    'Verhuisd naar een andere stad of naar het buitenland? DuoPlay maakt van een videogesprek een echte filmavond: ieder kiest dezelfde film op een eigen streamingdienst, en die speelt, pauzeert en spoelt op beide schermen tegelijk.'),
   ('Works with Netflix, Videoland, NPO Start, Disney+, Prime Video, YouTube and about 60 more.', 'Werkt met Netflix, Videoland, NPO Start, Disney+, Prime Video, YouTube en zo\'n 60 andere.')),
  ('skyshowtime-hbo-max-samen-kijken',
   ('Watch SkyShowtime and HBO Max together', 'SkyShowtime en HBO Max samen kijken'),
   ('Watch SkyShowtime and HBO Max series together while apart, in sync with video chat. Free Chrome extension.',
    'Kijk series op SkyShowtime en HBO Max samen op afstand, precies gelijk en met videobellen. Gratis Chrome-extensie.'),
   ('The big series on SkyShowtime and HBO Max are made for watching together. DuoPlay keeps both players in sync and goes along to the next episode automatically.',
    'De grote series op SkyShowtime en HBO Max zijn gemaakt om samen te kijken. DuoPlay houdt beide spelers gelijk en gaat vanzelf mee naar de volgende aflevering.'),
   ('Each of you needs your own subscription to the service.', 'Ieder heeft een eigen abonnement op de dienst nodig.')),
]
STEPS = [(("Install DuoPlay","Installeer DuoPlay"),("Add the free extension to Chrome (also works in Edge, Brave and Arc).","Voeg de gratis extensie toe aan Chrome (werkt ook in Edge, Brave en Arc).")),
         (("Open the same title","Open dezelfde titel"),("Both open the film or episode you want to watch, each on your own account.","Open allebei de film of aflevering die je wilt kijken, ieder op een eigen account.")),
         (("Share the room code","Deel de kamercode"),("Click the DuoPlay icon, create a room and send the code. Your friend enters it.","Klik op het DuoPlay-icoon, maak een kamer en stuur de code. De ander vult hem in.")),
         (("Press play","Druk op afspelen"),("Play, pause and skip now happen on both screens, with video chat beside the picture.","Afspelen, pauzeren en doorspoelen gebeurt nu op beide schermen, met videobellen naast het beeld."))]
(OUT / 'guides').mkdir(exist_ok=True)
for slug, h, desc, intro, note in GUIDES:
    steps = ''.join(f'<li><b>{both(*t)}</b> {both(*d)}</li>' for t, d in STEPS)
    others = ''.join(f'<li><a href="../{g[0]}/">{both(*g[1])}</a></li>' for g in GUIDES if g[0] != slug)
    body = f'''<main class="wrap"><div class="doc">
<h1>{both(*h)}</h1>
<p class="meta">{both(*desc)}</p>
<p>{both(*intro)}</p>
<h2>{both("How it works","Zo werkt het")}</h2>
<ol>{steps}</ol>
<p>{both(*note)}</p>
<div class="cta" style="justify-items:start"><a class="btn primary" href="{STORE}" rel="noopener">{CHROME}{both("Add to Chrome, it's free","Toevoegen aan Chrome, gratis")}</a></div>
<h2>{both("More guides","Meer uitleg")}</h2>
<ul>{others}</ul>
</div></main>'''
    (OUT / 'guides' / slug).mkdir(exist_ok=True)
    import json as _j
    howto = {"@context": "https://schema.org", "@type": "HowTo", "name": pick(h), "description": pick(desc), "inLanguage": LANG,
             "tool": [{"@type": "HowToTool", "name": "DuoPlay"}],
             "step": [{"@type": "HowToStep", "position": i + 1, "name": pick(t), "text": pick(d)} for i, (t, d) in enumerate(STEPS)]}
    gpage = head((f'{h[0]} | DuoPlay', f'{h[1]} | DuoPlay'), desc, '../../', f'guides/{slug}/') + header('../../') + body + footer('../../')
    gpage = gpage.replace('</head>', '<script type="application/ld+json">' + _j.dumps(howto, ensure_ascii=False) + '</script>\n</head>', 1)
    (OUT / 'guides' / slug / 'index.html').write_text(gpage)

# ------------------------------------------------------------------ invite link: getduoplay.com/j/#k7mpq3
EXT_ID = 'dcbmbckjdffkmjcbmlkfncogaeiaokho'
join_body = f"""<main class="wrap"><div class="doc" style="text-align:center">
<span class="pill"><i></i>{both("You're invited","Je bent uitgenodigd")}</span>
<h1 style="text-align:center;margin-top:18px">{both("Watch together on DuoPlay","Samen kijken met DuoPlay")}</h1>
<p class="meta" id="j-code-line">{both("Room code","Kamercode")} <b id="j-code" style="font:700 22px ui-monospace,Menlo,monospace;letter-spacing:.15em;color:var(--text)">······</b></p>
<div id="j-joining" hidden><p>{both("Joining… DuoPlay opens and takes you to the same film.","Je doet mee… DuoPlay opent en brengt je naar dezelfde film.")}</p></div>
<div id="j-install">
  <p>{both("Add DuoPlay to Chrome (free), then come back to this tab: you'll join automatically.","Voeg DuoPlay toe aan Chrome (gratis) en kom daarna terug naar dit tabblad: je doet dan vanzelf mee.")}</p>
  <div class="cta"><a class="btn primary" href="{STORE}" target="_blank" rel="noopener">{CHROME}{both("Add to Chrome, it's free","Toevoegen aan Chrome, gratis")}</a>
  <small>{both("Already have DuoPlay? Open it on the video and enter the code.","Heb je DuoPlay al? Open het bij de video en vul de code in.")}</small></div>
</div>
<p id="j-bad" hidden>{both("This invite link isn't complete. Ask your friend for the room code.","Deze uitnodigingslink is niet compleet. Vraag de ander om de kamercode.")}</p>
</div></main>
<script>
(function(){{
  var code=(location.hash||'').slice(1).toLowerCase(), q=new URLSearchParams(location.search);
  var ids=[q.get('ext')||'{EXT_ID}'];
  var $=function(i){{return document.getElementById(i)}};
  if(!/^[a-z0-9]{{6}}$/.test(code)){{$('j-code-line').hidden=true;$('j-install').hidden=true;$('j-bad').hidden=false;return;}}
  $('j-code').textContent=code;
  var ev=function(n){{try{{if(window.gtag)gtag('event',n,{{page_language:document.documentElement.lang}})}}catch(e){{}}}};ev('invite_open');
  var done=false;
  function tryJoin(){{
    if(done||!window.chrome||!chrome.runtime||!chrome.runtime.sendMessage)return;
    ids.forEach(function(id){{
      try{{chrome.runtime.sendMessage(id,{{type:'ping'}},function(r){{
        if(chrome.runtime.lastError||!r||!r.ok||done)return;
        done=true;$('j-install').hidden=true;$('j-joining').hidden=false;
        chrome.runtime.sendMessage(id,{{type:'join',code:code}},function(){{void chrome.runtime.lastError}});
        ev('invite_join');
      }});}}catch(e){{}}
    }});
  }}
  tryJoin();setInterval(tryJoin,2000);
  document.addEventListener('visibilitychange',tryJoin);
}})();
</script>"""
(OUT / 'j').mkdir(exist_ok=True)
(OUT / 'j' / 'index.html').write_text(head(('Join on DuoPlay', 'Doe mee met DuoPlay'), ('You are invited to watch together on DuoPlay.', 'Je bent uitgenodigd om samen te kijken met DuoPlay.'), '../', 'j/').replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"') + header('../') + join_body + footer('../'))

# guides on the homepage (internal links help search engines find and rank them)
teaser = ''.join(f'<li><a href="{LP}guides/{g[0]}/"><b>{pick(g[1])}</b><span>{pick(g[2])}</span></a></li>' for g in GUIDES)
_home = (OUT / 'index.html').read_text()
_home = _home.replace('<section class="closing">', f'''<section class="guides"><div class="wrap">
  <h2>{both("Guides","Uitleg")}</h2>
  <ul class="guide-list">{teaser}</ul>
</div></section>

<section class="closing">''', 1)
(OUT / 'index.html').write_text(_home)

# goodbye page, opened by the extension after uninstalling
bye = f'''<main class="wrap"><div class="doc">
<h1>{both("Sorry to see you go","Jammer dat je stopt")}</h1>
<p class="meta">{both("DuoPlay has been removed.","DuoPlay is verwijderd.")}</p>
<p>{both("Did something not work, or was something missing? A one-line email helps us make DuoPlay better.","Werkte er iets niet, of miste je iets? Een mailtje van één regel helpt ons DuoPlay beter te maken.")}</p>
<div class="mailrow"><a class="btn primary small" href="mailto:{MAIL}?subject=DuoPlay%20feedback">{MAIL}</a><button class="copybtn" type="button" data-copy="{MAIL}">{both("Copy","Kopiëren")}</button></div>
<p style="margin-top:28px"><a href="{STORE}" rel="noopener">{both("Changed your mind? Add DuoPlay again","Toch weer proberen? Voeg DuoPlay opnieuw toe")}</a></p>
</div></main>'''
(OUT / 'bye').mkdir(exist_ok=True)
(OUT / 'bye' / 'index.html').write_text(head(('DuoPlay', 'DuoPlay'), ('DuoPlay was removed.', 'DuoPlay is verwijderd.'), '../', 'bye/').replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"') + header('../') + bye + footer('../'))

if LANG == 'en': (SITE / 'robots.txt').write_text('User-agent: *\nAllow: /\nDisallow: /bye/\nDisallow: /j/\nSitemap: https://getduoplay.com/sitemap.xml\n')
if LANG == 'en':
    # last-changed date per page: only moves when the page's text really changed
    import json, hashlib, datetime
    lm_file = SITE / 'tools' / 'lastmod.json'
    lm = json.loads(lm_file.read_text()) if lm_file.exists() else {}
    today = datetime.date.today().isoformat()
    urls = []
    for l in ('', 'nl/'):
        for p in ['', 'support/', 'privacy/'] + [f'guides/{g[0]}/' for g in GUIDES]:
            f = SITE / l / p / 'index.html'
            if not f.exists():
                continue
            h = hashlib.sha1(re.sub(r'\?v=[0-9a-f]+', '', f.read_text()).encode()).hexdigest()
            key = l + p
            if lm.get(key, {}).get('hash') != h:
                lm[key] = {'hash': h, 'date': today}
            urls.append(f'  <url><loc>https://getduoplay.com/{key}</loc><lastmod>{lm[key]["date"]}</lastmod></url>\n')
    lm_file.write_text(json.dumps(lm, indent=1, sort_keys=True))
    (SITE / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(urls) + '</urlset>\n')

if LANG == 'en': (SITE / '404.html').write_text(head('DuoPlay', 'Page not found', '/') + header('/') +
    f'<main class="wrap"><div class="doc"><h1>{both("Page not found","Pagina niet gevonden")}</h1><p class="meta"><a href="/">{both("Back to DuoPlay","Terug naar DuoPlay")}</a></p></div></main>' + footer('/'))
print('built', [p.relative_to(SITE).as_posix() for p in SITE.rglob('*.html')])
