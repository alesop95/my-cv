# Ultimo allineamento dal template

<!-- generato da allinea-dal-template.py -->

Commit a monte: `b3b34588446ac47df3da60a05f48be4a3ba138e8`. File interessati dalla passata: 26. Commit e push del progetto restano manuali.

| Esito | File |
|---|---|
| VECCHIO | `.claude/PROJECT-SYSTEM.md` |
| VECCHIO | `.claude/norme/chat-non-e-memoria.md` |
| VECCHIO | `.claude/rules/chat-non-e-memoria.md` |
| MERGE | `.claude/skills/craft-apps/SKILL.md` |
| NUOVO | `.claude/skills/riprendi/CONSEGNE.md` |
| VECCHIO | `.claude/skills/riprendi/SKILL.md` |
| VECCHIO | `.claude/templates/AGENTS.md` |
| VECCHIO | `.claude/templates/CLAUDE.md` |
| VECCHIO | `.claude/templates/craft-apps/tools/craft-apps.py` |
| VECCHIO | `.claude/templates/craft-apps/tools/craft_apps_comune.py` |
| VECCHIO | `.claude/templates/craft-apps/tools/test-craft-apps.py` |
| VECCHIO | `.claude/templates/hooks-starter/hooks/apertura-sessione.ps1` |
| VECCHIO | `.claude/templates/hooks-starter/hooks/apertura-sessione.sh` |
| VECCHIO | `.claude/templates/parita-client.json` |
| NUOVO | `.claude/templates/tools/consegne-progetto.py` |
| NUOVO | `.claude/templates/tools/test-apertura-consegne.py` |
| VECCHIO | `.claude/templates/tools/test-parita.py` |
| NUOVO | `.claude/templates/tools/test_consegne.py` |
| VECCHIO | `.claude/templates/tools/verifica-ripresa.py` |
| VECCHIO | `tools/craft-apps.py` |
| VECCHIO | `tools/craft_apps_comune.py` |
| VECCHIO | `tools/test-craft-apps.py` |
| VECCHIO | `tools/verifica-ripresa.py` |
| VECCHIO | `.claude/hooks/apertura-sessione.ps1` |
| VECCHIO | `.claude/hooks/apertura-sessione.sh` |
| SUPERATO | `AGENTS.md` |

Conflitti ancora da risolvere: 0.

## Gate dei pacchetti

Gate dovuto: 1 voci del catalogo su 107 non sono mai state viste dal gate né decise (ultima tornata registrata il 2026-12-02). La tornata la avvia /riprendi, oppure /gate-pacchetti.

La riga si ricalcola in ogni momento con `python .claude/templates/tools/verifica-pacchetti.py --gate`. Una tornata dovuta si dice al proprietario nella prima risposta della sessione, perché l'agente non può lanciare `/gate-pacchetti` da sé.

Voci mai viste: `claude-seo`.
