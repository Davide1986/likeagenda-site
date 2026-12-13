import os, html
OUT=os.path.expanduser("~/Desktop/likeagenda-site")
EMAIL="davide@nolotech.it"
CSS="""
:root{--paper:#F6F0E3;--ink:#2A231C;--ink2:#6B5F52;--gold:#B8913F;--rule:#E3D8C3;--leather:#1E1915}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--leather);color:var(--ink);font:17px/1.6 -apple-system,BlinkMacSystemFont,"Helvetica Neue",Arial,sans-serif}
.sheet{max-width:820px;margin:28px auto;background:var(--paper);border-radius:22px;padding:44px 48px 36px;box-shadow:0 12px 40px rgba(0,0,0,.45)}
@media(max-width:640px){.sheet{margin:10px;padding:26px 20px;border-radius:16px}}
header{display:flex;justify-content:space-between;align-items:baseline;gap:12px;flex-wrap:wrap;border-bottom:2px solid var(--gold);padding-bottom:14px;margin-bottom:22px}
.brand{font-family:"Snell Roundhand","Apple Chancery",cursive,Georgia,serif;font-size:38px;color:var(--gold);text-decoration:none}
nav a{color:var(--ink2);text-decoration:none;margin-left:14px;font-size:15px}nav a:hover,nav a[aria-current]{color:var(--ink);text-decoration:underline}
h1{font-family:Georgia,"Times New Roman",serif;font-size:32px;line-height:1.2;margin:.2em 0 .4em}
h2{font-family:Georgia,serif;font-size:22px;margin:1.6em 0 .4em}
p,li{color:var(--ink)}.muted{color:var(--ink2);font-size:15px}
table{border-collapse:collapse;width:100%;font-size:15px;margin:.6em 0}th,td{border-bottom:1px solid var(--rule);text-align:left;padding:8px 6px;vertical-align:top}th{color:var(--ink2);font-weight:600}
.box{background:#FBF6EC;border:1px solid var(--rule);border-radius:14px;padding:14px 18px}
a{color:#2F5FB3}footer{margin-top:34px;border-top:1px solid var(--rule);padding-top:12px;font-size:14px;color:var(--ink2);display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px}
"""
def page(fname, lang, title, nav, body, other):
    links=" ".join(f'<a href="{h}"{" aria-current=\"page\"" if h==fname else ""}>{t}</a>' for h,t in nav)
    lt,lh=other
    doc=f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · LikeAgenda</title><meta name="description" content="LikeAgenda — {html.escape(title)}">
<style>{CSS}</style></head><body><main class="sheet">
<header><a class="brand" href="{'index.html' if lang=='it' else 'index-en.html'}">LikeAgenda</a><nav>{links} <a href="{lh}" hreflang="{'en' if lang=='it' else 'it'}">{lt}</a></nav></header>
{body}
<footer><span>© 2026 Davide De Rubeis</span><span><a href="mailto:{EMAIL}">{EMAIL}</a></span></footer>
</main></body></html>
"""
    open(os.path.join(OUT,fname),"w").write(doc)

NAV_IT=[("index.html","Home"),("privacy.html","Privacy"),("supporto.html","Assistenza")]
NAV_EN=[("index-en.html","Home"),("privacy-en.html","Privacy"),("support-en.html","Support")]

page("index.html","it","L'agenda su iPad e iPhone",NAV_IT,f"""
<h1>Carta, penna e calendario sullo stesso foglio.</h1>
<p>LikeAgenda è un'agenda per iPad e iPhone che si scrive a mano con Apple Pencil, come un'agenda di carta elegante, con gli appuntamenti del calendario di iOS sulla stessa pagina.</p>
<div class="box"><p><strong>Privacy prima di tutto.</strong> Nessun account, nessuna pubblicità, nessun tracciamento: le tue pagine restano sul tuo dispositivo (e, solo se lo attivi, nel tuo iCloud).</p></div>
<h2>Pagine utili</h2><ul><li><a href="privacy.html">Informativa sulla privacy</a></li><li><a href="supporto.html">Assistenza e domande frequenti</a></li></ul>
""",("English","index-en.html"))
page("index-en.html","en","The planner for iPad and iPhone",NAV_EN,f"""
<h1>Paper, pen and calendar on the same page.</h1>
<p>LikeAgenda is a planner for iPad and iPhone that you write by hand with Apple Pencil, like an elegant paper diary, with your iOS calendar events on the same page.</p>
<div class="box"><p><strong>Privacy first.</strong> No account, no ads, no tracking: your pages stay on your device (and, only if you turn it on, in your iCloud).</p></div>
<h2>Useful pages</h2><ul><li><a href="privacy-en.html">Privacy policy</a></li><li><a href="support-en.html">Support and FAQ</a></li></ul>
""",("Italiano","index.html"))

PRIV_IT=f"""
<h1>Informativa sulla privacy</h1><p class="muted">Ultimo aggiornamento: 13 dicembre 2026</p>
<p>LikeAgenda è un'app per iPad e iPhone sviluppata da Davide De Rubeis ("lo sviluppatore"), titolare del trattamento. Questa informativa spiega quali dati usa l'app e come.</p>
<div class="box"><ul>
<li><strong>Lo sviluppatore non raccoglie alcun dato.</strong> L'app non ha server propri, non richiede account e non contiene pubblicità, strumenti di analisi o tracciamento.</li>
<li>I tuoi contenuti restano <strong>sul tuo dispositivo</strong> e nei servizi Apple che scegli tu.</li>
<li>Riconoscimento della scrittura, lettura dei biglietti da visita e dettatura avvengono <strong>sul dispositivo</strong> (la dettatura tramite Apple solo con il tuo consenso).</li></ul></div>
<h2>Dati trattati sul dispositivo</h2>
<table><tr><th>Dato</th><th>Uso</th><th>Dove resta</th></tr>
<tr><td>Pagine dell'agenda (scrittura a mano, testi, post-it, foto, allegati, impostazioni)</td><td>Mostrare e salvare la tua agenda</td><td>Nella memoria dell'app sul dispositivo</td></tr>
<tr><td>Calendari e appuntamenti <em>(solo con il tuo permesso)</em></td><td>Mostrare, creare e modificare appuntamenti sul foglio</td><td>Nei calendari di iOS configurati da te</td></tr>
<tr><td>Promemoria <em>(solo con il tuo permesso)</em></td><td>Creare e mostrare promemoria</td><td>Nell'app Promemoria di iOS</td></tr>
<tr><td>Fotocamera <em>(solo con il tuo permesso, quando la usi)</em></td><td>Scansionare biglietti da visita</td><td>L'immagine resta nell'app; il testo è letto sul dispositivo (Apple Vision)</td></tr>
<tr><td>Foto e file <em>(solo quelli che scegli)</em></td><td>Aggiungere foto, immagini e PDF alle pagine o alla Rubrica</td><td>Nell'app sul dispositivo</td></tr>
<tr><td>Microfono e riconoscimento vocale <em>(solo con il tuo permesso)</em></td><td>Trasformare una nota vocale in testo, promemoria o appuntamento</td><td>Sul dispositivo. Solo se il dispositivo non ha l'italiano e <strong>tu lo consenti</strong>, l'audio viene inviato ad Apple per la trascrizione (revocabile in Impostazioni ▸ Privacy). L'audio non viene mai salvato né ricevuto dallo sviluppatore</td></tr>
<tr><td>Contatti <em>(solo quando confermi tu)</em></td><td>Salvare un biglietto da visita nei Contatti di iOS</td><td>Nei Contatti di iOS</td></tr>
<tr><td>Libreria foto (solo aggiunta)</td><td>Salvare una pagina esportata come immagine</td><td>Nella tua libreria foto</td></tr>
<tr><td>Notifiche <em>(solo se le attivi)</em></td><td>Riepilogo quotidiano e promemoria di scrittura</td><td>Notifiche locali generate sul dispositivo</td></tr></table>
<p>Dove disponibile, l'app può usare i modelli di Apple Intelligence <strong>sul dispositivo</strong> per capire le note vocali; nessun dato viene inviato allo sviluppatore.</p>
<h2>Sincronizzazione iCloud (facoltativa)</h2>
<p>Se attivi la sincronizzazione, le tue pagine vengono salvate nel <strong>tuo database privato iCloud</strong> (Apple CloudKit), per vederle sugli altri tuoi dispositivi. Lo sviluppatore non può accedervi. Puoi disattivarla in qualsiasi momento ed eliminare la copia in iCloud dall'app. Gli appuntamenti seguono il calendario di iOS e non vengono copiati.</p>
<h2>Anteprime dei link</h2>
<p>Quando alleghi un link a una pagina, l'app si collega <strong>direttamente a quel sito</strong> (come farebbe un browser) per scaricarne titolo e immagine di anteprima. Il sito può quindi vedere l'indirizzo IP del dispositivo, secondo la propria informativa. Aprendo il link si usa il tuo browser predefinito.</p>
<h2>Backup, esportazione e condivisione</h2>
<p>Backup, PDF e immagini vengono creati <strong>solo quando li richiedi</strong> e salvati o inviati dove scegli tu (File, AirDrop, Mail, WhatsApp, Telegram, ecc.). Le pagine condivise possono riportare la dicitura "Condiviso con LikeAgenda", che puoi disattivare. Se imposti una password, il backup è cifrato con AES-256-GCM; senza password il file non è cifrato: conservalo in un luogo sicuro.</p>
<h2>Servizi Apple</h2><p>I dati gestiti da iCloud, Calendario, Promemoria, Contatti e Foto sono trattati da Apple secondo la sua informativa privacy.</p>
<h2>Minori</h2><p>L'app non raccoglie dati di nessun utente, inclusi i minori.</p>
<h2>I tuoi diritti</h2><p>Puoi revocare in ogni momento i permessi (Impostazioni di iOS ▸ LikeAgenda), disattivare la sincronizzazione e cancellare tutti i dati eliminando l'app. Poiché lo sviluppatore non possiede i tuoi dati, non ci sono dati da consultare, correggere o cancellare presso di lui. Per qualsiasi domanda puoi scrivere al contatto qui sotto.</p>
<h2>Modifiche</h2><p>Eventuali modifiche saranno pubblicate su questa pagina con la nuova data.</p>
<h2>Contatti</h2><p>Titolare: Davide De Rubeis — <a href="mailto:{EMAIL}">{EMAIL}</a></p>
"""
PRIV_EN=f"""
<h1>Privacy policy</h1><p class="muted">Last updated: December 13, 2026</p>
<p>LikeAgenda is an iPad and iPhone app developed by Davide De Rubeis ("the developer"), the data controller. This policy explains what data the app uses and how.</p>
<div class="box"><ul>
<li><strong>The developer collects no data.</strong> The app has no servers of its own, requires no account and contains no advertising, analytics or tracking.</li>
<li>Your content stays <strong>on your device</strong> and in the Apple services you choose.</li>
<li>Handwriting recognition, business card reading and dictation happen <strong>on the device</strong> (dictation via Apple only with your consent).</li></ul></div>
<h2>Data processed on your device</h2>
<table><tr><th>Data</th><th>Purpose</th><th>Where it stays</th></tr>
<tr><td>Planner pages (handwriting, text, sticky notes, photos, attachments, settings)</td><td>Show and save your planner</td><td>In the app's storage on your device</td></tr>
<tr><td>Calendars and events <em>(only with your permission)</em></td><td>Show, create and edit events on the page</td><td>In the iOS calendars you set up</td></tr>
<tr><td>Reminders <em>(only with your permission)</em></td><td>Create and show reminders</td><td>In the iOS Reminders app</td></tr>
<tr><td>Camera <em>(only with your permission, when you use it)</em></td><td>Scan business cards</td><td>The image stays in the app; text is read on device (Apple Vision)</td></tr>
<tr><td>Photos and files <em>(only the ones you pick)</em></td><td>Add photos, images and PDFs to pages or to Contacts book</td><td>In the app on your device</td></tr>
<tr><td>Microphone and speech recognition <em>(only with your permission)</em></td><td>Turn a voice note into text, a reminder or an event</td><td>On device. Only if the device has no Italian model and <strong>you allow it</strong>, the audio is sent to Apple for transcription (revocable in Settings ▸ Privacy). Audio is never saved or received by the developer</td></tr>
<tr><td>Contacts <em>(only when you confirm)</em></td><td>Save a business card to iOS Contacts</td><td>In iOS Contacts</td></tr>
<tr><td>Photo library (add-only)</td><td>Save an exported page as an image</td><td>In your photo library</td></tr>
<tr><td>Notifications <em>(only if you turn them on)</em></td><td>Daily summary and writing reminder</td><td>Local notifications generated on the device</td></tr></table>
<p>Where available, the app may use Apple Intelligence models <strong>on device</strong> to understand voice notes; no data is sent to the developer.</p>
<h2>iCloud sync (optional)</h2>
<p>If you turn on sync, your pages are stored in <strong>your private iCloud database</strong> (Apple CloudKit) so you can see them on your other devices. The developer cannot access it. You can turn it off at any time and delete the iCloud copy from the app. Events follow your iOS calendar and are not copied.</p>
<h2>Link previews</h2>
<p>When you attach a link to a page, the app connects <strong>directly to that website</strong> (as a browser would) to fetch its title and preview image. The website may therefore see your device's IP address, under its own policy. Opening the link uses your default browser.</p>
<h2>Backup, export and sharing</h2>
<p>Backups, PDFs and images are created <strong>only when you ask</strong> and saved or sent where you choose (Files, AirDrop, Mail, WhatsApp, Telegram, etc.). Shared pages may carry the line "Shared with LikeAgenda", which you can turn off. With a password the backup is encrypted with AES-256-GCM; without one the file is not encrypted: keep it somewhere safe.</p>
<h2>Apple services</h2><p>Data handled by iCloud, Calendar, Reminders, Contacts and Photos is processed by Apple under its privacy policy.</p>
<h2>Children</h2><p>The app collects no data from any user, including children.</p>
<h2>Your rights</h2><p>You can revoke permissions at any time (iOS Settings ▸ LikeAgenda), turn off sync and delete all data by deleting the app. Since the developer holds none of your data, there is nothing to access, correct or delete on the developer's side. For any question, write to the contact below.</p>
<h2>Changes</h2><p>Any change will be published on this page with the new date.</p>
<h2>Contact</h2><p>Controller: Davide De Rubeis — <a href="mailto:{EMAIL}">{EMAIL}</a></p>
"""
page("privacy.html","it","Informativa sulla privacy",NAV_IT,PRIV_IT,("English","privacy-en.html"))
page("privacy-en.html","en","Privacy policy",NAV_EN,PRIV_EN,("Italiano","privacy.html"))

SUP_IT=f"""
<h1>Assistenza</h1>
<div class="box"><p>Hai una domanda o un problema? Scrivi a <a href="mailto:{EMAIL}?subject=LikeAgenda%20-%20Assistenza">{EMAIL}</a>. Di solito rispondiamo entro pochi giorni.<br>
Indica il modello di iPad o iPhone, la versione di iOS e cosa stavi facendo. Non inviare password o dati sensibili.</p></div>
<h2>Domande frequenti</h2>
<p><strong>Non vedo i miei appuntamenti.</strong><br>Impostazioni di iOS ▸ LikeAgenda ▸ Calendari ▸ Accesso completo. Poi in LikeAgenda ▸ Calendari scegli quali mostrare.</p>
<p><strong>Posso scrivere senza Apple Pencil?</strong><br>Sì: Impostazioni ▸ Scrittura ▸ "Disegna anche con il dito". In alternativa usa la modalità Tastiera.</p>
<p><strong>Come cambio carta, orari o penna?</strong><br>Dalle Impostazioni, oppure rifai la configurazione iniziale con Impostazioni ▸ "Configura di nuovo l'agenda".</p>
<p><strong>Come sincronizzo con gli altri miei dispositivi?</strong><br>Attiva la sincronizzazione iCloud nella sezione Sincronizzazione. È facoltativa e puoi disattivarla quando vuoi.</p>
<p><strong>Come sposto la mia agenda su un nuovo dispositivo?</strong><br>Backup ▸ Crea backup, salva il file (per esempio in iCloud Drive) e sul nuovo dispositivo Backup ▸ Ripristina. Imposta una password per cifrare il backup.</p>
<p><strong>Come condivido una pagina?</strong><br>Dalla pagina del giorno usa Condividi: immagine JPG o PDF ricercabile, da inviare con Messaggi, Mail, WhatsApp, Telegram e altre app.</p>
<p><strong>I miei dati vengono inviati a qualcuno?</strong><br>No. Leggi l'<a href="privacy.html">informativa sulla privacy</a>.</p>
"""
SUP_EN=f"""
<h1>Support</h1>
<div class="box"><p>Questions or problems? Write to <a href="mailto:{EMAIL}?subject=LikeAgenda%20-%20Support">{EMAIL}</a>. We usually reply within a few days.<br>
Include your iPad or iPhone model, iOS version and what you were doing. Do not send passwords or sensitive data.</p></div>
<h2>Frequently asked questions</h2>
<p><strong>I can't see my events.</strong><br>iOS Settings ▸ LikeAgenda ▸ Calendars ▸ Full Access. Then in LikeAgenda ▸ Calendars choose which ones to show.</p>
<p><strong>Can I write without Apple Pencil?</strong><br>Yes: Settings ▸ Writing ▸ "Draw with finger too". Or use Keyboard mode.</p>
<p><strong>How do I change paper, hours or pen?</strong><br>In Settings, or run the initial setup again with Settings ▸ "Set up the planner again".</p>
<p><strong>How do I sync with my other devices?</strong><br>Turn on iCloud sync in the Sync section. It is optional and you can turn it off at any time.</p>
<p><strong>How do I move my planner to a new device?</strong><br>Backup ▸ Create backup, save the file (e.g. in iCloud Drive) and on the new device Backup ▸ Restore. Set a password to encrypt the backup.</p>
<p><strong>How do I share a page?</strong><br>From the day page use Share: JPG image or searchable PDF, to send with Messages, Mail, WhatsApp, Telegram and other apps.</p>
<p><strong>Is my data sent to anyone?</strong><br>No. Read the <a href="privacy-en.html">privacy policy</a>.</p>
"""
page("supporto.html","it","Assistenza",NAV_IT,SUP_IT,("English","support-en.html"))
page("support-en.html","en","Support",NAV_EN,SUP_EN,("Italiano","supporto.html"))
open(os.path.join(OUT,".nojekyll"),"w").write("")
open(os.path.join(OUT,"README.md"),"w").write("# LikeAgenda — sito pubblico\n\nSolo le pagine pubbliche (privacy e assistenza) dell'app LikeAgenda. Il codice dell'app non è qui.\n\n- Privacy: privacy.html / privacy-en.html\n- Assistenza: supporto.html / support-en.html\n")
