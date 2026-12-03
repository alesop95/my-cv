#!/usr/bin/env python3
"""Il CV linka soltanto i topic del blog che hanno almeno un articolo pubblicato.

Perche' esiste. Decisione del proprietario del 2026-12-03 (ADR-018): gli interessi del CV restano
tutti elencati, ma il titolo di un interesse diventa link alla topic page del blog solo quando quel
topic ha un articolo, in entrambe le lingue del blog. Quali topic siano linkabili lo dichiara
main.tex con una riga per topic, `\\blogconpost{<tag italiano>}`; la macro `\\bloglinkwrap` legge la
dichiarazione e, se manca, scrive il titolo senza link. Questo strumento confronta le dichiarazioni
con gli articoli reali del blog e segnala la deriva nei due versi: un topic dichiarato che non ha
piu' articoli, e un topic che ne ha uno nuovo e non e' ancora dichiarato. Gira all'apertura di ogni
sessione dentro tools/session-check.sh, cosi' un articolo nuovo scritto in blog-alessio arriva al
CV senza che nessuno debba ricordarselo.

Fonti: main.tex (le chiamate a \\bloglinkwrap e le dichiarazioni \\blogconpost), il registro dei
topic src/config/topics.ts e gli articoli content/posts/<lingua>/*.mdx del blog, esclusi quelli con
`draft: true`.

Uso:
  python tools/check-blog-topics.py               confronto, uscita 1 se c'e' deriva
  python tools/check-blog-topics.py --blog <dir>  blog in un percorso diverso da ../blog-alessio

Codici: 0 allineato (o blog assente, dichiarato), 1 deriva, 2 sorgenti illeggibili.
"""
import argparse
import re
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
BS = chr(92)
RE_USO = re.compile(re.escape(BS) + r"bloglinkwrap\{([^}]+)\}\{([^}]+)\}")
RE_DICH = re.compile(r"^" + re.escape(BS) + r"blogconpost\{([^}]+)\}", re.M)
RE_TOPIC = re.compile(r"tags:\s*\{\s*en:\s*'([^']+)',\s*it:\s*'([^']+)'\s*\}")


def tag_pubblicati(cartella):
    tags = set()
    for f in sorted(cartella.glob("*.md*")):
        testa = f.read_text(encoding="utf-8", errors="replace").split("---")
        fm = testa[1] if len(testa) > 2 else ""
        if re.search(r"^draft:\s*true", fm, re.M):
            continue
        m = re.search(r"^tags:\s*\[([^\]]*)\]", fm, re.M)
        if m:
            tags.update(t.strip().strip("\"'") for t in m.group(1).split(",") if t.strip())
    return tags


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--blog", default=str(RADICE.parent / "blog-alessio"))
    a = ap.parse_args()
    blog = Path(a.blog)
    if not (blog / "content" / "posts").is_dir():
        print("[check-blog-topics] blog non trovato in %s: confronto saltato" % blog)
        return 0
    try:
        tex = (RADICE / "main.tex").read_text(encoding="utf-8")
        topics_ts = (blog / "src" / "config" / "topics.ts").read_text(encoding="utf-8")
    except OSError as e:
        print("[check-blog-topics] sorgente illeggibile: %s" % e)
        return 2
    usati = dict(RE_USO.findall(tex))  # tag it -> tag en
    dichiarati = set(RE_DICH.findall(tex))
    registro = {it: en for en, it in RE_TOPIC.findall(topics_ts)}
    it_pub = tag_pubblicati(blog / "content" / "posts" / "it")
    en_pub = tag_pubblicati(blog / "content" / "posts" / "en")

    difetti = []
    for it, en in sorted(usati.items()):
        if registro.get(it) not in (None, en):
            difetti.append("%s: main.tex usa il tag inglese %s, il blog %s" % (it, en, registro[it]))
        ha = it in it_pub and en in en_pub
        if ha and it not in dichiarati:
            difetti.append("%s: ha articoli in entrambe le lingue, manca la riga \\blogconpost{%s}" % (it, it))
        if not ha and it in dichiarati:
            dove = [l for l, s, t in (("it", it_pub, it), ("en", en_pub, en)) if t not in s]
            difetti.append("%s: dichiarato con articoli, ma nessun articolo pubblicato in %s" % (it, "/".join(dove)))
    for it in sorted(dichiarati - set(usati)):
        difetti.append("%s: dichiarato ma nessun interesse del CV lo usa" % it)

    linkati = sorted(dichiarati & set(usati))
    if difetti:
        print("[check-blog-topics] %d derive fra CV e blog:" % len(difetti))
        for d in difetti:
            print("   " + d)
        print("   correggere le righe \\blogconpost in main.tex e ricompilare con scripts/build.ps1")
        return 1
    print("[check-blog-topics] allineato: %d interessi su %d linkano un topic con articoli (%s)"
          % (len(linkati), len(usati), ", ".join(linkati) or "nessuno"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
