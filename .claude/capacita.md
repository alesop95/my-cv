# Indice delle capacità
<!-- generato da capacita-progetto.py: non modificare, si rigenera con --scrivi -->

Prima di costruire a mano si pesca qui; ciò che manca si cerca con `python .claude/templates/tools/cerca-pacchetto.py --progetto . <parole>`.

## Diagrammi, grafi e memoria

| Bisogno | Pacchetto | Comando | Stato |
|---|---|---|---|
| diagramma versionato (.mmd) | `diagrams` | `node .claude/templates/tools/render-diagrams.mjs` | rifiutato |
| diagramma modificabile o di rete (.drawio) | `drawio-skill` | skill | da decidere |
| diagramma per una pagina (HTML, SVG) | `diagram-design` | skill | da decidere |
| grafo del codice o dei documenti | `graphify` | `graphify . (CLI)` | da decidere |
| impatto di un oggetto nel codice | `analisi-codice` | skill | presente |
| cercare nella memoria | `vault-di-progetto` | `python tools/vault-progetto.py trova <parole>` | adottato |

## Pacchetti adottati

- guard-rail che cerca nei file del repository i…: `anonymization` → `python tools/Test-Anonymization.py`
- guida ai quattordici segni ricorrenti dei…: `anti-slop` → `python tools/lint-prosa.py`
- misura il consumo dai registri locali di Claude…: `ccusage` → `npx ccusage@latest`
- sedici comandi a invocazione manuale che…: `comandi-ragionamento` → skill `artefatto`, `assumptions`, `brief` e altre 13
- collega all'agente: `craft-apps` → skill `craft-apps`
- tre strumenti che attuano le convenzioni…: `fix-typography` → `python tools/fix-accents.py`
- rende universale un presidio pre-commit con una…: `gancio-globale` → voce in PACKAGES.md
- verifica prima del commit che cartelle private…: `guardia-pubblicazione` → `python tools/guardia-pubblicazione.py`
- sette hook di automazione pronti: `hooks-starter` → voce in PACKAGES.md
- formatter Markdown a diff minimo che srotola i…: `md-unwrap` → `python tools/md-unwrap.py`
- un controllo che segnala il lavoro atterrato…: `memoria-di-progetto` → `python tools/lint-memoria.py`
- modalità di interazione a botta e risposta per…: `micro-passi` → voce in PACKAGES.md
- sette skill ufficiali di Obsidian che fanno…: `obsidian-skills` → voce in PACKAGES.md
- la lista di che cosa resta da fare: `roadmap` → skill `roadmap`

## Strumenti in tools/ non nominati in CLAUDE.md

`check-proton-links`, `check-visibilita`, `chiudi-sessione`, `craft-mcp`, `guardia-cv`, `guardia-pubblicazione`, `lint-md-tables`, `sync-codex-skills`, `vault-progetto`, `verifica-milestone`, `verifica-schede`
