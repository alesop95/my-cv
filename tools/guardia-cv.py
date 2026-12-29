#!/usr/bin/env python3
"""Involucro di my-cv attorno a guardia-pubblicazione.py, con l'unica eccezione del progetto.

Perche' esiste. I tre PDF del CV in radice sono versionati di proposito (ADR-004, ADR-006), e
guardia-pubblicazione.py per scelta non accetta eccezioni: agganciato cosi' com'e' a `chiudi`
fermerebbe ogni commit. Lo strumento del pacchetto non si modifica, perche' arriva dal template e
l'allineamento lo riporterebbe all'originale; questo file invece e' solo del progetto, il template
non lo conosce e nessun allineamento lo sovrascrive (decisione del proprietario del 2026-12-02,
ADR-017).

Che cosa fa. Esegue la guardia, toglie dai riscontri i soli artefatti elencati per nome nella
chiave `ammessi` di `.guardia-pubblicazione.json`, e fallisce su tutto il resto. L'eccezione e' per
percorso esatto, non per estensione: un quarto PDF tracciato viene fermato. E l'eccezione non puo'
invecchiare in silenzio: un percorso ammesso che non e' piu' tracciato e' anch'esso un riscontro.

Codici: 0 nessun riscontro, 1 riscontri, 2 esito non calcolabile (come la guardia).
"""
import json
import subprocess
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
GUARDIA = RADICE / "tools" / "guardia-pubblicazione.py"
PREFISSO = "artefatto documentale tracciato fuori dal privato: "


def main():
    if not GUARDIA.is_file():
        print("guardia-cv: manca tools/guardia-pubblicazione.py")
        return 2
    try:
        conf = json.loads((RADICE / ".guardia-pubblicazione.json").read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as e:
        print("guardia-cv: configurazione illeggibile: %s" % e)
        return 2
    ammessi = set(conf.get("ammessi", []))

    p = subprocess.run([sys.executable, str(GUARDIA), "--radice", str(RADICE)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace",
                       stdin=subprocess.DEVNULL, timeout=120)
    if p.returncode not in (0, 1):
        print(p.stdout + p.stderr)
        return 2

    riscontri, tolti = [], []
    for riga in p.stdout.splitlines():
        r = riga.strip()
        if not r or r.startswith("guardia-pubblicazione:") or r.startswith("Un riscontro"):
            continue
        if r.startswith(PREFISSO) and r[len(PREFISSO):] in ammessi:
            tolti.append(r[len(PREFISSO):])
            continue
        riscontri.append(r)

    t = subprocess.run(["git", "-C", str(RADICE), "ls-files", "--"] + sorted(ammessi),
                       capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=60)
    if t.returncode != 0:
        print("guardia-cv: git non ha risposto: %s" % t.stderr.strip())
        return 2
    tracciati = set(t.stdout.splitlines())
    # Un ammesso non ancora tracciato ma presente su disco e' un candidato al prossimo commit, come
    # i tre PDF ATS al loro primo commit (voce 17): fermarlo bloccherebbe proprio il commit che lo
    # aggiunge. Invecchiata e' l'eccezione il cui file non e' ne' tracciato ne' presente.
    for a in sorted(ammessi - tracciati):
        if not (RADICE / a).is_file():
            riscontri.append("eccezione invecchiata: %s e' fra gli ammessi ma non e' tracciato ne' presente" % a)

    if riscontri:
        print("guardia-cv: %d riscontri" % len(riscontri))
        for r in riscontri:
            print("   " + r)
        return 1
    print("guardia-cv: nessun riscontro (%d artefatti ammessi per ADR-006)" % len(tolti))
    return 0


if __name__ == "__main__":
    sys.exit(main())
