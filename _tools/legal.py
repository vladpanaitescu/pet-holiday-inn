"""Generează paginile legale (termeni.html, confidentialitate.html) pe șablonul paginii de regulament
și pune subsolul cu datele firmei + SAL pe toate paginile secundare.
python3 _tools/legal.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UPDATED = "17 noiembrie 2026"

FIRMA = {
    "nume": "PET HOLIDAY INN S.R.L.",
    "sediu": "Jud. Ilfov, Oraș Măgurele, Str. Pârâului nr. 5",
    "cui": "53104720",
    "rc": "J2025096745004",
    "euid": "ROONRC.J2025096745004",
    "tel": "0778 393 527",
    "tel_href": "+40778393527",
    "email": "petholidayinn@gmail.com",
}

# subsol comun pentru paginile secundare (regulament, termeni, confidențialitate)
FOOT = f"""  <footer class="foot">
    <div class="foot__ribbon">Pet Holiday – hotelul unde vacanța patrupezilor devine realitate!</div>
    <div class="wrap foot__legal">
      <div class="foot__company"><b>{FIRMA['nume']}</b> · CUI {FIRMA['cui']} · Nr. Reg. Com. {FIRMA['rc']}<br>Sediu: {FIRMA['sediu']} · <a href="tel:{FIRMA['tel_href']}">{FIRMA['tel']}</a> · <a href="mailto:{FIRMA['email']}">{FIRMA['email']}</a></div>
      <nav class="foot__links"><a href="regulament.html">Regulament</a><a href="termeni.html">Termeni și condiții</a><a href="confidentialitate.html">Confidențialitate</a></nav>
      <a class="foot__sal" href="https://reclamatiisal.anpc.ro/" target="_blank" rel="noopener"><img src="assets/img/anpc-sal.png" alt="ANPC – Soluționarea alternativă a litigiilor" width="250" height="62"></a>
    </div>
    <div class="wrap foot__bottom"><span>© 2026 {FIRMA['nume']}. Toate drepturile rezervate.</span><a href="index.html" class="totop">Înapoi la site</a></div>
  </footer>"""


def page(slug, title, desc, eyebrow, h1, lead, toc, body):
    toc_html = "\n".join(f'      <a href="#{i}">{t}</a>' for i, t in toc)
    return f"""<!doctype html>
<html lang="ro">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{title} – Pet Holiday | Măgurele, Ilfov</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#1b2b18">
  <link rel="icon" type="image/png" sizes="64x64" href="assets/img/favicon-pet-holiday-64.png"><link rel="icon" type="image/png" sizes="192x192" href="assets/img/favicon-pet-holiday-192.png"><link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
  <link rel="stylesheet" href="assets/fonts.css">
  <link rel="stylesheet" href="styles.css?v=22">
</head>
<body class="page-rules">
  <svg width="0" height="0" style="position:absolute" aria-hidden="true">
    <symbol id="i-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
  </svg>

  <header class="rules-top">
    <div class="wrap">
      <div class="rules-bar">
        <a class="brand" href="index.html" aria-label="Pet Holiday – acasă">
          <img class="logo-full" src="assets/img/logo-client.webp" alt="Pet Holiday" width="51" height="64">
          <span class="brand__txt"><b>Pet Holiday</b><small>Hotel pentru animale</small></span>
        </a>
        <a class="btn btn--gold" href="index.html#contact"><span>Rezervă acum</span></a>
      </div>
      <a class="rules-bar__back" href="index.html"><svg class="ic"><use href="#i-arrow"/></svg>Înapoi la site</a>
      <p class="eyebrow eyebrow--light" style="margin-top:28px">{eyebrow}</p>
      <h1>{h1}</h1>
      <p>{lead}</p>
      <p style="margin-top:12px;font-size:14px;opacity:.7">Ultima actualizare: {UPDATED}</p>
    </div>
  </header>

  <main class="wrap rules">
    <nav class="rules__toc" aria-label="Cuprins">
      <b>Cuprins</b>
{toc_html}
    </nav>

    <div class="rules__body">
{body}
    </div>
  </main>

{FOOT}

  <script>
    const links = [...document.querySelectorAll(".rules__toc a")];
    const io = new IntersectionObserver(es => es.forEach(e => {{
      if (e.isIntersecting) links.forEach(l => l.classList.toggle("is-active", l.getAttribute("href") === "#" + e.target.id));
    }}), {{ rootMargin: "-30% 0px -60% 0px" }});
    document.querySelectorAll(".rule").forEach(s => io.observe(s));
  </script>
</body>
</html>
"""


def sec(i, n, title, html):
    return f'      <section class="rule" id="{i}">\n        <h2><span>{n:02d}</span>{title}</h2>\n{html}\n      </section>\n'


F = FIRMA
IDENT = f"""        <div class="callout">
          <p><b>{F['nume']}</b><br>Sediu social: {F['sediu']}<br>CUI: {F['cui']}<br>Nr. de ordine în Registrul Comerțului: {F['rc']}<br>EUID: {F['euid']}<br>Telefon / WhatsApp: {F['tel']} · E-mail: {F['email']}</p>
        </div>"""

# ---------------- TERMENI ȘI CONDIȚII ----------------
T = [
    ("furnizor", "Cine suntem", IDENT + """
        <p>Site-ul petholidayinn.ro și serviciile de cazare pentru animale de companie „Pet Holiday” sunt oferite de societatea de mai sus (denumită în continuare „Pet Holiday” sau „noi”). Persoana care solicită o rezervare este denumită „clientul” sau „proprietarul”.</p>"""),
    ("obiect", "Ce se aplică", """
        <p>Acești termeni stabilesc condițiile de folosire a site-ului și modul în care se fac rezervările pentru serviciile Pet Holiday: cazare pentru câini și pisici. Solicitările speciale (tratamente, îngrijire suplimentară, ajutor cu transportul) se discută individual, telefonic, înainte de confirmarea rezervării.</p>
        <p>Condițiile concrete ale cazării (vaccinuri și acte obligatorii, ce trebuie adus, tratamente, comportament, anulare, program, supraveghere și situații de urgență) sunt descrise în <a href="regulament.html">Regulamentul de cazare</a>, care face parte integrantă din acești termeni.</p>"""),
    ("rezervare", "Cum se face o rezervare", """
        <ul>
          <li>Formularul de pe site <b>nu încheie o rezervare</b>. El pregătește un mesaj pe WhatsApp, pe care clientul îl trimite către noi. Cererea poate fi făcută și telefonic sau pe e-mail.</li>
          <li>Răspundem cu disponibilitatea pentru perioada cerută și cu suma de plată. Rezervarea este <b>confirmată</b> doar după ce noi o acceptăm și clientul achită avansul.</li>
          <li>Prin trimiterea cererii, clientul declară că informațiile despre animal (vaccinuri, afecțiuni, tratamente, comportament) sunt complete și corecte.</li>
        </ul>"""),
    ("preturi", "Prețuri și plată", """
        <p>Tarifele sunt cele afișate pe site și în Regulament, exprimate în lei, pentru fiecare noapte de cazare. Estimarea afișată în formular este orientativă; suma finală este cea comunicată la confirmarea rezervării.</p>
        <p>Pentru confirmare se achită un avans egal cu contravaloarea primelor două nopți (sau a unei nopți, dacă rezervarea este pentru o singură noapte). Restul se achită la check-in sau la check-out, conform celor stabilite la confirmare. Modalitatea de plată (numerar, transfer bancar sau alta disponibilă) se comunică la confirmarea rezervării.</p>
        <p>Sosirea sau plecarea în afara intervalelor standard se taxează conform Regulamentului. Pentru solicitările speciale discutate individual, costul, dacă există, se comunică telefonic, înainte de confirmarea rezervării.</p>"""),
    ("anulare", "Anulare și dreptul de retragere", """
        <p>Anularea, modificarea sau neprezentarea sunt tratate conform secțiunii 7 din <a href="regulament.html#anulare">Regulament</a>: avansul este nerambursabil și nu poate fi reportat.</p>
        <div class="callout"><p>Serviciile Pet Holiday sunt servicii de cazare prestate la o dată sau într-o perioadă determinată. Conform art. 16 lit. l) din OUG nr. 34/2014 privind drepturile consumatorilor, <b>dreptul de retragere de 14 zile nu se aplică</b> acestor servicii.</p></div>"""),
    ("obligatii", "Obligațiile clientului", """
        <ul>
          <li>să respecte condițiile obligatorii de cazare și să prezinte carnetul de sănătate în original la check-in;</li>
          <li>să ne informeze, înainte de rezervare, despre orice afecțiune, tratament sau comportament (agresivitate, reactivitate, comportament distructiv) al animalului;</li>
          <li>să furnizeze un număr de telefon la care poate fi contactat pe toată durata cazării, precum și, opțional, al unei persoane desemnate pentru urgențe;</li>
          <li>să achite serviciile și eventualele daune provocate de animal, conform Regulamentului.</li>
        </ul>"""),
    ("raspundere", "Răspundere", """
        <p>Ne asumăm îngrijirea atentă a animalelor cazate, în limita serviciilor descrise în Regulament. Clientul ia la cunoștință că supravegherea pe timpul nopții se face prin camere video, fără prezență fizică permanentă, și că Pet Holiday nu este o unitate de spitalizare sau de monitorizare medicală permanentă.</p>
        <p>Nu răspundem pentru consecințele unor informații incomplete sau incorecte furnizate de client despre starea de sănătate sau comportamentul animalului. Procedura în caz de urgență medicală și suportarea costurilor sunt descrise în secțiunea 11.3 din Regulament.</p>"""),
    ("site", "Folosirea site-ului", """
        <p>Conținutul site-ului (texte, fotografii, ilustrații, logo) aparține Pet Holiday și nu poate fi copiat sau folosit în scop comercial fără acordul nostru scris. Informațiile de pe site sunt actualizate periodic; în caz de neconcordanță, prevalează cele comunicate la confirmarea rezervării.</p>
        <p>Modul în care prelucrăm datele personale este descris în <a href="confidentialitate.html">Politica de confidențialitate</a>.</p>"""),
    ("litigii", "Reclamații și litigii", """
        <p>Pentru orice nemulțumire, vă rugăm să ne contactați întâi la telefon, WhatsApp sau e-mail; răspundem în cel mai scurt timp, de regulă în maximum 30 de zile.</p>
        <p>Dacă nu ajungem la o soluție, consumatorii se pot adresa Autorității Naționale pentru Protecția Consumatorilor (ANPC), inclusiv prin procedura de soluționare alternativă a litigiilor (SAL): <a href="https://reclamatiisal.anpc.ro/" target="_blank" rel="noopener">reclamatiisal.anpc.ro</a>, sau instanțelor competente din România.</p>
        <p>Acești termeni sunt guvernați de legea română. Îi putem actualiza periodic; versiunea aplicabilă unei rezervări este cea în vigoare la data confirmării ei.</p>"""),
]
terms_body = "".join(sec(i, n + 1, t, h) for n, (i, t, h) in enumerate(T))
(ROOT / "termeni.html").write_text(page(
    "termeni", "Termeni și condiții",
    "Termenii și condițiile Pet Holiday Inn S.R.L.: cum se face o rezervare, prețuri, avans, anulare, răspundere și reclamații.",
    "Informații legale", "Termeni și condiții",
    "Condițiile în care oferim serviciile Pet Holiday și în care poate fi folosit acest site. Vă rugăm să le citiți împreună cu Regulamentul de cazare.",
    [(i, f"{n + 1}. {t}") for n, (i, t, _) in enumerate(T)], terms_body))

# ---------------- POLITICA DE CONFIDENȚIALITATE ----------------
C = [
    ("operator", "Cine prelucrează datele", IDENT + """
        <p>Suntem operatorul datelor dumneavoastră cu caracter personal, în sensul Regulamentului (UE) 2016/679 (GDPR). Pentru orice întrebare despre datele personale ne puteți scrie la adresa de e-mail de mai sus.</p>"""),
    ("date", "Ce date prelucrăm", """
        <ul>
          <li><b>Date de identificare și contact:</b> nume, telefon, e-mail, iar opțional telefonul unei persoane desemnate pentru urgențe;</li>
          <li><b>Date despre rezervare:</b> perioada, tipul de cazare, solicitările speciale discutate cu noi, plăți;</li>
          <li><b>Date despre animal:</b> specie, nume, rasă, vârstă, vaccinuri și deparazitări, afecțiuni și tratamente, comportament. Acestea privesc animalul, nu persoana, dar le tratăm cu aceeași grijă;</li>
          <li><b>Mesajele</b> pe care ni le trimiteți pe WhatsApp, telefon sau e-mail.</li>
        </ul>
        <p>Site-ul nu folosește conturi de utilizator, cookie-uri de marketing sau instrumente de analiză a traficului.</p>"""),
    ("scop", "De ce și pe ce temei", """
        <ul>
          <li><b>Pentru a răspunde cererii și a pregăti rezervarea</b> – demersuri înainte de încheierea contractului (art. 6 alin. 1 lit. b GDPR);</li>
          <li><b>Pentru prestarea serviciului</b> (cazare, solicitări speciale convenite, contactarea dumneavoastră în caz de urgență) – executarea contractului (art. 6 alin. 1 lit. b);</li>
          <li><b>Pentru facturare și evidențe contabile</b> – obligație legală (art. 6 alin. 1 lit. c);</li>
          <li><b>Pentru apărarea drepturilor noastre</b> în caz de litigiu – interes legitim (art. 6 alin. 1 lit. f).</li>
        </ul>
        <p>Nu folosim datele pentru publicitate și nu le vindem nimănui.</p>"""),
    ("destinatari", "Cui transmitem datele", """
        <ul>
          <li><b>WhatsApp (Meta Platforms)</b> – formularul de pe site deschide WhatsApp cu mesajul completat; mesajul este trimis de dumneavoastră prin serviciul WhatsApp, conform politicii acestuia;</li>
          <li><b>Google</b> – doar dacă alegeți să încărcați harta de pe site (vezi secțiunea „Cookie-uri”);</li>
          <li><b>Cabinetul veterinar</b> la care transportăm animalul în caz de urgență, în măsura necesară îngrijirii lui;</li>
          <li><b>Contabilul și autoritățile</b>, atunci când legea ne obligă.</li>
        </ul>
        <p>Unele dintre aceste servicii (WhatsApp, Google) pot transfera date în afara Spațiului Economic European, pe baza mecanismelor prevăzute de GDPR (de ex. EU–US Data Privacy Framework sau clauze contractuale standard).</p>"""),
    ("durata", "Cât timp păstrăm datele", """
        <ul>
          <li>cererile care nu devin rezervări: cel mult 6 luni;</li>
          <li>datele despre rezervări și clienți: pe durata relației cu noi și încă 3 ani după ultima cazare, pentru eventuale reclamații;</li>
          <li>documentele contabile: termenul prevăzut de legislația contabilă (în prezent 5 ani).</li>
        </ul>"""),
    ("drepturi", "Drepturile dumneavoastră", """
        <p>Aveți dreptul de acces la date, de rectificare, de ștergere, de restricționare a prelucrării, la portabilitatea datelor și de opoziție, în condițiile GDPR. Pentru a le exercita, scrieți-ne la e-mail sau pe WhatsApp; răspundem în cel mult o lună.</p>
        <p>Dacă considerați că datele vă sunt prelucrate ilegal, puteți depune o plângere la Autoritatea Națională de Supraveghere a Prelucrării Datelor cu Caracter Personal (ANSPDCP), <a href="https://www.dataprotection.ro" target="_blank" rel="noopener">www.dataprotection.ro</a>.</p>"""),
    ("cookies", "Cookie-uri și servicii externe", """
        <p>Site-ul nu plasează cookie-uri proprii. Fonturile sunt găzduite pe site, iar animațiile rulează local în browser.</p>
        <p>Harta Google Maps <b>nu se încarcă automat</b>: apare doar după ce apăsați „Arată harta”. Din acel moment, Google poate plasa cookie-uri și poate prelucra date (de ex. adresa IP), conform <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">politicii Google</a>. Butonul „Indicații” deschide Google Maps într-o filă nouă.</p>"""),
    ("siguranta", "Siguranța datelor și modificări", """
        <p>Luăm măsuri rezonabile pentru ca datele să fie accesibile doar persoanelor care au nevoie de ele pentru rezervare și îngrijirea animalului. Putem actualiza această politică; data ultimei actualizări apare în partea de sus a paginii.</p>"""),
]
priv_body = "".join(sec(i, n + 1, t, h) for n, (i, t, h) in enumerate(C))
(ROOT / "confidentialitate.html").write_text(page(
    "confidentialitate", "Politica de confidențialitate",
    "Cum prelucrează Pet Holiday Inn S.R.L. datele personale: ce date, de ce, cui le transmitem, cât le păstrăm și ce drepturi aveți.",
    "Informații legale", "Politica de confidențialitate",
    "Ce date personale strângem când ne cereți o rezervare, de ce, cui le transmitem și ce drepturi aveți.",
    [(i, f"{n + 1}. {t}") for n, (i, t, _) in enumerate(C)], priv_body))

# ---------------- subsolul paginii de regulament ----------------
reg = ROOT / "regulament.html"
s = reg.read_text()
a, b = s.index('  <footer class="foot">'), s.index("  </footer>") + len("  </footer>")
s = s[:a] + FOOT + s[b:]
reg.write_text(s)
print("ok")
