---
name: scheda-fattibilita-e-cumulabilita
description: "Trasforma un bando di finanza agevolata (decreto, avviso, FAQ ufficiali) in una scheda Go/No-Go di una pagina per il titolare e il consulente a partire dal profilo nel Brain: requisiti soggettivi, spese ammissibili e non ammissibili, verifica plafond De Minimis, cumulabilità, impegni post-concessione e stima del beneficio netto."
license: Proprietary
metadata:
  hermes:
    tags: [Bandi, Fattibilità, De Minimis, Cumulabilità, GBER]
    related_skills: [ricerca-e-filtro-bandi, fascicolo-domanda-e-rendicontazione, onboarding-bandi-agevolazioni]
---

# Scheda di fattibilità Go/No-Go e cumulabilità

Prima di spendere tempo su una domanda o vincolare un investimento, il titolare
deve sapere in una pagina se conviene davvero partecipare, quanto vale il
contributo netto e quali vincoli comporta.

## Verifiche obbligatorie sul testo ufficiale del bando

Parti sempre dai dati confermati dell'azienda nella Conoscenza viva del Brain
(`company_brain_knowledge` via `tool_call`) e dai documenti nel Brain
(`company_documents_search` via `tool_call`), poi leggi il testo integrale del
bando e le eventuali FAQ ufficiali controllando:

1. **Requisiti soggettivi:** codice ATECO, dimensione PMI (attenzione a imprese
   associate e collegate che possono far perdere lo status PMI), iscrizione
   attiva al Registro Imprese, sede operativa, regolarità contributiva (DURC),
   assenza di stato di impresa in difficoltà, regolarità sicurezza lavoro.
2. **Effetto di incentivazione / data spese:** le spese sono ammissibili solo
   dopo la presentazione della domanda o anche da una data precedente? Un ordine
   o un acconto pagato un giorno prima della data ammessa può rendere l'intera
   spesa inammissibile: segnalalo sempre in evidenza.
3. **Spese ammissibili e non ammissibili:** IVA (di regola non ammissibile se
   recuperabile), beni usati (spesso esclusi), leasing vs acquisto diretto,
   spese di consulenza e loro tetto percentuale, importo minimo e massimo.
4. **Regime di aiuto e De Minimis:**
   - verifica se il bando è in **De Minimis** (Reg. UE 2023/2831: massimale
     300.000 euro su base mobile di 3 anni per "impresa unica") oppure **GBER**
     (Reg. UE 651/2014);
   - controlla il plafond residuo in `bandi/deminimis.json` con lo script
     `controlla_bandi.py` e ricorda sempre di fare la verifica finale sul
     Registro Nazionale Aiuti di Stato (RNA) prima della firma.
5. **Cumulabilità:** verifica esplicitamente cosa dice il bando sul cumulo con
   altre agevolazioni sugli stessi costi (per esempio Nuova Sabatini, crediti
   d'imposta Transizione, altri bandi regionali) e sul divieto di doppio
   finanziamento (specie su misure PNRR).
6. **Valutazione e rischio esaurimento:** graduatoria con punteggi (indica quali
   criteri premiano questa azienda: certificazioni, parità di genere, giovani,
   impatto ambientale) oppure sportello a ordine cronologico / click-day.
7. **Vincoli post-concessione:** durata del vincolo di non alienazione dei beni,
   obblighi occupazionali, tempi massimi di realizzazione e rendicontazione,
   eventuale fideiussione per anticipi.

## Struttura della scheda Go/No-Go (massimo 1 pagina)

- **Verdetto preliminare:** **GO consigliato** / **VALUTARE con consulente** /
  **NO-GO**, con motivazione in due righe.
- **Beneficio stimato:** investimento previsto, contributo lordo stimato (fondo
  perduto / tasso agevolato / credito d'imposta), eventuali costi di pratica o
  perizia da considerare, stima del beneficio netto (indicando esplicitamente
  che è una stima da validare col commercialista).
- **Rischi e punti di attenzione** (date ordine/acconto, plafond De Minimis,
  cumulabilità, vincoli).
- **Decisione richiesta:** cosa deve confermare il titolare ed entro quale data.

Appena il titolare decide GO o NO-GO, registra la scelta come pagina condivisa
`decision` nella Conoscenza viva del Brain (`company_brain_write` via
`tool_call`, con `owner` esplicito, come bozza provvisoria da confermare), così
tutta l'azienda (inclusi Amministrazione e Controllo di Gestione) conosce
l'esito e il motivo.
