#!/usr/bin/env python3
"""Genera le pagine HTML del sito dai testi qui sotto. Uso: python3 tools/gen.py (dalla radice)."""
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.lachi.solutions"
LANGS = ["fr", "en", "it", "sl"]

def v(asset):
    """Percorso dell'asset con ?v=<hash>: gli asset sono in cache 7 giorni, il parametro forza il rinnovo."""
    return f"../assets/{asset}?v=" + hashlib.sha256((ROOT / "assets" / asset).read_bytes()).hexdigest()[:8]
EMAIL = "info@lachi.solutions"
ADDRESS = "Rue Rothschild 54<br>1202 Genève, Suisse"
LINKEDIN = "https://www.linkedin.com/company/lachi-solutions-geneve"
LI_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.45 20.45h-3.55v-5.57c0-1.33-.03-3.04-1.85-3.04'
           '-1.85 0-2.14 1.45-2.14 2.94v5.67H9.36V9h3.41v1.56h.05c.47-.9 1.63-1.85 3.36-1.85 3.6 0 4.27 2.37 4.27 5.45'
           'v6.29zM5.34 7.43a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77'
           'C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/></svg>')

T = {
 "fr": dict(
  title="Lachi Solutions — Conseil IT, fintech et transformation numérique à Genève",
  desc="Conseil indépendant en informatique, produits fintech, gestion de contenu d'entreprise et intelligence artificielle. Lachi Solutions, Genève.",
  h1="Conseil IT, fintech et transformation numérique",
  lead="Lachi Solutions accompagne les PME et les organisations, de la définition du projet à sa mise en œuvre, depuis Genève.",
  cta="Contact", nav=("Services", "Approche", "Contact"),
  services=[
   ("Transformation numérique et gestion de projets IT",
    "Feuille de route, PMO et pilotage de projets, du cahier des charges à la mise en production. Gouvernance et conformité (LPD, RGPD)."),
   ("Produits fintech et paiements",
    "Product management de portefeuilles numériques, cartes prépayées et en marque blanche, paiements alternatifs et programmes de fidélité. Parcours KYC/KYB, intégration avec émetteurs et processeurs."),
   ("Gestion de contenu d'entreprise (ECM)",
    "Choix et déploiement de solutions ECM, archivage, flux documentaires et intégration avec les systèmes existants. Expérience Alfresco, Kofax, Java/Spring, BPM."),
   ("Intelligence artificielle et données",
    "Identification des cas d'usage, agents et assistants IA intégrés aux processus métier, automatisation, analyse de données et détection de fraude."),
  ],
  about=[
   "Lachi Solutions est le cabinet de conseil indépendant d'Ivo Lachi, ingénieur informaticien italien établi à Genève. Plus de quinze ans entre développement logiciel, architecture de plateformes de paiement et product management dans la fintech, ainsi que la co-fondation, comme CTO, d'une entreprise de marketing numérique.",
   "Il suit personnellement chaque mandat et fait appel, selon les besoins, à un réseau d'experts. Le fil conducteur: relier la technologie aux objectifs de l'entreprise, de la définition du projet à son exécution.",
  ],
  langs="Langues de travail: français, anglais, italien, slovène.",
  contact_lead="Un projet, une question? Écrivez-nous.",
  legal_form="Entreprise individuelle", city="Genève", ide="IDE",
  legal_link=("Mentions légales", "mentions-legales.html"), privacy_link=("Confidentialité", "confidentialite.html"),
  legal_dir="fr",
 ),
 "en": dict(
  title="Lachi Solutions — IT, fintech and digital transformation consulting, Geneva",
  desc="Independent consulting in IT, fintech products, enterprise content management and artificial intelligence. Lachi Solutions, Geneva.",
  h1="IT, fintech and digital transformation consulting",
  lead="Lachi Solutions supports SMEs and organisations from project definition to delivery, from Geneva.",
  cta="Contact", nav=("Services", "Approach", "Contact"),
  services=[
   ("Digital transformation and IT project management",
    "Roadmaps, PMO and project steering, from requirements to go-live. Governance and compliance (Swiss FADP, GDPR)."),
   ("Fintech products and payments",
    "Product management of digital wallets, prepaid and private-label cards, alternative payments and loyalty programmes. KYC/KYB flows, integration with issuers and processors."),
   ("Enterprise content management (ECM)",
    "Selection and deployment of ECM solutions, archiving, document workflows and integration with existing systems. Experience with Alfresco, Kofax, Java/Spring, BPM."),
   ("Artificial intelligence and data",
    "Use-case identification, AI agents and assistants embedded in business processes, automation, data analysis and fraud detection."),
  ],
  about=[
   "Lachi Solutions is the independent consultancy of Ivo Lachi, an Italian computer engineer based in Geneva. Over fifteen years across software development, payment platform architecture and fintech product management, plus the co-founding, as CTO, of a digital marketing company.",
   "He follows every engagement personally and brings in a network of experts when needed. The common thread: connecting technology with business goals, from project definition to execution.",
  ],
  langs="Working languages: French, English, Italian, Slovenian.",
  contact_lead="A project or a question? Write to us.",
  legal_form="Sole proprietorship", city="Geneva", ide="UID",
  legal_link=("Legal notice", "legal-notice.html"), privacy_link=("Privacy", "privacy.html"),
  legal_dir="en",
 ),
 "it": dict(
  title="Lachi Solutions — Consulenza IT, fintech e trasformazione digitale a Ginevra",
  desc="Consulenza indipendente in informatica, prodotti fintech, gestione documentale e intelligenza artificiale. Lachi Solutions, Ginevra.",
  h1="Consulenza IT, fintech e trasformazione digitale",
  lead="Lachi Solutions accompagna PMI e organizzazioni dalla definizione del progetto alla sua realizzazione, da Ginevra.",
  cta="Contatti", nav=("Servizi", "Approccio", "Contatti"),
  services=[
   ("Trasformazione digitale e gestione progetti IT",
    "Roadmap, PMO e pilotaggio dei progetti, dal capitolato alla messa in produzione. Governance e conformità (LPD, GDPR)."),
   ("Prodotti fintech e pagamenti",
    "Product management di wallet digitali, carte prepagate e private label, pagamenti alternativi e programmi fedeltà. Flussi KYC/KYB, integrazione con emittenti e processor."),
   ("Gestione documentale (ECM)",
    "Scelta e deployment di soluzioni ECM, archiviazione, flussi documentali e integrazione con i sistemi esistenti. Esperienza Alfresco, Kofax, Java/Spring, BPM."),
   ("Intelligenza artificiale e dati",
    "Individuazione dei casi d'uso, agenti e assistenti IA integrati nei processi aziendali, automazione, analisi dei dati e rilevamento delle frodi."),
  ],
  about=[
   "Lachi Solutions è lo studio di consulenza indipendente di Ivo Lachi, ingegnere informatico italiano stabilito a Ginevra. Oltre quindici anni tra sviluppo software, architettura di piattaforme di pagamento e product management in ambito fintech, oltre alla co-fondazione, come CTO, di un'azienda di marketing digitale.",
   "Segue personalmente ogni mandato e attiva, quando serve, una rete di esperti. Il filo conduttore: collegare la tecnologia agli obiettivi dell'azienda, dalla definizione del progetto alla sua esecuzione.",
  ],
  langs="Lingue di lavoro: francese, inglese, italiano, sloveno.",
  contact_lead="Un progetto, una domanda? Scriveteci.",
  legal_form="Ditta individuale", city="Ginevra", ide="IDE",
  legal_link=("Note legali", "mentions-legales.html"), privacy_link=("Privacy", "confidentialite.html"),
  legal_dir="fr",
 ),
 "sl": dict(
  title="Lachi Solutions — IT svetovanje, fintech in digitalna preobrazba, Ženeva",
  desc="Neodvisno svetovanje na področju informatike, fintech produktov, upravljanja dokumentov in umetne inteligence. Lachi Solutions, Ženeva.",
  h1="IT svetovanje, fintech in digitalna preobrazba",
  lead="Lachi Solutions spremlja mala in srednja podjetja ter organizacije od opredelitve projekta do njegove izvedbe, iz Ženeve.",
  cta="Kontakt", nav=("Storitve", "Pristop", "Kontakt"),
  services=[
   ("Digitalna preobrazba in vodenje IT projektov",
    "Načrt razvoja, PMO in vodenje projektov od specifikacije zahtev do uvedbe v produkcijo. Upravljanje in skladnost (LPD, GDPR)."),
   ("Fintech produkti in plačila",
    "Produktno vodenje digitalnih denarnic, predplačniških kart in kart pod lastno blagovno znamko, alternativnih plačil in programov zvestobe. Postopki KYC/KYB, integracija z izdajatelji in procesorji."),
   ("Upravljanje dokumentov (ECM)",
    "Izbira in uvedba rešitev ECM, arhiviranje, dokumentni tokovi in integracija z obstoječimi sistemi. Izkušnje z Alfresco, Kofax, Java/Spring, BPM."),
   ("Umetna inteligenca in podatki",
    "Opredelitev primerov uporabe, agenti in asistenti z umetno inteligenco, vključeni v poslovne procese, avtomatizacija, analiza podatkov in odkrivanje goljufij."),
  ],
  about=[
   "Lachi Solutions je neodvisno svetovalno podjetje Iva Lachija, italijanskega računalniškega inženirja s sedežem v Ženevi. Več kot petnajst let izkušenj z razvojem programske opreme, arhitekturo plačilnih platform in produktnim vodenjem na področju fintecha; soustanovitelj in CTO podjetja za digitalni marketing.",
   "Vsak mandat vodi osebno, po potrebi pa vključi mrežo strokovnjakov. Rdeča nit: povezati tehnologijo s poslovnimi cilji, od opredelitve projekta do njegove izvedbe.",
  ],
  langs="Delovni jeziki: francoščina, angleščina, italijanščina, slovenščina.",
  contact_lead="Projekt ali vprašanje? Pišite nam.",
  legal_form="Samostojni podjetnik", city="Ženeva", ide="IDE",
  legal_link=("Pravno obvestilo", "legal-notice.html"), privacy_link=("Zasebnost", "privacy.html"),
  legal_dir="en",
 ),
}

# Sezioni aggiunte il 2026-11-06: progetti (piattaforma adtech, senza nome del cliente), IA, percorso.
# Niente nomi di clienti o datori di lavoro (regola del CLAUDE.md), niente cifre.
MORE = {
 "fr": dict(
  nav=("Réalisations", "IA", "Parcours"),
  projects_lead="Plateforme de marketing à la performance, cofondée en 2023: architecture, développement et exploitation.",
  projects=[
   ("Moteur historique et tracking",
    "Moteur de campagnes CPC, CPL et CPM, suivi des clics, impressions et conversions, postbacks vers les affiliés, calcul des commissions et filtrage du trafic frauduleux."),
   ("Nouveau tracking et re-plateforme",
    "Passage du monolithe à des services Java/Spring Boot sur PostgreSQL, tracking déplacé sur une nouvelle infrastructure sans interruption, CI/CD avec retour arrière automatique, sauvegardes hors site."),
   ("Campagnes, Meta et DEM",
    "Modules de gestion des campagnes, budgets et paiements; synchronisation des campagnes, coûts et leads Meta; e-mailings (DEM) via les plateformes de routage; collecte et livraison des leads aux annonceurs."),
   ("Portails et pilotage",
    "Centre de commande pour les opérateurs, portails annonceurs et affiliés, alertes et supervision de la plateforme."),
  ],
  ai_lead="L'IA fait partie du travail quotidien, du code aux processus métier: modèles choisis selon le cas, données sous contrôle, validation humaine.",
  ai=[
   ("Développement assisté par agents",
    "Agents de code pour les migrations, les revues, les tests et la documentation; bases de connaissances que les agents consultent avant d'agir."),
   ("Lecture de documents",
    "Extraction des données de factures, reçus et formulaires, classement et routage automatiques dans les flux documentaires."),
   ("Créations et campagnes",
    "Génération de créations publicitaires et de leurs variantes, analyse des performances, règles d'optimisation des achats média."),
   ("Anomalies et fraude",
    "Détection de trafic anormal, de conversions suspectes et d'écarts dans les données de campagne."),
  ],
  cv=[
   ("2026 –", "Fondateur, Lachi Solutions", "Conseil IT indépendant · Genève"),
   ("2023 –", "Cofondateur et CTO", "Plateforme adtech · Italie"),
   ("2022 – 2026", "Product manager et architecte logiciel", "Fintech: CRM modulaire, application de cartes prépayées Visa, Apple Pay et Google Wallet, KYC · Milan"),
   ("2010 – 2021", "Architecte logiciel et consultant ECM", "Alfresco, Kofax et BPM pour l'industrie, l'assurance et le secteur public; intégration SAP et AS/400 · Trieste"),
   ("2008 – 2013", "Développeur et consultant Ericsson INS", "Service anti-fraude sur le réseau d'un opérateur mobile · Ljubljana"),
   ("Formation", "Ingénierie informatique", "Université de Trieste"),
  ],
 ),
 "en": dict(
  nav=("Projects", "AI", "Background"),
  projects_lead="A performance marketing platform co-founded in 2023: architecture, development and operations.",
  projects=[
   ("Legacy engine and tracking",
    "CPC, CPL and CPM campaign engine, click, impression and conversion tracking, postbacks to affiliates, commission calculation and fraudulent traffic filtering."),
   ("New tracking and re-platforming",
    "From a monolith to Java/Spring Boot services on PostgreSQL, tracking moved to new infrastructure without downtime, CI/CD with automatic rollback, off-site backups."),
   ("Campaigns, Meta and email",
    "Modules for campaigns, budgets and payouts; sync of Meta campaigns, costs and leads; email marketing through sending platforms; lead collection and delivery to advertisers."),
   ("Portals and operations",
    "Command centre for operators, advertiser and affiliate portals, platform alerting and monitoring."),
  ],
  ai_lead="AI is part of everyday work, from code to business processes: models chosen case by case, data kept under control, human review.",
  ai=[
   ("Agent-assisted development",
    "Coding agents for migrations, reviews, tests and documentation; knowledge bases the agents read before they act."),
   ("Document reading",
    "Data extraction from invoices, receipts and forms, automatic classification and routing in document workflows."),
   ("Creatives and campaigns",
    "Generation of ad creatives and their variants, performance analysis, rules to optimise media buying."),
   ("Anomalies and fraud",
    "Detection of abnormal traffic, suspicious conversions and gaps in campaign data."),
  ],
  cv=[
   ("2026 –", "Founder, Lachi Solutions", "Independent IT consulting · Geneva"),
   ("2023 –", "Co-founder and CTO", "Adtech platform · Italy"),
   ("2022 – 2026", "Product manager and software architect", "Fintech: modular CRM, Visa prepaid card app, Apple Pay and Google Wallet, KYC · Milan"),
   ("2010 – 2021", "Software architect and ECM consultant", "Alfresco, Kofax and BPM for industry, insurance and the public sector; SAP and AS/400 integration · Trieste"),
   ("2008 – 2013", "Ericsson INS developer and consultant", "Anti-fraud service on a mobile operator's network · Ljubljana"),
   ("Education", "Computer engineering", "University of Trieste"),
  ],
 ),
 "it": dict(
  nav=("Progetti", "IA", "Percorso"),
  projects_lead="Piattaforma di performance marketing co-fondata nel 2023: architettura, sviluppo ed esercizio.",
  projects=[
   ("Engine storico e tracking",
    "Motore delle campagne CPC, CPL e CPM, tracciamento di click, impression e conversioni, postback agli affiliati, calcolo delle commissioni e filtro del traffico fraudolento."),
   ("Nuovo tracking e re-platforming",
    "Dal monolite a servizi Java/Spring Boot su PostgreSQL, tracking spostato su una nuova infrastruttura senza interruzioni, CI/CD con rollback automatico, backup fuori sede."),
   ("Campagne, Meta e DEM",
    "Moduli per campagne, budget e pagamenti; sincronizzazione di campagne, costi e lead Meta; invii DEM tramite le piattaforme di mailing; raccolta e consegna dei lead agli inserzionisti."),
   ("Portali e controllo",
    "Command center per gli operatori, portali per inserzionisti e affiliati, allarmi e monitoraggio della piattaforma."),
  ],
  ai_lead="L'IA fa parte del lavoro quotidiano, dal codice ai processi aziendali: modelli scelti caso per caso, dati sotto controllo, verifica umana.",
  ai=[
   ("Sviluppo assistito da agenti",
    "Agenti di codice per migrazioni, revisioni, test e documentazione; basi di conoscenza che gli agenti consultano prima di agire."),
   ("Lettura dei documenti",
    "Estrazione dei dati da fatture, ricevute e moduli, classificazione e smistamento automatici nei flussi documentali."),
   ("Creatività e campagne",
    "Generazione di creatività pubblicitarie e delle loro varianti, analisi delle performance, regole di ottimizzazione degli acquisti media."),
   ("Anomalie e frodi",
    "Rilevamento di traffico anomalo, conversioni sospette e scostamenti nei dati delle campagne."),
  ],
  cv=[
   ("2026 –", "Fondatore, Lachi Solutions", "Consulenza IT indipendente · Ginevra"),
   ("2023 –", "Co-fondatore e CTO", "Piattaforma adtech · Italia"),
   ("2022 – 2026", "Product manager e architetto software", "Fintech: CRM modulare, app di carte prepagate Visa, Apple Pay e Google Wallet, KYC · Milano"),
   ("2010 – 2021", "Architetto software e consulente ECM", "Alfresco, Kofax e BPM per industria, assicurazioni e pubblica amministrazione; integrazione SAP e AS/400 · Trieste"),
   ("2008 – 2013", "Sviluppatore e consulente Ericsson INS", "Servizio antifrode sulla rete di un operatore mobile · Lubiana"),
   ("Formazione", "Ingegneria informatica", "Università degli Studi di Trieste"),
  ],
 ),
 "sl": dict(
  nav=("Projekti", "UI", "Poklicna pot"),
  projects_lead="Platforma za performančni marketing, soustanovljena leta 2023: arhitektura, razvoj in obratovanje.",
  projects=[
   ("Prvotni pogon in sledenje",
    "Pogon za kampanje CPC, CPL in CPM, sledenje klikom, prikazom in konverzijam, povratna obvestila (postback) partnerjem, izračun provizij in filtriranje goljufivega prometa."),
   ("Novo sledenje in prenova platforme",
    "Prehod z monolita na storitve Java/Spring Boot s PostgreSQL, selitev sledenja na novo infrastrukturo brez prekinitve, CI/CD s samodejno povrnitvijo, varnostne kopije na ločeni lokaciji."),
   ("Kampanje, Meta in e-pošta",
    "Moduli za kampanje, proračune in izplačila; sinhronizacija kampanj, stroškov in potencialnih strank iz Mete; e-poštne kampanje prek platform za pošiljanje; zbiranje in posredovanje potencialnih strank oglaševalcem."),
   ("Portali in nadzor",
    "Nadzorni center za operaterje, portala za oglaševalce in partnerje, opozorila in spremljanje platforme."),
  ],
  ai_lead="Umetna inteligenca je del vsakdanjega dela, od kode do poslovnih procesov: modeli, izbrani glede na primer, podatki pod nadzorom, človeški pregled.",
  ai=[
   ("Razvoj s pomočjo agentov",
    "Agenti za kodo pri migracijah, pregledih, testih in dokumentaciji; baze znanja, ki jih agenti preberejo, preden ukrepajo."),
   ("Branje dokumentov",
    "Pridobivanje podatkov z računov, potrdil in obrazcev, samodejno razvrščanje in usmerjanje v dokumentnih tokovih."),
   ("Oglasi in kampanje",
    "Ustvarjanje oglasov in njihovih različic, analiza uspešnosti, pravila za optimizacijo zakupa medijev."),
   ("Anomalije in goljufije",
    "Odkrivanje nenavadnega prometa, sumljivih konverzij in odstopanj v podatkih kampanj."),
  ],
  cv=[
   ("2026 –", "Ustanovitelj, Lachi Solutions", "Neodvisno IT svetovanje · Ženeva"),
   ("2023 –", "Soustanovitelj in CTO", "Adtech platforma · Italija"),
   ("2022 – 2026", "Produktni vodja in programski arhitekt", "Fintech: modularni CRM, aplikacija za predplačniške kartice Visa, Apple Pay in Google Wallet, KYC · Milano"),
   ("2010 – 2021", "Programski arhitekt in svetovalec za ECM", "Alfresco, Kofax in BPM za industrijo, zavarovalnice in javni sektor; integracija s SAP in AS/400 · Trst"),
   ("2008 – 2013", "Razvijalec in svetovalec za Ericsson INS", "Storitev za preprečevanje goljufij v omrežju mobilnega operaterja · Ljubljana"),
   ("Izobrazba", "Računalniško inženirstvo", "Univerza v Trstu"),
  ],
 ),
}

FORM = {
 "fr": dict(name="Nom", email="E-mail", message="Message", send="Envoyer", sending="Envoi en cours…", lang_widget="fr-fr",
            ok="Message envoyé. Nous vous répondons rapidement.",
            invalid="Vérifiez les champs: nom, e-mail valide et un message d'au moins 10 caractères.",
            captcha="La vérification a échoué. Cochez la case puis réessayez.",
            rate="Trop de messages envoyés. Réessayez plus tard.",
            server="Envoi impossible pour le moment. Réessayez plus tard.",
            noscript="Le formulaire de contact nécessite JavaScript."),
 "en": dict(name="Name", email="E-mail", message="Message", send="Send", sending="Sending…", lang_widget="en",
            ok="Message sent. We will get back to you shortly.",
            invalid="Please check the fields: a name, a valid e-mail and a message of at least 10 characters.",
            captcha="Verification failed. Tick the box and try again.",
            rate="Too many messages sent. Please try again later.",
            server="Sending is not possible right now. Please try again later.",
            noscript="The contact form requires JavaScript."),
 "it": dict(name="Nome", email="E-mail", message="Messaggio", send="Invia", sending="Invio in corso…", lang_widget="it",
            ok="Messaggio inviato. Vi risponderemo a breve.",
            invalid="Controllate i campi: nome, e-mail valida e un messaggio di almeno 10 caratteri.",
            captcha="Verifica non riuscita. Spuntate la casella e riprovate.",
            rate="Troppi messaggi inviati. Riprovate più tardi.",
            server="Invio non possibile al momento. Riprovate più tardi.",
            noscript="Il modulo di contatto richiede JavaScript."),
 "sl": dict(name="Ime", email="E-pošta", message="Sporočilo", send="Pošlji", sending="Pošiljanje …", lang_widget="sl",
            ok="Sporočilo je poslano. Kmalu vam odgovorimo.",
            invalid="Preverite polja: ime, veljaven e-naslov in sporočilo z vsaj 10 znaki.",
            captcha="Preverjanje ni uspelo. Označite polje in poskusite znova.",
            rate="Poslanih je preveč sporočil. Poskusite pozneje.",
            server="Pošiljanje trenutno ni mogoče. Poskusite pozneje.",
            noscript="Kontaktni obrazec potrebuje JavaScript."),
}

LEGAL = {
 "fr": dict(
  legal_title="Mentions légales — Lachi Solutions",
  legal=[("Mentions légales", None),
         ("Éditeur du site", "Lachi Solutions, entreprise individuelle inscrite au Registre du commerce de Genève.<br>Rue Rothschild 54, 1202 Genève, Suisse.<br>IDE CHE-432.855.350.<br>Titulaire: Ivo Lachi."),
         ("Contact", '<a href="../fr/#contact">Formulaire de contact</a>'),
         ("Responsabilité", "Le contenu de ce site est fourni à titre d'information. Lachi Solutions s'efforce de le maintenir exact et à jour, sans garantie d'exhaustivité.")],
  privacy_title="Confidentialité — Lachi Solutions",
  privacy=[("Confidentialité", None),
           ("Aucun cookie, aucun suivi", "Ce site n'utilise ni cookies ni outils de suivi ou d'analyse d'audience. Aucune donnée personnelle n'est collectée lors de la simple consultation. L'hébergeur peut conserver des journaux techniques (adresse IP, date, page consultée) à des fins de sécurité, pour une durée limitée."),
           ("Formulaire de contact", "Les données saisies dans le formulaire (nom, e-mail, message) sont transmises par e-mail à Lachi Solutions et ne sont pas enregistrées sur le serveur du site. Une vérification anti-spam (ALTCHA) s'exécute dans votre navigateur et sur notre propre serveur: elle n'utilise ni cookies ni service tiers. Ces données sont traitées uniquement pour répondre à votre demande et, le cas échéant, préparer un mandat, conformément à la loi fédérale sur la protection des données (LPD). Elles ne sont ni vendues ni transmises à des tiers à des fins de marketing."),
           ("Vos droits", f'Vous pouvez demander l\'accès à vos données, leur rectification ou leur suppression via le <a href="../fr/#contact">formulaire de contact</a>.'),
           ("Responsable du traitement", "Ivo Lachi, Lachi Solutions, Rue Rothschild 54, 1202 Genève, Suisse.")],
  back="Retour à l'accueil",
 ),
 "en": dict(
  legal_title="Legal notice — Lachi Solutions",
  legal=[("Legal notice", None),
         ("Publisher", "Lachi Solutions, sole proprietorship (entreprise individuelle) registered with the Geneva Commercial Register.<br>Rue Rothschild 54, 1202 Geneva, Switzerland.<br>UID CHE-432.855.350.<br>Owner: Ivo Lachi."),
         ("Contact", '<a href="../en/#contact">Contact form</a>'),
         ("Liability", "The content of this website is provided for information purposes. Lachi Solutions endeavours to keep it accurate and up to date, without guarantee of completeness.")],
  privacy_title="Privacy — Lachi Solutions",
  privacy=[("Privacy", None),
           ("No cookies, no tracking", "This website uses neither cookies nor tracking or analytics tools. No personal data is collected when you simply browse it. The hosting provider may keep technical logs (IP address, date, page requested) for security purposes, for a limited time."),
           ("Contact form", "The data you enter in the form (name, e-mail, message) is forwarded by e-mail to Lachi Solutions and is not stored on the website server. An anti-spam check (ALTCHA) runs in your browser and on our own server: it uses neither cookies nor any third-party service. This data is processed only to answer your request and, where applicable, to prepare an engagement, in accordance with the Swiss Federal Act on Data Protection (FADP). It is neither sold nor passed on to third parties for marketing purposes."),
           ("Your rights", f'You may request access to your data, its correction or its deletion through the <a href="../en/#contact">contact form</a>.'),
           ("Data controller", "Ivo Lachi, Lachi Solutions, Rue Rothschild 54, 1202 Geneva, Switzerland.")],
  back="Back to home",
 ),
}

def head(lang, title, desc, path, alternates=True, extra_head=""):
    alt = ""
    if alternates:
        alt = "\n".join(f'  <link rel="alternate" hreflang="{l}" href="{SITE}/{l}/">' for l in LANGS)
        alt += f'\n  <link rel="alternate" hreflang="x-default" href="{SITE}/fr/">'
    locale = {"fr": "fr_CH", "en": "en_GB", "it": "it_CH", "sl": "sl_SI"}[lang]
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{SITE}/{path}">
{alt}
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{SITE}/{path}">
  <meta property="og:locale" content="{locale}">
  <meta name="theme-color" content="#f3f2f2">
  <link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{v("style.css")}">{extra_head}
</head>"""

def header(lang):
    items = "".join(
        f'<li><a href="../{l}/" hreflang="{l}" lang="{l}"{" aria-current=\"page\"" if l == lang else ""}>{l.upper()}</a></li>'
        for l in LANGS)
    return f"""<header class="site-header">
  <div class="wrap">
    <a class="logo" href="../{lang}/" aria-label="Lachi Solutions"><span class="logo-word">lachi<span class="logo-dot"></span></span><span class="logo-bar"></span><span class="logo-sub">solutions</span></a>
    <nav aria-label="Language"><ul class="lang">{items}</ul></nav>
  </div>
</header>"""

def footer(lang, scripts=""):
    t = T[lang]
    return f"""<footer class="site-footer">
  <div class="wrap">
    <p>Lachi Solutions · {t["legal_form"]} · {t["city"]} · {t["ide"]} CHE-432.855.350</p>
    <nav aria-label="Legal">
      <a href="../{t["legal_dir"]}/{t["legal_link"][1]}">{t["legal_link"][0]}</a>
      <a href="../{t["legal_dir"]}/{t["privacy_link"][1]}">{t["privacy_link"][0]}</a>
      <a href="{LINKEDIN}" rel="noopener" target="_blank" aria-label="LinkedIn">{LI_ICON}</a>
    </nav>
  </div>
</footer>
{scripts}<script src="{v("lang.js")}"></script>
</body>
</html>
"""

def contact_form(lang):
    f = FORM[lang]
    msgs = " ".join(f'data-{k}="{f[k]}"' for k in ("ok", "invalid", "captcha", "rate", "server", "sending"))
    return f"""      <form class="contact-form" id="contact-form" action="#" method="post" novalidate data-lang="{lang}" {msgs}>
        <div class="form-row">
          <label>{f["name"]}<input type="text" name="name" autocomplete="name" maxlength="100" required></label>
          <label>{f["email"]}<input type="email" name="email" autocomplete="email" maxlength="254" required></label>
        </div>
        <label>{f["message"]}<textarea name="message" rows="4" minlength="10" maxlength="5000" required></textarea></label>
        <div class="hp" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
        <div class="form-actions">
          <altcha-widget challenge="/api/contact/challenge" type="checkbox" auto="onfocus" language="{f["lang_widget"]}"></altcha-widget>
          <button class="btn" type="submit">{f["send"]}</button>
        </div>
        <p class="form-status" role="status" aria-live="polite"></p>
        <noscript><p class="form-status">{f["noscript"]}</p></noscript>
      </form>"""

def cards(items):
    return "\n".join(f'        <details>\n          <summary><h3>{h}</h3></summary>\n          <p>{p}</p>\n        </details>' for h, p in items)

def home(lang):
    t, m = T[lang], MORE[lang]
    about = "\n".join(f"        <p>{p}</p>" for p in t["about"])
    cv = "\n".join(f'          <details>\n            <summary><span class="cv-when">{w}</span><span class="cv-role">{r}</span></summary>\n            <p>{d}</p>\n          </details>'
                   for w, r, d in m["cv"])
    s, _, c = t["nav"]
    pr, ai, bg = m["nav"]
    extra = f'\n  <link rel="stylesheet" href="{v("altcha/altcha.css")}">'
    widget_js = (f'<script type="module" src="../assets/altcha/altcha.min.js"></script>\n'
                 f'<script type="module" src="../assets/altcha/i18n/{FORM[lang]["lang_widget"]}.js"></script>\n'
                 f'<script type="module" src="{v("contact.js")}"></script>\n')
    return f"""{head(lang, t["title"], t["desc"], f"{lang}/", extra_head=extra)}
<body>
{header(lang)}
<main>
  <section class="hero">
    <div class="wrap">
      <h1>{t["h1"]}</h1>
      <p class="lead">{t["lead"]}</p>
      <a class="btn" href="#contact">{t["cta"]}</a>
    </div>
  </section>

  <section id="services" class="split">
    <div class="wrap">
      <div class="sec-head"><span class="eyebrow">01</span><h2>{s}</h2></div>
      <div class="acc">
{cards(t["services"])}
      </div>
    </div>
  </section>

  <section id="projects" class="split">
    <div class="wrap">
      <div class="sec-head"><span class="eyebrow">02</span><h2>{pr}</h2><p class="sec-lead">{m["projects_lead"]}</p></div>
      <div class="acc">
{cards(m["projects"])}
      </div>
    </div>
  </section>

  <section id="ai" class="split">
    <div class="wrap">
      <div class="sec-head"><span class="eyebrow">03</span><h2>{ai}</h2><p class="sec-lead">{m["ai_lead"]}</p></div>
      <div class="acc">
{cards(m["ai"])}
      </div>
    </div>
  </section>

  <section id="about" class="split">
    <div class="wrap">
      <div class="sec-head"><span class="eyebrow">04</span><h2>{bg}</h2></div>
      <div class="prose">
{about}
        <p class="langs">{t["langs"]}</p>
        <div class="acc cv">
{cv}
        </div>
      </div>
    </div>
  </section>

  <section id="contact" class="split">
    <div class="wrap">
      <div class="sec-head"><span class="eyebrow">05</span><h2>{c}</h2><p class="sec-lead">{t["contact_lead"]}</p></div>
{contact_form(lang)}
    </div>
  </section>
</main>
{footer(lang, widget_js)}"""

def legal_page(lang, title, sections, back, path):
    body = []
    for h, txt in sections:
        if txt is None:
            body.append(f"    <h1>{h}</h1>")
        else:
            body.append(f"    <h2>{h}</h2>\n    <p>{txt}</p>")
    return f"""{head(lang, title, title, path, alternates=False)}
<body>
{header(lang)}
<main class="page">
  <div class="wrap">
{chr(10).join(body)}
    <a class="back" href="../{lang}/">{back}</a>
  </div>
</main>
{footer(lang)}"""

ROOT_INDEX = f"""<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <title>Lachi Solutions</title>
  <meta name="robots" content="noindex">
  <meta http-equiv="refresh" content="0; url=fr/">
  <link rel="canonical" href="{SITE}/fr/">
  <script>
    (function () {{
      var langs = ["fr", "en", "it", "sl"], pick = "fr";
      try {{ pick = localStorage.getItem("ls-lang") || (navigator.language || "fr").slice(0, 2).toLowerCase(); }} catch (e) {{}}
      if (langs.indexOf(pick) < 0) pick = "fr";
      location.replace(pick + "/" + (location.protocol === "file:" ? "index.html" : ""));
    }})();
  </script>
</head>
<body>
  <p><a href="fr/">Français</a> · <a href="en/">English</a> · <a href="it/">Italiano</a> · <a href="sl/">Slovenščina</a></p>
</body>
</html>
"""

def main():
    for lang in LANGS:
        (ROOT / lang / "index.html").write_text(home(lang), encoding="utf-8")
    L = LEGAL["fr"]
    (ROOT / "fr/mentions-legales.html").write_text(legal_page("fr", L["legal_title"], L["legal"], L["back"], "fr/mentions-legales.html"), encoding="utf-8")
    (ROOT / "fr/confidentialite.html").write_text(legal_page("fr", L["privacy_title"], L["privacy"], L["back"], "fr/confidentialite.html"), encoding="utf-8")
    L = LEGAL["en"]
    (ROOT / "en/legal-notice.html").write_text(legal_page("en", L["legal_title"], L["legal"], L["back"], "en/legal-notice.html"), encoding="utf-8")
    (ROOT / "en/privacy.html").write_text(legal_page("en", L["privacy_title"], L["privacy"], L["back"], "en/privacy.html"), encoding="utf-8")
    (ROOT / "index.html").write_text(ROOT_INDEX, encoding="utf-8")
    print("ok")

if __name__ == "__main__":
    main()
