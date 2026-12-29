#!/usr/bin/env python3
"""Segnala, a ogni apertura di sessione, che cosa è cambiato nei progetti che alimentano un'analisi privata.

Perché esiste. Alcune analisi del livello privato dipendono dallo stato di altri progetti, che
avanzano in sessioni proprie: una fornitura in valutazione, una scadenza spostata, una nomina
firmata. Il 2026-12-15 il proprietario ha chiesto che l'analisi resti sempre aggiornata sullo
stato dei progetti senza doverlo ricordare a ogni sessione. Un controllo che conta i commit non
basta, perché non dice quali voci sono cambiate; questo strumento confronta lo stato attuale con
quello visto all'ultima lettura e stampa le sole differenze.

Che cosa legge. `_notes/ascolto-progetti.json`, privato, con una voce per progetto:

  {"progetti": [{"nome": "etichetta", "percorso": "radice del repository, anche relativa a questo",
                  "voci_json": {"file": "data/x.json", "ids": ["ID-1", "ID-2"]},
                  "file": ["percorso/relativo/da/seguire.md"],
                  "analisi": "file privato da aggiornare quando cambia qualcosa"}]}

Per ogni progetto riporta i commit arrivati dopo l'ultima lettura (oggetto, mai il diff), le voci
JSON il cui contenuto è cambiato, e i file seguiti modificati, anche non committati. Lo stato
visto si scrive in `_notes/ascolto-stato.json` solo con `--segna`, che l'agente lancia dopo aver
riportato le differenze nell'analisi: così una sessione che cade prima di aggiornare non perde
l'avviso. Legge solo repository locali, non apre la rete, non stampa contenuti delle voci.

Uso:
  python tools/ascolto-progetti.py            # differenze dall'ultima lettura, esce 1 se ce ne sono
  python tools/ascolto-progetti.py --segna    # registra lo stato attuale come letto
"""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
CONFIG = RADICE / "_notes" / "ascolto-progetti.json"
STATO = RADICE / "_notes" / "ascolto-stato.json"


def git(percorso: Path, *args: str) -> str:
    r = subprocess.run(["git", "-C", str(percorso), *args], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    return r.stdout.strip() if r.returncode == 0 else ""


def impronta(dati: object) -> str:
    return hashlib.sha256(json.dumps(dati, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


def voci_json(percorso: Path, spec: dict) -> dict:
    f = percorso / spec["file"]
    if not f.is_file():
        return {}
    dati = json.loads(f.read_text(encoding="utf-8"))
    elenco = dati if isinstance(dati, list) else next((v for v in dati.values() if isinstance(v, list)), [])
    ids = set(spec.get("ids", []))
    return {v["id"]: impronta(v) for v in elenco if isinstance(v, dict) and v.get("id") in ids}


def file_seguiti(percorso: Path, elenco: list) -> dict:
    out = {}
    for rel in elenco:
        f = percorso / rel
        if f.is_file():
            out[rel] = hashlib.sha256(f.read_bytes()).hexdigest()[:16]
    return out


def stato_attuale(p: dict) -> dict:
    percorso = RADICE / p["percorso"]
    return {
        "head": git(percorso, "rev-parse", "HEAD"),
        "voci": voci_json(percorso, p["voci_json"]) if p.get("voci_json") else {},
        "file": file_seguiti(percorso, p.get("file", [])),
    }


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--segna", action="store_true", help="registra lo stato attuale come letto")
    a = ap.parse_args()
    if not CONFIG.is_file():
        print("ascolto-progetti: nessun _notes/ascolto-progetti.json, niente da seguire")
        return 0
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    visto = json.loads(STATO.read_text(encoding="utf-8")) if STATO.is_file() else {}
    nuovo, avvisi, misurati = {}, 0, 0
    for p in cfg.get("progetti", []):
        nome, percorso = p["nome"], RADICE / p["percorso"]
        if not (percorso / ".git").exists():
            print(f"ascolto-progetti: {nome}: repository non raggiungibile, non misurato")
            if nome in visto:
                nuovo[nome] = visto[nome]  # --segna non deve dimenticare chi oggi non si raggiunge
            continue
        misurati += 1
        ora = stato_attuale(p)
        nuovo[nome] = ora
        prima = visto.get(nome)
        if a.segna:
            continue
        if prima is None:
            print(f"ascolto-progetti: {nome}: mai letto; leggere lo stato e poi --segna")
            avvisi += 1
            continue
        righe = []
        if prima["head"] != ora["head"]:
            log = git(percorso, "log", "--format=%h %ad %s", "--date=short", f"{prima['head']}..{ora['head']}")
            commit = [r for r in log.splitlines() if r]
            righe.append(f"{len(commit)} commit nuovi" + "".join(f"\n      {c}" for c in commit[:8]) if commit
                         else "HEAD è cambiato ma i commit non si elencano: storia riscritta o tornata indietro")
        cambiate = sorted(k for k in set(prima["voci"]) | set(ora["voci"]) if prima["voci"].get(k) != ora["voci"].get(k))
        if cambiate:
            righe.append("voci cambiate: " + ", ".join(cambiate))
        mod = sorted(k for k in set(prima["file"]) | set(ora["file"]) if prima["file"].get(k) != ora["file"].get(k))
        if mod:
            righe.append("file cambiati: " + ", ".join(mod))
        if righe:
            avvisi += 1
            print(f"ascolto-progetti: {nome}: " + "; ".join(righe))
            if p.get("analisi"):
                print(f"   da riportare in {p['analisi']}, poi: python tools/ascolto-progetti.py --segna")
    if a.segna:
        STATO.write_text(json.dumps(nuovo, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"ascolto-progetti: stato registrato per {misurati} progetti")
        return 0
    if not avvisi and misurati:
        print(f"ascolto-progetti: nessuna novità dall'ultima lettura ({misurati} progetti misurati)")
    return 1 if avvisi else 0


if __name__ == "__main__":
    sys.exit(main())
