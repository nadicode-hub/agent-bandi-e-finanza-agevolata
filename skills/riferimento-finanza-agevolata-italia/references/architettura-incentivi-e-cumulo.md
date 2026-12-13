# Architettura degli Incentivi, Aiuti di Stato e Cumulo (Italia / UE)

> **Regola di verifica live:** questo riferimento copre la struttura normativa e operativa stabile della finanza agevolata. **Non usare mai aliquote, percentuali di credito d'imposta, finestre di Legge di Bilancio, dotazioni residue o massimali settoriali come numeri fissi:** verifica sempre live su `incentivi.gov.it`, `mimit.gov.it`, `invitalia.it`, `simest.it`, `rna.gov.it`, `gazzettaufficiale.it`, portali regionali e Camere di Commercio prima di consegnare una valutazione.

## 1. Definizione PMI UE (Raccomandazione 2003/361/CE e DM 18/04/2005)

La qualifica di **Micro, Piccola o Media Impresa** non dipende solo dai numeri del bilancio della singola società: va verificata considerando i legami partecipativi e di controllo sull'ultimo bilancio chiuso (con perdita/acquisizione dello status solo se le soglie vengono superate o rientrate per **due esercizi consecutivi**).

- **Parametri dimensionali:**
  1. **ULA (Unità Lavorative Anno):** requisito sempre vincolante (micro < 10, piccola < 50, media < 250 ULA).
  2. **Soglia finanziaria (alternativa):** fatturato annuo **oppure** totale di bilancio (attivo patrimoniale) entro i limiti UE della fascia.
- **Tipologia di relazione tra imprese (errore più frequente nelle istruttorie):**
  - **Impresa autonoma:** nessuna partecipazione >= 25% detenuta da o in altre imprese (salvo eccezioni per investitori istituzionali/business angels entro i limiti della Raccomandazione). Si contano solo i dati propri.
  - **Impresa associata (25% <= quota <= 50%):** ai dati dell'azienda si sommano in misura **proporzionale** alla percentuale di capitale o diritti di voto (la maggiore tra le due) i dati delle imprese associate a monte e a valle.
  - **Impresa collegata (> 50% o influenza dominante, anche tramite persone fisiche operanti su mercati contigui/adiacenti):** ai dati dell'azienda si sommano al **100%** i dati delle imprese collegate.
- **Attenzione pratica:** se una PMI apparente è controllata da una holding o da soci con altre società nello stesso settore o filiera contigua, può risultare **Grande Impresa** ed essere esclusa (o subire revoca in controllo ex post). Segnala sempre eventuali partecipazioni e chiedi conferma al commercialista prima della domanda.

## 2. Disciplina Europea degli Aiuti di Stato: GBER vs De Minimis e RNA

Ogni misura selettiva che concede un vantaggio economico a imprese rientra in un preciso quadro europeo (artt. 107-108 TFUE):

### A. Regime De Minimis (Reg. UE 2023/2831 e regimi settoriali)
- **Meccanica del triennio mobile:** dal Reg. UE 2023/2831 il periodo di osservazione non è più per esercizi finanziari ma su **3 anni mobili** a ritroso dalla data di concessione del nuovo aiuto (es. per concessione il 15/06/2026 si sommano gli aiuti concessi tra il 15/06/2023 e il 15/06/2026).
- **Perimetro di "impresa unica":** il plafond non si calcola sulla singola P.IVA ma sull'**impresa unica** (tutte le imprese collegate tra loro secondo l'art. 2 par. 2 del Regolamento, comprese fusioni/scissioni rilevanti).
- **Regimi settoriali distinti:** produzione agricola primaria, pesca/acquacoltura e SIEG (Servizi di Interesse Economico Generale) hanno regolamenti e massimali propri — verifica sempre live il massimale vigente del settore applicabile prima di eseguire il calcolo in Python.
- **Calcolo in ESL (Equivalente Sovvenzione Lordo):** per un contributo a fondo perduto l'ESL coincide con l'importo del contributo; per finanziamenti a tasso agevolato o garanzie pubbliche (es. Fondo di Garanzia MCC) l'ESL è la quota di vantaggio finanziario attualizzato calcolata dall'ente gestore e registrata in RNA.

### B. Regime di Esenzione GBER (Reg. UE 651/2014 e s.m.i.)
- Utilizzato per aiuti di importo superiore o con finalità specifiche: investimenti a finalità regionale, R&S e innovazione, tutela ambientale ed efficienza energetica, formazione, consulenze PMI, fiere.
- **Condizioni inderogabili GBER:**
  - **Effetto di incentivazione (art. 6):** di norma la domanda deve essere presentata **prima** dell'avvio dei lavori (primo impegno giuridicamente vincolante a ordinare attrezzature o avviare lavori; studi preliminari di fattibilità non contano come avvio lavori).
  - **Divieto di concessione a "impresa in difficoltà" (art. 2 punto 18 GBER):** verifica sempre sul bilancio che non ricorrano perdite superiori alla metà del capitale sociale sottoscritto, procedure concorsuali o parametri di rapporto debito/patrimonio netto e EBITDA/interessi critici (per grandi imprese).
  - **Clausola Deggendorf:** esclusione in caso di aiuti illegali precedenti non restituiti.

### C. Registro Nazionale Aiuti di Stato (RNA — `rna.gov.it`)
- La verifica operativa sul file `bandi/deminimis.json` è un presidio interno, **mai sostitutivo** della visura ufficiale sul **Registro Nazionale Aiuti (RNA)** (e SIAN/SIPA per agricoltura/pesca).
- Ogni concessione registrata riporta il **COR (Codice Concessione RNA)**, la data di concessione (che fissa la finestra mobile) e l'importo **ESL** effettivo. Attenzione al ritardo di registrazione degli aiuti fiscali/automatici (che confluiscono spesso dopo la dichiarazione dei redditi nel quadro RS).

## 3. Mappa degli Strumenti di Finanza Agevolata (Italia ed UE)

Verifica sempre live apertura, dotazioni e aliquote correnti; questa è la tassonomia stabile degli strumenti da combinare:

1. **Contributo a fondo perduto (conto impianti / conto esercizio):** somma erogata senza obbligo di restituzione, in percentuale sulle spese ammissibili; spesso soggetta a ritenuta 4% (art. 28 DPR 600/1973) se in conto esercizio, mentre i contributi in conto impianti seguono il trattamento fiscale dei beni cui afferiscono (verifica con commercialista).
2. **Credito d'imposta:** compensabile in F24 tramite servizi telematici dell'Agenzia delle Entrate; spesso richiede comunicazioni preventive e consuntive su portali dedicati (es. GSE/MIMIT), perizie tecniche asseverate o certificazioni contabili del revisore, e rispetto delle finestre normative vigenti.
3. **Finanziamento agevolato:** mutuo a tasso zero o ridotto (es. misure Invitalia, Simest per internazionalizzazione, fondi rotativi regionali), spesso abbinato a una quota di fondo perduto e con durata e preammortamento definiti dal bando.
4. **Garanzia pubblica (Fondo di Garanzia PMI — MCC):** garanzia diretta o riassicurazione su finanziamenti bancari per investimenti o liquidità; riduce il costo del credito e facilita l'accesso bancario ma **assorbe plafond De Minimis/GBER per la propria quota ESL** (verificare sempre l'ESL prima di sommare altri bandi).
5. **Contributi in conto interessi (es. Nuova Sabatini):** contributo statale rapportato agli interessi convenzionali su finanziamenti/leasing per beni strumentali nuovi; verificare sempre live apertura fondi, maggiorazioni per beni 4.0/green/Sud e regole di cumulo.
6. **Bandi regionali (PR FESR / FSE+ 2021-2027) e Voucher Camere di Commercio (PID):** legati alla **sede operativa/unità locale** dove si realizza l'investimento (non alla sola sede legale), con sportelli a graduatoria di merito o a esaurimento fondi.
7. **Fondi interprofessionali e misure energetiche/europee:** fondi paritetici per la formazione continua, misure GSE per efficienza/rinnovabili, EU Funding & Tenders, Cascade Funding e programmi EDIH.

## 4. Cumulabilità e Divieto di Doppio Finanziamento

Due concetti distinti che non vanno mai confusi:

- **Divieto di doppio finanziamento (tipico PNRR — art. 9 Reg. UE 2021/241 e fondi strutturali UE):** la stessa quota di costo non può essere coperta due volte con due fonti di finanziamento pubblico.
- **Cumulabilità:** è ammessa solo se entrambe le misure la consentono espressamente, entro il limite del 100% della spesa effettivamente sostenuta (o del massimale di intensità GBER più favorevole applicabile), tenendo conto anche dell'eventuale non concorrenza alla formazione del reddito/IRAP quando prevista dalla norma.
- **Controllo obbligatorio prima di combinare due agevolazioni:** verifica (1) la clausola di cumulo nel testo di entrambi i bandi/decreti, (2) se uno dei due è misura generale (non aiuto di Stato) o aiuto di Stato, (3) l'ESL complessivo risultante e (4) la coerenza con il divieto di doppio finanziamento PNRR/FESR.

## 5. Principio DNSH (Do No Significant Harm) e Premialità ESG

Obbligatorio su tutte le misure finanziate da PNRR e spesso richiamato sui bandi FESR:
- L'investimento non deve arrecare danno significativo a nessuno dei **6 obiettivi ambientali** della Tassonomia UE (Reg. UE 2020/852): mitigazione cambiamenti climatici, adattamento, uso sostenibile risorse idriche, economia circolare, prevenzione inquinamento, biodiversità.
- Richiede verifiche documentali ex ante ed ex post (schede tecniche DNSH, certificazioni di prodotto, smaltimento rifiuti, classi energetiche, attestazioni fornitori) da raccogliere **prima** dell'acquisto, non in sede di rendicontazione finale.
- **Titoli premiali ricorrenti nelle graduatorie:** ISO 14001, ISO 50001, EMAS, UNI/PdR 125 (Parità di Genere), Rating di Legalità AGCM, impresa giovanile/femminile. Verifica con **ISO e Certificazioni** che i certificati siano validi alla data della domanda e per l'intera durata richiesta.

## 6. Presidi Anti-Revoca in Rendicontazione e Post-Concessione

1. **Finestra temporale delle spese:** verifica data di preventivo, conferma d'ordine, pagamento acconto, DDT, fattura elettronica e saldo rispetto alle date di ammissibilità del bando (e all'effetto di incentivazione). Un acconto pagato prima della domanda può invalidare l'intera voce di spesa.
2. **CUP e diciture in fattura (art. 5 D.L. 13/2023 conv. L. 41/2023 e regole del bando):** ogni fattura elettronica relativa a spese agevolate che prevedono il **Codice Unico di Progetto (CUP)** deve riportarlo nella struttura XML/causale insieme alla dicitura esatta richiesta dal bando. Se una fattura arriva priva di CUP, segnala subito l'anomalia per verificare con l'ente/consulente se è ammessa regolarizzazione (es. nota integrativa/storno e riemissione).
3. **Tracciabilità integrale dei pagamenti:** solo bonifici bancari/SEPA o strumenti espressamente ammessi, emessi dal conto corrente intestato all'impresa beneficiaria (evitando contanti, assegni non ammessi, compensazioni, carte personali o bonifici cumulativi privi di dettaglio univoco per fattura e CUP).
4. **Prova della spesa e della consegna:** servono contestualmente (a) fattura elettronica conforme, (b) contabile bancaria definitiva eseguita (non la semplice presa in carico), (c) estratto conto con evidenza dell'addebito, (d) eventuale quietanza liberatoria del fornitore secondo modello del bando, (e) DDT, verbale di installazione/collaudo, targhetta/matricola e perizia asseverata se prevista.
5. **DURC e regolarità all'erogazione:** prima di inviare un SAL o un saldo, verifica che DURC e visura camerale siano regolari e che non sussistano debiti erariali bloccanti (verifiche ex art. 48-bis DPR 602/1973).
6. **Vincoli post-saldo:** monitora la durata del **vincolo di non alienazione e mantenimento della sede/destinazione d'uso** dei beni agevolati (tipicamente 3 anni per PMI, 5 anni per alcune misure o grandi imprese — verifica il decreto specifico), eventuali vincoli occupazionali, obblighi di **pubblicità/targhetta** (emblema UE / PNRR / Regione su sito e beni) e la **conservazione decennale** del fascicolo digitale completo.
