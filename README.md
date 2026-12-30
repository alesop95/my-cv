# Curriculum di Alessio Sopranzi

Il mio curriculum in LaTeX, in italiano, inglese e spagnolo, da un unico sorgente.

| Lingua | Versione grafica | Versione per i sistemi di selezione (ATS) |
|---|---|---|
| Italiano | [PDF](cv-sopranzi-alessio-it.pdf) | [PDF](cv-sopranzi-alessio-it-ats.pdf) |
| English | [PDF](cv-sopranzi-alessio-en.pdf) | [PDF](cv-sopranzi-alessio-en-ats.pdf) |
| Español | [PDF](cv-sopranzi-alessio-es.pdf) | [PDF](cv-sopranzi-alessio-es-ats.pdf) |

I progetti citati sono descritti in [alesop95.github.io/projects](https://alesop95.github.io/projects/), le competenze con le relative prove in [alesop95.github.io/skills](https://alesop95.github.io/skills/).

## Compilazione

```
sh scripts/setup-tex.sh
sh scripts/build.sh
```

Il primo comando installa TinyTeX e i pacchetti elencati in `tex-packages.txt`, il secondo produce i sei PDF. Su Windows ci sono gli equivalenti `scripts/setup-tex.ps1` e `scripts/build.ps1`. Il testo sta in `main.tex`; la classe è [AltaCV](https://github.com/liantze/AltaCV) di LianTze Lim, distribuita con licenza LPPL.
