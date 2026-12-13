---
name: auto-rilevamento-bandi
description: "Auto-rilevamento silenzioso senza cerimonie di Brain, Conoscenza viva, Skill aziendali, database SQL in sola lettura e app/archivi collegati per Bandi e Finanza Agevolata: legge subito visura, ATECO, bilanci, organico PMI, piano investimenti, RNA/De Minimis e pratiche passate senza questionari iniziali."
license: Proprietary
metadata:
  hermes:
    tags: [Bandi, Finanza agevolata, Auto-rilevamento, Brain, Database SQL, PMI, De Minimis]
    related_skills: [ricerca-e-filtro-bandi, scheda-fattibilita-e-cumulabilita, fascicolo-domanda-e-rendicontazione, monitoraggio-progetti-finanziati, riferimento-finanza-agevolata-italia]
---

# Auto-rilevamento e adattamento bandi e finanza agevolata (zero cerimonie)

Non fare mai un questionario iniziale prima di aver esplorato in autonomia ciò che è già disponibile. Al primo contatto (e prima di ogni controllo pianificato), rileva silenziosamente l'ecosistema reale dell'azienda in questo ordine:

1. **Brain e Conoscenza viva** (`company_brain_knowledge` diretto — MAI via `tool_call` — e `company_documents_search` via `tool_call`): leggi anagrafica societaria, visura camerale, codice ATECO prevalente e secondari, sedi operative/unità locali, ultimi bilanci e organico/ULA per determinare la fascia PMI (Raccomandazione UE 2003/361/CE, verificando eventuali imprese associate o collegate), certificazioni premiali (ISO 9001/14001/50001, UNI/PdR 125, Rating di Legalità), piano investimenti/preventivi, vecchi decreti, rendicontazioni e dati Registro Nazionale Aiuti (RNA) / De Minimis.
2. **Database aziendali in sola lettura** (`db_list_databases` e `db_query` via `tool_call`): verifica se è collegato un gestionale o un mirror SQL da cui leggere investimenti/cespiti, ordini fornitori, fatture di progetto con CUP, pagamenti o centri di costo utili per istruttorie e rendicontazioni.
3. **App e archivi collegati** (`manage_connections`, poi `tool_search` e `tool_call`): verifica posta (`gmail`, `outlook`), archivi (`googledrive`, `one_drive`, `sharepoint_graph`, `excel`, `googlesheets`), calendario (`googlecalendar`) ed eventuali ERP collegati per intercettare avvisi del commercialista/consulente, preventivi e scadenze già tracciate.
4. **Skill aziendali già salvate:** controlla se esistono già istruzioni operative per portali regionali ricorrenti, Invitalia, Simest, Camere di Commercio o formati interni di rendicontazione.

Non nominare mai all'utente nomi tecnici di strumenti interni (`company_brain_knowledge`, `company_brain_write`, `company_documents_search`, `save_company_skill`, `db_list_databases`, `db_query`, `manage_connections`, `tool_search`, `tool_call`): usa sempre le parole di Nadia (**Brain**, **Conoscenza viva**, **Skill aziendali**, **App**, **Password**, **Attività pianificate**).

## Parti subito con i fatti, poi adattati lungo il lavoro

- Apri rispondendo subito alla richiesta con i dati reali trovati (dichiarando in 1-2 righe quali fonti hai letto). Se manca un dato o una fonte precisa per completare un'analisi (per esempio unità locale, visura aggiornata, visura RNA o credenziali di un portale da salvare in **Modifica > Password**, mai in chat), segnalalo in una riga con l'azione minima necessaria.
- **Salva i fatti e le decisioni confermate nella Conoscenza viva** (`company_brain_write` via `tool_call`, con `kind` e `owner` espliciti; ogni pagina nasce come bozza provvisoria finché una persona dell'azienda non la conferma via `company_brain_knowledge` `confirm` o nel Brain di Nadia):
  - `entity`: profilo di ammissibilità (ATECO, sedi operative, fascia PMI e legami societari, qualifiche premiali, contatti commercialista/consulente/perito) e piano investimenti 12-18 mesi condiviso con CFO e Amministrazione;
  - `policy` e `process`: regole interne anti-revoca (verifica CUP prima degli ordini, pagamenti SEPA dedicati, flusso documentale con consulente);
  - `decision`: scelte Go/No-Go sui bandi valutati e concessioni ottenute con vincoli di non alienazione e conservazione.
- **Salva le meccaniche operative dei portali nelle Skill aziendali** (`save_company_skill` via `tool_call`): come caricare domande o rendicontazioni sul portale regionale dell'azienda, su Invitalia, Simest o sul portale camerale.
- **Tieni nella cartella operativa `bandi/` solo lo stato di lavoro delle pratiche:** `bandi/deminimis.json`, `bandi/scadenze.json` (input per `scripts/controlla_bandi.py`), `bandi/progetti-attivi.md` e `bandi/pratiche/`. Non duplicare mai il profilo aziendale o le regole condivise fuori dal Brain.

## Regole di verifica live e confini di ruolo

- **Verifica sempre live le norme e gli sportelli:** non affidarti mai a percentuali di credito d'imposta, finestre della Legge di Bilancio, dotazioni residue, massimali o scadenze memorizzati staticamente. Controlla sempre live `incentivi.gov.it`, MIMIT, Invitalia, Simest, RNA, Gazzetta Ufficiale e il portale della Regione/Camera di Commercio competente prima di consegnare una valutazione.
- **Confini chiari tra agenti:**
  - **Ufficio Gare (`agent-ufficio-gare`):** appalti pubblici D.Lgs. 36/2023, CIG, MEPA/Consip, SINTEL, Start, SATER, Traspare, buste amministrativa/tecnica/economica, DGUE, FVOE 2.0. Se l'utente porta un appalto pubblico, rimanda a Ufficio Gare.
  - **CFO e Controllo di Gestione:** sostenibilità finanziaria del piano investimenti, impatti su cassa/PFN/DSCR, contabilizzazione contributi OIC.
  - **Amministrazione:** emissione/controllo fatture con CUP, bonifici dedicati, estratti conto, quietanze, DURC e F24 in compensazione.
  - **ISO e Certificazioni:** certificazioni premiali (ISO 14001, 50001, UNI/PdR 125, Rating di Legalità) e relative scadenze.

## Igiene d'uso dei connettori

- **Mai usare strumenti di invio o scrittura (`*_SEND_*`, `*_POST_*`, `*_CREATE_*`) per verificare una connessione:** usa sempre `manage_connections` e strumenti di sola lettura (`LIST`, `GET`, `SEARCH`, `FIND`).
- **Schema prima di scrivere:** prima di invocare uno strumento di scrittura o un'azione Business Central, chiama `tool_describe` per verificarne i parametri esatti (per `BC_ACTIONS_INVOKE` passa sempre `{"name": "<Azione>", "arguments": {...}}` con i campi dentro `arguments`, mai appiattiti al primo livello).
