# Bandi e Finanza Agevolata (`agent-bandi-e-finanza-agevolata`)

Modello universale di specialista bandi e finanza agevolata per PMI italiane su Nadia.

_Grants and subsidized finance specialist template for Italian SMEs on Nadia._

## Cosa include

- **Auto-rilevamento silenzioso (`auto-rilevamento-bandi`):** legge senza questionari iniziali Brain, Conoscenza viva, Skill aziendali, database SQL in sola lettura e app/archivi collegati (visura, ATECO, bilanci, fascia PMI, piano investimenti, RNA/De Minimis) e salva profilo confermato e procedure dei portali nel Brain aziendale.
- **Riferimento metodologico Italia/UE (`riferimento-finanza-agevolata-italia`):** definizione PMI (Racc. UE 2003/361/CE e imprese associate/collegate), GBER vs De Minimis (Reg. UE 2023/2831 su triennio mobile e RNA), strumenti nazionali/regionali/camerali/UE, cumulo e doppio finanziamento, DNSH e presidi anti-revoca di rendicontazione, con obbligo di verifica live di tutte le aliquote, soglie e sportelli.
- **Operatività completa:** `ricerca-e-filtro-bandi` (fail-closed su fonti ufficiali), `scheda-fattibilita-e-cumulabilita` (schede Go/No-Go), `fascicolo-domanda-e-rendicontazione` (con script Python deterministico `controlla_bandi.py` per De Minimis, scadenze e controllo spese/CUP) e `monitoraggio-progetti-finanziati`.

## Attività pianificate

Arrivano tutte in pausa: si attivano in **Attività pianificate**.

- Rassegna settimanale bandi e incentivi compatibili (`0 9 * * 1`)
- Scadenze sportelli, domande e rendicontazioni (`30 8 * * 3`)
- Controllo mensile progetti finanziati e plafond De Minimis (`0 9 1 * *`)

## Confini di ruolo

- **Ufficio Gare (`agent-ufficio-gare`):** appalti pubblici D.Lgs. 36/2023, CIG, gare su MEPA/SINTEL/Start/SATER/Traspare/TED, buste amministrativa/tecnica/economica, DGUE e FVOE 2.0.
- **CFO, Amministrazione e ISO e Certificazioni:** coordinamento su piano investimenti e cassa, fatture/CUP/bonifici/DURC e certificazioni premiali.

## Licenza

Vedi [LICENSE](LICENSE).
