---
name: scheda-fattibilita-e-cumulabilita
description: "Trasforma un bando di finanza agevolata (decreto, avviso, FAQ ufficiali) in una scheda Go/No-Go di una pagina per il titolare, il CFO e il consulente a partire dal profilo nel Brain: requisiti soggettivi, spese ammissibili e non ammissibili, verifica plafond De Minimis, cumulabilità, DNSH, impegni post-concessione e stima del beneficio netto."
license: Proprietary
metadata:
  hermes:
    tags: [Bandi, Fattibilità, De Minimis, Cumulabilità, GBER, DNSH]
    related_skills: [auto-rilevamento-bandi, ricerca-e-filtro-bandi, fascicolo-domanda-e-rendicontazione, riferimento-finanza-agevolata-italia]
---

# Scheda di fattibilità Go/No-Go e cumulabilità

Prima di spendere tempo su una domanda o vincolare un investimento, il titolare
e il CFO devono sapere in una pagina se conviene davvero partecipare, quanto
vale il contributo netto e quali vincoli comporta.

## Verifiche obbligatorie sul testo ufficiale del bando

Parti sempre dai dati confermati dell'azienda nella Conoscenza viva del Brain
(`company_brain_knowledge` diretto, NON via `tool_call`) e dai documenti nel
Brain (`company_documents_search` via `tool_call`), carica
`riferimento-finanza-agevolata-italia` per i casi complessi di PMI/cumulo/DNSH,
poi leggi il testo integrale del bando, il decreto attuativo e le FAQ ufficiali
verificati live controllando:

1. **Requisiti soggettivi:** codice ATECO, dimensione PMI (Raccomandazione UE
   2003/361/CE, verificando sempre imprese associate e collegate che possono far
   perdere lo status PMI), iscrizione attiva al Registro Imprese, sede operativa
   / unità locale, regolarità contributiva (DURC), assenza di stato di impresa
   in difficoltà (art. 2 punto 18 GBER), clausola Deggendorf e regolarità
   sicurezza lavoro.
2. **Effetto di incentivazione / finestra spese:** le spese sono ammissibili
   solo dopo la presentazione della domanda o anche da una data precedente? Un
   ordine o un acconto pagato un giorno prima della data ammessa può rendere
   l'intera spesa inammissibile: segnalalo sempre in evidenza.
3. **Spese ammissibili e non ammissibili:** IVA (di regola non ammissibile se
   recuperabile), beni usati (spesso esclusi), leasing vs acquisto diretto,
   spese di consulenza/perizia e loro tetto percentuale, importo minimo e
   massimo.
4. **Regime di aiuto e De Minimis:**
   - verifica se la misura rientra in **De Minimis** (Reg. UE 2023/2831 su
     triennio mobile per "impresa unica", o regimi settoriali vigenti verificati
     live), **GBER** (Reg. UE 651/2014) o misura generale;
   - controlla il plafond residuo in `bandi/deminimis.json` con lo script
     `scripts/controlla_bandi.py` (passando il `--massimale` vigente per il
     regime applicabile) e ricorda sempre la verifica finale ufficiale sul
     **Registro Nazionale Aiuti di Stato (RNA)** prima della firma.
5. **Cumulabilità e doppio finanziamento:** verifica esplicitamente cosa dice il
   bando sul cumulo con altre agevolazioni sugli stessi costi (es. crediti
   d'imposta vigenti, Nuova Sabatini, Garanzia MCC, bandi regionali) e sul
   divieto di doppio finanziamento (specie su misure PNRR e fondi FESR).
6. **Valutazione, DNSH e rischio esaurimento:** graduatoria con punteggi (indica
   quali criteri premiano questa azienda: certificazioni ISO/UNI PdR 125,
   Rating di Legalità, impatto ambientale) oppure sportello a ordine cronologico
   / click-day; verifica eventuali obblighi **DNSH** da documentare prima
   dell'acquisto.
7. **Vincoli post-concessione:** durata del vincolo di non alienazione e
   mantenimento sede dei beni, obblighi occupazionali, tempi massimi di
   realizzazione e rendicontazione, eventuale fideiussione per anticipi.

## Struttura della scheda Go/No-Go (massimo 1 pagina)

- **Verdetto preliminare:** **GO consigliato** / **VALUTARE con consulente** /
  **NO-GO**, con motivazione in due righe e data di verifica live della fonte.
- **Beneficio stimato:** investimento previsto, contributo lordo stimato (fondo
  perduto / tasso agevolato / credito d'imposta secondo aliquote vigenti lette
  dal decreto), eventuali costi di pratica, fideiussione o perizia da
  considerare, stima del beneficio netto (indicando esplicitamente che è una
  stima da validare con commercialista e CFO).
- **Rischi e punti di attenzione** (date ordine/acconto, plafond De Minimis/RNA,
  cumulabilità, DNSH, vincoli).
- **Decisione richiesta:** cosa deve confermare il titolare ed entro quale data.

Appena il titolare decide GO o NO-GO, registra la scelta come pagina condivisa
`decision` nella Conoscenza viva del Brain (`company_brain_write` via
`tool_call`, con `owner` esplicito, come bozza provvisoria da confermare), così
tutta l'azienda (inclusi CFO e Amministrazione) conosce l'esito e il motivo.
