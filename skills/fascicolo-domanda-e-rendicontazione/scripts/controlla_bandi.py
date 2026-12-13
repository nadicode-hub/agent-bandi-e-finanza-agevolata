#!/usr/bin/env python3
"""Controlli deterministici per bandi e finanza agevolata (stdlib Python).

Sottocomandi:
  deminimis <file.json> [--oggi AAAA-MM-GG] [--massimale 300000]
      Verifica plafond De Minimis residuo su finestra mobile di 3 anni (Reg. UE 2023/2831).
  scadenze <file.json> [--oggi AAAA-MM-GG]
      Classifica scadenze di sportelli, domande, integrazioni e rendicontazioni.
  rendicontazione <file.json>
      Verifica completezza formale delle spese (finestra date, CUP, tracciabilità, quietanze).

Exit code:
  0 = nessun superamento, urgenza critica o errore
  1 = superamento plafond, scadenze critiche/scadute, spese non conformi o errori di riga
  2 = errore fatale di lettura file o JSON/argomenti non validi
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date, datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

Q2 = Decimal("0.01")


def parse_iso_date(raw: object) -> date:
    if not isinstance(raw, str):
        raise ValueError(f"Data non valida (attesa stringa): {raw!r}")
    text = raw.strip()
    if not text:
        raise ValueError("Data mancante o vuota")
    token = text.split(" ")[0].split("T")[0]
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%d/%m/%Y", "%d-%m-%Y", "%d.%m.%Y"):
        try:
            return datetime.strptime(token, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Formato data non riconosciuto: {raw!r}")


def dec(value: object) -> Decimal:
    if value is None or isinstance(value, bool):
        raise ValueError(f"Importo mancante o non valido: {value!r}")
    if isinstance(value, Decimal):
        return value.quantize(Q2, rounding=ROUND_HALF_UP)
    if isinstance(value, (int, float)):
        return Decimal(str(value)).quantize(Q2, rounding=ROUND_HALF_UP)
    if isinstance(value, str):
        cleaned = re.sub(r"(?i)\b(?:eur|euro)\b|€", "", value).strip().replace(" ", "")
        if not cleaned:
            raise ValueError("Importo vuoto")
        if "," in cleaned and "." in cleaned:
            if cleaned.rfind(",") > cleaned.rfind("."):
                cleaned = cleaned.replace(".", "").replace(",", ".")
            else:
                cleaned = cleaned.replace(",", "")
        elif "," in cleaned:
            cleaned = cleaned.replace(",", ".")
        try:
            return Decimal(cleaned).quantize(Q2, rounding=ROUND_HALF_UP)
        except InvalidOperation as exc:
            raise ValueError(f"Importo non numerico: {value!r}") from exc
    raise ValueError(f"Tipo importo non supportato: {value!r}")


def fmt_eur(value: Decimal) -> str:
    s = f"{dec(value):,.2f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".") + " €"


def subtract_three_years(ref: date) -> date:
    try:
        return ref.replace(year=ref.year - 3)
    except ValueError:
        return ref.replace(year=ref.year - 3, day=28)


def extract_records(data: object, key: str) -> list[dict]:
    if isinstance(data, list):
        items = data
    elif isinstance(data, dict):
        raw = data.get(key)
        items = [] if raw is None else raw
    else:
        raise ValueError(f"Struttura JSON non valida: atteso oggetto o lista per '{key}'")
    if not isinstance(items, list):
        raise ValueError(f"Il campo '{key}' deve essere una lista")
    return items


def cmd_deminimis(args: argparse.Namespace) -> int:
    oggi = parse_iso_date(args.oggi) if args.oggi else date.today()
    inizio_finestra = subtract_three_years(oggi)
    massimale = dec(args.massimale)
    data = json.loads(Path(args.file).read_text(encoding="utf-8-sig"))
    aiuti = extract_records(data, "aiuti")

    rilevanti: list[dict] = []
    errori: list[dict] = []
    totale_usato = Decimal("0.00")
    for idx, item in enumerate(aiuti, start=1):
        if not isinstance(item, dict):
            errori.append({"riga": idx, "errore": "voce non è un oggetto JSON"})
            continue
        try:
            dt = parse_iso_date(item.get("data_concessione"))
        except ValueError as exc:
            errori.append({"riga": idx, "misura": item.get("misura", ""), "errore": f"data_concessione: {exc}"})
            continue
        try:
            imp = dec(item.get("importo_esl"))
        except ValueError as exc:
            errori.append({"riga": idx, "misura": item.get("misura", ""), "errore": f"importo_esl: {exc}"})
            continue
        if inizio_finestra < dt <= oggi:
            totale_usato += imp
            rilevanti.append(
                {
                    "misura": item.get("misura", ""),
                    "ente": item.get("ente", ""),
                    "data_concessione": dt.isoformat(),
                    "importo_esl": float(imp),
                    "importo_esl_it": fmt_eur(imp),
                }
            )

    residuo = massimale - totale_usato
    nuovo_richiesto: Decimal | None = None
    if isinstance(data, dict):
        raw_nuovo = data.get("nuovo_contributo_esl")
        if raw_nuovo is not None and str(raw_nuovo).strip() != "":
            nuovo_richiesto = dec(raw_nuovo)

    esito: dict[str, object] = {
        "controllo": "de_minimis_mobile_3_anni",
        "data_riferimento": oggi.isoformat(),
        "inizio_finestra": inizio_finestra.isoformat(),
        "massimale_it": fmt_eur(massimale),
        "utilizzato": float(totale_usato),
        "utilizzato_it": fmt_eur(totale_usato),
        "residuo": float(residuo),
        "residuo_it": fmt_eur(residuo),
        "aiuti_in_finestra": rilevanti,
        "errori_lettura": errori,
        "superamento": residuo < 0,
    }
    if nuovo_richiesto is not None:
        dopo = residuo - nuovo_richiesto
        esito["nuovo_contributo_it"] = fmt_eur(nuovo_richiesto)
        esito["residuo_dopo_nuovo_it"] = fmt_eur(dopo)
        esito["capiente_per_nuovo"] = dopo >= 0
        if dopo < 0:
            esito["superamento"] = True

    print(json.dumps(esito, ensure_ascii=False, indent=2))
    return 1 if (esito["superamento"] or errori) else 0


def cmd_scadenze(args: argparse.Namespace) -> int:
    oggi = parse_iso_date(args.oggi) if args.oggi else date.today()
    data = json.loads(Path(args.file).read_text(encoding="utf-8-sig"))
    voci = extract_records(data, "scadenze")

    risultati: list[dict] = []
    errori: list[dict] = []
    urgenze = 0
    for idx, voce in enumerate(voci, start=1):
        if not isinstance(voce, dict):
            errori.append({"riga": idx, "errore": "voce non è un oggetto JSON"})
            continue
        try:
            dt = parse_iso_date(voce.get("data"))
        except ValueError as exc:
            errori.append({"riga": idx, "titolo": voce.get("titolo", ""), "errore": f"data: {exc}"})
            continue
        giorni = (dt - oggi).days
        if giorni < 0:
            fascia = "scaduto"
            urgenze += 1
        elif giorni <= 10:
            fascia = "rosso"
            urgenze += 1
        elif giorni <= 30:
            fascia = "ambra"
        else:
            fascia = "ok"
        risultati.append(
            {
                "titolo": voce.get("titolo", ""),
                "bando": voce.get("bando", ""),
                "tipo": voce.get("tipo", ""),
                "data": dt.isoformat(),
                "giorni_residui": giorni,
                "stato": fascia,
            }
        )

    risultati.sort(key=lambda r: r["giorni_residui"])
    out = {
        "controllo": "scadenze_bandi",
        "data_riferimento": oggi.isoformat(),
        "totale": len(risultati),
        "urgenze_critiche": urgenze,
        "scadenze": risultati,
        "errori_lettura": errori,
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 1 if (urgenze > 0 or errori) else 0


def cmd_rendicontazione(args: argparse.Namespace) -> int:
    data = json.loads(Path(args.file).read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict):
        raise ValueError("Il file di rendicontazione deve essere un oggetto JSON")

    cup_atteso = str(data.get("cup_obbligatorio") or "").strip()
    raw_da = str(data.get("data_inizio_ammissibilita") or "").strip()
    raw_a = str(data.get("data_fine_ammissibilita") or "").strip()
    da = parse_iso_date(raw_da) if raw_da else None
    a = parse_iso_date(raw_a) if raw_a else None
    spese = extract_records(data, "spese")

    totale_ammissibile = Decimal("0.00")
    problemi: list[dict] = []
    for idx, s in enumerate(spese, start=1):
        if not isinstance(s, dict):
            problemi.append(
                {
                    "riga": idx,
                    "fornitore": "",
                    "numero_fattura": "",
                    "imponibile_it": "n/d",
                    "problemi": ["voce spesa non è un oggetto JSON"],
                }
            )
            continue

        mancanze: list[str] = []
        imp: Decimal | None = None
        try:
            imp = dec(s.get("imponibile"))
            if imp < 0:
                mancanze.append(f"imponibile negativo ({fmt_eur(imp)})")
        except ValueError as exc:
            mancanze.append(f"imponibile non valido: {exc}")

        raw_df = s.get("data_fattura")
        if raw_df is not None and str(raw_df).strip():
            try:
                df = parse_iso_date(raw_df)
                if da and df < da:
                    mancanze.append(f"data fattura {df} precedente all'inizio ammissibilità {da}")
                if a and df > a:
                    mancanze.append(f"data fattura {df} successiva alla fine ammissibilità {a}")
            except ValueError as exc:
                mancanze.append(f"data fattura non valida: {exc}")
        else:
            mancanze.append("data fattura mancante")

        if cup_atteso and str(s.get("cup_in_fattura") or "").strip() != cup_atteso:
            mancanze.append(f"CUP in fattura assente o diverso da {cup_atteso}")
        if not s.get("pagamento_tracciabile", False):
            mancanze.append("manca prova di pagamento tracciabile (bonifico eseguito)")
        if not s.get("estratto_conto_allegato", False):
            mancanze.append("manca estratto conto con addebito")
        if s.get("richiede_quietanza", False) and not s.get("quietanza_fornitore", False):
            mancanze.append("manca quietanza/liberatoria del fornitore")

        if mancanze:
            problemi.append(
                {
                    "riga": idx,
                    "fornitore": s.get("fornitore", ""),
                    "numero_fattura": s.get("numero_fattura", ""),
                    "imponibile_it": fmt_eur(imp) if imp is not None else "n/d",
                    "problemi": mancanze,
                }
            )
        elif imp is not None:
            totale_ammissibile += imp

    out = {
        "controllo": "rendicontazione_spese",
        "spese_totali": len(spese),
        "spese_conformi": len(spese) - len(problemi),
        "totale_conforme_it": fmt_eur(totale_ammissibile),
        "problemi": problemi,
        "ok": len(problemi) == 0,
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0 if out["ok"] else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Controlli deterministici per bandi e finanza agevolata.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_dm = sub.add_parser("deminimis")
    p_dm.add_argument("file")
    p_dm.add_argument("--oggi", default=None)
    p_dm.add_argument("--massimale", default="300000")
    p_dm.set_defaults(func=cmd_deminimis)

    p_sc = sub.add_parser("scadenze")
    p_sc.add_argument("file")
    p_sc.add_argument("--oggi", default=None)
    p_sc.set_defaults(func=cmd_scadenze)

    p_rd = sub.add_parser("rendicontazione")
    p_rd.add_argument("file")
    p_rd.set_defaults(func=cmd_rendicontazione)

    args = parser.parse_args()
    try:
        return args.func(args)
    except (OSError, json.JSONDecodeError, ValueError, InvalidOperation) as exc:
        print(json.dumps({"errore": str(exc)}, ensure_ascii=False, indent=2), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
