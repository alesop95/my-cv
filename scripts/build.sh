#!/bin/sh
# Compila main.tex nelle tre lingue (EN/IT/ES), sovrascrivendo i tre PDF stabili versionati.
#
# Sostituisce la build a lingua singola (via latexmk) del 2026-07-06: da quando main.tex è
# parametrizzato per lingua (\CVlanguage), l'utente ha chiesto (2026-07-08) che ogni
# ricompilazione aggiorni sempre e comunque tutte e tre le lingue insieme, così che un commit
# non possa mai lasciarne una disallineata dalle altre.
#
# Produce cv-sopranzi-alessio-en.pdf, cv-sopranzi-alessio-it.pdf, cv-sopranzi-alessio-es.pdf nella
# radice del progetto: nomi stabili (nessuna data), pensati per essere versionati in git come link
# diretto e sempre aggiornato al CV in ciascuna lingua (estende ADR-004 alle tre lingue). Diverso
# da scripts/build-multilang.sh, che produce invece istantanee DATATE in dated-builds/<lingua>/,
# un archivio storico locale non versionato (ADR-005): i due script coesistono per due scopi
# diversi, build.sh è quello da lanciare prima di ogni commit.
#
# Compila con pdflatex direttamente (due passaggi fissi), non con latexmk, per lo stesso motivo di
# build-multilang.sh: l'argomento "-jobname" iniettato non è un vero nome di file e
# comprometterebbe l'analisi delle dipendenze di latexmk.
#
# Uso:
#   sh scripts/build.sh [--main FILE.tex] [--tex-dir DIR] [--clean]
set -eu

MAIN=""
TEX_DIR=""
CLEAN=0

while [ $# -gt 0 ]; do
  case "$1" in
    --main)     MAIN="$2"; shift ;;
    --tex-dir)  TEX_DIR="$2"; shift ;;
    --clean)    CLEAN=1 ;;
    *) echo "[build] Argomento sconosciuto: $1" >&2; exit 2 ;;
  esac
  shift
done

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
PROJECT_ROOT=$(dirname -- "$SCRIPT_DIR")
[ -n "$MAIN" ]    || MAIN="$PROJECT_ROOT/main.tex"
[ -n "$TEX_DIR" ] || TEX_DIR="$HOME/.TinyTeX"

MAIN_DIR=$(dirname -- "$MAIN")
MAIN_NAME=$(basename -- "$MAIN" .tex)

if [ "$CLEAN" -eq 1 ]; then
  # I derivati vivono in build/ dal riordino della radice: spazzare il solo MAIN_DIR
  # lasciava intatti gli ausiliari mentre il messaggio ne annunciava la rimozione.
  CLEAN_BUILD_DIR="$MAIN_DIR/build"
  for lang in en it es; do
    rm -f "$MAIN_DIR"/cv-sopranzi-alessio-"$lang".* "$MAIN_DIR"/cv-sopranzi-alessio-"$lang"-ats.*
    rm -f "$CLEAN_BUILD_DIR"/cv-sopranzi-alessio-"$lang".* "$CLEAN_BUILD_DIR"/cv-sopranzi-alessio-"$lang"-ats.*
  done
  # pdfa.xmpi non porta il nome del jobname: e un derivato di pdfx condiviso fra le tre lingue.
  rm -f "$CLEAN_BUILD_DIR/pdfa.xmpi"
  echo "[build] Rimossi i PDF stabili in radice e gli ausiliari in build/ nelle tre lingue."
  exit 0
fi

[ -f "$MAIN" ] || { echo "[build] File non trovato: $MAIN" >&2; exit 1; }

# Le immagini incluse da main.tex stanno in attachments/, ignorato da git (ADR-003): in un clone
# pulito mancano e pdflatex fallisce con un errore oscuro. Dal 2026-12-02 si controllano prima,
# con un messaggio che dice quale file manca e perche' (voce 10 della roadmap).
missing_images=$(grep -v '^[[:space:]]*%' "$MAIN" \
    | grep -oE '(photo[LR]?\{[^}]*\}|includegraphics(\[[^]]*\])?)\{[^}]+\}' \
    | sed -E 's/.*\{([^}]+)\}$/\1/' \
    | while IFS= read -r img; do [ -e "$(dirname -- "$MAIN")/$img" ] || printf '%s; ' "$img"; done)
if [ -n "$missing_images" ]; then
    echo "[build] Immagini incluse da main.tex e assenti: ${missing_images}la cartella attachments/ non e' versionata (ADR-003): rimettere a mano i file prima di compilare." >&2
    exit 1
fi

find_pdflatex() {
  if command -v pdflatex >/dev/null 2>&1; then command -v pdflatex; return 0; fi
  for p in "$TEX_DIR"/bin/*/pdflatex; do
    [ -x "$p" ] && { echo "$p"; return 0; }
  done
  return 1
}

PDFLATEX=$(find_pdflatex) || { echo "[build] pdflatex non trovato. Esegui prima sh scripts/setup-tex.sh." >&2; exit 1; }

# I derivati di compilazione vanno in build/ invece di ingombrare la radice: sono tredici
# file per tre lingue, tutti gia ignorati da git, quindi il riordino non tocca nulla di
# versionato. I tre PDF vengono riportati in radice a compilazione finita, perche ADR-004 e
# ADR-006 li vogliono la per avere un URL stabile su GitHub.
BUILD_DIR="$MAIN_DIR/build"
mkdir -p "$BUILD_DIR"

cd "$MAIN_DIR"

# Per ogni lingua due varianti: quella a due colonne e quella ATS a colonna singola
# (voce 17, ADR-020), dallo stesso sorgente con \CVats a 1.
for variante in en:0 en:1 it:0 it:1 es:0 es:1; do
  lang="${variante%%:*}"; ats="${variante##*:}"
  if [ "$ats" = 1 ]; then JOBNAME="cv-sopranzi-alessio-$lang-ats"; else JOBNAME="cv-sopranzi-alessio-$lang"; fi
  TEX_INPUT="\\providecommand\\CVlanguage{$lang}\\providecommand\\CVats{$ats}\\input{$MAIN_NAME.tex}"
  echo "[build] Compilo $MAIN_NAME.tex in lingua '$lang' -> $JOBNAME.pdf ..."
  for pass in 1 2; do
    if ! "$PDFLATEX" -interaction=nonstopmode -halt-on-error -synctex=1 -file-line-error "-output-directory=$BUILD_DIR" "-jobname=$JOBNAME" "$TEX_INPUT" >/dev/null; then
      echo "[build] Compilazione fallita (lingua $lang, passaggio $pass). Vedi build/$JOBNAME.log." >&2
      exit 1
    fi
  done
  [ -f "$BUILD_DIR/$JOBNAME.pdf" ] || { echo "[build] PDF non prodotto per la lingua $lang: build/$JOBNAME.pdf" >&2; exit 1; }
done

# In radice si copia solo quando tutte le varianti sono riuscite: un errore a metà lascerebbe
# nel commit successivo lingue di versioni diverse.
for lang in en it es; do
  for JOBNAME in "cv-sopranzi-alessio-$lang" "cv-sopranzi-alessio-$lang-ats"; do
    cp -f "$BUILD_DIR/$JOBNAME.pdf" "$MAIN_DIR/$JOBNAME.pdf"
    echo "[build] Fatto: $MAIN_DIR/$JOBNAME.pdf"
  done
done

echo ""
echo "[build] Tutte e tre le lingue aggiornate nella radice del progetto, a due colonne e ATS."
