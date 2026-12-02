#!/usr/bin/env python3
"""Controlli deterministici per bandi e finanza agevolata (stdlib Python).

Sottocomandi:
  deminimis <file.json> [--oggi AAAA-MM-GG] [--massimale 300000]
      Verifica plafond De Minimis residuo su finestra mobile di 3 anni (Reg. UE 2023/2831).
  scadenze <file.json> [--oggi AAAA-MM-GG]
      Classifica scadenze di sportelli, domande, integrazioni e rendicontazioni.
  rendicontazione <file.json>
      Verifica completezza formale delle spese (finestra date, CUP, tracciabilità, quietanze).
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

Q2 = Decimal("0.01")


def parse_iso_date(raw: str) -> date:
    return date.fromisoformat(raw.strip()[:10])


def dec(value: object) -> Decimal:
    return Decimal(str(value)).quantize(Q2, rounding=ROUND_HALF_UP)


def fmt_eur(value: Decimal) -> str:
    s = f"{dec(value):,.2f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".") + " €"


def subtract_three_years(ref: date) -> date:
    try:
        return ref.replace(year=ref.year - 3)
    except ValueError:
        return ref.replace(year=ref.year - 3, day=28)


def cmd_deminimis(args: argparse.Namespace) -> int:
    oggi = parse_iso_date(args.oggi) if args.oggi else date.today()
    inizio_finestra = subtract_three_years(oggi)
    massimale = dec(args.massimale)
    data = json.loads(Path(args.file).read_text(encoding="utf-8"))
    aiuti = data.get("aiuti", data if isinstance(data, list) else [])

    rilevanti: list[dict] = []
    totale_usato = Decimal("0.00")
    for item in aiuti:
        dt = parse_iso_date(item["data_concessione"])
        imp = dec(item["importo_esl"])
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
    nuovo_richiesto = dec(data["nuovo_contributo_esl"]) if isinstance(data, dict) and data.get("nuovo_contributo_esl") is not None else None
    esito = {
        "controllo": "de_minimis_mobile_3_anni",
        "data_riferimento": oggi.isoformat(),
        "inizio_finestra": inizio_finestra.isoformat(),
        "massimale_it": fmt_eur(massimale),
        "utilizzato": float(totale_usato),
        "utilizzato_it": fmt_eur(totale_usato),
        "residuo": float(residuo),
        "residuo_it": fmt_eur(residuo),
        "aiuti_in_finestra": rilevanti,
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
    return 1 if esito["superamento"] else 0


def cmd_scadenze(args: argparse.Namespace) -> int:
    oggi = parse_iso_date(args.oggi) if args.oggi else date.today()
    data = json.loads(Path(args.file).read_text(encoding="utf-8"))
    voci = data.get("scadenze", data if isinstance(data, list) else [])

    risultati: list[dict] = []
    urgenze = 0
    for voce in voci:
        dt = parse_iso_date(voce["data"])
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
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 1 if urgenze > 0 else 0


def cmd_rendicontazione(args: argparse.Namespace) -> int:
    data = json.loads(Path(args.file).read_text(encoding="utf-8"))
    cup_atteso = (data.get("cup_obbligatorio") or "").strip()
    da = parse_iso_date(data["data_inizio_ammissibilita"]) if data.get("data_inizio_ammissibilita") else None
    a = parse_iso_date(data["data_fine_ammissibilita"]) if data.get("data_fine_ammissibilita") else None
    spese = data.get("spese", [])

    totale_ammissibile = Decimal("0.00")
    problemi: list[dict] = []
    for idx, s in enumerate(spese, start=1):
        imp = dec(s.get("imponibile", 0))
        mancanze: list[str] = []
        if s.get("data_fattura"):
            df = parse_iso_date(s["data_fattura"])
            if da and df < da:
                mancanze.append(f"data fattura {df} precedente all'inizio ammissibilità {da}")
            if a and df > a:
                mancanze.append(f"data fattura {df} successiva alla fine ammissibilità {a}")
        else:
            mancanze.append("data fattura mancante")

        if cup_atteso and (s.get("cup_in_fattura") or "").strip() != cup_atteso:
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
                    "imponibile_it": fmt_eur(imp),
                    "problemi": mancanze,
                }
            )
        else:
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
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
