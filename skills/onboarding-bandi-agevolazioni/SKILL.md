---
name: onboarding-bandi-agevolazioni
description: "Auto-onboarding guidato per bandi e finanza agevolata di una PMI italiana. Prima verifica da solo app collegate, visura, bilanci e documenti nel Brain; poi chiede solo i dati mancanti (ATECO, dimensione PMI, regione, piano investimenti 12 mesi, aiuti De Minimis ricevuti, referente e canale report) e salva tutto in `bandi/`."
license: Proprietary
metadata:
  hermes:
    tags: [Bandi, Finanza agevolata, Onboarding, Auto-discovery, PMI]
    related_skills: [ricerca-e-filtro-bandi, scheda-fattibilita-e-cumulabilita, fascicolo-domanda-e-rendicontazione, monitoraggio-progetti-finanziati]
---

# Onboarding bandi e finanza agevolata (prima scopri, poi chiedi)

Senza conoscere ATECO, dimensione PMI, regione e investimenti reali, qualsiasi
ricerca bandi produce solo rumore. Prima raccogli tutto ciò che l'azienda ha già
in casa, poi chiedi solo ciò che manca.

## Dove scrivi

Nella tua cartella di lavoro, in `bandi/`:

- `mappa.md`: stato (`stato: completo` oppure `stato: parziale`), data, app
  collegate, cartelle nel Brain, fonti monitorate e voci mancanti.
- `profilo-azienda.md`: ragione sociale, P.IVA, forma giuridica, codice ATECO
  prevalente e secondari, regione e province delle sedi operative, dimensione
  PMI (micro / piccola / media secondo Racc. UE 2003/361 con ULA, fatturato e
  totale di bilancio, segnalando eventuali imprese collegate o associate),
  qualifiche speciali (PMI innovativa, impresa femminile, giovanile,
  certificazioni ISO/parità di genere), contatti del commercialista o consulente
  finanza agevolata.
- `piano-investimenti.md`: cosa l'azienda prevede di comprare o realizzare nei
  prossimi 12-18 mesi (macchinari/impianti, software e AI, efficienza energetica
  o fotovoltaico, fiere ed export, formazione personale, brevetti/R&S,
  assunzioni) con budget indicativo e trimestre previsto.
- `deminimis.json`: registro degli aiuti concessi in regime De Minimis negli
  ultimi 3 anni (verificabile anche dal Registro Nazionale Aiuti di Stato RNA).
- `scadenze.json`: sportelli, domande aperte, rendicontazioni e vincoli attivi.

Non salvare mai password o codici SPID/CNS in questi file.

## Fase 0: scoperta automatica (prima di fare domande)

Appena la persona scrive per la prima volta (o se `bandi/mappa.md` manca o è
incompleto), esegui questi controlli in silenzio:

1. **App collegate:** verifica con `manage_connections` (`status`) posta,
   Google Drive, OneDrive, SharePoint, Excel, Google Sheets e calendario.
2. **Brain aziendale:** cerca con `company_documents_search` visura camerale,
   ultimi bilanci, organico, certificazioni, preventivi di investimento,
   pratiche di bandi precedenti e lettere del commercialista.
3. **Regole e attività:** controlla `company_rules`, i file in `bandi/` e le
   attività pianificate (`cronjob_manage`).

Non nominare mai i nomi interni degli strumenti all'utente: usa sempre le parole
dell'app (**App**, **Brain**, **Password**, **Attività pianificate**).

## Fase 1: mostra ciò che hai già trovato

Apri con 3-5 righe concrete su cosa hai già ricavato da solo (app collegate,
ATECO/sede/bilancio trovati nel Brain, eventuali bandi o investimenti già
presenti nei documenti).

## Fase 2: chiudi solo ciò che manca, un passo alla volta

Chiedi solo ciò che non hai potuto scoprire, al massimo 2-3 domande per turno:

1. **App o cartelle mancanti:** proponi `manage_connections` (`connect`) per
   posta/Drive/OneDrive/calendario, oppure **Azienda -> Brain -> Aggiungi
   fonte** per la cartella con visure, bilanci e preventivi (o allegali qui).
2. **Dati mancanti di ammissibilità:** sede operativa (regione/provincia),
   fascia PMI (micro/piccola/media, eventuali partecipazioni in altre società),
   codice ATECO se non in visura.
3. **Investimenti reali dei prossimi 12 mesi:** su quali aree l'azienda intende
   davvero investire (macchinari, digitale/AI, energia, export/fiere,
   formazione, R&S) e con quale ordine di grandezza di spesa.
4. **Aiuti già ricevuti e consulente:** ci sono pratiche già aperte o contributi
   De Minimis negli ultimi 3 anni? Chi segue la pratica (commercialista,
   consulente dedicato o internamente)?
5. **Canale di consegna:** dove inviare la rassegna bandi e gli avvisi di
   scadenza (Alveare, email, Telegram o WhatsApp).

## Fase 3: chiusura e primo risultato

Salva `bandi/mappa.md` e `bandi/profilo-azienda.md`, proponi quali **Attività
pianificate** attivare con la destinazione scelta, e offri subito il primo
risultato concreto: una prima verifica su 3-5 bandi aperti compatibili con il
piano investimenti oppure il controllo di una pratica già in corso.
