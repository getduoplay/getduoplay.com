#!/usr/bin/env python3
"""Builds getduoplay.com: index.html, support/index.html, privacy/index.html.
Shared header and footer live here; page texts are in EN and NL side by side (.l-en / .l-nl).
Run: python3 website/tools/build.py"""
import os, re, subprocess, sys
from pathlib import Path
from guides_more import PAGES, UI, NOTE

# Built twice: English at /, Dutch at /nl/ (each page in one language, so search engines see real pages)
LANG = os.environ.get('DP_LANG')
if not LANG:
    for l in ('nl', 'en'):  # Dutch first, so the English run's sitemap sees the latest Dutch pages
        subprocess.run([sys.executable, __file__], env={**os.environ, 'DP_LANG': l}, check=True)
    sys.exit(0)
LP = '/' if LANG == 'en' else '/nl/'   # root of this language
ALTS = {}                              # {lang: path} of the page being built: only versions that exist (set by head)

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
# Other stores: fill in the listing URL once it is live; None = no link shown.
FIREFOX = 'https://addons.mozilla.org/firefox/addon/duoplay/'
EDGE = 'https://microsoftedge.microsoft.com/addons/detail/hljbaajdclepmomfmdfbjgbjgbpgdclf'
# Support contact form (own server, server-tools/contact.py). Empty = show the mail address instead.
CONTACT_URL = os.environ.get('DP_CONTACT') or 'https://contact.willemcloud.nl/'
# Feature section (1.5 features): build with DP_FEATURES=1 to preview; switch on once 1.5.0 is live.
FEATURES = os.environ.get('DP_FEATURES', '1') == '1'   # DP_FEATURES=0 to hide

def store_links(sep=' · '):
    out = [f'<a href="{u}" rel="noopener">{n}</a>' for n, u in (('Firefox', FIREFOX), ('Edge', EDGE)) if u]
    return sep.join(out)
# Google Analytics 4 for the website (measurement ID of the getduoplay.com web stream). None = no tracking, no cookie bar.
GA_ID = 'GTM-MPTQX4SJ'   # Google tag of the getduoplay.com property (own account)

def both(en, nl, tag='span'):
    if LANG in UI:                     # extra guide-only languages: translated chrome, English as fallback
        return UI[LANG].get(en, en)
    return en if LANG == 'en' else nl

def pick(x):
    return x if isinstance(x, str) else (x[0] if LANG == 'en' else x[1])

CHROME = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5"/><path d="M12 8.5h8.5M8.97 13.75 4.7 6.35M15.03 13.75l-4.26 7.38"/></svg>'
# Chooser buttons carry an icon per browser (same line style as CHROME); site.js shows the chosen one
_HIDE = ' style="display:none"'
BICONS = CHROME.replace('<svg ', '<svg data-i="chrome" ', 1) + ''.join(
    f'<svg data-i="{k}" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"{_HIDE}>{d}</svg>' for k, d in (
        ('edge', '<path d="M20.978 11.372a9 9 0 1 0 -1.593 5.773"/><path d="M20.978 11.372c.21 2.993 -5.034 2.413 -6.913 1.486c1.392 -1.6 .402 -4.038 -2.274 -3.851c-1.745 .122 -2.927 1.157 -2.784 3.202c.28 3.99 4.444 6.205 10.36 4.79"/><path d="M3.022 12.628c-.283 -4.043 8.717 -7.228 11.248 -2.688"/><path d="M12.628 20.978c-2.993 .21 -5.162 -4.725 -3.567 -9.748"/>'),  # Tabler Icons brand-edge (MIT)
        ('firefox', '<path d="M4.028 7.82a9 9 0 1 0 12.823 -3.4c-1.636 -1.02 -3.064 -1.02 -4.851 -1.02h-1.647"/><path d="M4.914 9.485c-1.756 -1.569 -.805 -5.38 .109 -6.17c.086 .896 .585 1.208 1.111 1.685c.88 -.275 1.313 -.282 1.867 0c.82 -.91 1.694 -2.354 2.628 -2.093c-1.082 1.741 -.07 3.733 1.371 4.173c-.17 .975 -1.484 1.913 -2.76 2.686c-1.296 .938 -.722 1.85 0 2.234c.949 .506 3.611 -1 4.545 .354c-1.698 .102 -1.536 3.107 -3.983 2.727c2.523 .957 4.345 .462 5.458 -.34c1.965 -1.52 2.879 -3.542 2.879 -5.557c-.014 -1.398 .194 -2.695 -1.26 -4.75"/>'),  # Tabler Icons brand-firefox (MIT)
        ('opera', '<ellipse cx="12" cy="12" rx="8.5" ry="9"/><ellipse cx="12" cy="12" rx="3.6" ry="6.8"/>')))

def analytics():
    # Consent Mode: nothing is stored until the visitor clicks Accept in the cookie bar
    if not GA_ID:
        return ''
    return (f'<script async src="https://www.googletagmanager.com/gtm.js?id={GA_ID}"></script>\n'
            "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
            # Europe (EU/EEA, UK, Switzerland): nothing until "Accept". Elsewhere statistics are on by default;
            # ads stay off everywhere. The cookie bar still lets every visitor decline (a stored choice always wins).
            "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'});"
            "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',"
            "region:['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE','IS','LI','NO','GB','CH']});"
            "try{var c=localStorage.getItem('consent');if(c==='granted'||c==='denied')gtag('consent','update',{analytics_storage:c})}catch(e){}"
            "gtag('js',new Date());</script>\n")

def cookiebar():
    if not GA_ID:
        return ''
    return f'''<div class="consent" id="consent" hidden role="dialog" aria-label="Cookies">
  <p>{UI[LANG]["cookie"] if LANG in UI else both("We use cookies for anonymous visitor statistics (in Europe only if you agree; elsewhere you can decline). The DuoPlay extension itself doesn't track you.","We gebruiken cookies voor anonieme bezoekersstatistieken (in Europa alleen als je dat goed vindt, elders kun je weigeren). De DuoPlay-extensie zelf volgt je niet.")} <a href="{LP}privacy/#website">{both("More","Meer")}</a></p>
  <div class="consent-actions"><button type="button" class="copybtn" data-consent="denied">{both("Decline","Weigeren")}</button><button type="button" class="btn primary small" data-consent="granted">{both("Accept","Accepteren")}</button></div>
</div>
'''

def head(title, desc, prefix, path='', alts=None):
    global ALTS
    ALTS = alts or {'en': path, 'nl': 'nl/' + path}
    title, desc = pick(title), pick(desc)
    here = 'https://getduoplay.com/' + ALTS[LANG].lstrip('/')
    hreflang = ''.join(f'<link rel="alternate" hreflang="{l}" href="https://getduoplay.com/{u}">\n'
                       for l, u in list(ALTS.items()) + [('x-default', ALTS['en'])])
    redirect = ("<script>(function(){try{if(!localStorage.getItem('lang')&&(navigator.language||'').toLowerCase().indexOf('nl')===0)"
                "location.replace('/nl'+location.pathname+location.search+location.hash)}catch(e){}})()</script>") if LANG == 'en' and 'nl' in ALTS else ''
    return f'''<!doctype html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0f0e17">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="/apple-touch-icon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://getduoplay.com/img/og.jpg">
<meta property="og:url" content="{here}">
<link rel="canonical" href="{here}">
{hreflang}<meta name="twitter:card" content="summary_large_image">
{analytics()}<link rel="preload" href="/assets/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={VCSS}">
{redirect}
</head>
<body>'''

def hdr_btn(follow):
    # On pages with a browser chooser this button follows the chosen browser (Chrome by default); elsewhere it is the plain Chrome button.
    attrs = f' data-add="{both("Add to {b}","Toevoegen")}" data-soon="{both("Soon","Binnenkort")}"' if follow else ''
    return f'<a class="btn primary small{" hdr-cta" if follow else ""}" href="{STORE}" rel="noopener"{attrs}>{BICONS if follow else CHROME}<span>{both("Add to Chrome","Toevoegen")}</span></a>'

def lang_switch():
    if len(ALTS) < 2:
        return ''
    links = ''.join(f'<a href="/{u.lstrip("/")}" data-lang="{l}"' + (' aria-current="true"' if l == LANG else '') + f'>{l.upper()}</a>' for l, u in ALTS.items())
    return f'<div class="lang" role="group" aria-label="Language">{links}</div>'

def header(prefix, home=False, chooser=False):
    nav = (f'<a href="#how">{both("How it works","Hoe het werkt")}</a><a href="#services">{both("Services","Diensten")}</a>' if home
           else f'<a href="{LP}">{both("Home","Home")}</a>')
    return f'''<header class="top"><div class="wrap">
  <a class="brand" href="{LP}"><img src="/img/logo.svg" alt="" width="30" height="30">DuoPlay</a>
  <nav class="nav" aria-label="Main">{nav}<a href="{LP}support/">{both("Support","Support")}</a></nav>
  {lang_switch()}
  {hdr_btn(home or chooser)}
</div></header>'''

def footer(prefix):
    return f'''<footer><div class="wrap">
  <a href="{LP}support/">{both("Support","Support")}</a>
  <a href="{LP}privacy/">{both("Privacy","Privacy")}</a>
  <a href="{LP}guides/watch-netflix-together-long-distance/">{both("Guides","Uitleg")}</a>
  <a href="{STORE}" rel="noopener">Chrome Web Store</a>
  {store_links(chr(10) + '  ')}
  <a href="{LP}support/#contact">Contact</a>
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


# ---- hero: the illustration gets a light animation layer (SVG + CSS, no video): twinkling stars, drifting clouds, a clock
# that ticks on both screens, and a sync badge. Coordinates are in the 800x305 space of img/hero.webp.
import random as _rnd
def hero_layer():
    r = _rnd.Random(7)
    defs = ('<defs><radialGradient id="hg-moon"><stop offset="0" stop-color="#fff6d8" stop-opacity=".55"/><stop offset="1" stop-color="#fff6d8" stop-opacity="0"/></radialGradient>'
            '<radialGradient id="hg-cloud"><stop offset="0" stop-color="#b9a6ff" stop-opacity=".30"/><stop offset="1" stop-color="#b9a6ff" stop-opacity="0"/></radialGradient>'
            '<linearGradient id="hg-star"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient></defs>')
    out = [defs]
    # (offset, tile box, streak start, who talks first)
    for k, (ox, tile, streak, talk) in enumerate(((0, (280, 58, 364, 122), (104, 82), 0), (345, (435, 58, 520, 122), (566, 84), 0))):
        x0, x1 = 86 + ox, 368 + ox
        tx0, ty0, tx1, ty1 = tile
        clip = f'hc{k}'
        out.append(f'<clipPath id="{clip}"><path clip-rule="evenodd" d="M{x0} 77H{x1}V134H{x0}ZM{tx0} {ty0}H{tx1}V{ty1}H{tx0}Z"/></clipPath>')
        g = [f'<g clip-path="url(#{clip})">']
        g.append(f'<circle class="h-moon" cx="{181 + ox}" cy="108" r="30" fill="url(#hg-moon)"/>')
        n = 0
        while n < 16:
            x, y = r.uniform(x0 + 4, x1 - 4), r.uniform(80, 126)
            if tx0 - 4 < x < tx1 + 4 and ty0 - 4 < y < ty1 + 4: continue
            g.append(f'<circle class="h-star" cx="{x:.1f}" cy="{y:.1f}" r="{r.uniform(.5, 1):.2f}" fill="#fff" style="animation-delay:-{r.uniform(0, 5):.1f}s"/>')
            n += 1
        g.append(f'<ellipse class="h-cloud" cx="{x0}" cy="96" rx="46" ry="7" fill="url(#hg-cloud)"/>')
        g.append(f'<ellipse class="h-cloud h-cloud2" cx="{x0}" cy="114" rx="38" ry="6" fill="url(#hg-cloud)"/>')
        g.append(f'<path class="h-streak" d="M{streak[0]} {streak[1]}l30 14" stroke="url(#hg-star)" stroke-width="1.2" stroke-linecap="round" fill="none"/>')
        g.append('</g>')
        out.append(''.join(g))
        # progress bar + time (cover the still image with live versions)
        bx = 92 + ox
        out.append(f'<rect x="{90 + ox}" y="219" width="276" height="10" fill="#000"/>'
                   f'<rect x="{bx}" y="223" width="270" height="2" rx="1" fill="#4e4e4e"/>'
                   f'<rect class="live-fill" data-x="{bx}" x="{bx}" y="223" width="124" height="2" rx="1" fill="#fff"/>'
                   f'<circle class="live-knob" cx="{bx + 124}" cy="224" r="3" fill="#fff"/>'
                   f'<rect x="{101 + ox}" y="226.5" width="38" height="9" fill="#000"/>'
                   f'<text class="live-time" data-fmt="full" x="{103 + ox}" y="232.6" font-size="6.3" fill="#e8e8f0" font-family="Inter,system-ui,sans-serif">24:13 / 52:40</text>')
        # who is talking: small level bars on the video-chat tile, taking turns
        bars = ''.join(f'<rect class="h-bar" x="{tx0 + 6 + i * 3.4:.1f}" y="{ty1 - 8}" width="2.2" height="6" rx="1" fill="#4ade80" style="animation-delay:{i * .18:.2f}s"/>' for i in range(3))
        out.append(f'<g class="h-talk h-talk{k}"><rect x="{tx0 + 3}" y="{ty1 - 11}" width="16" height="11" rx="3" fill="#000" opacity=".5"/>{bars}</g>')
    # sync badge in the middle (covers the still pill)
    out.append('<rect x="358" y="13" width="85" height="20" rx="10" fill="#6b5be9"/>'
               '<g class="h-spin"><path d="M366.4 21.4a4.2 4.2 0 0 1 7.2-1M373.6 24.6a4.2 4.2 0 0 1-7.2 1" stroke="#fff" stroke-width="1.2" fill="none" stroke-linecap="round"/></g>'
               '<text class="live-time" data-fmt="badge" x="379" y="26" font-size="7.4" font-weight="700" fill="#fff" font-family="Inter,system-ui,sans-serif">In sync · 24:13</text>')
    # data hopping between the two laptops
    out.append('<g class="dots"><circle r="2.2" fill="#a99fff"><animateMotion dur="2.6s" repeatCount="indefinite" path="M245 54Q300 24 358 30"/></circle>'
               '<circle r="2.2" fill="#a99fff"><animateMotion dur="2.6s" begin="1.3s" repeatCount="indefinite" path="M443 30Q500 24 553 54"/></circle></g>')
    return '<svg class="live" viewBox="0 0 800 305" preserveAspectRatio="none" aria-hidden="true" focusable="false">' + ''.join(out) + '</svg>'
HERO_LAYER = hero_layer()

FICON = {
  'cam': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="6" width="14" height="12" rx="2"/><path d="m16 10 6-3v10l-6-3"/><circle class="a-rec" cx="6.5" cy="10.5" r="1.4"/></svg>',
  'wait': '<svg viewBox="0 0 24 24" aria-hidden="true"><path class="trk" d="M3 8h18M3 16h18"/><path class="a-fill a-one" pathLength="18" d="M3 8h18"/><path class="a-fill a-two" pathLength="18" d="M3 16h18"/></svg>',
  'send': '<svg viewBox="0 0 24 24" aria-hidden="true"><g class="a-send"><path d="M22 2 11 13"/><path d="M22 2 15 22l-4-9-9-4z"/></g></svg>',
  'duck': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 5 6 9H2v6h4l5 4z"/><path class="a-w1" d="M15.5 8.5a5 5 0 0 1 0 7"/><path class="a-w2" d="M19 5a10 10 0 0 1 0 14"/></svg>',
  'lock': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="11" width="16" height="10" rx="2"/><path class="a-shackle" d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>',
  'free': '<svg viewBox="0 0 24 24" aria-hidden="true"><g class="a-gift"><path d="M20 12v8H4v-8M2 7h20v5H2zM12 22V7M12 7H7.5a2.5 2.5 0 1 1 0-5C11 2 12 7 12 7zM12 7h4.5a2.5 2.5 0 1 0 0-5C13 2 12 7 12 7z"/></g></svg>',
}
FEATS = [
  ('cam', ("Video chat beside the picture", "Videobellen naast het beeld"),
   ("See and hear each other in a sidebar next to the film, not on top of it.", "Je ziet en hoort elkaar in een zijbalk naast de film, niet eroverheen.")),
  ('wait', ("Waits for each other", "Wacht op elkaar"),
   ("A stalling video, a dropped connection or an ad? DuoPlay waits, then you carry on together.", "Hapert de video, valt de verbinding weg of komt er reclame? DuoPlay wacht, en daarna kijken jullie samen verder.")),
  ('send', ("Invite in one click", "Uitnodigen met één klik"),
   ("Copy the invite link or send it straight to WhatsApp.", "Kopieer de uitnodigingslink of stuur hem meteen via WhatsApp.")),
  ('duck', ("Film quieter while you talk", "Film zachter als je praat"),
   ("Optional: the film dips while your friend talks, so you hear each other.", "Optioneel: de film gaat zachter terwijl je partner praat, zodat je elkaar verstaat.")),
  ('lock', ("Private by design", "Privé vanaf de basis"),
   ("Video and chat go straight between you two. No tracking, no ads.", "Beeld en chat gaan rechtstreeks tussen jullie twee. Geen tracking, geen advertenties.")),
  ('free', ("Free, no account", "Gratis, geen account"),
   ("Install, send a link and watch. You only need your own streaming subscription.", "Installeren, link sturen en kijken. Je hebt alleen je eigen streamingabonnement nodig.")),
]
features_html = '' if not FEATURES else f'''<section class="feats" id="features"><div class="wrap">
  <h2>{both("Made for watching with two","Gemaakt om met z'n tweeën te kijken")}</h2>
  <ul class="features">{''.join(f'<li>{FICON[i]}<div><b>{pick(t)}</b><span>{pick(d)}</span></div></li>' for i, t, d in FEATS)}</ul>
  <p class="fine"><a href="{LP}privacy/">{both("How DuoPlay handles privacy","Zo gaat DuoPlay om met privacy")}</a></p>
</div></section>
'''

FAQ = [
  (("Is DuoPlay really free?", "Is DuoPlay echt gratis?"),
   ("Yes. DuoPlay has no subscription, no ads and no account. You only need your own streaming subscription for paid services.",
    "Ja. DuoPlay heeft geen abonnement, geen advertenties en geen account. Je hebt alleen je eigen streamingabonnement nodig voor betaalde diensten.")),
  (("Does my friend need DuoPlay too?", "Moet mijn partner DuoPlay ook hebben?"),
   ("Yes. You both install the free extension and each of you watches on your own account. Your friend joins by clicking your invite link.",
    "Ja. Jullie installeren allebei de gratis extensie en ieder kijkt op een eigen account. Je partner doet mee door op jouw uitnodigingslink te klikken.")),
  (("Does DuoPlay stream the film to my friend?", "Stuurt DuoPlay de film door naar mijn partner?"),
   ("No. Each of you plays the film in your own browser. DuoPlay only keeps play, pause and skip in sync, so the picture stays sharp on both screens.",
    "Nee. Ieder speelt de film af in de eigen browser. DuoPlay houdt alleen afspelen, pauzeren en doorspoelen gelijk, dus het beeld blijft op beide schermen scherp.")),
  (("Which browsers does it work in?", "In welke browsers werkt het?"),
   ("Chrome, Edge, Brave and Arc, on a computer. It does not work on phones or TVs.",
    "Chrome, Edge, Brave en Arc, op een computer. Op telefoons en tv's werkt het niet.")),
  (("How many people can watch together?", "Met hoeveel mensen kun je samen kijken?"),
   ("Two. DuoPlay is made for watching with one other person: a partner, a friend or family far away.",
    "Met z'n tweeën. DuoPlay is gemaakt om samen met één ander te kijken: je partner, een vriend of familie ver weg.")),
  (("Is the video chat private?", "Is het videobellen privé?"),
   ("Yes. Video, sound, chat and sync go directly between your two computers, encrypted. Our server only helps you find each other. The extension has no tracking.",
    "Ja. Beeld, geluid, chat en sync gaan versleuteld rechtstreeks tussen jullie twee computers. Onze server helpt alleen om elkaar te vinden. De extensie volgt je niet.")),
  (("Do we need to be on the same network?", "Moeten we op hetzelfde netwerk zitten?"),
   ("No. DuoPlay works across cities and countries. If a direct connection isn't possible, an encrypted relay keeps you connected.",
    "Nee. DuoPlay werkt tussen steden en landen. Lukt een directe verbinding niet, dan houdt een versleutelde tussenstap jullie verbonden.")),
]
faq_html = '\n  '.join(f'<details><summary>{pick(q)}</summary><p>{pick(a)}</p></details>' for q, a in FAQ)

trust_html = f'''<section class="trust"><div class="wrap">
  <h2>{both("Simple, private and free","Simpel, privé en gratis")}</h2>
  <ul class="points">
    <li>{ICON['user']}<b>{both("No account needed","Geen account nodig")}</b><span>{both("Install, send a link and start watching.","Installeren, link sturen en kijken.")}</span></li>
    <li>{ICON['lock']}<b>{both("Private by design","Privé vanaf de basis")}</b><span>{both("Video and chat go straight between you two. The extension has no tracking and no ads.","Beeld en chat gaan rechtstreeks tussen jullie twee. De extensie volgt je niet en heeft geen advertenties.")} <a href="{LP}privacy/">{both("Privacy","Privacy")}</a></span></li>
    <li>{ICON['free']}<b>{both("Free","Gratis")}</b><span>{both("DuoPlay itself costs nothing. You only need your own streaming subscription.","DuoPlay zelf kost niets. Je hebt alleen je eigen streamingabonnement nodig.")}</span></li>
  </ul>
</div></section>'''

BROWSERS = [('chrome', 'Chrome', STORE), ('edge', 'Edge', EDGE), ('firefox', 'Firefox', FIREFOX), ('opera', 'Opera', STORE)]
# shortcut: Opera installs from the Chrome Web Store (Opera shows 'Allow extensions from other stores'); use its own listing once Opera approves DuoPlay
# Chips choose the browser; a browser without a listing URL yet shows "coming soon" instead of a link.
browser_chips = ''.join(f'<button type="button" class="chip" data-b="{k}" data-name="{n}" data-url="{u or ""}" aria-pressed="false">{n}</button>' for k, n, u in BROWSERS)

def chooser(anchor=''):
    return f'''<div class="cta chooser"{(' id="' + anchor + '"') if anchor else ''} data-add="{both("Add to {b}, it's free","Toevoegen aan {b}, gratis")}" data-soon="{both("{b}: coming soon","{b}: binnenkort")}">
    <div class="browsers" role="group" aria-label="{both("Choose your browser","Kies je browser")}">{browser_chips}</div>
    <a class="btn primary cta-main" href="{STORE}" rel="noopener">{BICONS}<span>{both("Add to Chrome, it's free","Toevoegen aan Chrome, gratis")}</span></a>
    <small>{both("Brave and Arc: install from the Chrome Web Store","Brave en Arc: installeer via de Chrome Web Store")}</small>
  </div>'''

home = head(('DuoPlay: Watch Party with Video Chat', 'DuoPlay – Samen kijken op afstand met videobellen'), ('Watch Netflix, Disney+, YouTube, Videoland and more together, perfectly in sync, with video chat. Free Chrome extension, no account.', 'Kijk samen Netflix, Videoland, NPO Start, Disney+ en meer, precies gelijk en met videobellen. Gratis Chrome-extensie, geen account.'), '') + header('', home=True) + f'''
<main>
<section class="hero"><div class="wrap">
  <span class="pill"><i></i>{both("Free Chrome extension","Gratis Chrome-extensie")}</span>
  <h1>{both("Two screens. <em>One experience.</em>","Twee schermen. <em>Eén beleving.</em>")}</h1>
  <p class="lead">{both("Watch films and series together, perfectly in sync, with video chat right beside the picture. Wherever you both are.",
                        "Kijk samen films en series, precies gelijk, met videobellen direct naast het beeld. Waar jullie ook zijn.")}</p>
  {chooser('get')}
  <div class="shot"><div class="stage">
    <img src="/img/hero.webp" srcset="/img/hero-800.webp 800w, /img/hero.webp 1600w" sizes="(max-width: 1100px) 100vw, 1080px"
      width="1600" height="610" fetchpriority="high"
      alt="Two laptops playing the same episode at the same moment, each with the other person on video"
      data-alt-nl="Twee laptops die dezelfde aflevering op hetzelfde moment afspelen, elk met de ander in beeld">
    {HERO_LAYER}
  </div></div>
</div></section>

<section class="services" id="services"><div class="wrap">
  <p class="eyebrow">{both("Works with the services you already use","Werkt met de diensten die je al gebruikt")}</p>
  <ul class="names">{names}</ul>
  <p class="fine">{both("Each of you watches on your own account. DuoPlay isn't affiliated with these services.",
                        "Ieder kijkt op een eigen account. DuoPlay is niet verbonden aan deze diensten.")}</p>
</div></section>

<section class="band" id="how"><div class="wrap">
  <h2>{both("Watching together takes a minute","Samen kijken regel je in een minuut")}</h2>
  <p class="sub">{both("No accounts, nothing to set up. Just one link.","Geen accounts, niets in te stellen. Alleen één link.")}</p>
  <ol class="steps">
    <li><h3>{both("Open DuoPlay","Open DuoPlay")}</h3><p>{both("Click the DuoPlay icon on the film or episode you want to watch.","Klik op het DuoPlay-icoon bij de film of aflevering die je wilt kijken.")}</p></li>
    <li><h3>{both("Send the invite link","Stuur de uitnodigingslink")}</h3><p>{both("Copy the link and send it to your friend. They click it, join your room, and you see each other.","Kopieer de link en stuur hem naar je partner. Die klikt erop, komt in jullie kamer en jullie zien elkaar.")}</p></li>
    <li><h3>{both("Watch in sync","Kijk tegelijk")}</h3><p>{both("Play, pause or skip and it happens on both screens. DuoPlay even brings your friend to the right episode.","Afspelen, pauzeren of doorspoelen gebeurt op beide schermen. DuoPlay brengt de ander zelfs naar de juiste aflevering.")}</p></li>
  </ol>
  <div class="syncdemo" aria-hidden="true">
    <div class="sd-row"><span class="sd-who">{both("You","Jij")}</span><span class="sd-bar"><i></i></span></div>
    <div class="sd-row"><span class="sd-who">{both("Your friend","Je partner")}</span><span class="sd-bar"><i></i></span></div>
    <span class="sd-badge"><b class="sd-ok">{both("In sync","Gelijk")}</b><b class="sd-wait">{both("Waiting for your friend…","Even wachten op je partner…")}</b></span>
  </div>
</div></section>

{features_html or trust_html}

<section class="closing"><div class="wrap"><div class="card">
  <h2>{both("Ready for movie night?","Klaar voor filmavond?")}</h2>
  <p class="sub">{both("Add DuoPlay to Chrome and send your first invite in a minute.","Voeg DuoPlay toe aan Chrome en stuur binnen een minuut je eerste uitnodiging.")}</p>
  {chooser()}
</div></div></section>

<section class="faq" id="faq"><div class="wrap">
  <h2>{both("Questions before you start","Vragen vooraf")}</h2>
  {faq_html}
  <p class="sub">{both("Something not working?","Werkt er iets niet?")} <a href="{LP}support/">{both("See Support","Kijk bij Support")}</a></p>
</div></section>


</main>
''' + footer('')
import json as _json
_site_ld = {"@context": "https://schema.org", "@type": "WebSite", "name": "DuoPlay", "url": "https://getduoplay.com/"}  # sitenaam in Google
_ld = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "DuoPlay",
       "applicationCategory": "EntertainmentApplication", "operatingSystem": "Chrome, Edge, Brave, Arc",
       "description": pick(("Watch Netflix, Disney+, YouTube, Videoland and more together, perfectly in sync, with video chat.",
                            "Kijk samen Netflix, Videoland, NPO Start, Disney+ en meer, precies gelijk en met videobellen.")),
       "url": "https://getduoplay.com" + LP, "downloadUrl": STORE, "inLanguage": LANG,
       "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
       "publisher": {"@type": "Organization", "name": "DuoPlay", "url": "https://getduoplay.com/"}}
_faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": LANG,
           "mainEntity": [{"@type": "Question", "name": pick(q), "acceptedAnswer": {"@type": "Answer", "text": pick(a)}} for q, a in FAQ]}
home = home.replace('</head>', ''.join('<script type="application/ld+json">' + _json.dumps(x, ensure_ascii=False) + '</script>\n' for x in (_site_ld, _ld, _faq_ld)) + '</head>', 1)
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
    # the address only shows when the form fails; elsewhere we link to the form
    for word, label in (('Questions', 'use the contact form'), ('Vragen', 'gebruik het contactformulier')):
        html = html.replace(f'{word}: <b>{MAIL}</b>', f'{word}: <a href="{LP}support/#contact">{label}</a>')
    html = html.replace('about 70 more', 'about 60 more').replace('zo’n 70 andere', 'zo’n 60 andere')
    return html

FORM_CSS = '''<style>
.cform{display:grid;gap:16px;margin-top:18px;scroll-margin-top:90px}
.cform label{display:grid;gap:6px;font-weight:600;font-size:14px;color:var(--text)}
.cform input,.cform select,.cform textarea{font:400 16px/1.4 var(--font);color:var(--text);color-scheme:dark;background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:11px 12px;width:100%;min-width:0;box-sizing:border-box}
.cform textarea{resize:vertical}
.cform :focus-visible{outline:2px solid var(--brand);outline-offset:1px}
.cform ::file-selector-button{font:600 13px var(--font);color:var(--text);background:var(--bg);border:1px solid var(--border);border-radius:8px;padding:6px 10px;margin-right:10px;cursor:pointer}
.cform .btn{justify-self:start;border:0;cursor:pointer}
.cform .btn:disabled{opacity:.6;cursor:wait}
.cform .hp{position:absolute;left:-9999px}
.cform:not(:has([name=problem] [value=other]:checked)) .other,.cform:not(:has([name=site] [value=other]:checked)) .other-site{display:none}
.cform [role=status]{margin:0}
.cform [data-state=ok]{color:var(--success)}
</style>'''
FORM_JS = '''<script>(()=>{
const f=document.querySelector('.cform'),s=f.querySelector('[role=status]'),b=f.querySelector('button');
const show=k=>{s.textContent=f.dataset[k];s.dataset.state=k};
f.addEventListener('submit',async e=>{
  e.preventDefault();
  const file=f.elements.file.files[0];
  if(file&&file.size>10*1024*1024)return show('big');
  b.disabled=true;show('busy');
  try{
    const r=await fetch(f.action,{method:'POST',body:new FormData(f)});
    if(!r.ok)throw 0;
    f.reset();show('ok');
  }catch{show('fail')}
  b.disabled=false;
});
})()</script>'''

def contact_form():
    problems = (("The button or DuoPlay window doesn’t appear", "De knop of het DuoPlay-venster verschijnt niet"),
                ("We can’t connect", "Verbinden lukt niet"),
                ("The video doesn’t stay in sync", "De video loopt niet gelijk"),
                ("No picture or sound from my partner", "Geen beeld of geluid van mijn partner"),
                ("Camera or microphone gets no access", "Camera of microfoon krijgt geen toegang"),
                ("My partner hears the film through my microphone", "Mijn partner hoort de film via mijn microfoon"),
                ("DuoPlay doesn’t work on this site", "DuoPlay werkt niet op deze site"))
    options = ''.join(f'<option>{both(*p)}</option>' for p in problems)
    # the sites built into the extension, A to Z; anything else goes in the free field
    names = ('Netflix', 'YouTube', 'Prime Video', 'Disney+', 'HBO Max', 'Videoland', 'NPO Start', 'SkyShowtime', 'Viaplay', 'Apple TV+',
             'ARD & ZDF', 'Arte', 'BBC iPlayer', 'Bilibili', 'Canal Digitaal', 'Canal+', 'Channel 4', 'Channel 5', 'Cinetree', 'Crunchyroll',
             'CuriosityStream', 'Dailymotion', 'DAZN', 'Discovery+', 'DR TV', 'France.tv', 'Fubo', 'Hulu', 'ITVX', 'JioHotstar', 'Joyn', 'Kick',
             'KIJK', 'KPN TV', 'M6+', 'MUBI', 'Nebula', 'NLZIET', 'NOS', 'NOW', 'NRK TV', 'Paramount+', 'Pathé Thuis', 'Peacock', 'Pickx', 'Picl',
             'Play', 'Plex', 'Pluto TV', 'RaiPlay', 'Rakuten TV', 'RTBF Auvio', 'RTL+', 'RTLXL', 'RTVE Play', 'Sky', 'Sling', 'Starz', 'Streamz',
             'SVT Play', 'TED', 'Telenet TV', 'TF1+', 'Tubi', 'Twitch', 'TV 2 Play', 'TV4 Play', 'Vimeo', 'VRT MAX', 'VTM GO', 'Yle Areena', 'Ziggo GO')
    sites = ''.join(f'<option>{x}</option>' for x in sorted(names, key=str.lower))
    return f'''{FORM_CSS}<form class="cform" id="contact" action="{CONTACT_URL}" method="post" enctype="multipart/form-data"
 data-busy="{both("Sending…","Versturen…")}" data-ok="{both("Thanks, your message has been sent. We usually reply within a few days.","Bedankt, je bericht is verstuurd. We reageren meestal binnen een paar dagen.")}"
 data-big="{both("That file is larger than 10 MB.","Dat bestand is groter dan 10 MB.")}" data-fail="{both(f"Sending didn’t work. Please email {MAIL} instead.", f"Versturen lukte niet. Mail dan naar {MAIL}.")}">
<label>{both("What is the problem?","Wat is het probleem?")}<select name="problem" required><option value="">{both("Choose…","Kies…")}</option>{options}<option value="other">{both("Something else","Anders")}</option></select></label>
<label class="other">{both("What is it about?","Waar gaat het over?")}<input name="other" maxlength="150"></label>
<label>{both("On which streaming site?","Op welke streamingsite?")}<select name="site"><option value="">{both("Choose…","Kies…")}</option><option value="other">{both("Another site, not in this list","Andere site, staat er niet bij")}</option>{sites}</select></label>
<label class="other-site">{both("Which site?","Welke site?")}<input name="site_other" maxlength="150"></label>
<label>{both("What happens?","Wat gebeurt er?")}<textarea name="message" rows="6" maxlength="5000" required></textarea></label>
<label>{both("Screenshot or file (optional, max 10 MB)","Screenshot of bestand (niet verplicht, max 10 MB)")}<input type="file" name="file" accept=".png,.jpg,.jpeg,.webp,.gif,.heic,.pdf,.txt,.log,.mp4,.mov,.webm"></label>
<label>{both("Your email address, so we can reply","Je e-mailadres, zodat we kunnen antwoorden")}<input type="email" name="email" maxlength="200" autocomplete="email" required></label>
<div class="hp" aria-hidden="true"><input name="hp_url" tabindex="-1" autocomplete="off"></div>
<input type="hidden" name="lang" value="{LANG}">
<button class="btn primary" type="submit">{both("Send","Versturen")}</button>
<p role="status"></p>
<p class="meta"><a href="{LP}privacy/#website">{both("What happens with your message","Wat er met je bericht gebeurt")}</a></p>
</form>{FORM_JS}'''

def contact_privacy():
    return '<p>' + both("The contact form on the Support page sends what you fill in (including your email address and any file you attach) and your browser type to our own server, through Cloudflare, which emails it to our mailbox using Google (Gmail). We only use it to help you. The copy on the server is deleted after 90 days; copies in our email are removed when no longer needed. Your IP address is used briefly to limit spam and is not stored.",
                       "Het contactformulier op de Supportpagina stuurt wat je invult (ook je e-mailadres en een eventueel bestand) en je browsertype via Cloudflare naar onze eigen server, die het met Google (Gmail) naar onze mailbox mailt. We gebruiken het alleen om je te helpen. De kopie op de server wordt na 90 dagen verwijderd; kopieën in onze e-mail verwijderen we als ze niet meer nodig zijn. Je IP-adres wordt kort gebruikt om spam te beperken en niet opgeslagen.") + '</p>'

for name, title, desc in (('support', ('DuoPlay Support', 'DuoPlay hulp en support'), ('Help with DuoPlay: answers to common questions and how to contact us.', 'Hulp bij DuoPlay: antwoorden op veelgestelde vragen en contact.')),
                          ('privacy', ('DuoPlay Privacy', 'DuoPlay privacy'), ('How DuoPlay handles your data: no accounts, no tracking, peer-to-peer.', 'Hoe DuoPlay met je gegevens omgaat: geen accounts, geen tracking, peer-to-peer.'))):
    a = articles(f'{name}.html')
    doc = restyle(a[LANG])
    if CONTACT_URL:
        pat, repl = ((r'<div class="mailrow">.*?</div>', lambda m: contact_form()) if name == 'support'
                     else (r'<h2 id="website">.*?</p>', lambda m: m.group(0) + contact_privacy()))
        doc, n = re.subn(pat, repl, doc, count=1, flags=re.S)
        assert n == 1, f'contact form: nothing to replace on {name}'
    body = f'<main class="wrap"><div class="doc">{doc}</div></main>'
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
def more_links(skip=''):
    return ''.join(f'<li><a href="/{p[LANG]["path"]}">{p[LANG]["h"]}</a></li>' for p in PAGES if LANG in p and p[LANG]['path'] != skip)

(OUT / 'guides').mkdir(exist_ok=True)
for slug, h, desc, intro, note in GUIDES:
    steps = ''.join(f'<li><b>{both(*t)}</b> {both(*d)}</li>' for t, d in STEPS)
    others = ''.join(f'<li><a href="../{g[0]}/">{both(*g[1])}</a></li>' for g in GUIDES if g[0] != slug) + more_links()
    body = f'''<main class="wrap"><div class="doc">
<h1>{both(*h)}</h1>
<p class="meta">{both(*desc)}</p>
<p>{both(*intro)}</p>
<h2>{both("How it works","Zo werkt het")}</h2>
<ol>{steps}</ol>
<p>{both(*note)}</p>
{chooser()}
<h2>{both("More guides","Meer uitleg")}</h2>
<ul>{others}</ul>
</div></main>'''
    (OUT / 'guides' / slug).mkdir(exist_ok=True)
    import json as _j
    howto = {"@context": "https://schema.org", "@type": "HowTo", "name": pick(h), "description": pick(desc), "inLanguage": LANG,
             "tool": [{"@type": "HowToTool", "name": "DuoPlay"}],
             "step": [{"@type": "HowToStep", "position": i + 1, "name": pick(t), "text": pick(d)} for i, (t, d) in enumerate(STEPS)]}
    gpage = head((f'{h[0]} | DuoPlay', f'{h[1]} | DuoPlay'), desc, '../../', f'guides/{slug}/') + header('../../', chooser=True) + body + footer('../../')
    gpage = gpage.replace('</head>', '<script type="application/ld+json">' + _j.dumps(howto, ensure_ascii=False) + '</script>\n</head>', 1)
    (OUT / 'guides' / slug / 'index.html').write_text(gpage)

# ------------------------------------------------------------------ one page per service, own text (guides_more.py)
def service_page(entry):
    import json as _j
    g = entry[LANG]
    alts = {l: v['path'] for l, v in entry.items()}
    items = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
    others = ''.join(f'<li><a href="{LP}guides/{x[0]}/">{both(*x[1])}</a></li>' for x in GUIDES) if LANG not in UI else ''
    others += more_links(g['path'])
    related = f'<h2>{both("More guides","Meer uitleg")}</h2>\n<ul>{others}</ul>' if others else ''
    body = f'''<main class="wrap"><div class="doc">
<h1>{g['h']}</h1>
<p class="meta">{g['desc']}</p>
<p>{g['intro']}</p>
<h2>{g['about'][0]}</h2>
<p>{g['about'][1]}</p>
<h2>{g['steps'][0]}</h2>
<ol>{items(f'<b>{b}</b> {t}' for b, t in g['steps'][1])}</ol>
<h2>{g['tips'][0]}</h2>
<ul>{items(g['tips'][1])}</ul>
<p class="meta">{g.get('note') or NOTE[LANG]}</p>
{chooser()}
{related}
</div></main>'''
    howto = {"@context": "https://schema.org", "@type": "HowTo", "name": g['h'], "description": g['desc'], "inLanguage": LANG,
             "tool": [{"@type": "HowToTool", "name": "DuoPlay"}],
             "step": [{"@type": "HowToStep", "position": i + 1, "name": b.rstrip(' .,:'), "text": f'{b} {t}'} for i, (b, t) in enumerate(g['steps'][1])]}
    page = head(f"{g['h']} | DuoPlay", g['desc'], '../../', g['path'], alts) + header('../../', chooser=True) + body + footer('../../')
    page = page.replace('</head>', '<script type="application/ld+json">' + _j.dumps(howto, ensure_ascii=False) + '</script>\n</head>', 1)
    out = SITE / g['path']
    out.mkdir(parents=True, exist_ok=True)
    (out / 'index.html').write_text(page)

for entry in PAGES:
    if LANG in entry:
        service_page(entry)
if LANG == 'en':                       # the extra languages only have these guide pages; their nav goes to the English site
    for LANG in UI:
        for entry in PAGES:
            if LANG in entry:
                service_page(entry)
    LANG = 'en'

# ------------------------------------------------------------------ invite link: getduoplay.com/j/#k7mpq3
EXT_ID = 'dcbmbckjdffkmjcbmlkfncogaeiaokho'
join_body = f"""<main class="wrap"><div class="doc" style="text-align:center">
<span class="pill"><i></i>{both("You're invited","Je bent uitgenodigd")}</span>
<h1 style="text-align:center;margin-top:18px">{both("Watch together on DuoPlay","Samen kijken met DuoPlay")}</h1>
<p class="meta" id="j-code-line">{both("Room code","Kamercode")} <b id="j-code" style="font:700 22px ui-monospace,Menlo,monospace;letter-spacing:.15em;color:var(--text)">······</b></p>
<div id="j-joining" hidden><p>{both("DuoPlay is opening in a new window: click “Join room” there to enter. It then takes you to the same film.","DuoPlay opent in een nieuw venster: klik daar op “Meedoen” om binnen te komen. Daarna ga je mee naar dezelfde film.")}</p></div>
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
  var ids=[(location.hostname==='localhost'&&q.get('ext'))||'{EXT_ID}'];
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
(OUT / 'j' / 'index.html').write_text(head(('Join on DuoPlay', 'Doe mee met DuoPlay'), ('You are invited to watch together on DuoPlay.', 'Je bent uitgenodigd om samen te kijken met DuoPlay.'), '../', 'j/').replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"').replace(analytics(), '') + header('../') + join_body + footer('../').replace(cookiebar(), ''))  # no analytics here: the room code is in the URL

# guides on the homepage (internal links help search engines find and rank them)
teaser = ''.join(f'<li><a href="{LP}guides/{g[0]}/"><b>{pick(g[1])}</b><span>{pick(g[2])}</span></a></li>' for g in GUIDES)
_home = (OUT / 'index.html').read_text()
_home = _home.replace('</main>', f'''<section class="guides"><div class="wrap">
  <h2>{both("Guides","Uitleg")}</h2>
  <ul class="guide-list">{teaser}</ul>
</div></section>
</main>''', 1)
(OUT / 'index.html').write_text(_home)

# goodbye page, opened by the extension after uninstalling
bye = f'''<main class="wrap"><div class="doc">
<h1>{both("Sorry to see you go","Jammer dat je stopt")}</h1>
<p class="meta">{both("DuoPlay has been removed.","DuoPlay is verwijderd.")}</p>
<p>{both("Did something not work, or was something missing? A short message helps us make DuoPlay better.","Werkte er iets niet, of miste je iets? Een kort bericht helpt ons DuoPlay beter te maken.")}</p>
<div class="mailrow"><a class="btn primary small" href="{LP}support/#contact">{both("Tell us what happened","Vertel wat er misging")}</a></div>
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
    urls, keys = [], []
    for l in ('', 'nl/'):
        for p in ['', 'support/', 'privacy/'] + [f'guides/{g[0]}/' for g in GUIDES]:
            keys.append(l + p)
    keys += [v['path'] for entry in PAGES for v in entry.values()]
    for key in keys:
        f = SITE / key / 'index.html'
        if not f.exists():
            continue
        h = hashlib.sha1(re.sub(r'\?v=[0-9a-f]+', '', f.read_text()).encode()).hexdigest()
        if lm.get(key, {}).get('hash') != h:
            lm[key] = {'hash': h, 'date': today}
        urls.append(f'  <url><loc>https://getduoplay.com/{key}</loc><lastmod>{lm[key]["date"]}</lastmod></url>\n')
    lm_file.write_text(json.dumps(lm, indent=1, sort_keys=True))
    (SITE / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(urls) + '</urlset>\n')

if LANG == 'en': (SITE / '404.html').write_text(head('DuoPlay', 'Page not found', '/') + header('/') +
    f'<main class="wrap"><div class="doc"><h1>{both("Page not found","Pagina niet gevonden")}</h1><p class="meta"><a href="/">{both("Back to DuoPlay","Terug naar DuoPlay")}</a></p></div></main>' + footer('/'))
print('built', [p.relative_to(SITE).as_posix() for p in SITE.rglob('*.html')])
