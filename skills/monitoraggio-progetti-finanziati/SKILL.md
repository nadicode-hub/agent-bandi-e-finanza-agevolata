---
name: monitoraggio-progetti-finanziati
description: "Presidia i progetti già ammessi a contributo dopo la concessione: avanzamento lavori (SAL), richieste di proroga o variazione, vincoli di non alienazione e destinazione d'uso dei beni, obblighi di pubblicità/targhetta, conservazione documentale, registro De Minimis aggiornato e riesame mensile di processo (velocità di revisione)."
license: Proprietary
metadata:
  hermes:
    tags: [Bandi, Monitoraggio, Vincoli, SAL, Post-concessione]
    related_skills: [fascicolo-domanda-e-rendicontazione, onboarding-bandi-agevolazioni, scheda-fattibilita-e-cumulabilita]
---

# Monitoraggio progetti finanziati, vincoli e riesame mensile

Ottenere il decreto di concessione è solo metà del lavoro: la revoca del
contributo può arrivare anche anni dopo per una proroga chiesta in ritardo,
un bene spostato di sede o un obbligo di pubblicità dimenticato.

## Registro dei progetti attivi e condivisione nel Brain

Per ogni contributo concesso mantieni una scheda operativa in
`bandi/progetti-attivi.md` (e aggiorna `bandi/scadenze.json` e
`bandi/deminimis.json`), e registra anche i vincoli chiave (CUP, divieti di
alienazione, obblighi di dicitura in fattura e scadenze critiche) nella
Conoscenza viva del Brain (`company_brain_write` via `tool_call`, `kind: entity`
o `policy` con `owner` esplicito, come bozza provvisoria da confermare), così
Amministrazione e Operazioni conoscono i vincoli prima di vendere un bene o
pagare una fattura:

- nome misura, ente gestore, numero decreto/protocollo, CUP e COR (Codice
  Concessione RNA);
- importo investimento ammesso, contributo concesso e modalità di erogazione
  (anticipo, SAL, saldo);
- data avvio lavori, data fine lavori prevista e termine ultimo di
  rendicontazione;
- vincoli post-saldo: anni di non alienazione/mantenimento sede dei beni
  agevolati (spesso 3 o 5 anni per PMI), eventuali obblighi occupazionali,
  targhette/loghi di pubblicità (per esempio emblema UE o PNRR sul sito o sul
  bene);
- periodo di conservazione obbligatoria dell'intero fascicolo digitale (spesso
  10 anni dalla concessione).

## Controlli mensili

1. Verifica i SAL e la data di fine lavori: se un fornitore è in ritardo,
   segnala almeno **45 giorni prima** se conviene preparare con il consulente
   una richiesta motivata di proroga o variazione.
2. Verifica la validità di DURC e visura camerale prima di ogni richiesta di
   erogazione (molti enti sospendono il bonifico con DURC irregolare o scaduto).
3. Ricorda gli obblighi di pubblicità/targhetta e la conservazione del fascicolo
   in caso di controllo documentale o ispezione in loco.
4. Aggiorna `bandi/deminimis.json` ogni volta che arriva una nuova concessione
   o esce un aiuto dalla finestra mobile dei 3 anni, e ricalcola il plafond
   residuo con `scripts/controlla_bandi.py`.

## Riesame mensile del processo (velocità di revisione)

In chiusura del controllo mensile (o su richiesta), rileggi
`bandi/miglioramenti-osservati.md` e verifica le pagine `decision` già presenti
nel Brain (`company_brain_knowledge` via `tool_call`) per non riproporre temi
già chiusi senza fatti nuovi:

- Seleziona al massimo **1-3 proposte concrete di miglioramento** sostenute
  ciascuna da almeno **2 episodi reali datati** (per esempio introdurre un
  controllo preventivo del CUP prima di inviare ordini di investimento o un
  promemoria automatico per il DURC).
- Presenta ogni proposta distinguendo chiaramente gli episodi osservati dal
  *riferimento di buona pratica* suggerito.
- **Se approvata:** aggiorna la pagina condivisa `process` o `policy` nella
  Conoscenza viva del Brain con `company_brain_write` (chiedendo conferma
  esplicita via `company_brain_knowledge` `confirm` o nel Brain di Nadia) e
  registra una pagina `decision`.
- **Se respinta o rinviata:** registra comunque una pagina `decision` condivisa
  nel Brain con data e motivo, così nessun Agente insiste sullo stesso punto
  senza elementi nuovi.
