#!/usr/bin/env python3
"""Dice, a ogni apertura di sessione, quali fonti di un'analisi privata sono invecchiate e se la normativa è cambiata.

Perché esiste. Un'analisi che si appoggia a leggi, guide di settore e strumenti della community
diventa falsa da sola: una legge di bilancio cambia un'aliquota, un testo unico rinumera gli
articoli, una guida di settore esce in edizione nuova. Il 2026-12-18 il proprietario ha chiesto
che all'avvio non si controllino solo i progetti collegati ma anche le fonti e la normativa. Il
controllo dei progetti lo fa `ascolto-progetti.py`; questo strumento fa il resto.

Che cosa legge. `_notes/fonti-registro.json`, privato, con questa forma:

  {"legal_consultant": "radice del progetto con l'indice normativo",
   "max_giorni_corpus": 3,
   "fonti": [{"id": "breve", "tipo": "norma|web|guida|community|progetto",
              "titolo": "che cos'è", "rif": "URN, URL o percorso",
              "usata_in": "dove serve", "verificata_il": "AAAA-MM-GG",
              "rivedere_ogni_giorni": 365, "da_leggere": false,
              "sorveglia": ["\\"frase esatta\\"", "..."]}]}

Che cosa controlla. Le fonti con `da_leggere` vero, che restano segnalate finché qualcuno non le
legge e aggiorna il registro. Le fonti la cui verifica è più vecchia di `rivedere_ogni_giorni`.
La freschezza dell'indice normativo, dalla data dell'ultimo aggiornamento automatico nel suo
registro. E gli atti entrati nell'indice dopo l'ultimo controllo segnato che contengono una delle
frasi sorvegliate, esclusi quelli già nel registro: sono i candidati a modificare una norma usata.
L'ultimo controllo si scrive in `_notes/fonti-registro-stato.json` solo con `--segna`, dopo che gli
atti nuovi sono stati letti e riportati nell'analisi, come fa `ascolto-progetti.py`. La data di un
atto è quella della firma e non quella in cui entra nell'indice, spesso settimane dopo: si guarda
quindi anche indietro di MARGINE giorni, tolti gli atti già visti.
`legal_consultant` può essere relativo alla radice di questo repository.

Se il registro manca, cioè in un clone pubblico, esce 0 senza dire niente. Non apre la rete:
legge l'indice SQLite in sola lettura.

Uso:
  python tools/fonti-registro.py            # esce 1 se c'è qualcosa da fare
  python tools/fonti-registro.py --segna    # registra oggi come ultimo controllo della normativa
"""
import argparse
import datetime as dt
import json
import re
import sqlite3
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
REGISTRO = RADICE / "_notes" / "fonti-registro.json"
STATO = RADICE / "_notes" / "fonti-registro-stato.json"
MARGINE = dt.timedelta(days=90)


def data(s):
    return dt.date.fromisoformat(str(s)[:10])


def ultimo_aggiornamento_corpus(radice):
    log = radice / "data" / "index" / "auto_update.log"
    if not log.exists():
        return None, []
    righe = log.read_text(encoding="utf-8", errors="replace").splitlines()
    fine = [r for r in righe if "fine aggiornamento automatico" in r]
    if not fine:
        return None, []
    quando = data(fine[-1].split()[0])
    # gli avvisi dell'ultima esecuzione: le righe dopo l'ultimo inizio
    inizi = [i for i, r in enumerate(righe) if "inizio aggiornamento" in r]
    da = inizi[-1] if inizi else max(0, len(righe) - 15)
    avvisi = list(dict.fromkeys(r.split("  ", 1)[-1] for r in righe[da:] if "ATTENZIONE" in r))
    return quando, avvisi


def atti_nuovi(radice, frasi, dopo, noti):
    db = radice / "data" / "index" / "legge.sqlite"
    if not db.exists():
        return None
    con = sqlite3.connect(f"file:{db.as_posix()}?mode=ro", uri=True)
    trovati = {}
    for frase in frasi:
        try:
            righe = con.execute(
                "select distinct urn, data, titolo from chunks where chunks match ? and data > ?",
                (frase, dopo.isoformat()),
            ).fetchall()
        except sqlite3.OperationalError as e:
            print(f"  frase non valida per l'indice: {frase} ({e})")
            continue
        for urn, d, titolo in righe:
            if urn in noti:
                continue
            trovati.setdefault(urn, (d, re.sub(r"\s*\(\w+\)\s*$", "", titolo or ""), set()))[2].add(frase)
    con.close()
    return trovati


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--segna", action="store_true")
    a = ap.parse_args()
    if not REGISTRO.exists():
        return 0
    reg = json.loads(REGISTRO.read_text(encoding="utf-8"))
    oggi = dt.date.today()
    stato = json.loads(STATO.read_text(encoding="utf-8")) if STATO.exists() else {}
    fonti = reg.get("fonti", [])
    problemi = []

    lc = reg.get("legal_consultant")
    if lc:
        radice = (RADICE / lc).resolve()
        dopo = data(stato.get("ultimo_controllo_normativa", reg.get("controllo_iniziale", "2026-01-01"))) - MARGINE
        frasi = sorted({fr for f in fonti for fr in f.get("sorveglia", [])})
        visti = set(stato.get("atti_visti", []))
        noti = {f["rif"] for f in fonti if str(f.get("rif", "")).startswith("urn:")} | visti
        nuovi = atti_nuovi(radice, frasi, dopo, noti)
    if a.segna:
        if lc:
            if nuovi is None:
                print("fonti-registro: indice normativo non trovato, controllo non segnato: nessun atto è stato guardato")
                return 1
            # Il riepilogo ne mostra dodici: qui si elencano tutti, perché da ora non ricompaiono.
            for urn, (d, titolo, _) in sorted(nuovi.items(), key=lambda x: x[1][0], reverse=True):
                print(f"   segnato come visto: {d} {titolo[:110]} <{urn}>")
            stato["atti_visti"] = sorted(visti | set(nuovi))
        stato["ultimo_controllo_normativa"] = oggi.isoformat()
        STATO.write_text(json.dumps(stato, indent=2) + "\n", encoding="utf-8")
        print(f"fonti-registro: controllo della normativa segnato al {oggi.isoformat()}")
        return 0

    for f in fonti:
        if f.get("da_leggere"):
            problemi.append(f"da leggere: {f['titolo']} [{f['id']}] -> {f.get('usata_in', '')}")
    for f in fonti:
        giorni = f.get("rivedere_ogni_giorni")
        if giorni and f.get("verificata_il") and (oggi - data(f["verificata_il"])).days > giorni:
            problemi.append(f"da riverificare: {f['titolo']} [{f['id']}], verificata il {f['verificata_il']}, ogni {giorni} giorni")

    if lc:
        quando, avvisi = ultimo_aggiornamento_corpus(radice)
        massimo = reg.get("max_giorni_corpus", 3)
        if quando is None:
            problemi.append(f"indice normativo: nessun aggiornamento registrato in {radice.as_posix()}")
        elif (oggi - quando).days > massimo:
            problemi.append(f"indice normativo fermo dal {quando.isoformat()}: aggiornarlo prima di fidarsi del controllo")
        for av in avvisi:
            problemi.append(f"indice normativo, ultimo aggiornamento: {av}")
        if nuovi is None:
            problemi.append("indice normativo non trovato: controllo degli atti nuovi saltato")
        else:
            for urn, (d, titolo, quali) in sorted(nuovi.items(), key=lambda x: x[1][0], reverse=True)[:12]:
                problemi.append(f"atto non ancora visto, firmato dopo il {dopo.isoformat()}: {d} {titolo[:110]} <{urn}> per {', '.join(sorted(quali))}")
            if len(nuovi) > 12:
                problemi.append(f"... e altri {len(nuovi) - 12} atti nuovi")

    if not problemi:
        return 0
    print(f"fonti-registro: {len(problemi)} voci da guardare")
    for p in problemi:
        print("   " + p)
    print("   rimedio: aggiornare _notes/fonti-registro.json e l'analisi, poi: python tools/fonti-registro.py --segna")
    return 1


if __name__ == "__main__":
    sys.exit(main())
