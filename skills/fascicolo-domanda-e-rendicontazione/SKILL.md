---
name: fascicolo-domanda-e-rendicontazione
description: "Prepara e verifica il fascicolo per presentare una domanda di finanza agevolata e per la successiva rendicontazione delle spese: preventivi, dichiarazioni, verifica CUP e diciture obbligatorie in fattura, bonifici parlanti, quietanze, calcolo plafond De Minimis e scadenze tramite script Python deterministico."
license: Proprietary
metadata:
  hermes:
    tags: [Bandi, Domanda, Rendicontazione, CUP, De Minimis, Quietanze]
    related_skills: [scheda-fattibilita-e-cumulabilita, monitoraggio-progetti-finanziati, onboarding-bandi-agevolazioni]
---

# Fascicolo di domanda e rendicontazione

Molti contributi vinti vengono decurtati o revocati non per mancanza del
progetto, ma per errori formali in rendicontazione: una fattura senza CUP, un
pagamento in contanti o cumulativo, una quietanza mancante o un giorno di
ritardo. Qui la precisione è tutto.

## Fase A: fascicolo di domanda

Per ogni bando approvato dal titolare crea una cartella datata
`bandi/pratiche/<AAAA-MM-Nome-Bando>/` e raccogli dai documenti nel Brain
(`company_documents_search` via `tool_call`) e dalla Conoscenza viva
(`company_brain_knowledge` via `tool_call`) la checklist dei documenti:

- visura camerale aggiornata e documento d'identità del legale rappresentante;
- ultimi bilanci approvati / situazioni contabili e verifica dimensione PMI;
- preventivi dettagliati (e preventivi comparativi se richiesti dal bando),
  coerenti con le voci di spesa ammesse;
- bozza della relazione tecnica/descrittiva del progetto (solo dati verificati
  dal Brain e dal titolare);
- dichiarazioni richieste (De Minimis, antiriciclaggio, titolare effettivo,
  DNSH se PNRR) preparate in bozza per revisione del consulente e firma del
  legale rappresentante;
- marca da bollo o deleghe se previste.

## Fase B: controlli di rendicontazione (anti-revoca)

Prima di caricare una fattura o un pagamento in rendicontazione, controlla
sempre ogni singolo requisito del bando:

1. **Data della spesa:** ordine, DDT, fattura e pagamento cadono nella finestra
   temporale ammessa dal bando?
2. **CUP e dicitura obbligatoria in fattura:** se il bando richiede il Codice
   Unico di Progetto (CUP) o una dicitura specifica nella fattura elettronica,
   verifica che compaia esattamente come prescritto (o segnala subito se serve
   un'integrazione/regolarizzazione consentita dall'ente).
3. **Tracciabilità del pagamento:** solo bonifico bancario/SEPA o strumenti
   tracciabili ammessi dal bando, dal conto aziendale, con causale chiara
   (numero fattura + CUP se richiesto). Segnala subito pagamenti in contanti,
   compensazioni, carte personali o bonifici cumulativi non scomposti.
4. **Quietanza e prova di addebito:** contabile definitiva eseguita (non
   semplice disposizione revocabile) + estratto conto che prova l'addebito +
   eventuale liberatoria del fornitore su carta intestata.
5. **Beni consegnati e collaudati:** DDT, verbale di installazione/collaudo,
   foto della targhetta/matricola o perizia tecnica asseverata se richiesta.

Se durante i controlli emergono errori ripetitivi a monte (ordini emessi senza
CUP, fatture non conformi, bonifici cumulativi), segnalali subito per correggere
la pratica in corso e annota l'episodio datato in
`bandi/miglioramenti-osservati.md` per il riesame mensile del processo.

## Calcoli deterministici (mai a mente)

Usa lo script `scripts/controlla_bandi.py` incluso in questa skill per:
- verificare il plafond **De Minimis** residuo su finestra mobile di 3 anni
  (massimale 300.000 euro, Reg. UE 2023/2831);
- calcolare i giorni residui alle scadenze (`rosso` <=10 gg, `ambra` <=30 gg,
  `scaduto` <0 gg);
- controllare la completezza di un elenco spese di rendicontazione (CUP,
  fattura, bonifico, estratto conto, quietanza, data nella finestra).

Se un portale o una procedura di caricamento ricorre su più pratiche aziendali,
salva le istruzioni operative come **Skill aziendale** condivisa
(`save_company_skill` via `tool_call`).

## Regola ferma

Non invii mai domande o rendicontazioni e non firmi dichiarazioni: consegni il
fascicolo completo, l'elenco di ciò che manca e le bozze da far approvare al
titolare e al consulente.
