#!/usr/bin/env bash
# Verifica di coerenza all'apertura della sessione, invocata dall'hook SessionStart.
#
# Perché esiste. `CLAUDE.md` prescriveva di leggere l'indice e invocare `sync-context` a inizio
# sessione, ma quella era una prescrizione all'agente, non un meccanismo: se l'agente dimentica, o
# se la sessione parte con una richiesta urgente, nessuno controlla niente. La differenza fra una
# regola e un meccanismo è esattamente ciò che ha prodotto la deriva dell'inventario dei link e le
# quattro affermazioni false del diagramma di architettura di luglio.
#
# Tre dei quattro controlli sono di sola lettura e segnalano soltanto. Il quarto, il grafo di
# architettura, si ripara da solo: dal 2026-09-24, per decisione dell'utente, una sua deriva viene
# rigenerata con `--write` e poi riverificata. La ragione della differenza è che quel grafo misura i
# dischi della macchina e non il repository, quindi deriva ogni volta che nasce o sparisce una
# cartella su X: o E:, senza che sia in gioco alcuna scelta di contenuto; la rigenerazione tocca
# solo la regione generata di `architecture.md`, e il file modificato resta da committare a mano.
# Gli altri tre restano in sola lettura perché una loro deriva nasce da una modifica al sorgente, e
# chi l'ha fatta deve vederla. Girano in circa due secondi e mezzo in totale, misurati, quindi non
# pesano sull'apertura.
#
# Il risultato torna a Claude Code come JSON: `systemMessage` per l'utente, e `additionalContext`
# con l'output reale dei controlli falliti, così l'agente vede la deriva prima di iniziare a
# lavorare invece di scoprirla a metà.
#
# Fuori da questo insieme, deliberatamente: `scripts/check-links.ps1` e `.sh`, che fanno richieste
# HTTP verso una sessantina di URL. Non si eseguono all'apertura di ogni sessione, sia per il tempo
# sia perché un fallimento di rete non è una deriva del progetto.

set -uo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.." || exit 0

CHECKS=(
  "convenzione Markdown|python tools/md-unwrap.py --check --only-tracked ."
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
details=""

for entry in "${CHECKS[@]}"; do
  name="${entry%%|*}"
  rest="${entry#*|}"
  cmd="${rest%%|*}"
  fix=""
  [ "$rest" != "$cmd" ] && fix="${rest#*|}"
  out="$(eval "$cmd" 2>&1)"
  rc=$?
  if [ "$rc" -ne 0 ] && [ -n "$fix" ]; then
    eval "$fix" >/dev/null 2>&1
    out="$(eval "$cmd" 2>&1)"
    rc=$?
    [ "$rc" -eq 0 ] && fixed_names+=("$name")
  fi
  if [ "$rc" -ne 0 ]; then
    failed_names+=("$name")
    details="${details}--- ${name} (exit ${rc}) ---"$'\n'"${out}"$'\n\n'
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

if [ "${#failed_names[@]}" -eq 0 ]; then
  if [ -n "$gate_ctx" ]; then
    jq -n --arg m "Stato del progetto coerente: i quattro controlli di apertura passano.${fixed_note}${gate_note}" \
      --arg ctx "$gate_ctx" \
      '{systemMessage: $m, hookSpecificOutput: {hookEventName: "SessionStart", additionalContext: $ctx}}'
  else
    jq -n --arg m "Stato del progetto coerente: i quattro controlli di apertura passano.${fixed_note}" \
      '{systemMessage: $m, suppressOutput: true}'
  fi
  exit 0
fi

joined=$(printf '%s, ' "${failed_names[@]}")
joined="${joined%, }"

jq -n \
  --arg m "Deriva rilevata all'apertura: ${joined}. Il dettaglio è nel contesto della sessione.${fixed_note}${gate_note}" \
  --arg ctx "${gate_ctx}

Controlli di apertura falliti. Rigenerare gli artefatti derivati prima di lavorare: python tools/extract-cv-links.py --write per l'inventario dei link, python tools/extract-ecosystem.py --write per il grafo di architettura, python tools/md-unwrap.py <file> per la convenzione Markdown.

${details}" \
  '{systemMessage: $m, hookSpecificOutput: {hookEventName: "SessionStart", additionalContext: $ctx}}'
exit 0
