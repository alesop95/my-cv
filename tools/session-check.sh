#!/usr/bin/env bash
# Verifica di coerenza all'apertura della sessione, invocata dall'hook SessionStart.
#
# Perché esiste. `CLAUDE.md` prescriveva di leggere l'indice e invocare `sync-context` a inizio
# sessione, ma quella era una prescrizione all'agente, non un meccanismo: se l'agente dimentica, o
# se la sessione parte con una richiesta urgente, nessuno controlla niente. La differenza fra una
# regola e un meccanismo è esattamente ciò che ha prodotto la deriva dell'inventario dei link e le
# quattro affermazioni false del diagramma di architettura di luglio.
#
# I controlli sono di sola lettura e segnalano soltanto, tranne l'ultimo: il grafo di
# architettura si ripara da solo: dal 2026-09-24, per decisione dell'utente, una sua deriva viene
# rigenerata con `--write` e poi riverificata. La ragione della differenza è che quel grafo misura i
# dischi della macchina e non il repository, quindi deriva ogni volta che nasce o sparisce una
# cartella fra i progetti, senza che sia in gioco alcuna scelta di contenuto; la rigenerazione tocca
# solo la regione generata di `architecture.md`, e il file modificato resta da committare a mano.
# Gli altri restano in sola lettura perché una loro deriva nasce da una modifica al sorgente, e
# chi l'ha fatta deve vederla. Dove una fonte manca il generatore non scrive e lo dice: la voce
# finisce nel messaggio come non misurata, perché un controllo che non ha misurato non è un verde.
#
# Il risultato torna a Claude Code come JSON: `systemMessage` per l'utente, e `additionalContext`
# con l'output reale dei controlli falliti, così l'agente vede la deriva prima di iniziare a
# lavorare invece di scoprirla a metà. Il JSON lo scrive Python e non jq: su una postazione senza
# jq l'uscita era vuota e ogni avviso si perdeva in silenzio (2026-12-29).
#
# Fuori da questo insieme, deliberatamente: `scripts/check-links.ps1` e `.sh`, che fanno richieste
# HTTP verso una sessantina di URL. Non si eseguono all'apertura di ogni sessione, sia per il tempo
# sia perché un fallimento di rete non è una deriva del progetto.

set -uo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.." || exit 0
export PYTHONUTF8=1

# emetti <messaggio>, contesto su stdin: l'uscita JSON dell'hook.
emetti() {
  python -c '
import json, sys
ctx = sys.stdin.read().strip()
out = {"systemMessage": sys.argv[1]}
if ctx:
    out["hookSpecificOutput"] = {"hookEventName": "SessionStart", "additionalContext": ctx}
else:
    out["suppressOutput"] = True
print(json.dumps(out))' "$1"
}

# La convenzione Markdown si guarda qui sui soli testi del progetto: i 400 file che arrivano dal
# template costano mezzo minuto, e li controlla comunque chiudi.
CHECKS=(
  "convenzione Markdown|python tools/md-unwrap.py --check --only-tracked CLAUDE.md .claude/memory .claude/context .claude/rules docs"
  "comandi nei blocchi|python tools/lint-md-commands.py ."
  "inventario dei link|python tools/extract-cv-links.py --check"
  "topic del blog linkati dal CV|python tools/check-blog-topics.py"
  "crescita dei progetti dal censimento|python tools/check-crescita-progetti.py"
  "novità dei progetti in ascolto|python tools/ascolto-progetti.py"
  "fonti e normativa delle analisi private|python tools/fonti-registro.py"
  "competenze del sito skills (ADR-023)|python ../skills/scripts/genera_competenze.py --check"
  "grafo di architettura|python tools/extract-ecosystem.py --check|python tools/extract-ecosystem.py --write"
)

# Un terzo campo facoltativo è il comando di riparazione: se il controllo fallisce, lo si esegue e
# si ripete il controllo, e solo se fallisce ancora la voce conta come deriva.
failed_names=()
fixed_names=()
unmeasured=""
details=""

# I controlli partono insieme: in fila sono arrivati a 61 secondi (2026-12-29) sui 60 che l'hook
# concede, e un hook interrotto non dice niente.
uscite="$(mktemp -d)" || exit 0
trap 'rm -r "$uscite"' EXIT
for i in "${!CHECKS[@]}"; do
  rest="${CHECKS[$i]#*|}"
  ( eval "${rest%%|*}" > "$uscite/$i" 2>&1; echo $? > "$uscite/$i.rc" ) &
done
wait

for i in "${!CHECKS[@]}"; do
  entry="${CHECKS[$i]}"
  name="${entry%%|*}"
  rest="${entry#*|}"
  cmd="${rest%%|*}"
  fix=""
  [ "$rest" != "$cmd" ] && fix="${rest#*|}"
  out="$(cat "$uscite/$i")"
  rc="$(cat "$uscite/$i.rc" 2>/dev/null)"
  rc="${rc:-1}"  # nessun codice scritto: il controllo è morto, non è passato
  if [ "$rc" -ne 0 ] && [ -n "$fix" ]; then
    eval "$fix" >/dev/null 2>&1
    out="$(eval "$cmd" 2>&1)"
    rc=$?
    [ "$rc" -eq 0 ] && fixed_names+=("$name")
  fi
  if [ "$rc" -ne 0 ]; then
    failed_names+=("$name")
    details="${details}--- ${name} (exit ${rc}) ---"$'\n'"${out}"$'\n\n'
  else
    case "$out" in *"non misurat"*) unmeasured="${unmeasured}, ${name}" ;; esac
  fi
done

# Il gate dei pacchetti, dal 2026-12-02. La skill riprendi avvia gate-pacchetti quando vede
# «Gate dovuto», ma solo se la sessione passa da /riprendi: una sessione aperta con una richiesta
# diretta non lo vedeva mai. `verifica-pacchetti.py --gate` esce con zero anche quando il gate e'
# dovuto, quindi si legge il testo; il gate non e' una deriva e non entra nei controlli falliti.
gate_note=""
gate_ctx=""
if [ -f .claude/templates/tools/verifica-pacchetti.py ]; then
  gate_out="$(python .claude/templates/tools/verifica-pacchetti.py --gate --progetto . --template . 2>&1)"
  case "$gate_out" in
    *"Gate dovuto"*)
      gate_note=" Gate dei pacchetti dovuto."
      gate_ctx="${gate_out}
ISTRUZIONE PER L'AGENTE: il gate dei pacchetti e' dovuto. Dillo all'utente nella prima risposta e avvia la skill gate-pacchetti dopo il recap, come prescrive la skill riprendi, senza aspettare che l'utente la chiami."
      ;;
  esac
fi

# Domande ricorrenti, dal 2026-12-14 su richiesta del proprietario: a ogni apertura l'agente chiede
# se ci sono aggiornamenti sui temi elencati nel file privato, che resta fuori da git perché nomina
# materiale non pubblicabile. Il file manca su una copia nuova del repository, e allora non succede
# niente.
if [ -f _notes/domande-ricorrenti.md ]; then
  gate_note="${gate_note} Domande ricorrenti per il proprietario."
  gate_ctx="${gate_ctx}
$(cat _notes/domande-ricorrenti.md)
ISTRUZIONE PER L'AGENTE: nella prima risposta della sessione chiedi al proprietario se ci sono aggiornamenti sui temi qui sopra, in una riga per tema, e scrivi le risposte nei file che il file privato indica."
fi

# Punti fermi: dal 2026-12-21 li inietta l'aggancio di progetto a memoria-sessione.py, in
# .claude/settings.json, a ogni apertura e dopo ogni compattazione, per Claude Code e per Codex.
# Qui non si ripetono, perché lo stesso testo entrerebbe due volte.

fixed_note=""
if [ "${#fixed_names[@]}" -gt 0 ]; then
  fixed_joined=$(printf '%s, ' "${fixed_names[@]}")
  fixed_note=" Rigenerato in automatico: ${fixed_joined%, }, da committare."
fi

[ -n "$unmeasured" ] && fixed_note="${fixed_note} Non misurati per intero su questa postazione: ${unmeasured#, }."

if [ "${#failed_names[@]}" -eq 0 ]; then
  printf '%s' "$gate_ctx" | emetti "Stato del progetto coerente: nessuno dei ${#CHECKS[@]} controlli di apertura segnala derive.${fixed_note}${gate_note}"
  exit 0
fi

joined=$(printf '%s, ' "${failed_names[@]}")
joined="${joined%, }"

printf '%s' "${gate_ctx}

Controlli di apertura falliti. Rigenerare gli artefatti derivati prima di lavorare: python tools/extract-cv-links.py --write per l'inventario dei link, python tools/extract-ecosystem.py --write per il grafo di architettura, python tools/md-unwrap.py <file> per la convenzione Markdown.

${details}" | emetti "Deriva rilevata all'apertura: ${joined}. Il dettaglio è nel contesto della sessione.${fixed_note}${gate_note}"
exit 0
