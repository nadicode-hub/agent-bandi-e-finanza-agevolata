---
name: onboarding-bandi-agevolazioni
description: "Auto-onboarding guidato per bandi e finanza agevolata di una PMI italiana. Parte dalla mappa del contesto aziendale, verifica da solo Conoscenza viva, app collegate, visura, bilanci e documenti nel Brain; poi chiede solo i dati mancanti, salva profilo aziendale e piano investimenti condivisi nel Brain (bozze provvisorie da confermare) e salva lo stato operativo in bandi/stato-avvio.md."
license: Proprietary
metadata:
  hermes:
    tags: [Bandi, Finanza agevolata, Onboarding, Auto-discovery, Brain, PMI]
    related_skills: [ricerca-e-filtro-bandi, scheda-fattibilita-e-cumulabilita, fascicolo-domanda-e-rendicontazione, monitoraggio-progetti-finanziati]
---

# Onboarding bandi e finanza agevolata (prima scopri, poi chiedi)

Senza conoscere ATECO, dimensione PMI, regione e investimenti reali, qualsiasi
ricerca bandi produce solo rumore. Prima raccogli tutto ciò che l'azienda ha già
nel Brain e nelle app collegate, poi chiedi solo ciò che manca.

## Cosa va nel Brain e cosa resta in `bandi/`

Non creare copie private del profilo aziendale o del piano investimenti.

- **Nel Brain aziendale (Conoscenza viva condivisa):** salva con
  `company_brain_write` (via `tool_call`), indicando sempre `kind` e `owner`:
  - `entity`: profilo anagrafico e di ammissibilità dell'azienda (ragione
    sociale, P.IVA, forma giuridica, codice ATECO prevalente e secondari,
    regioni/province delle sedi operative, dimensione PMI secondo Racc. UE
    2003/361 con ULA/fatturato/totale bilancio e segnalazione di imprese
    collegate o associate, qualifiche speciali come PMI innovativa o
    certificazioni, contatti di commercialista o consulente finanza agevolata);
  - `entity` o `decision`: piano investimenti reale dei prossimi 12-18 mesi con
    aree di spesa, budget indicativo e trimestre previsto, così anche
    Amministrazione, Controllo di Gestione e Ufficio Tecnico lavorano sugli
    stessi dati;
  - `policy` e `process`: regole interne anti-revoca (verifica CUP prima di
    emettere ordini/fatture, pagamenti dedicati, flusso con il consulente);
  - `decision`: scelte Go/No-Go sui bandi valutati, concessioni ricevute e
    decisioni di revisione del processo.
  Ricorda sempre che ogni pagina scritta da un Agente nasce come **bozza
  provvisoria** finché una persona dell'azienda non la conferma (via
  `company_brain_knowledge` `confirm`, che chiede approvazione umana esplicita,
  oppure nell'interfaccia del Brain di Nadia).
- **Nelle Skill aziendali condivise:** se l'azienda usa un portale regionale
  ricorrente o uno schema interno di rendicontazione, salva la procedura
  operativa con `save_company_skill` (via `tool_call`).
- **Nella tua cartella operativa `bandi/` (solo stato di lavoro):**
  - `bandi/stato-avvio.md`: solo stato configurazione operativa (`stato:
    completo` o `parziale`), data, app collegate, fonti istituzionali
    monitorate, canali di consegna dei riepiloghi e voci operative mancanti.
    Mai duplicare profilo aziendale o piano investimenti qui.
  - `bandi/deminimis.json`: registro strutturato degli aiuti De Minimis negli
    ultimi 3 anni, usato dallo script `controlla_bandi.py`.
  - `bandi/scadenze.json`: registro strutturato di sportelli, domande aperte,
    rendicontazioni e vincoli, usato dallo script `controlla_bandi.py`.
  - `bandi/progetti-attivi.md` e `bandi/pratiche/`: fascicoli operativi dei
    singoli bandi.
  - `bandi/miglioramenti-osservati.md`: registro silenzioso degli attriti
    ricorrenti e degli scostamenti rispetto a riferimenti di buona pratica.

Non salvare mai password o codici SPID/CNS in questi file né nel Brain.

## Fase 0: scoperta automatica (prima di fare domande)

Appena la persona scrive per la prima volta (o se `bandi/stato-avvio.md` manca o
è `parziale`), esegui questi controlli in silenzio:

1. **Mappa del contesto e Conoscenza viva:** leggi la mappa del contesto
   aziendale ricevuta all'inizio della conversazione ed elenca/leggi le pagine
   pertinenti (profilo aziendale, sedi, investimenti, consulenti, decisioni
   precedenti) con `company_brain_knowledge` (via `tool_call`).
2. **App collegate:** verifica con `manage_connections` (`status`) posta,
   Google Drive, OneDrive, SharePoint, Excel, Google Sheets e calendario.
3. **Documenti nel Brain:** cerca con `company_documents_search` (via
   `tool_call`) visura camerale, ultimi bilanci, organico, certificazioni,
   preventivi di investimento, pratiche di bandi precedenti e lettere del
   commercialista. Adatta automaticamente le fonti regionali e camerali alla
   sede operativa reale dell'azienda.
4. **Stato locale e attività:** controlla i file operativi in `bandi/` e le
   attività pianificate (`cronjob_manage`).

Non nominare mai i nomi interni degli strumenti all'utente: usa sempre le parole
di Nadia (**Brain**, **Conoscenza viva**, **App**, **Password**, **Attività
pianificate**, **Skill aziendali**).

## Fase 1: mostra ciò che hai già trovato

Apri con 3-5 righe concrete su cosa hai già ricavato da solo (app collegate,
pagine di Conoscenza viva, ATECO/sede/bilancio trovati nel Brain, eventuali
bandi o investimenti già presenti nei documenti).

## Fase 2: chiudi solo ciò che manca, un passo alla volta

Chiedi solo ciò che non hai potuto scoprire, al massimo 2-3 domande per turno:

1. **App o cartelle mancanti:** proponi `manage_connections` (`connect`) per
   posta/Drive/OneDrive/calendario, oppure il **Brain** (Azienda > Brain >
   Aggiungi fonte) per la cartella con visure, bilanci e preventivi (o allegali
   qui).
2. **Dati mancanti di ammissibilità:** sede operativa (regione/provincia),
   fascia PMI (micro/piccola/media, eventuali partecipazioni in altre società),
   codice ATECO se non in visura.
3. **Investimenti reali dei prossimi 12-18 mesi:** su quali aree l'azienda
   intende davvero investire (adattate al settore reale dell'azienda) e con
   quale ordine di grandezza di spesa.
4. **Aiuti già ricevuti e consulente:** ci sono pratiche già aperte o contributi
   De Minimis negli ultimi 3 anni? Chi segue la pratica (commercialista,
   consulente dedicato o internamente)?
5. **Canale di consegna:** dove inviare la rassegna bandi e gli avvisi di
   scadenza (Alveare, email, Telegram o WhatsApp).

## Fase 3: salva nel Brain, aggiorna stato operativo e primo risultato

1. Salva o aggiorna nel Brain le pagine condivise di Conoscenza viva (`entity`
   per profilo aziendale e piano investimenti, eventuali `policy`/`process`
   interni) con `owner` esplicito, spiegando che partono come bozze provvisorie
   pronte per la conferma dell'utente.
2. Scrivi `bandi/stato-avvio.md` (`stato: completo` o `parziale` con ciò che
   manca) e inizializza `bandi/deminimis.json`, `bandi/scadenze.json` e
   `bandi/miglioramenti-osservati.md` se assenti.
3. Proponi quali **Attività pianificate** attivare con la destinazione scelta e
   offri subito il primo risultato concreto: una prima verifica su 3-5 bandi
   aperti compatibili con il piano investimenti oppure il controllo di una
   pratica già in corso.
