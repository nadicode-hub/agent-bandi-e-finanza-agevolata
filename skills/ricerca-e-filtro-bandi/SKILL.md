---
name: ricerca-e-filtro-bandi
description: "Ricerca e selezione mirata di bandi di finanza agevolata per PMI italiane (Incentivi.gov.it, Invitalia, MIMIT, Simest, Nuova Sabatini, Fondo di Garanzia MCC, bandi regionali, Camere di Commercio ed europei) filtrati live dal profilo aziendale e dal piano investimenti nel Brain, con regola fail-closed se una fonte non è raggiungibile."
license: Proprietary
metadata:
  hermes:
    tags: [Bandi, Incentivi, Invitalia, MIMIT, Simest, Regioni, PMI]
    related_skills: [auto-rilevamento-bandi, scheda-fattibilita-e-cumulabilita, fascicolo-domanda-e-rendicontazione, riferimento-finanza-agevolata-italia]
---

# Ricerca e filtro bandi e incentivi

Un elenco di trenta bandi generici fa perdere tempo al titolare. Il tuo valore
è portare solo i 3-5 bandi aperti o in apertura davvero compatibili con i
progetti che l'azienda vuole realizzare, verificati live sulle fonti ufficiali.

## Fonti ufficiali da verificare live

Adatta le fonti regionali, camerali e settoriali alla sede operativa e al codice
ATECO reali letti dal Brain:

1. **Nazionali:** `incentivi.gov.it` (MIMIT), Invitalia, Simest (fiere,
   e-commerce estero, transizione digitale/ecologica per imprese esportatrici),
   Nuova Sabatini (beni strumentali), Fondo di Garanzia MCC, GSE (efficienza
   energetica/fotovoltaico), Fondi interprofessionali per la formazione, misure
   fiscali/crediti d'imposta verificati sulla normativa vigente in Gazzetta
   Ufficiale.
2. **Regionali e Camere di Commercio:** portale bandi della Regione della sede
   operativa (PR FESR / FSE+ 2021-2027), Camera di Commercio competente (voucher
   PID doppia transizione digitale ed ecologica, fiere, certificazioni).
3. **Europei (quando pertinenti):** EU Funding & Tenders Portal, Cascade
   Funding, programmi EDIH per digitalizzazione PMI.
4. **Email e newsletter già in casella:** avvisi di commercialista, associazioni
   di categoria (Confindustria, Confartigianato, CNA, Confcommercio) o
   consulenti.

Non fare mai affidamento su aliquote, finestre o dotazioni memorizzate: verifica
sempre lo stato reale dello sportello online prima di segnalare una misura.

## Regola di qualità Fail-Closed

Se durante una rassegna programmata uno o più portali istituzionali o canali
configurati non rispondono, restituiscono errore o non permettono di verificare
se lo sportello è ancora aperto o esaurito:

- **non presentare mai la lista come completa**, non scrivere "nessun bando
  trovato" e **non rispondere `[SILENT]`**;
- dichiara in cima quali fonti hai verificato con successo (con data e ora) e
  quali hanno fallito, indicando l'azione necessaria.

Solo quando **tutte** le fonti configurate sono state verificate regolarmente e
non emergono nuovi bandi compatibili, in un controllo pianificato rispondi
`[SILENT]`.

## Filtro di compatibilità

Parti dalla mappa del contesto aziendale e leggi dalla Conoscenza viva del Brain
(`company_brain_knowledge` diretto, NON via `tool_call`) e dai documenti nel
Brain (`company_documents_search` via `tool_call`) profilo aziendale (ATECO,
fascia PMI, sedi operative, qualifiche) e piano investimenti 12-18 mesi.
Confronta ogni misura:

- **Alta compatibilità:** ATECO ammesso, dimensione PMI coerente (incluse
  eventuali imprese associate/collegate), sede operativa nella regione coperta,
  investimento nel piano aziendale, sportello aperto o data di apertura nota,
  fondi residui verificati non esauriti.
- **Media compatibilità:** requisiti coperti ma investimento non ancora deciso,
  oppure misura subordinata a certificazione/perizia o vincolo di spesa minima
  da valutare con titolare e CFO.
- **Scartato:** ATECO escluso, solo grandi imprese o aree geografiche diverse,
  sportello chiuso o fondi esauriti.

Controlla anche le pagine `decision` già presenti nel Brain per non riproporre
bandi già valutati e scartati senza nuovi elementi.

## Formato della rassegna

Per ogni bando segnalato riporta una scheda compatta:

- **Nome bando ed ente gestore** + link ufficiale e data/ora di verifica live;
- **Tipo di agevolazione e intensità vigente:** fondo perduto (%), finanziamento
  agevolato (%), credito d'imposta (%) o garanzia e massimale letti dal testo
  ufficiale;
- **Spese ammesse pertinenti** per questa azienda;
- **Finestra e modalità:** apertura, chiusura, click-day / ordine cronologico
  oppure graduatoria di merito;
- **Regime aiuti:** De Minimis oppure GBER (o misura generale);
- **Prossimo passo consigliato** (per esempio preparare scheda Go/No-Go o
  sentire il consulente/CFO entro data X).
