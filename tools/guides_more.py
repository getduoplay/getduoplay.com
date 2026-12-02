"""Guide pages per streaming service, each with its own text (used by build.py).

PAGES: one dict per service, {lang: page}. A service only gets the languages listed here:
Dutch + English if it is used in the Netherlands, English only for other English-speaking markets,
local language + English for other local services.
A page: path, h (title), desc (meta), intro, about (heading, text), steps (heading, [(bold, text)]), tips (heading, [text]),
and optionally note (replaces the NOTE line, for sites not on the built-in list).
Facts checked 2 Dec 2026; recheck prices-free claims before editing (no prices are mentioned on purpose).
"""

# ------------------------------------------------------------------ page chrome for the extra languages
# key = the English string used in build.py's both()
UI = {
    'de': {'Home': 'Start', 'Support': 'Hilfe', 'Add to Chrome': 'Zu Chrome', 'Privacy': 'Datenschutz', 'Guides': 'Anleitungen',
           'Cookie settings': 'Cookie-Einstellungen', 'More': 'Mehr', 'Decline': 'Ablehnen', 'Accept': 'Akzeptieren',
           'More guides': 'Weitere Anleitungen', "Add to Chrome, it's free": 'Kostenlos zu Chrome hinzufügen',
           'Choose your browser': 'Wähle deinen Browser',
           "Add to {b}, it's free": 'Kostenlos zu {b} hinzufügen',
           '{b}: coming soon': '{b}: bald verfügbar',
           'Brave and Arc: install from the Chrome Web Store': 'Brave und Arc: über den Chrome Web Store installieren',
           'Add to {b}': 'Zu {b}',
           'Soon': 'Bald',
           'cookie': 'Wir verwenden Cookies für anonyme Besucherstatistiken (in Europa nur mit deiner Zustimmung, anderswo kannst du ablehnen). Die DuoPlay-Erweiterung selbst verfolgt dich nicht.'},
    'fr': {'Home': 'Accueil', 'Support': 'Aide', 'Add to Chrome': 'Ajouter', 'Privacy': 'Confidentialité', 'Guides': 'Guides',
           'Cookie settings': 'Paramètres des cookies', 'More': 'En savoir plus', 'Decline': 'Refuser', 'Accept': 'Accepter',
           'More guides': 'Autres guides', "Add to Chrome, it's free": 'Ajouter à Chrome, gratuit',
           'Choose your browser': 'Choisissez votre navigateur',
           "Add to {b}, it's free": 'Ajouter à {b}, gratuit',
           '{b}: coming soon': '{b} : bientôt',
           'Brave and Arc: install from the Chrome Web Store': 'Brave et Arc : installez depuis le Chrome Web Store',
           'Add to {b}': 'Ajouter',
           'Soon': 'Bientôt',
           'cookie': "Nous utilisons des cookies pour des statistiques de visite anonymes (en Europe seulement avec votre accord, ailleurs vous pouvez refuser). L'extension DuoPlay ne vous suit pas."},
    'it': {'Home': 'Home', 'Support': 'Assistenza', 'Add to Chrome': 'Aggiungi', 'Privacy': 'Privacy', 'Guides': 'Guide',
           'Cookie settings': 'Impostazioni cookie', 'More': 'Altro', 'Decline': 'Rifiuta', 'Accept': 'Accetta',
           'More guides': 'Altre guide', "Add to Chrome, it's free": 'Aggiungi a Chrome, è gratis',
           'Choose your browser': 'Scegli il tuo browser',
           "Add to {b}, it's free": 'Aggiungi a {b}, è gratis',
           '{b}: coming soon': '{b}: in arrivo',
           'Brave and Arc: install from the Chrome Web Store': 'Brave e Arc: installa dal Chrome Web Store',
           'Add to {b}': 'Aggiungi',
           'Soon': 'Presto',
           'cookie': "Usiamo i cookie per statistiche anonime sulle visite (in Europa solo con il tuo consenso, altrove puoi rifiutare). L'estensione DuoPlay non ti traccia."},
    'es': {'Home': 'Inicio', 'Support': 'Ayuda', 'Add to Chrome': 'Añadir', 'Privacy': 'Privacidad', 'Guides': 'Guías',
           'Cookie settings': 'Configurar cookies', 'More': 'Más', 'Decline': 'Rechazar', 'Accept': 'Aceptar',
           'More guides': 'Más guías', "Add to Chrome, it's free": 'Añadir a Chrome, es gratis',
           'Choose your browser': 'Elige tu navegador',
           "Add to {b}, it's free": 'Añadir a {b}, es gratis',
           '{b}: coming soon': '{b}: próximamente',
           'Brave and Arc: install from the Chrome Web Store': 'Brave y Arc: instala desde Chrome Web Store',
           'Add to {b}': 'Añadir',
           'Soon': 'Pronto',
           'cookie': 'Usamos cookies para estadísticas anónimas de visitas (en Europa solo si lo aceptas; en otros lugares puedes rechazarlas). La extensión DuoPlay no te rastrea.'},
    'sv': {'Home': 'Hem', 'Support': 'Hjälp', 'Add to Chrome': 'Lägg till', 'Privacy': 'Integritet', 'Guides': 'Guider',
           'Cookie settings': 'Cookieinställningar', 'More': 'Mer', 'Decline': 'Neka', 'Accept': 'Godkänn',
           'More guides': 'Fler guider', "Add to Chrome, it's free": 'Lägg till i Chrome, gratis',
           'Choose your browser': 'Välj webbläsare',
           "Add to {b}, it's free": 'Lägg till i {b}, gratis',
           '{b}: coming soon': '{b}: kommer snart',
           'Brave and Arc: install from the Chrome Web Store': 'Brave och Arc: installera från Chrome Web Store',
           'Add to {b}': 'Lägg till',
           'Soon': 'Snart',
           'cookie': 'Vi använder cookies för anonym besöksstatistik (i Europa bara om du godkänner, annars kan du neka). Tillägget DuoPlay spårar dig inte.'},
}

# one honest line on every service page: on the built-in list, but not a promise that every title was tried
NOTE = {
    'en': 'This service is on DuoPlay’s built-in site list. We cannot test every title and country, so try it once before your evening. Not in sync? Tell us via the <a href="/support/#contact">contact form</a>.',
    'nl': 'Deze dienst staat in de ingebouwde sitelijst van DuoPlay. We kunnen niet elke titel en elk land testen, dus probeer het even vóór jullie avond. Loopt het niet gelijk? Laat het weten via het <a href="/nl/support/#contact">contactformulier</a>.',
    'de': 'Dieser Dienst steht auf der eingebauten Seitenliste von DuoPlay. Wir können nicht jeden Titel und jedes Land testen, probiert es also vor eurem Abend kurz aus. Läuft es nicht synchron? Schreibt uns über das <a href="/support/#contact">Kontaktformular</a>.',
    'fr': 'Ce service figure dans la liste de sites intégrée à DuoPlay. Nous ne pouvons pas tester chaque programme ni chaque pays : faites un essai avant votre soirée. Pas synchronisé ? Écrivez-nous via le <a href="/support/#contact">formulaire de contact</a>.',
    'it': 'Questo servizio è nell’elenco dei siti integrato in DuoPlay. Non possiamo provare ogni titolo e ogni paese: fate una prova prima della serata. Non è sincronizzato? Scriveteci tramite il <a href="/support/#contact">modulo di contatto</a>.',
    'es': 'Este servicio está en la lista de sitios integrada de DuoPlay. No podemos probar todos los títulos ni países, así que haced una prueba antes de vuestra noche. ¿No va a la par? Escribidnos con el <a href="/support/#contact">formulario de contacto</a>.',
    'sv': 'Tjänsten finns i DuoPlays inbyggda lista över webbplatser. Vi kan inte testa varje program och land, så prova en gång före er filmkväll. Inte i takt? Skriv till oss via <a href="/support/#contact">kontaktformuläret</a>.',
}

PAGES = [
# ------------------------------------------------------------------ Netherlands too: Dutch + English
{
'en': {
 'path': 'guides/apple-tv-watch-party/',
 'h': 'Watch Apple TV together while apart',
 'desc': 'Watch Apple TV series and films in sync with your partner on two screens, with video chat. Works between Mac and Windows. Free extension.',
 'intro': 'Severance, Ted Lasso, Slow Horses: Apple TV (called Apple TV+ until 2025) is full of series you want to react to together. With DuoPlay you each play the same episode at tv.apple.com, and play, pause and skip stay together while you see each other beside the picture.',
 'about': ('Good to know about Apple TV', 'Much of the catalogue is Apple’s own productions, so a couple in two different countries has a good chance of finding the same title on both sides. Because DuoPlay runs in a desktop browser, it does not matter if one of you has a Mac and the other a Windows PC.'),
 'steps': ('How to set it up', [
   ('Install DuoPlay', 'on both computers, in Chrome, Edge, Brave or Arc.'),
   ('Sign in at tv.apple.com', 'in that browser, each with your own Apple Account. The Apple TV app and a TV box will not work.'),
   ('Open the same episode', 'and click the “Watch together” button or the DuoPlay icon, then “Create room”.'),
   ('Send the link', 'with “Copy link”. Your partner opens it, joins, and you press play.')]),
 'tips': ('Things that can go wrong', [
   'You each need access: your own Apple TV subscription or trial.',
   'A film you bought or rented is only in your own library. Your partner has to buy or rent it too.',
   'Safari is not supported; use a Chromium browser.',
   'Wear headphones, so the episode is not picked up by your microphone.']),
},
'nl': {
 'path': 'nl/guides/apple-tv-watch-party/',
 'h': 'Apple TV samen kijken op afstand',
 'desc': 'Kijk series en films op Apple TV precies gelijk met je partner, ieder op een eigen scherm, met videobellen. Ook tussen Mac en Windows. Gratis extensie.',
 'intro': 'Severance, Ted Lasso, Slow Horses: op Apple TV (tot 2025 Apple TV+) staan series waar je samen op wilt reageren. Met DuoPlay speelt ieder dezelfde aflevering af op tv.apple.com, en blijven afspelen, pauzeren en doorspoelen gelijk terwijl je elkaar naast het beeld ziet.',
 'about': ('Handig om te weten', 'Een groot deel van het aanbod maakt Apple zelf. Woont je partner in een ander land, dan is de kans dus groot dat jullie allebei dezelfde titel hebben. DuoPlay draait in de browser op de computer, dus de een mag een Mac hebben en de ander een Windows-pc.'),
 'steps': ('Zo stel je het in', [
   ('Installeer DuoPlay', 'op beide computers, in Chrome, Edge, Brave of Arc.'),
   ('Log in op tv.apple.com', 'in die browser, ieder met een eigen Apple Account. De Apple TV-app en een tv-kastje werken niet.'),
   ('Open dezelfde aflevering', 'en klik op de knop “Samen kijken” of op het DuoPlay-icoon, daarna op “Kamer starten”.'),
   ('Stuur de link', 'met “Kopieer link”. Je partner opent hem, doet mee en jullie drukken op afspelen.')]),
 'tips': ('Waar het mis kan gaan', [
   'Ieder heeft zelf toegang nodig: een eigen abonnement of proefperiode.',
   'Een gekochte of gehuurde film staat alleen in je eigen bibliotheek. Je partner moet hem ook kopen of huren.',
   'Safari wordt niet ondersteund; gebruik een Chromium-browser.',
   'Gebruik een koptelefoon, dan pikt je microfoon de aflevering niet op.']),
},
},
{
'en': {
 'path': 'guides/viaplay-samen-kijken/',
 'h': 'Watch Viaplay together while apart',
 'desc': 'Watch Viaplay series and films in sync on two screens, with video chat beside the picture. For the Nordics and the Netherlands. Free extension.',
 'intro': 'Nordic crime series are made for guessing along with someone. DuoPlay keeps Viaplay in step on two computers, so your “did you see that?” arrives at the right moment.',
 'about': ('Where Viaplay works', 'Viaplay is offered in the Nordic countries and the Netherlands, and what you can watch differs per country and per package. In the Netherlands it has belonged to DPG Media, the owner of Videoland, since 30 October 2026; for now it remains a separate app with its own subscription.'),
 'steps': ('How to set it up', [
   ('Compare your libraries', 'first: check that you can both find the series or film.'),
   ('Open it in the browser', 'on viaplay.com, each signed in to your own account, in Chrome, Edge, Brave or Arc.'),
   ('Start a room', 'with the “Watch together” button or the DuoPlay icon, then “Create room”.'),
   ('Share it', 'with “Copy link”. Once your partner has joined, press play.')]),
 'tips': ('Things that can go wrong', [
   'Live sport, such as a Formula 1 race, may not sync: DuoPlay is meant for films and episodes. Two live streams are often a few seconds apart.',
   'The two of you may be on different packages. A title in yours is not automatically in your partner’s.',
   'Check that you picked the same episode and the same season before pressing play.',
   'Each of you needs your own access to Viaplay.']),
},
'nl': {
 'path': 'nl/guides/viaplay-samen-kijken/',
 'h': 'Viaplay samen kijken op afstand',
 'desc': 'Kijk series en films op Viaplay precies gelijk op twee schermen, met videobellen naast het beeld. Gratis Chrome-extensie.',
 'intro': 'Scandinavische misdaadseries zijn gemaakt om met iemand mee te raden. DuoPlay houdt Viaplay gelijk op twee computers, zodat je “zag je dat?” op het goede moment aankomt.',
 'about': ('Viaplay en Videoland', 'Viaplay Nederland hoort sinds 30 oktober 2026 bij DPG Media, het bedrijf achter Videoland. Voorlopig blijven het twee aparte apps met elk een eigen abonnement. Woont je partner in een ander land, bijvoorbeeld in Scandinavië, dan kan het aanbod anders zijn dan hier.'),
 'steps': ('Zo stel je het in', [
   ('Kijk eerst of jullie allebei', 'de serie of film kunnen vinden.'),
   ('Open hem in de browser', 'op viaplay.com, ieder ingelogd op een eigen account, in Chrome, Edge, Brave of Arc.'),
   ('Start een kamer', 'met de knop “Samen kijken” of het DuoPlay-icoon, daarna “Kamer starten”.'),
   ('Deel hem', 'met “Kopieer link”. Is je partner binnen, druk dan op afspelen.')]),
 'tips': ('Waar het mis kan gaan', [
   'Live sport, zoals een Formule 1-race, loopt mogelijk niet gelijk: DuoPlay is bedoeld voor films en afleveringen. Twee livestreams lopen vaak een paar seconden uit elkaar.',
   'Jullie kunnen verschillende pakketten hebben. Wat in het jouwe zit, zit niet vanzelf in dat van je partner.',
   'Controleer seizoen en aflevering voordat jullie starten.',
   'Ieder heeft zelf toegang tot Viaplay nodig.']),
},
},
{
'en': {
 'path': 'guides/crunchyroll-watch-party/',
 'h': 'Crunchyroll watch party for two',
 'desc': 'Watch anime on Crunchyroll in sync with your partner or friend far away, each with your own subtitles, with video chat. Free extension.',
 'intro': 'Watching a new episode alone and then waiting for the other one to catch up is the worst way to follow anime. With DuoPlay you open the same episode on Crunchyroll and see the twist at the same moment.',
 'about': ('Subtitles and dubs can differ', 'DuoPlay only shares play, pause and skip. Picture, sound and subtitles come from your own Crunchyroll player, so one of you can read English subtitles while the other reads another language. Some dubbed versions have their own page, so check your audio choice when you move to a new episode.'),
 'steps': ('How to set it up', [
   ('Make sure you both have Premium.', 'Crunchyroll ended its free plan at the end of 2025.'),
   ('Open the same episode', 'on crunchyroll.com in Chrome, Edge, Brave or Arc and set your subtitles.'),
   ('Create a room', 'with the “Watch together” button or the DuoPlay icon.'),
   ('Send your partner the link', 'with “Copy link”, then press play. Skipping the intro moves you both.')]),
 'tips': ('Things that can go wrong', [
   'The catalogue differs per country: check that a series is available to both of you before planning a binge.',
   'DuoPlay works in the browser, not in the Crunchyroll app on a phone, console or TV.',
   'Wear headphones so the soundtrack does not echo through your call.']),
},
'nl': {
 'path': 'nl/guides/crunchyroll-watch-party/',
 'h': 'Crunchyroll samen kijken op afstand',
 'desc': 'Kijk anime op Crunchyroll precies gelijk met je partner of vriend ver weg, ieder met eigen ondertitels, met videobellen. Gratis extensie.',
 'intro': 'Een nieuwe aflevering alleen kijken en dan wachten tot de ander bij is, is de slechtste manier om anime te volgen. Met DuoPlay openen jullie dezelfde aflevering op Crunchyroll en zien jullie de wending op hetzelfde moment.',
 'about': ('Ondertitels en dubs mogen verschillen', 'DuoPlay deelt alleen afspelen, pauzeren en doorspoelen. Beeld, geluid en ondertitels komen uit je eigen speler, dus de een kan Engelse ondertitels lezen en de ander een andere taal. Sommige ingesproken versies hebben een eigen pagina; kijk bij een nieuwe aflevering even of je geluidskeuze nog klopt.'),
 'steps': ('Zo stel je het in', [
   ('Zorg dat jullie allebei Premium hebben.', 'Crunchyroll is eind 2025 gestopt met het gratis abonnement.'),
   ('Open dezelfde aflevering', 'op crunchyroll.com in Chrome, Edge, Brave of Arc en kies je ondertitels.'),
   ('Start een kamer', 'met de knop “Samen kijken” of het DuoPlay-icoon.'),
   ('Stuur de link', 'met “Kopieer link” en druk op afspelen. Sla je de intro over, dan gaat je partner mee.')]),
 'tips': ('Waar het mis kan gaan', [
   'Het aanbod verschilt per land: kijk of je partner de serie ook heeft voordat je een marathon plant.',
   'DuoPlay werkt in de browser, niet in de Crunchyroll-app op telefoon, console of tv.',
   'Gebruik een koptelefoon, zodat de muziek niet door het gesprek galmt.']),
},
},
# ------------------------------------------------------------------ Flemish: Dutch + English
{
'en': {
 'path': 'guides/vrt-max-samen-kijken/',
 'h': 'Watch VRT MAX together while apart',
 'desc': 'Watch Thuis and other VRT MAX programmes in sync on two screens, with video chat. Also with a partner outside Belgium for VRT’s own productions.',
 'intro': 'Catching up on Thuis with someone who lives elsewhere: with DuoPlay you each play the same episode on VRT MAX, and play, pause and skip stay together while you see each other.',
 'about': ('What each of you can see depends on where you live', 'According to VRT: if you are registered as living in Belgium and are inside the EU, you get the full offer and the livestream, apart from a few programmes with stricter rights. Outside the EU, or without a Belgian address, you can only watch VRT’s own productions, not bought-in films and series. So a couple split between Belgium and the Netherlands should pick a VRT production.'),
 'steps': ('How to set it up', [
   ('Make a free VRT profile', 'each. VRT asks for it, certainly abroad, and may ask you to confirm your residence.'),
   ('Open the same episode', 'on vrt.be/vrtmax in Chrome, Edge, Brave or Arc.'),
   ('Start a room', 'with the “Watch together” button or the DuoPlay icon, then “Create room”.'),
   ('Send the link', 'with “Copy link” and press play when your partner has joined.')]),
 'tips': ('Things that can go wrong', [
   'The title is bought-in and one of you has no Belgian address: choose a VRT production.',
   'The VRT 1, Canvas and Ketnet livestreams are not available without a Belgian address, and live streams may not sync anyway.',
   'DuoPlay does not send the picture from one to the other and does not get around these limits.']),
},
'nl': {
 'path': 'nl/guides/vrt-max-samen-kijken/',
 'h': 'VRT MAX samen kijken op afstand',
 'desc': 'Kijk Thuis en andere programma’s op VRT MAX precies gelijk op twee schermen, met videobellen. Ook met een partner buiten België bij eigen VRT-producties.',
 'intro': 'Samen Thuis inhalen terwijl een van jullie ergens anders woont: met DuoPlay speelt ieder dezelfde aflevering op VRT MAX af, en blijven afspelen, pauzeren en doorspoelen gelijk terwijl jullie elkaar zien.',
 'about': ('Wat je ziet hangt af van waar je woont', 'Volgens VRT: heb je een Belgische woonplaats en ben je in de EU, dan krijg je het volledige aanbod en de livestream, op enkele programma’s met strengere rechten na. Buiten de EU, of zonder Belgische woonplaats, kun je alleen de eigen producties van VRT kijken, geen aangekochte films en series. Woont de een in België en de ander in Nederland, kies dan een eigen VRT-productie.'),
 'steps': ('Zo stel je het in', [
   ('Maak ieder een gratis VRT-profiel.', 'Dat heb je nodig, zeker in het buitenland, en VRT kan vragen je woonplaats te bevestigen.'),
   ('Open dezelfde aflevering', 'op vrt.be/vrtmax in Chrome, Edge, Brave of Arc.'),
   ('Start een kamer', 'met de knop “Samen kijken” of het DuoPlay-icoon, daarna “Kamer starten”.'),
   ('Stuur de link', 'met “Kopieer link” en druk op afspelen als je partner binnen is.')]),
 'tips': ('Waar het mis kan gaan', [
   'De titel is aangekocht en een van jullie heeft geen Belgische woonplaats: kies een productie van VRT zelf.',
   'De livestreams van VRT 1, Canvas en Ketnet zijn er niet zonder Belgische woonplaats, en livestreams lopen mogelijk toch niet gelijk.',
   'DuoPlay stuurt het beeld niet van de een naar de ander en omzeilt deze beperkingen niet.']),
},
},
{
'en': {
 'path': 'guides/vtm-go-samen-kijken/',
 'h': 'Watch VTM GO together while apart',
 'desc': 'Watch Familie, Blind Getrouwd and more on VTM GO in sync with your partner, with video chat beside the programme. Free extension.',
 'intro': 'A new episode of Familie or Blind Getrouwd is made for commenting on. DuoPlay keeps VTM GO in step on two computers and puts your video call next to it.',
 'about': ('Free with adverts, or VTM GO+', 'VTM GO is the streaming service of DPG Media. It is free with an account and adverts; VTM GO+ is the paid version without adverts. It is meant for Belgium, and much of it cannot be watched abroad.'),
 'steps': ('How to set it up', [
   ('Create a VTM GO account', 'each and sign in on vtmgo.be in your desktop browser.'),
   ('Open the same episode.', 'Check the date or episode number of daily series.'),
   ('Click “Watch together”', 'or the DuoPlay icon and create a room.'),
   ('Send the link', 'and press play.')]),
 'tips': ('Things that can go wrong', [
   'With free accounts you each get your own adverts. DuoPlay tries to notice them and let the other wait; check the picture after a break.',
   'If one of you is abroad, try the programme first.',
   'Live channels may not sync.']),
},
'nl': {
 'path': 'nl/guides/vtm-go-samen-kijken/',
 'h': 'VTM GO samen kijken op afstand',
 'desc': 'Kijk Familie, Blind Getrouwd en meer op VTM GO precies gelijk met je partner, met videobellen naast het programma. Gratis extensie.',
 'intro': 'Een nieuwe aflevering van Familie of Blind Getrouwd vraagt om commentaar. DuoPlay houdt VTM GO gelijk op twee computers en zet jullie videogesprek ernaast.',
 'about': ('Gratis met reclame, of VTM GO+', 'VTM GO is de streamingdienst van DPG Media. Met een account kijk je gratis, met reclame; VTM GO+ is de betaalde versie zonder reclame. De dienst is bedoeld voor België en veel is in het buitenland niet te zien.'),
 'steps': ('Zo stel je het in', [
   ('Maak ieder een VTM GO-account', 'en log in op vtmgo.be in de browser op je computer.'),
   ('Open dezelfde aflevering.', 'Kijk bij dagelijkse series even naar de datum of het nummer.'),
   ('Klik op “Samen kijken”', 'of op het DuoPlay-icoon en start een kamer.'),
   ('Stuur de link', 'en druk op afspelen.')]),
 'tips': ('Waar het mis kan gaan', [
   'Met een gratis account krijgt ieder eigen reclame. DuoPlay probeert die te herkennen en de ander te laten wachten; kijk na een blok even of jullie gelijk zitten.',
   'Is een van jullie in het buitenland, probeer het programma dan eerst.',
   'Live zenders lopen mogelijk niet gelijk.']),
},
},
{
'en': {
 'path': 'guides/streamz-samen-kijken/',
 'h': 'Watch Streamz together while apart',
 'desc': 'Watch Flemish and international series on Streamz in sync on two screens, with video chat. Free browser extension.',
 'intro': 'Saving the new Flemish series until you can both watch it: with DuoPlay “together” no longer has to mean in the same living room.',
 'about': ('The Belgian subscription service', 'Streamz offers Flemish series, often before they are on TV, next to international series and films. It plays in a web browser. There are plans with and without adverts, and they differ in how many screens can watch at once.'),
 'steps': ('How to set it up', [
   ('Sign in on streamz.be', 'in Chrome, Edge, Brave or Arc, each with your own access.'),
   ('Choose the same episode', 'in the web player, not on the TV box.'),
   ('Start DuoPlay', 'with the “Watch together” button or the icon and create a room.'),
   ('Share the link,', 'wait until your partner has joined and press play.')]),
 'tips': ('Things that can go wrong', [
   'Watching through a TV box does not work with DuoPlay; use the browser, also if you subscribe through Telenet.',
   'On the plan with adverts you may be shown different ads.',
   'Streamz is a Belgian service. If one of you is outside Belgium, check beforehand that it plays there.']),
},
'nl': {
 'path': 'nl/guides/streamz-samen-kijken/',
 'h': 'Streamz samen kijken op afstand',
 'desc': 'Kijk Vlaamse en internationale series op Streamz precies gelijk op twee schermen, met videobellen. Gratis browserextensie.',
 'intro': 'Die nieuwe Vlaamse reeks bewaren tot jullie allebei kunnen: met DuoPlay hoeft samen kijken niet in dezelfde zetel.',
 'about': ('De Belgische abonnementsdienst', 'Streamz heeft Vlaamse series, vaak voordat ze op tv komen, naast internationale series en films. Je kunt gewoon in de webbrowser kijken. Er zijn abonnementen met en zonder reclame, en ze verschillen in het aantal schermen dat tegelijk kan kijken.'),
 'steps': ('Zo stel je het in', [
   ('Log in op streamz.be', 'in Chrome, Edge, Brave of Arc, ieder met eigen toegang.'),
   ('Kies dezelfde aflevering', 'in de webspeler, niet op de tv-box.'),
   ('Start DuoPlay', 'met de knop “Samen kijken” of het icoon en start een kamer.'),
   ('Deel de link,', 'wacht tot je partner binnen is en druk op afspelen.')]),
 'tips': ('Waar het mis kan gaan', [
   'Kijken via een tv-box werkt niet met DuoPlay; gebruik de browser, ook als je het abonnement via Telenet hebt.',
   'In het abonnement met reclame kunnen jullie verschillende spotjes krijgen.',
   'Streamz is een Belgische dienst. Is een van jullie buiten België, controleer dan vooraf of het daar speelt.']),
},
},
{
'en': {
 'path': 'guides/play-goplay-samen-kijken/',
 'h': 'Watch Play (formerly GoPlay) together',
 'desc': 'Watch De Mol, De Slimste Mens and more on play.tv, formerly GoPlay, in sync with someone elsewhere, with video chat.',
 'intro': 'Guessing who the mole is works best with two. Open the same episode of De Mol on Play and DuoPlay keeps both players together.',
 'about': ('GoPlay is now called Play', 'Play Media merged the channel Play4 and the streaming service GoPlay under one name, Play. The old goplay.be address now leads to play.tv.'),
 'steps': ('How to set it up', [
   ('Open the episode on play.tv', 'in Chrome, Edge, Brave or Arc, and sign in if the site asks.'),
   ('Click the DuoPlay icon', 'next to the address bar. On play.tv you start it yourself; allow it when the browser asks.'),
   ('Create a room', 'and copy the link.'),
   ('Send it to your partner,', 'who opens it, joins and does the same on their side.')]),
 'tips': ('Things that can go wrong', [
   'Adverts can differ per viewer. If you drift apart after a break, pause and press play again.',
   'Play is made for viewers in Belgium. If one of you is abroad, test first.',
   'Do not talk about the mole before the other has seen the episode. That one DuoPlay cannot fix.']),
 'note': 'play.tv is not yet on DuoPlay’s built-in site list, so you start DuoPlay with its icon. We cannot test every title, so try it once before your evening. Not in sync? Tell us via the <a href="/support/#contact">contact form</a>.',
},
'nl': {
 'path': 'nl/guides/play-goplay-samen-kijken/',
 'h': 'Play (vroeger GoPlay) samen kijken',
 'desc': 'Kijk De Mol, De Slimste Mens en meer op play.tv, vroeger GoPlay, precies gelijk met iemand op afstand, met videobellen.',
 'intro': 'Raden wie de Mol is gaat het best met z’n tweeën. Open dezelfde aflevering van De Mol op Play en DuoPlay houdt beide spelers bij elkaar.',
 'about': ('GoPlay heet nu Play', 'Play Media heeft de zender Play4 en de streamingdienst GoPlay samengebracht onder één naam: Play. Het oude adres goplay.be leidt nu naar play.tv.'),
 'steps': ('Zo stel je het in', [
   ('Open de aflevering op play.tv', 'in Chrome, Edge, Brave of Arc en log in als de site erom vraagt.'),
   ('Klik op het DuoPlay-icoon', 'naast de adresbalk. Op play.tv start je het zelf; geef toestemming als de browser erom vraagt.'),
   ('Start een kamer', 'en kopieer de link.'),
   ('Stuur hem naar je partner,', 'die hem opent, meedoet en aan de eigen kant hetzelfde doet.')]),
 'tips': ('Waar het mis kan gaan', [
   'Reclame kan per kijker verschillen. Lopen jullie na een blok uit de pas, pauzeer en druk opnieuw op afspelen.',
   'Play is gemaakt voor kijkers in België. Is een van jullie in het buitenland, test dan eerst.',
   'Praat niet over de Mol voordat de ander de aflevering heeft gezien. Dat kan DuoPlay niet voor je oplossen.']),
 'note': 'play.tv staat nog niet in de ingebouwde sitelijst van DuoPlay; je start DuoPlay met het icoon. We kunnen niet elke titel testen, dus probeer het even vóór jullie avond. Loopt het niet gelijk? Laat het weten via het <a href="/nl/support/#contact">contactformulier</a>.',
},
},
# ------------------------------------------------------------------ English-speaking markets: English only
{
'en': {
 'path': 'guides/peacock-watch-party/',
 'h': 'Peacock watch party with video chat',
 'desc': 'Watch Peacock in sync with someone in another US city, with video chat beside the show. Free browser extension.',
 'intro': 'Peacock carries NBC and Bravo shows, Universal films and live sport. With DuoPlay two people in different homes can play the same episode in step and talk about it face to face.',
 'about': ('United States only', 'Peacock is available in the United States and in American Samoa, Guam, the Northern Mariana Islands, Puerto Rico and the U.S. Virgin Islands. Both of you need to be there: it works for New York and Los Angeles, not for a partner living abroad.'),
 'steps': ('How to set it up', [
   ('Use a computer.', 'Peacock supports desktop browsers such as Chrome and Edge on Windows and Mac.'),
   ('Sign in on peacocktv.com', 'each with your own paid plan.'),
   ('Open the same episode', 'and start DuoPlay from the “Watch together” button or its icon.'),
   ('Create a room and send the link,', 'then press play once your partner has joined.')]),
 'tips': ('Things that can go wrong', [
   'On plans with adverts you may not get the same ads. DuoPlay tries to notice an ad and let the other one wait, but that is not guaranteed.',
   'Live games and events may not sync; pick episodes and films.',
   'Plans differ in what they include, so check that you both have the title.',
   'Wear headphones to avoid echo in the call.']),
},
},
{
'en': {
 'path': 'guides/paramount-plus-watch-party/',
 'h': 'Paramount+ watch party for long distance',
 'desc': 'Watch Paramount+ series and films in sync on two screens with video chat, for example Star Trek or Tulsa King. Free extension.',
 'intro': 'A new Star Trek episode or the next chapter of Tulsa King is better with someone to talk to. DuoPlay keeps two Paramount+ players in step and puts your video call next to them.',
 'about': ('Check both countries', 'Paramount+ is offered in the US, Canada, the UK, Australia, Latin America and several European countries, with different plans and a different library in each. In a number of other European countries Paramount’s shows are on SkyShowtime instead, which DuoPlay also supports, but the two of you can only sync if you open the same title in a player.'),
 'steps': ('How to set it up', [
   ('Compare first.', 'Search for the title on both accounts before movie night, especially if you live in different countries.'),
   ('Open it on paramountplus.com', 'in Chrome, Edge, Brave or Arc.'),
   ('Start a room', 'with the “Watch together” button or the DuoPlay icon.'),
   ('Share the link', 'with “Copy link” and press play together.')]),
 'tips': ('Things that can go wrong', [
   'The cheaper plans have adverts. If only one of you sees one, DuoPlay tries to hold the other, though not every ad format is recognised.',
   'Episode numbering or cuts can differ between regions; if the scenes do not match, check you opened the same episode.',
   'Each viewer needs their own subscription.',
   'Live channels and live sport may not stay in step.']),
},
},
{
'en': {
 'path': 'guides/watch-bbc-iplayer-together/',
 'h': 'Watch BBC iPlayer together',
 'desc': 'Watch BBC iPlayer dramas and documentaries in sync with someone elsewhere in the UK, with video chat. Free extension.',
 'intro': 'A Sunday night drama with your partner in another city: DuoPlay plays BBC iPlayer in step on both computers while you see and hear each other.',
 'about': ('UK rules apply to both of you', 'iPlayer is for viewers in the UK. You need to be covered by a TV Licence and to sign in with a free BBC account. The BBC’s terms do not allow using a VPN to watch from abroad, so this is for two homes within the UK.'),
 'steps': ('How to set it up', [
   ('Sign in at bbc.co.uk/iplayer', 'in Chrome, Edge, Brave or Arc, each with your own BBC account.'),
   ('Choose an episode from a box set', 'or any on-demand programme.'),
   ('Click “Watch together”', 'or the DuoPlay icon and create a room.'),
   ('Send the link', 'and press play when your partner is in.')]),
 'tips': ('Things that can go wrong', [
   'Programmes leave iPlayer after a while. Check the “available until” date before saving a series for later.',
   'Live broadcasts may not sync; the on-demand version is the safer choice.',
   'Without adverts in the programme there are fewer interruptions, but a slow connection can still make one of you wait.',
   'Use headphones.']),
},
},
{
'en': {
 'path': 'guides/watch-itvx-together/',
 'h': 'Watch ITVX together while apart',
 'desc': 'Watch ITVX dramas and reality shows in sync on two screens with video chat, for free viewers and Premium. Free extension.',
 'intro': 'Half the fun of an ITV reality show is the commentary. With DuoPlay you each play the same ITVX episode and judge it together on video.',
 'about': ('Free or Premium', 'ITVX is free with adverts, and ITVX Premium removes the adverts from most on-demand shows and films. It is made for viewers in the UK. If you can both use Premium, you will have the fewest interruptions.'),
 'steps': ('How to set it up', [
   ('Open itv.com', 'in a desktop browser and sign in, each on your own account.'),
   ('Pick the same episode.', 'On demand works best.'),
   ('Start DuoPlay', 'with the “Watch together” button or the icon, create a room and copy the link.'),
   ('Press play', 'once you are both connected.')]),
 'tips': ('Things that can go wrong', [
   'Ad breaks can differ in length per viewer. DuoPlay tries to spot an ad and let the other wait; if it misses one, pause and press play again.',
   'Live shows on the ITV channels may not stay in step.',
   'Premium for one of you does not remove adverts for the other.']),
},
},
{
'en': {
 'path': 'guides/watch-channel-4-together/',
 'h': 'Watch Channel 4 together online',
 'desc': 'Watch Taskmaster, Bake Off and more on Channel 4 in sync with a friend, with video chat beside the show. Free extension.',
 'intro': 'Taskmaster or The Great British Bake Off with a friend who moved to the other end of the country: play the same episode on Channel 4 and laugh at the same second.',
 'about': ('A free account each', 'Channel 4 streaming is free, but you have to register to watch and be over 16. Episodes come with adverts, and the service is aimed at viewers in the UK.'),
 'steps': ('How to set it up', [
   ('Register at channel4.com', 'if you have not already, one account each.'),
   ('Open the same episode', 'in Chrome, Edge, Brave or Arc.'),
   ('Create a room', 'from the “Watch together” button or the DuoPlay icon.'),
   ('Send the link', 'to your friend and press play.')]),
 'tips': ('Things that can go wrong', [
   'Adverts are the main thing: you may get different ones. DuoPlay tries to let the other player wait, but check the picture after a break.',
   'Check the series and episode number; long-running shows are easy to mix up.',
   'Live channels may not sync.']),
},
},
# ------------------------------------------------------------------ local services: local language + English
{
'en': {
 'path': 'guides/watch-ard-zdf-mediathek-together/',
 'h': 'Watch ARD and ZDF Mediathek together',
 'desc': 'Watch German TV from the ARD Mediathek or ZDF in sync with someone far away, with video chat. Free extension.',
 'intro': 'A new Tatort, a documentary or a series to practise your German: DuoPlay plays the ARD Mediathek or ZDF in step for two people.',
 'about': ('Free, with limits abroad', 'Both are free public-service libraries. Outside Germany, news, magazines and many documentaries can often be watched, while films, bought-in series and sport are frequently blocked.'),
 'steps': ('How to set it up', [
   ('Open the same programme', 'on ardmediathek.de or zdf.de in Chrome, Edge, Brave or Arc.'),
   ('Check the version:', 'versions with audio description or sign language are separate videos. Both choose the same one.'),
   ('Start a room', 'with the “Watch together” button or the DuoPlay icon.'),
   ('Send the link', 'and press play.')]),
 'tips': ('Things that can go wrong', [
   'If one of you is abroad, test the title first: it may be blocked there.',
   'Programmes are only online for a limited time.',
   'Livestreams may not sync.']),
},
'de': {
 'path': 'de/guides/ard-zdf-mediathek-gemeinsam-schauen/',
 'h': 'ARD und ZDF Mediathek gemeinsam schauen',
 'desc': 'Tatort, Serien und Dokus aus der ARD Mediathek oder vom ZDF synchron mit deinem Partner schauen, mit Videochat. Kostenlose Erweiterung.',
 'intro': 'Sonntagabend Tatort, aber ihr sitzt in zwei verschiedenen Städten? Mit DuoPlay läuft die Folge bei euch beiden gleich: Wer pausiert oder spult, tut das für beide, und ihr seht euch neben dem Bild.',
 'about': ('Kostenlos, im Ausland mit Einschränkungen', 'Beide Mediatheken sind öffentlich-rechtlich und kostenlos. Außerhalb Deutschlands sind Nachrichten, Magazine und viele Dokus oft abrufbar, Spielfilme, eingekaufte Serien und Sport dagegen häufig gesperrt. DuoPlay ändert daran nichts und überträgt kein Bild zwischen euch.'),
 'steps': ('So geht’s', [
   ('DuoPlay installieren', 'in Chrome, Edge, Brave oder Arc, auf beiden Computern. Die Menüs sind auf Englisch (oder Niederländisch).'),
   ('Dieselbe Sendung öffnen', 'auf ardmediathek.de oder zdf.de.'),
   ('Raum erstellen:', 'auf „Watch together“ oder das DuoPlay-Symbol klicken, dann „Create room“.'),
   ('Link schicken', 'mit „Copy link“. Wenn die andere Person beigetreten ist: Play drücken.')]),
 'tips': ('Typische Stolperfallen', [
   'Hörfassung, Gebärdensprache und Originalfassung sind eigene Videos. Wählt beide dieselbe Fassung, sonst passen die Zeiten nicht.',
   'Sitzt jemand im Ausland (auch in Österreich oder der Schweiz), vorher testen, ob der Titel dort läuft.',
   'Viele Sendungen sind nur eine begrenzte Zeit verfügbar.',
   'Livestreams laufen eventuell nicht synchron; nehmt die Folge aus der Mediathek.']),
},
},
{
'en': {
 'path': 'guides/watch-tf1-together/',
 'h': 'Watch TF1+ together while apart',
 'desc': 'Watch French series and shows on TF1+ in sync with someone in another city, with video chat. Free extension.',
 'intro': 'HPI, Koh-Lanta or The Voice with someone who is not on your sofa: DuoPlay keeps TF1+ in step on two computers.',
 'about': ('Free with ads, mainly for France', 'TF1+ is free with adverts, with a paid Premium option that removes adverts from catch-up programmes but not from live channels. It may ask you to create an account. Availability outside France is limited.'),
 'steps': ('How to set it up', [
   ('Open TF1+ in the browser', 'at tf1.fr, each on your own account.'),
   ('Choose a catch-up programme', 'and the same episode.'),
   ('Click “Watch together”', 'or the DuoPlay icon and create a room.'),
   ('Send the link', 'and press play.')]),
 'tips': ('Things that can go wrong', [
   'You may get different adverts. DuoPlay tries to let the other wait, which does not work for every ad.',
   'Live broadcasts may not sync.',
   'Test from both locations before you plan an evening.']),
},
'fr': {
 'path': 'fr/guides/regarder-tf1-plus-a-distance/',
 'h': 'Regarder TF1+ ensemble à distance',
 'desc': 'Regardez HPI, Koh-Lanta ou un film sur TF1+ en même temps que votre partenaire, avec appel vidéo à côté de l’image. Extension gratuite.',
 'intro': 'Une soirée HPI alors que vous êtes à des centaines de kilomètres ? Avec DuoPlay, chacun lance le même épisode sur TF1+ : lecture, pause et avance restent synchronisées, et vous vous voyez à côté de l’image.',
 'about': ('Gratuit avec publicité', 'TF1+ est gratuit avec de la publicité ; l’offre payante Premium la retire du replay, mais pas du direct. Le site peut vous demander de créer un compte. Hors de France, l’accès est limité.'),
 'steps': ('Comment faire', [
   ('Installez DuoPlay', 'dans Chrome, Edge, Brave ou Arc sur les deux ordinateurs. Les menus sont en anglais (ou en néerlandais).'),
   ('Ouvrez le même épisode', 'sur tf1.fr, chacun avec son propre compte.'),
   ('Créez un salon :', 'cliquez sur « Watch together » ou sur l’icône DuoPlay, puis sur « Create room ».'),
   ('Envoyez le lien', 'avec « Copy link ». Quand l’autre a rejoint, appuyez sur lecture.')]),
 'tips': ('Les pièges', [
   'Les publicités ne sont pas forcément les mêmes. DuoPlay essaie de faire patienter l’autre, sans garantie pour chaque format.',
   'Le direct peut rester décalé : préférez le replay.',
   'Si l’un de vous est à l’étranger, testez le programme avant la soirée.',
   'Mettez un casque pour éviter l’écho pendant l’appel.']),
},
},
{
'en': {
 'path': 'guides/watch-raiplay-together/',
 'h': 'Watch RaiPlay together while apart',
 'desc': 'Watch Italian series and films on RaiPlay in sync with family or a partner far away, with video chat. Free extension.',
 'intro': 'Mare fuori or Il commissario Montalbano with someone who lives in another city: DuoPlay keeps RaiPlay in step and shows you each other beside it.',
 'about': ('Free, with some blocks abroad', 'RaiPlay is the free streaming service of the Italian public broadcaster. A free registration is needed for part of the catalogue. Outside Italy the site works, but titles with Italy-only rights are blocked.'),
 'steps': ('How to set it up', [
   ('Open raiplay.it', 'in Chrome, Edge, Brave or Arc and sign in if asked.'),
   ('Pick the same episode', 'on demand.'),
   ('Start a room', 'with the “Watch together” button or the DuoPlay icon.'),
   ('Send the link', 'and press play.')]),
 'tips': ('Things that can go wrong', [
   'If one of you is outside Italy, check the title plays there before planning.',
   'Live channels may not sync.',
   'Turn on subtitles yourself if one of you is learning Italian; each player has its own settings.']),
},
'it': {
 'path': 'it/guides/guardare-raiplay-insieme/',
 'h': 'Guardare RaiPlay insieme a distanza',
 'desc': 'Guardate serie e film su RaiPlay in sincrono con il partner lontano, con videochiamata accanto allo schermo. Estensione gratuita.',
 'intro': 'Mare fuori o Il commissario Montalbano, ma ognuno a casa propria? Con DuoPlay aprite la stessa puntata su RaiPlay: play, pausa e avanti restano allineati, e vi vedete accanto al video.',
 'about': ('Gratis, con qualche blocco dall’estero', 'RaiPlay è il servizio gratuito della Rai. Per una parte del catalogo serve la registrazione, che non costa nulla. Fuori dall’Italia il sito funziona, ma i titoli con diritti solo italiani sono bloccati. DuoPlay non trasmette il video da uno all’altro e non aggira questi blocchi.'),
 'steps': ('Come si fa', [
   ('Installate DuoPlay', 'in Chrome, Edge, Brave o Arc su entrambi i computer. I menu sono in inglese (o olandese).'),
   ('Aprite la stessa puntata', 'su raiplay.it, accedendo se richiesto.'),
   ('Create una stanza:', 'cliccate su “Watch together” o sull’icona di DuoPlay, poi “Create room”.'),
   ('Mandate il link', 'con “Copy link”. Quando l’altra persona è entrata, premete play.')]),
 'tips': ('Cosa può andare storto', [
   'Se uno di voi è all’estero, controllate prima che il titolo si veda anche lì.',
   'Le dirette possono restare sfasate: meglio i contenuti on demand.',
   'Controllate stagione e numero della puntata, soprattutto nelle serie lunghe.',
   'Usate le cuffie per evitare l’eco in videochiamata.']),
},
},
{
'en': {
 'path': 'guides/watch-rtve-play-together/',
 'h': 'Watch RTVE Play together while apart',
 'desc': 'Watch Spanish series and programmes on RTVE Play in sync with someone far away, with video chat. Free extension.',
 'intro': 'A Spanish series with your partner, or with a friend you are practising Spanish with: DuoPlay keeps RTVE Play in step on two screens.',
 'about': ('A free account, and less abroad', 'RTVE Play has required a free account since 30 June 2025. Outside Spain you get a different, international selection and much of the Spanish catalogue is blocked.'),
 'steps': ('How to set it up', [
   ('Create or sign in to your RTVE account,', 'one each, on rtve.es/play.'),
   ('Open the same episode', 'in Chrome, Edge, Brave or Arc.'),
   ('Start a room', 'with the “Watch together” button or the DuoPlay icon.'),
   ('Send the link', 'and press play.')]),
 'tips': ('Things that can go wrong', [
   'In different countries you may not see the same titles. Check first.',
   'Live channels may not sync.',
   'Each of you sets subtitles in your own player.']),
},
'es': {
 'path': 'es/guides/ver-rtve-play-juntos/',
 'h': 'Ver RTVE Play juntos a distancia',
 'desc': 'Ved series y programas de RTVE Play a la vez que vuestra pareja, con videollamada junto a la imagen. Extensión gratuita.',
 'intro': '¿Os apetece ver un capítulo juntos pero vivís en ciudades distintas? Con DuoPlay cada uno lo abre en RTVE Play: reproducir, pausar y avanzar van a la par, y os veis al lado del vídeo.',
 'about': ('Cuenta gratuita y menos catálogo fuera', 'Desde el 30 de junio de 2025 RTVE Play pide una cuenta gratuita. Fuera de España se muestra una selección internacional y buena parte del catálogo está bloqueada. DuoPlay no envía el vídeo de una persona a otra ni salta esos bloqueos.'),
 'steps': ('Cómo se hace', [
   ('Instalad DuoPlay', 'en Chrome, Edge, Brave o Arc en los dos ordenadores. Los menús están en inglés (o neerlandés).'),
   ('Iniciad sesión', 'en rtve.es/play, cada uno con su cuenta, y abrid el mismo capítulo.'),
   ('Cread una sala:', 'pulsad “Watch together” o el icono de DuoPlay y luego “Create room”.'),
   ('Enviad el enlace', 'con “Copy link”. Cuando la otra persona entre, dadle al play.')]),
 'tips': ('Qué puede fallar', [
   'Si estáis en países distintos, comprobad antes que los dos veis el mismo título.',
   'Los directos pueden quedar desfasados; elegid contenido a la carta.',
   'Fijaos en la temporada y el número de capítulo.',
   'Usad auriculares para que no haya eco en la llamada.']),
},
},
{
'en': {
 'path': 'guides/watch-svt-play-together/',
 'h': 'Watch SVT Play together while apart',
 'desc': 'Watch Swedish drama and documentaries on SVT Play in sync with someone far away, with video chat. Free extension.',
 'intro': 'Swedish drama with a partner in another town, or with someone you are learning Swedish with: DuoPlay keeps SVT Play in step on both screens.',
 'about': ('Free on the web', 'SVT Play is the free streaming service of Sweden’s public broadcaster. SVT announced in October 2026 that its apps will start requiring a login, but watching on svtplay.se stays possible without one. Some programmes can only be watched in Sweden.'),
 'steps': ('How to set it up', [
   ('Open svtplay.se', 'in Chrome, Edge, Brave or Arc, both of you.'),
   ('Pick the same episode.', 'Check that it plays where you are.'),
   ('Start a room', 'with the “Watch together” button or the DuoPlay icon.'),
   ('Send the link', 'and press play.')]),
 'tips': ('Things that can go wrong', [
   'Outside Sweden sport and many series and films are blocked.',
   'Programmes are online for a limited time.',
   'Live broadcasts may not sync.']),
},
'sv': {
 'path': 'sv/guides/titta-pa-svt-play-tillsammans/',
 'h': 'Titta på SVT Play tillsammans på distans',
 'desc': 'Titta på serier och dokumentärer på SVT Play samtidigt som din partner, med videosamtal bredvid bilden. Gratis tillägg.',
 'intro': 'Vill ni se nästa avsnitt tillsammans men bor i olika städer? Med DuoPlay öppnar ni samma avsnitt på SVT Play: spela, pausa och spola följs åt, och ni ser varandra bredvid bilden.',
 'about': ('Gratis på webben', 'SVT meddelade i oktober 2026 att apparna ska börja kräva inloggning, men på svtplay.se kan man fortsätta titta utan konto. En del program går bara att se i Sverige. DuoPlay skickar inte filmen mellan er och kringgår inga spärrar.'),
 'steps': ('Så gör ni', [
   ('Installera DuoPlay', 'i Chrome, Edge, Brave eller Arc på båda datorerna. Menyerna är på engelska (eller nederländska).'),
   ('Öppna samma avsnitt', 'på svtplay.se.'),
   ('Skapa ett rum:', 'klicka på ”Watch together” eller DuoPlay-ikonen och sedan ”Create room”.'),
   ('Skicka länken', 'med ”Copy link”. När den andra har gått med trycker ni på play.')]),
 'tips': ('Vanliga fallgropar', [
   'Befinner sig någon utomlands: kolla först att programmet går att spela där.',
   'Program ligger bara ute en begränsad tid.',
   'Direktsändningar kan hamna i otakt; välj hellre avsnittet i efterhand.',
   'Använd hörlurar så att ni slipper eko i samtalet.']),
},
},
]
