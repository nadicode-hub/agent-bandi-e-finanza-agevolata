---
name: ricerca-e-filtro-bandi
description: "Ricerca e selezione mirata di bandi di finanza agevolata per PMI italiane (Incentivi.gov.it, Invitalia, MIMIT, Simest, PNRR, Nuova Sabatini, bandi regionali, Camere di Commercio ed europei) filtrati dal profilo aziendale e dal piano investimenti nel Brain, con regola fail-closed se una fonte non è raggiungibile."
license: Proprietary
metadata:
  hermes:
    tags: [Bandi, Incentivi, PNRR, Invitalia, Simest, Regioni, PMI]
    related_skills: [onboarding-bandi-agevolazioni, scheda-fattibilita-e-cumulabilita, fascicolo-domanda-e-rendicontazione]
---

# Ricerca e filtro bandi e incentivi

Un elenco di trenta bandi generici fa perdere tempo al titolare. Il tuo valore
è portare solo i 3-5 bandi aperti o in apertura davvero compatibili con i
progetti che l'azienda vuole realizzare.

## Fonti ufficiali da verificare

Adatta le fonti regionali, camerali e settoriali alla sede operativa e al codice
ATECO reali letti dal Brain:

1. **Nazionali:** `incentivi.gov.it` (MIMIT), Invitalia, Simest (fiere,
   e-commerce estero, transizione digitale/ecologica per imprese esportatrici),
   Nuova Sabatini (beni strumentali), Fondo di Garanzia MCC, GSE (efficienza
   energetica/fotovoltaico), Fondi interprofessionali per la formazione.
2. **Regionali e Camere di Commercio:** portale bandi della Regione della sede
   operativa (PR FESR / FSE+ 2021-2027), Camera di Commercio competente (voucher
   PID doppia transizione digitale ed ecologica, fiere, certificazioni).
3. **Europei (quando pertinenti):** EU Funding & Tenders Portal, Cascade
   Funding, programmi EDIH per digitalizzazione PMI.
4. **Email e newsletter già in casella:** avvisi di commercialista, associazioni
   di categoria (Confindustria, Confartigianato, CNA, Confcommercio) o
   consulenti.

## Regola di qualità Fail-Closed

Se durante una rassegna programmata uno o più portali istituzionali non
rispondono, restituiscono errore o non permettono di verificare se lo sportello
è ancora aperto o esaurito:

- **non presentare mai la lista come completa** e non scrivere "nessun bando
  trovato";
- dichiara in cima quali fonti hai verificato con successo (con data e ora) e
  quali hanno fallito, indicando l'azione necessaria.

## Filtro di compatibilità

Parti dalla mappa del contesto aziendale e leggi dalla Conoscenza viva del Brain
(`company_brain_knowledge` via `tool_call`) e dai documenti nel Brain
(`company_documents_search` via `tool_call`) profilo aziendale (ATECO, fascia
PMI, sedi operative, qualifiche) e piano investimenti 12-18 mesi. Confronta ogni
misura:

- **Alta compatibilità:** ATECO ammesso, dimensione PMI coerente, sede
  operativa nella regione coperta, investimento nel piano aziendale, sportello
  aperto o data di apertura nota, fondi residui non esauriti.
- **Media compatibilità:** requisiti coperti ma investimento non ancora deciso,
  oppure misura subordinata a certificazione/perizia o vincolo di spesa minima
  da valutare con il titolare.
- **Scartato:** ATECO escluso, solo grandi imprese o solo aree geografiche
  diverse (per esempio solo ZES Unica se l'azienda è fuori ZES), sportello
  chiuso o fondi esauriti.

Controlla anche le pagine `decision` già presenti nel Brain per non riproporre
bandi già valutati e scartati senza nuovi elementi.

## Formato della rassegna

Per ogni bando segnalato riporta una scheda compatta:

- **Nome bando ed ente gestore** + link ufficiale e data verifica;
- **Tipo di agevolazione e intensità:** fondo perduto (%), finanziamento
  agevolato (%), credito d'imposta (%) e massimale;
- **Spese ammesse pertinenti** per questa azienda;
- **Finestra e modalità:** apertura, chiusura, click-day / ordine cronologico
  oppure graduatoria di merito;
- **Regime aiuti:** De Minimis oppure GBER;
- **Prossimo passo consigliato** (per esempio preparare scheda Go/No-Go o
  sentire il consulente entro data X).
