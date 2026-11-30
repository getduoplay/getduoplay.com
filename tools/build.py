#!/usr/bin/env python3
"""Builds getduoplay.com: index.html, support/index.html, privacy/index.html.
Shared header and footer live here; page texts are in EN and NL side by side (.l-en / .l-nl).
Run: python3 website/tools/build.py"""
import re
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
import hashlib
def _v(name):
    return hashlib.sha1((SITE / 'assets' / name).read_bytes()).hexdigest()[:8]
VCSS, VJS = _v('site.css'), _v('site.js')
WEBSTORE = SITE.parent / 'webstore'
STORE = 'https://chromewebstore.google.com/detail/dcbmbckjdffkmjcbmlkfncogaeiaokho'
MAIL = 'help@getduoplay.com'

def both(en, nl, tag='span'):
    return f'<{tag} class="l-en">{en}</{tag}><{tag} class="l-nl">{nl}</{tag}>'

CHROME = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5"/><path d="M12 8.5h8.5M8.97 13.75 4.7 6.35M15.03 13.75l-4.26 7.38"/></svg>'

def head(title, desc, prefix, path=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0f0e17">
<link rel="icon" type="image/png" sizes="32x32" href="{prefix}favicon-32.png">
<link rel="apple-touch-icon" href="{prefix}apple-touch-icon.png">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://getduoplay.com/img/og.jpg">
<meta property="og:url" content="https://getduoplay.com/{path}">
<link rel="canonical" href="https://getduoplay.com/{path}">
<meta name="twitter:card" content="summary_large_image">
<script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500}});
gtag('js',new Date());
(function(){{var c;try{{c=localStorage.getItem('consent')}}catch(e){{}}if(c==='granted')gtag('consent','update',{{analytics_storage:'granted'}});}})();
(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','GTM-W5Q7XL6B');
</script>
<link rel="preload" href="{prefix}assets/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{prefix}assets/site.css?v={VCSS}">
<script>(function(){{var l;try{{l=localStorage.getItem('lang')}}catch(e){{}}if(!l)l=(navigator.language||'').toLowerCase().indexOf('nl')===0?'nl':'en';document.documentElement.lang=l}})()</script>
</head>
<body>'''

def header(prefix, home=False):
    nav = (f'<a href="#how">{both("How it works","Hoe het werkt")}</a><a href="#services">{both("Services","Diensten")}</a>' if home
           else f'<a href="{prefix}">{both("Home","Home")}</a>')
    return f'''<header class="top"><div class="wrap">
  <a class="brand" href="{prefix}"><img src="{prefix}img/logo.svg" alt="" width="30" height="30">DuoPlay</a>
  <nav class="nav" aria-label="Main">{nav}<a href="{prefix}support/">{both("Support","Support")}</a></nav>
  <div class="lang" role="group" aria-label="Language"><button type="button" data-lang="en">EN</button><button type="button" data-lang="nl">NL</button></div>
  <a class="btn primary small" href="{STORE}" rel="noopener">{CHROME}{both("Add to Chrome","Toevoegen")}</a>
</div></header>'''

def footer(prefix):
    return f'''<footer><div class="wrap">
  <a href="{prefix}support/">{both("Support","Support")}</a>
  <a href="{prefix}privacy/">{both("Privacy","Privacy")}</a>
  <a href="{STORE}" rel="noopener">Chrome Web Store</a>
  <span>{MAIL}</span>
  <button type="button" class="linkbtn" data-consent-open>{both("Cookie settings","Cookie-instellingen")}</button>
  <span class="copy">© 2026 DuoPlay</span>
</div></footer>
<div class="consent" id="consent" hidden role="dialog" aria-label="Cookies">
  <p>{both("We use cookies for anonymous visitor statistics, only if you agree. The DuoPlay extension itself doesn't track you.","We gebruiken cookies voor anonieme bezoekersstatistieken, alleen als je dat goed vindt. De DuoPlay-extensie zelf volgt je niet.")} <a href="{prefix}privacy/#website">{both("More","Meer")}</a></p>
  <div class="consent-actions"><button type="button" class="copybtn" data-consent="denied">{both("Decline","Weigeren")}</button><button type="button" class="btn primary small" data-consent="granted">{both("Accept","Accepteren")}</button></div>
</div>
<script src="{prefix}assets/site.js?v={VJS}" defer></script>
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

home = head('DuoPlay', 'Watch Netflix, YouTube, Videoland and more together, perfectly in sync, with video chat. Free Chrome extension.', '') + header('', home=True) + f'''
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
    <li>{ICON['lock']}<b>{both("Private by design","Privé vanaf de basis")}</b><span>{both("Video and chat go straight between you two. The extension has no tracking and no ads.","Beeld en chat gaan rechtstreeks tussen jullie twee. De extensie volgt je niet en heeft geen advertenties.")} <a href="privacy/">{both("Privacy","Privacy")}</a></span></li>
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
(SITE / 'index.html').write_text(home)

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
    html = html.replace('https://claude.ai/artifact/JxMTEnicp8D8keRpMhPpGu', '/support/').replace('https://claude.ai/artifact/PV2ndcxfQdWend8GkmZHWQ', '/privacy/')
    html = re.sub(r'(/support/|/privacy/)#(en|nl)', r'\1', html)
    html = html.replace(' target="_blank" rel="noopener"', '')
    # copy button from site.js
    html = re.sub(r'<button class="copy" type="button" id="copy-(en|nl)" data-done="[^"]*">([^<]*)</button>',
                  rf'<button class="copybtn" type="button" data-copy="{MAIL}">\2</button>', html)
    html = html.replace('<a class="mail" href="mailto:help@getduoplay.com?subject=DuoPlay">help@getduoplay.com</a>',
                        '<a class="btn primary small" href="mailto:help@getduoplay.com?subject=DuoPlay">help@getduoplay.com</a>')
    html = html.replace('about 70 more', 'about 60 more').replace('zo’n 70 andere', 'zo’n 60 andere')
    return html

for name, title, desc in (('support', 'DuoPlay Support', 'Help with DuoPlay: answers to common questions and how to contact us.'),
                          ('privacy', 'DuoPlay Privacy', 'How DuoPlay handles your data: no accounts, no tracking, peer-to-peer.')):
    a = articles(f'{name}.html')
    body = f'<main class="wrap"><div class="doc"><div class="l-en">{restyle(a["en"])}</div><div class="l-nl">{restyle(a["nl"])}</div></div></main>'
    (SITE / name).mkdir(exist_ok=True)
    (SITE / name / 'index.html').write_text(head(title, desc, '../', f'{name}/') + header('../') + body + footer('../'))

# goodbye page, opened by the extension after uninstalling
bye = f'''<main class="wrap"><div class="doc">
<h1>{both("Sorry to see you go","Jammer dat je stopt")}</h1>
<p class="meta">{both("DuoPlay has been removed.","DuoPlay is verwijderd.")}</p>
<p>{both("Did something not work, or was something missing? A one-line email helps us make DuoPlay better.","Werkte er iets niet, of miste je iets? Een mailtje van één regel helpt ons DuoPlay beter te maken.")}</p>
<div class="mailrow"><a class="btn primary small" href="mailto:{MAIL}?subject=DuoPlay%20feedback">{MAIL}</a><button class="copybtn" type="button" data-copy="{MAIL}">{both("Copy","Kopiëren")}</button></div>
<p style="margin-top:28px"><a href="{STORE}" rel="noopener">{both("Changed your mind? Add DuoPlay again","Toch weer proberen? Voeg DuoPlay opnieuw toe")}</a></p>
</div></main>'''
(SITE / 'bye').mkdir(exist_ok=True)
(SITE / 'bye' / 'index.html').write_text(head('DuoPlay', 'DuoPlay was removed.', '../', 'bye/').replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"') + header('../') + bye + footer('../'))

(SITE / 'robots.txt').write_text('User-agent: *\nAllow: /\nDisallow: /bye/\nSitemap: https://getduoplay.com/sitemap.xml\n')
(SITE / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
  + ''.join(f'  <url><loc>https://getduoplay.com/{p}</loc></url>\n' for p in ('', 'support/', 'privacy/')) + '</urlset>\n')

(SITE / '404.html').write_text(head('DuoPlay', 'Page not found', '/') + header('/') +
    f'<main class="wrap"><div class="doc"><h1>{both("Page not found","Pagina niet gevonden")}</h1><p class="meta"><a href="/">{both("Back to DuoPlay","Terug naar DuoPlay")}</a></p></div></main>' + footer('/'))
print('built', [p.relative_to(SITE).as_posix() for p in SITE.rglob('*.html')])
