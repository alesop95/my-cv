#!/usr/bin/env python3
"""Avvisa quando i progetti sono cresciuti dall'ultimo censimento e il CV rischia di essere indietro.

Perché esiste. Il CV e il profilo professionale derivano dal censimento dei progetti in
`_notes/censimento-progetti-<data>.md`, privato. I progetti però crescono ogni giorno, e nessuno
ricorda di rifare il censimento: il 2026-12-02 il proprietario ha osservato che i suoi progetti
erano «cresciuti di molto» rispetto a ciò che il CV raccontava. Decisione del 2026-12-03 (ADR-019,
voce 35): un controllo all'apertura di ogni sessione confronta la data del censimento più recente
con i commit successivi dei repository delle due radici e avvisa quando conviene rifarlo.

Che cosa misura. Per ogni cartella di primo livello di E: e di D: che sia un repository git conta i
commit con data successiva al giorno del censimento, su tutti i rami ed esclusi i commit di allineamento del template, che non sono lavoro sul
progetto («Strumenti di progetto aggiornati», «Allineamento dal template»), e segnala le cartelle
il cui nome il censimento non nomina, cioè i progetti nati dopo; questo repository è escluso. Legge soltanto i repository locali:
non apre la rete e non usa gh. I progetti di D: sono aziendali, quindi per loro stampa soltanto i
numeri, mai i nomi, anche se l'uscita resta nella sessione e non in un file tracciato.

Quando avvisa. Esce 1 se un singolo repository ha almeno --soglia commit dopo il censimento
(predefinita 30), se compare un progetto nuovo, o se il censimento ha più di --giorni giorni
(predefinito 45); altrimenti esce 0. Esce 0 anche quando il censimento non c'è, dichiarandolo,
perché su un'altra macchina il livello privato può mancare. Il rimedio è rifare il censimento e
riallineare CV e profilo, non correggere questo strumento.

Uso:
  python tools/check-crescita-progetti.py
  python tools/check-crescita-progetti.py --soglia 50 --giorni 60
"""
import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
RADICI = [("E", Path("E:/")), ("D", Path("D:/"))]
SALTA = {"$RECYCLE.BIN", "System Volume Information"}


def censimento():
    file = sorted((RADICE / "_notes").glob("censimento-progetti-*.md"))
    if not file:
        return None, None, ""
    ultimo = file[-1]
    m = re.search(r"(\d{4}-\d{2}-\d{2})", ultimo.name)
    return ultimo, dt.date.fromisoformat(m.group(1)), ultimo.read_text(encoding="utf-8", errors="replace")


def commit_dopo(repo, giorno):
    try:
        out = subprocess.run(["git", "-C", str(repo), "rev-list", "--all", "--count",
                              "--since=%sT23:59:59" % giorno.isoformat(),
                              "--invert-grep", "--grep=^Strumenti di progetto aggiornati",
                              "--grep=^Allineamento dal template"],
                             capture_output=True, text=True, timeout=30)
        return int(out.stdout.strip() or 0) if out.returncode == 0 else 0
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--soglia", type=int, default=30)
    ap.add_argument("--giorni", type=int, default=45)
    a = ap.parse_args()

    file, giorno, testo = censimento()
    if file is None:
        print("[crescita-progetti] nessun censimento in _notes/: confronto saltato")
        return 0
    eta = (dt.date.today() - giorno).days
    nominati = testo.lower()

    avvisi, righe = [], []
    for sigla, radice in RADICI:
        if not radice.is_dir():
            continue
        cresciuti, nuovi, tot = [], 0, 0
        for cartella in sorted(radice.iterdir()):
            if not cartella.is_dir() or cartella.name in SALTA or cartella.resolve() == RADICE or not (cartella / ".git").exists():
                continue
            n = commit_dopo(cartella, giorno)
            tot += n
            if cartella.name.lower() not in nominati:
                nuovi += 1
                if sigla == "E":
                    avvisi.append("progetto nuovo dopo il censimento: E:/%s" % cartella.name)
            if n >= a.soglia:
                cresciuti.append((cartella.name, n))
        righe.append("%s: %d commit dopo il censimento" % (sigla, tot))
        if sigla == "D":
            if cresciuti:
                avvisi.append("D: %d progetti aziendali con almeno %d commit ciascuno (nomi non stampati)" % (len(cresciuti), a.soglia))
            if nuovi:
                avvisi.append("D: %d progetti aziendali nuovi dopo il censimento (nomi non stampati)" % nuovi)
        else:
            for nome, n in cresciuti:
                avvisi.append("E:/%s ha %d commit dopo il censimento" % (nome, n))
    if eta > a.giorni:
        avvisi.append("il censimento ha %d giorni (soglia %d)" % (eta, a.giorni))

    testa = "[crescita-progetti] censimento del %s, %d giorni fa; %s" % (giorno.isoformat(), eta, "; ".join(righe))
    if avvisi:
        print(testa)
        for x in avvisi:
            print("   " + x)
        print("   rimedio: rifare il censimento in _notes/ e riallineare CV e profilo (voce 15 della roadmap)")
        return 1
    print(testa + ": nessuna crescita oltre le soglie")
    return 0


if __name__ == "__main__":
    sys.exit(main())
