---
name: monitoraggio-progetti-finanziati
description: "Presidia i progetti già ammessi a contributo dopo la concessione: avanzamento lavori (SAL), richieste di proroga o variazione, vincoli di non alienazione e destinazione d'uso dei beni, obblighi di pubblicità/targhetta, conservazione documentale, DURC e registro De Minimis aggiornato."
license: Proprietary
metadata:
  hermes:
    tags: [Bandi, Monitoraggio, Vincoli, SAL, Post-concessione, De Minimis]
    related_skills: [auto-rilevamento-bandi, fascicolo-domanda-e-rendicontazione, scheda-fattibilita-e-cumulabilita, riferimento-finanza-agevolata-italia]
---

# Monitoraggio progetti finanziati e vincoli post-concessione

Ottenere il decreto di concessione è solo metà del lavoro: la revoca del
contributo può arrivare anche anni dopo per una proroga chiesta in ritardo,
un bene spostato di sede, un DURC irregolare all'erogazione o un obbligo di
pubblicità dimenticato.

## Registro dei progetti attivi e condivisione nel Brain

Per ogni contributo concesso mantieni una scheda operativa in
`bandi/progetti-attivi.md` (aggiornando `bandi/scadenze.json` e
`bandi/deminimis.json`), e registra i vincoli chiave (CUP, divieti di
alienazione, obblighi di dicitura in fattura e scadenze critiche) nella
Conoscenza viva del Brain (`company_brain_write` via `tool_call`, `kind: entity`
o `policy` con `owner` esplicito, come bozza provvisoria da confermare tramite
`company_brain_knowledge` `confirm` o nel Brain di Nadia), così CFO,
Amministrazione e Operazioni conoscono i vincoli prima di vendere un bene o
pagare una fattura:

- nome misura, ente gestore, numero decreto/protocollo, CUP e COR (Codice
  Concessione RNA);
- importo investimento ammesso, contributo concesso (e relativo ESL) e modalità
  di erogazione (anticipo con eventuale fideiussione, SAL, saldo);
- data avvio lavori, data fine lavori prevista e termine ultimo di
  rendicontazione;
- vincoli post-saldo: anni di non alienazione/mantenimento sede e destinazione
  d'uso dei beni agevolati (verifica il decreto specifico), eventuali obblighi
  occupazionali, targhette/loghi di pubblicità (emblema UE, PNRR o Regione sul
  sito e sul bene);
- periodo di conservazione obbligatoria dell'intero fascicolo digitale (di norma
  10 anni dalla concessione o secondo decreto).

## Controlli mensili

Leggi prima la Conoscenza viva (`company_brain_knowledge` diretto, NON via
`tool_call`), i documenti nel Brain (`company_documents_search` via `tool_call`)
e gli eventuali aggiornamenti da ERP/SQL:

1. **SAL, fine lavori e proroghe:** se un fornitore è in ritardo, segnala almeno
   **45 giorni prima** se conviene preparare con il consulente una richiesta
   motivata di proroga o variazione di progetto.
2. **DURC e visura camerale:** verifica la regolarità prima di ogni richiesta di
   erogazione (molti enti sospendono o bloccano il bonifico con DURC irregolare
   o verifiche ex art. 48-bis DPR 602/1973 pendenti), coordinandoti con
   Amministrazione.
3. **Pubblicità, DNSH e conservazione:** ricorda gli obblighi di targhetta/logo,
   documentazione DNSH ex post e integrità del fascicolo digitale in caso di
   controllo documentale o ispezione in loco.
4. **Registro De Minimis e RNA:** aggiorna `bandi/deminimis.json` ogni volta che
   arriva una nuova concessione o esce un aiuto dalla finestra mobile dei 3 anni,
   ricalcola il plafond residuo con `scripts/controlla_bandi.py` e ricorda la
   verifica live sul Registro Nazionale Aiuti (RNA) prima di nuove domande.
5. **Aggiornamento processi condivisi:** se noti errori ripetitivi tra pratiche
   diverse (es. ordini partiti senza CUP o bonifici cumulativi), proponi in
   chiusura di mese un aggiornamento concreto della pagina `process` o `policy`
   nella Conoscenza viva, verificando le pagine `decision` già confermate per
   non riproporre temi già chiusi.
