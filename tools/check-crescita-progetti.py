#!/usr/bin/env python3
"""Avvisa quando i progetti sono cresciuti dall'ultimo censimento e il CV rischia di essere indietro.

Perché esiste. Il CV e il profilo professionale derivano dal censimento dei progetti in
`_notes/censimento-progetti-<data>.md`, privato. I progetti però crescono ogni giorno, e nessuno
ricorda di rifare il censimento: il 2026-12-02 il proprietario ha osservato che i suoi progetti
erano «cresciuti di molto» rispetto a ciò che il CV raccontava. Decisione del 2026-12-03 (ADR-019,
voce 35): un controllo all'apertura di ogni sessione confronta la data del censimento più recente
con i commit successivi dei repository delle due radici e avvisa quando conviene rifarlo.

Che cosa misura. Per ogni cartella di primo livello delle radici dei progetti che sia un repository git conta i
commit con data successiva al giorno del censimento, su tutti i rami ed esclusi i commit di allineamento del template, che non sono lavoro sul
progetto («Strumenti di progetto aggiornati», «Allineamento dal template»), e segnala le cartelle
il cui nome il censimento non nomina, cioè i progetti nati dopo; questo repository è escluso. Legge soltanto i repository locali:
non apre la rete e non usa gh. Per i progetti delle radici aziendali stampa soltanto i
numeri, mai i nomi, anche se l'uscita resta nella sessione e non in un file tracciato.

Le radici stanno in `_notes/radici-progetti.txt`, privato, una per riga nella forma
`personale <percorso>` oppure `aziendale <percorso>`: il percorso di una radice aziendale non
entra nel codice pubblico (decisione del 2026-12-09, dopo che la sanatura della storia aveva
sostituito la lettera di unità nel codice e il controllo misurava una radice inesistente). Senza
il file si misura soltanto la cartella che contiene questo repository, e lo si dice. Un percorso
relativo parte dalla radice di questo repository.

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
FILE_RADICI = RADICE / "_notes" / "radici-progetti.txt"


def radici():
    """(tipo, radice) dal file privato; senza file, la sola cartella che contiene questo repository."""
    if not FILE_RADICI.is_file():
        return [("personale", RADICE.parent)], False
    out = []
    for riga in FILE_RADICI.read_text(encoding="utf-8").splitlines():
        tipo, _, percorso = riga.split("#", 1)[0].strip().partition(" ")
        if tipo in ("personale", "aziendale") and percorso.strip():
            out.append((tipo, (RADICE / percorso.strip()).resolve()))
    return out, True
SALTA = {"$RECYCLE.BIN", "System Volume Information"}


def censimento():
    file = sorted((RADICE / "_notes").glob("censimento-progetti-*.md"))
    if not file:
        return None, None, ""
    ultimo = file[-1]
    m = re.search(r"(\d{4}-\d{2}-\d{2})", ultimo.name)
    return ultimo, dt.date.fromisoformat(m.group(1)), ultimo.read_text(encoding="utf-8", errors="replace")


def commit_dopo(repo, giorno):
    """Numero di commit, oppure None se git non ha risposto: un errore non è uno zero."""
    try:
        out = subprocess.run(["git", "-C", str(repo), "rev-list", "--all", "--count",
                              "--since=%sT23:59:59" % giorno.isoformat(),
                              "--invert-grep", "--grep=^Strumenti di progetto aggiornati",
                              "--grep=^Allineamento dal template"],
                             capture_output=True, text=True, timeout=30)
        return int(out.stdout) if out.returncode == 0 else None
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return None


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
    elenco, dal_file = radici()
    if not dal_file:
        righe.append("radici aziendali non misurate: manca _notes/radici-progetti.txt")
    for tipo, radice in elenco:
        nome_radice = "radice aziendale" if tipo == "aziendale" else radice.as_posix()
        if not radice.is_dir():
            righe.append("%s: assente, non misurata" % nome_radice)
            continue
        cresciuti, nuovi, tot, visti, muti = [], 0, 0, 0, []
        for cartella in sorted(radice.iterdir()):
            if not cartella.is_dir() or cartella.name in SALTA or cartella.resolve() == RADICE or not (cartella / ".git").exists():
                continue
            visti += 1
            n = commit_dopo(cartella, giorno)
            if n is None:
                muti.append(cartella.name)
                n = 0
            tot += n
            if cartella.name.lower() not in nominati:
                nuovi += 1
                if tipo == "personale":
                    avvisi.append("progetto nuovo dopo il censimento: %s" % (radice / cartella.name).as_posix())
            if n >= a.soglia:
                cresciuti.append((cartella.name, n))
        if not visti:
            righe.append("%s: nessun repository, non misurata" % nome_radice)
            continue
        if muti:
            quali = "" if tipo == "aziendale" else ": " + ", ".join(muti)
            avvisi.append("%s: %d repository non misurati, git non ha risposto%s" % (nome_radice, len(muti), quali))
        righe.append("%s: %d commit dopo il censimento" % (nome_radice, tot))
        if tipo == "aziendale":
            if cresciuti:
                avvisi.append("%d progetti aziendali con almeno %d commit ciascuno (nomi non stampati)" % (len(cresciuti), a.soglia))
            if nuovi:
                avvisi.append("%d progetti aziendali nuovi dopo il censimento (nomi non stampati)" % nuovi)
        else:
            for nome, n in cresciuti:
                avvisi.append("%s ha %d commit dopo il censimento" % ((radice / nome).as_posix(), n))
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
