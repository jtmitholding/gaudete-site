"""Generates the static pages of the Gaudete site (4 languages, 3 pages each).
Run from the repo root: python tools/build.py
Root (/) is French, then /en/, /es/, /it/. Change DOMAIN and EMAIL here only."""
import os

DOMAIN = "gaudete-app.com"
EMAIL = "jtmitholding@gmail.com"
UPDATED = {"fr": "19 novembre 2026", "en": "November 19, 2026", "es": "19 de noviembre de 2026", "it": "19 novembre 2026"}
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
LANGS = ["fr", "en", "es", "it"]
PREFIX = {"fr": "", "en": "en/", "es": "es/", "it": "it/"}

T = {
"fr": dict(
  html="fr", title="Gaudete · Une prière avant le scroll",
  desc="Gaudete bloque les apps qui t'en prennent trop et te propose un temps de prière avant de les ouvrir. Application iPhone catholique.",
  h1="Une prière avant le scroll.", lead="Gaudete est une application toute simple : elle met la prière au cœur de ta vie.",
  verse="« Soyez toujours joyeux. Priez sans cesse. »", verse_src="1 Thessaloniciens 5, 16-17",
  button="Télécharger sur l'App Store", note="Application pour iPhone. Français, anglais, espagnol et italien.",
  how_h="Comment ça marche",
  how=["Tu choisis les apps qui t'en prennent trop, avec Temps d'écran d'Apple.",
       "Chaque fois que tu voudras en ouvrir une, Gaudete te propose un petit temps de prière.",
       "À toi de méditer ou de prier aussi longtemps que tu le souhaites, puis d'appuyer sur « Amen » pour accéder à ton app."],
  plans_h="Gratuit ou Premium",
  free_h="Gratuit", free=["Une app bloquée", "Les 20 citations", "Le Je vous salue Marie"],
  prem_h="Gaudete Premium · 2,99 € par an", prem=["Apps illimitées et groupes d'apps entiers", "Des prières et des versets de la Bible en plus", "Le partage de tes citations en image"],
  priv_h="Ta vie privée", priv="Pas de compte, pas de publicité. Tout reste sur ton iPhone : Gaudete ne collecte aucune donnée sur ton usage.",
  nav_priv="Confidentialité", nav_support="Aide et conditions", nav_home="Accueil",
  p_title="Politique de confidentialité", p_updated="Dernière mise à jour",
  p=[("En bref","Gaudete ne collecte aucune donnée personnelle. Il n'y a ni compte, ni serveur de Gaudete, ni publicité, ni outil de mesure d'audience."),
     ("Ce qui reste sur ton iPhone","Le choix des apps à bloquer (Apple le transmet sous forme de jetons opaques : Gaudete ne connaît ni le nom des apps ni ton usage), la durée d'ouverture, tes citations préférées (le cœur) et la date de ton premier lancement. Ces informations ne quittent jamais ton appareil."),
     ("Temps d'écran","Gaudete utilise la fonction Temps d'écran d'Apple (Family Controls) uniquement pour que tu gères toi-même ton usage de ton propre appareil. Aucune donnée d'usage n'est partagée, vendue ni utilisée pour de la publicité."),
     ("Abonnement","L'achat de Gaudete Premium est géré par Apple (App Store). Gaudete ne reçoit ni ton nom, ni ton moyen de paiement. Il lit seulement, sur ton appareil, si ton abonnement est actif."),
     ("Mises à jour","Gaudete peut télécharger des mises à jour de ses textes et de ses écrans depuis les serveurs d'Expo. Comme pour toute connexion internet, ton adresse IP et la version de l'app sont visibles par ce service. Aucune autre donnée n'est envoyée."),
     ("Enfants","Gaudete ne s'adresse pas spécialement aux enfants et ne collecte aucune donnée sur personne."),
     ("Contact","Pour toute question : "+EMAIL)],
  s_title="Aide et conditions",
  s=[("Contact et assistance","Écris-nous à "+EMAIL+". Nous répondons en général sous quelques jours."),
     ("Débloquer une app","Ouvre l'app bloquée, lis ou dis la prière, puis appuie sur « Amen ». L'app reste ouverte le temps réglé dans Gaudete, puis elle est de nouveau bloquée."),
     ("Restaurer mes achats","Dans Gaudete, touche « Gaudete Premium », puis « Restaurer mes achats », avec le compte Apple qui a acheté l'abonnement."),
     ("Annuler l'abonnement","Réglages de l'iPhone, ton nom, Abonnements, Gaudete. L'abonnement annuel se renouvelle automatiquement, sauf annulation au moins 24 heures avant la fin de la période en cours."),
     ("Conditions d'utilisation","Gaudete est soumis aux conditions d'utilisation standard d'Apple (Licensed Application End User License Agreement) : "+EULA)],
  foot="Gaudete · Réjouissez-vous"),
"en": dict(
  html="en", title="Gaudete · A prayer before you scroll",
  desc="Gaudete blocks the apps that take too much of your time and offers a moment of prayer before you open them. A Catholic iPhone app.",
  h1="A prayer before you scroll.", lead="Gaudete is a very simple app: it puts prayer at the heart of your life.",
  verse="\"Rejoice always. Pray without ceasing.\"", verse_src="1 Thessalonians 5:16-17",
  button="Download on the App Store", note="iPhone app. English, French, Spanish and Italian.",
  how_h="How it works",
  how=["You choose the apps that take too much of your time, with Apple's Screen Time.",
       "Each time you want to open one, Gaudete offers a short moment of prayer.",
       "It is up to you to meditate or pray as long as you wish, then tap \"Amen\" to open your app."],
  plans_h="Free or Premium",
  free_h="Free", free=["One blocked app", "The 20 quotes", "The Hail Mary"],
  prem_h="Gaudete Premium · 2.99 euros a year", prem=["Unlimited apps and whole groups of apps", "Extra prayers and Bible verses", "Sharing your quotes as images"],
  priv_h="Your privacy", priv="No account, no ads. Everything stays on your iPhone: Gaudete collects no data about how you use it.",
  nav_priv="Privacy", nav_support="Help and terms", nav_home="Home",
  p_title="Privacy policy", p_updated="Last updated",
  p=[("In short","Gaudete collects no personal data. There is no account, no Gaudete server, no advertising and no analytics tool."),
     ("What stays on your iPhone","Your choice of apps to block (Apple hands them over as opaque tokens: Gaudete knows neither the names of the apps nor how you use them), the opening time, your favorite quotes (the heart) and the date of your first launch. This information never leaves your device."),
     ("Screen Time","Gaudete uses Apple's Screen Time feature (Family Controls) only so that you can manage the use of your own device yourself. No usage data is shared, sold or used for advertising."),
     ("Subscription","The purchase of Gaudete Premium is handled by Apple (App Store). Gaudete receives neither your name nor your payment method. It only reads, on your device, whether your subscription is active."),
     ("Updates","Gaudete may download updates to its texts and screens from Expo's servers. As with any internet connection, your IP address and the app version are visible to that service. No other data is sent."),
     ("Children","Gaudete is not aimed specifically at children and collects no data about anyone."),
     ("Contact","For any question: "+EMAIL)],
  s_title="Help and terms",
  s=[("Contact and support","Write to us at "+EMAIL+". We usually answer within a few days."),
     ("Unblocking an app","Open the blocked app, read or say the prayer, then tap \"Amen\". The app stays open for the time set in Gaudete, then it is blocked again."),
     ("Restore purchases","In Gaudete, tap \"Gaudete Premium\", then \"Restore purchases\", with the Apple account that bought the subscription."),
     ("Cancel the subscription","iPhone Settings, your name, Subscriptions, Gaudete. The annual subscription renews automatically unless canceled at least 24 hours before the end of the current period."),
     ("Terms of use","Gaudete is covered by Apple's standard Licensed Application End User License Agreement: "+EULA)],
  foot="Gaudete · Rejoice"),
"es": dict(
  html="es", title="Gaudete · Una oración antes del scroll",
  desc="Gaudete bloquea las apps que te quitan demasiado tiempo y te propone un momento de oración antes de abrirlas. Aplicación católica para iPhone.",
  h1="Una oración antes del scroll.", lead="Gaudete es una aplicación muy sencilla: pone la oración en el centro de tu vida.",
  verse="«Estad siempre alegres. Orad sin cesar.»", verse_src="1 Tesalonicenses 5, 16-17",
  button="Descargar en el App Store", note="Aplicación para iPhone. Español, francés, inglés e italiano.",
  how_h="Cómo funciona",
  how=["Tú eliges las apps que te quitan demasiado tiempo, con Tiempo de uso de Apple.",
       "Cada vez que quieras abrir una, Gaudete te propone un breve momento de oración.",
       "Tú decides cuánto tiempo meditar o rezar y luego pulsas «Amén» para abrir tu app."],
  plans_h="Gratis o Premium",
  free_h="Gratis", free=["Una app bloqueada", "Las 20 citas", "El Ave María"],
  prem_h="Gaudete Premium · 2,99 € al año", prem=["Apps ilimitadas y grupos enteros de apps", "Más oraciones y versículos de la Biblia", "Compartir tus citas como imagen"],
  priv_h="Tu privacidad", priv="Sin cuenta, sin anuncios. Todo se queda en tu iPhone: Gaudete no recoge ningún dato sobre cómo lo usas.",
  nav_priv="Privacidad", nav_support="Ayuda y condiciones", nav_home="Inicio",
  p_title="Política de privacidad", p_updated="Última actualización",
  p=[("En resumen","Gaudete no recoge ningún dato personal. No hay cuenta, ni servidor de Gaudete, ni publicidad, ni herramienta de analítica."),
     ("Lo que se queda en tu iPhone","La elección de las apps que bloquear (Apple las entrega como identificadores opacos: Gaudete no conoce ni el nombre de las apps ni cómo las usas), el tiempo de apertura, tus citas favoritas (el corazón) y la fecha de tu primer uso. Esta información nunca sale de tu dispositivo."),
     ("Tiempo de uso","Gaudete utiliza la función Tiempo de uso de Apple (Family Controls) únicamente para que tú mismo gestiones el uso de tu propio dispositivo. Ningún dato de uso se comparte, se vende ni se usa para publicidad."),
     ("Suscripción","La compra de Gaudete Premium la gestiona Apple (App Store). Gaudete no recibe tu nombre ni tu método de pago. Solo lee, en tu dispositivo, si tu suscripción está activa."),
     ("Actualizaciones","Gaudete puede descargar actualizaciones de sus textos y pantallas desde los servidores de Expo. Como en cualquier conexión a internet, tu dirección IP y la versión de la app son visibles para ese servicio. No se envía ningún otro dato."),
     ("Niños","Gaudete no se dirige especialmente a los niños y no recoge datos de nadie."),
     ("Contacto","Para cualquier pregunta: "+EMAIL)],
  s_title="Ayuda y condiciones",
  s=[("Contacto y asistencia","Escríbenos a "+EMAIL+". Solemos responder en pocos días."),
     ("Desbloquear una app","Abre la app bloqueada, lee o di la oración y pulsa «Amén». La app permanece abierta el tiempo que hayas ajustado en Gaudete y después vuelve a bloquearse."),
     ("Restaurar compras","En Gaudete, toca «Gaudete Premium» y después «Restaurar compras», con la cuenta de Apple que compró la suscripción."),
     ("Cancelar la suscripción","Ajustes del iPhone, tu nombre, Suscripciones, Gaudete. La suscripción anual se renueva automáticamente, salvo que la canceles al menos 24 horas antes del final del periodo en curso."),
     ("Condiciones de uso","Gaudete se rige por el contrato de licencia estándar de Apple (Licensed Application End User License Agreement): "+EULA)],
  foot="Gaudete · Alegraos"),
"it": dict(
  html="it", title="Gaudete · Prega prima di scorrere",
  desc="Gaudete blocca le app che ti rubano troppo tempo e ti propone un momento di preghiera prima di aprirle. App cattolica per iPhone.",
  h1="Una preghiera prima di scorrere.", lead="Gaudete è un'app semplicissima: mette la preghiera al centro della tua vita.",
  verse="«State sempre lieti. Pregate senza interruzione.»", verse_src="1 Tessalonicesi 5, 16-17",
  button="Scarica dall'App Store", note="App per iPhone. Italiano, francese, inglese e spagnolo.",
  how_h="Come funziona",
  how=["Scegli le app che ti rubano troppo tempo, con Tempo di utilizzo di Apple.",
       "Ogni volta che vorrai aprirne una, Gaudete ti propone un breve momento di preghiera.",
       "Sta a te meditare o pregare per tutto il tempo che vuoi, poi premi «Amen» per aprire la tua app."],
  plans_h="Gratis o Premium",
  free_h="Gratis", free=["Un'app bloccata", "Le 20 citazioni", "L'Ave Maria"],
  prem_h="Gaudete Premium · 2,99 € all'anno", prem=["App illimitate e interi gruppi di app", "Altre preghiere e versetti della Bibbia", "Condivisione delle tue citazioni come immagine"],
  priv_h="La tua privacy", priv="Nessun account, nessuna pubblicità. Tutto resta sul tuo iPhone: Gaudete non raccoglie alcun dato su come lo usi.",
  nav_priv="Privacy", nav_support="Aiuto e condizioni", nav_home="Home",
  p_title="Informativa sulla privacy", p_updated="Ultimo aggiornamento",
  p=[("In breve","Gaudete non raccoglie alcun dato personale. Non ci sono account, server di Gaudete, pubblicità o strumenti di analisi."),
     ("Cosa resta sul tuo iPhone","La scelta delle app da bloccare (Apple le consegna come identificatori opachi: Gaudete non conosce né il nome delle app né come le usi), il tempo di apertura, le tue citazioni preferite (il cuore) e la data del primo avvio. Queste informazioni non lasciano mai il tuo dispositivo."),
     ("Tempo di utilizzo","Gaudete usa la funzione Tempo di utilizzo di Apple (Family Controls) solo perché tu possa gestire da solo l'uso del tuo dispositivo. Nessun dato d'uso viene condiviso, venduto o usato per la pubblicità."),
     ("Abbonamento","L'acquisto di Gaudete Premium è gestito da Apple (App Store). Gaudete non riceve né il tuo nome né il tuo metodo di pagamento. Legge solo, sul tuo dispositivo, se il tuo abbonamento è attivo."),
     ("Aggiornamenti","Gaudete può scaricare aggiornamenti dei suoi testi e delle sue schermate dai server di Expo. Come in ogni connessione a internet, il tuo indirizzo IP e la versione dell'app sono visibili a quel servizio. Non viene inviato nessun altro dato."),
     ("Minori","Gaudete non si rivolge in modo particolare ai minori e non raccoglie dati su nessuno."),
     ("Contatti","Per qualsiasi domanda: "+EMAIL)],
  s_title="Aiuto e condizioni",
  s=[("Contatti e assistenza","Scrivici a "+EMAIL+". Di solito rispondiamo entro pochi giorni."),
     ("Sbloccare un'app","Apri l'app bloccata, leggi o di' la preghiera, poi premi «Amen». L'app resta aperta per il tempo impostato in Gaudete, poi viene bloccata di nuovo."),
     ("Ripristinare gli acquisti","In Gaudete, tocca «Gaudete Premium», poi «Ripristina acquisti», con l'account Apple che ha acquistato l'abbonamento."),
     ("Annullare l'abbonamento","Impostazioni dell'iPhone, il tuo nome, Abbonamenti, Gaudete. L'abbonamento annuale si rinnova automaticamente, salvo disdetta almeno 24 ore prima della fine del periodo in corso."),
     ("Condizioni d'uso","Gaudete è regolato dal contratto di licenza standard di Apple (Licensed Application End User License Agreement): "+EULA)],
  foot="Gaudete · Rallegratevi"),
}

def head(lang, t, page, title, desc):
    rel = "../" if PREFIX[lang] else ""
    alts = "".join(f'  <link rel="alternate" hreflang="{l}" href="https://{DOMAIN}/{PREFIX[l]}{page}">\n' for l in LANGS)
    alts += f'  <link rel="alternate" hreflang="x-default" href="https://{DOMAIN}/{page}">\n'
    return f'''<!doctype html>
<html lang="{t["html"]}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="https://{DOMAIN}/{PREFIX[lang]}{page}">
{alts}  <meta name="theme-color" content="#F6F3EC">
  <link rel="stylesheet" href="{rel}assets/style.css">
</head>
<body>
  <header class="wrap top">
    <a class="brand" href="./">Gaudete</a>
    <nav class="langs" aria-label="Language">
{"".join(f'      <a href="{"../" if PREFIX[lang] else ""}{PREFIX[l]}{page}" hreflang="{l}"' + (' aria-current="page"' if l == lang else '') + f'>{l.upper()}</a>' + chr(10) for l in LANGS)}    </nav>
  </header>
'''

def foot(lang, t):
    return f'''  <footer class="wrap">
    <a href="./">{t["nav_home"]}</a><a href="privacy.html">{t["nav_priv"]}</a><a href="support.html">{t["nav_support"]}</a><a href="mailto:{EMAIL}">{EMAIL}</a>
    <p>{t["foot"]}</p>
  </footer>
</body>
</html>
'''

def li(items): return "".join(f"<li>{i}</li>" for i in items)

def landing(lang, t):
    rel = "../" if PREFIX[lang] else ""
    return head(lang, t, "", t["title"], t["desc"]) + f'''
  <main>
    <section class="wrap hero">
      <div>
        <h1>{t["h1"]}</h1>
        <p class="lead">{t["lead"]}</p>
        <p class="verse">{t["verse"]}<small>{t["verse_src"]}</small></p>
        <p><a class="button" href="https://apps.apple.com/app/gaudete/id6833888017">{t["button"]}</a></p>
        <p class="note">{t["note"]}</p>
      </div>
      <div class="phone"><img src="{rel}assets/img/welcome.webp" width="300" height="650" alt="Gaudete"></div>
    </section>
    <section class="wrap">
      <h2>{t["how_h"]}</h2>
      <ol class="list">{li(t["how"])}</ol>
    </section>
    <section class="wrap">
      <h2>{t["plans_h"]}</h2>
      <div class="cards">
        <div class="card"><h3>{t["free_h"]}</h3><ul class="list">{li(t["free"])}</ul></div>
        <div class="card"><h3>{t["prem_h"]}</h3><ul class="list">{li(t["prem"])}</ul></div>
      </div>
    </section>
    <section class="wrap">
      <h2>{t["priv_h"]}</h2>
      <p>{t["priv"]} <a href="privacy.html">{t["nav_priv"]}</a></p>
    </section>
  </main>
''' + foot(lang, t)

def doc(lang, t, page, title, blocks, updated=False):
    body = "".join(f"<h2>{h}</h2><p>{p.replace(EULA, f'<a href={chr(34)}{EULA}{chr(34)}>{EULA}</a>')}</p>" for h, p in blocks)
    upd = f'<p class="note">{t["p_updated"]} : {UPDATED[lang]}</p>' if updated else ""
    return head(lang, t, page, f"{title} · Gaudete", t["desc"]) + f'''
  <main class="wrap doc">
    <h1>{title}</h1>
    {upd}
    {body}
  </main>
''' + foot(lang, t)

for lang in LANGS:
    t = T[lang]
    d = PREFIX[lang].rstrip("/") or "."
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(landing(lang, t))
    open(os.path.join(d, "privacy.html"), "w", encoding="utf-8").write(doc(lang, t, "privacy.html", t["p_title"], t["p"], True))
    open(os.path.join(d, "support.html"), "w", encoding="utf-8").write(doc(lang, t, "support.html", t["s_title"], t["s"]))
open("CNAME", "w").write(DOMAIN + "\n")
open("README.md", "w", encoding="utf-8").write(f"""# {DOMAIN}

Public site of Gaudete (Catholic digital-fasting iPhone app): landing, privacy policy and help/terms in French (`/`), English (`/en/`), Spanish (`/es/`) and Italian (`/it/`). Plain HTML and CSS, served by GitHub Pages from `main`. The app itself lives in the private repo `jtmitholding/gaudete`.

Pages are generated: edit `tools/build.py` and run `python tools/build.py`. Domain and contact address are set at the top of that file. The privacy text must say the same as what the app really does (no account, no server, no analytics). Source Serif 4 font: SIL Open Font License 1.1.
""")
print("ok")
