# my-cv

> Istruzioni di team, versionate. Questo file è l'indice del progetto.

## Cos'è questo progetto

`my-cv` è il Curriculum Vitae in formato LaTeX di Alessio Sopranzi. Il CV è scritto a mano e aggiornato manualmente: non si genera automaticamente da nessuna pipeline. La tassonomia delle competenze IT in `skills-repo` è però la fonte di verità per selezionare, nominare e descrivere le skill da includere: quando si aggiunge o rimuove una competenza, si verifica prima che il nome sia coerente con come quella skill compare nel sito pubblico `alesop95.github.io/skills/`. Dal 2026-12-11 (ADR-023) il sito si genera dalla mappa progetto-competenze in `projects/data/competenze.json`: 22 competenze in sette aree, ciascuna con i progetti che la dimostrano, ed è quella mappa lo strumento di lettura per decidere cosa enfatizzare. Il grafo interattivo della tassonomia vecchia è stato tolto.

`skills-repo` vive localmente a `$env:LETTERDOC_SKILLS_REPO`. Lo popola `scripts/genera_competenze.py` di quel repository a partire dalla mappa del repository `projects`; `lettore-doc` non scrive più le pagine pubbliche. `my-cv` non chiama nessuna pipeline: legge come riferimento, e l'apertura di sessione controlla con `genera_competenze.py --check` che il sito sia allineato alla mappa.

## Procedura di ripresa in una sessione nuova

Riprendere con la skill `riprendi`, che prima verifica con `tools/verifica-ripresa.py` che il file di ripresa descriva il presente. Le decisioni durature e private del proprietario stanno in `_notes/punti-fermi.md`, che l'hook di progetto inietta a ogni apertura e dopo ogni compattazione: prima di scrivere su uno di quei temi si rilegge la voce. Poi si legge `.claude/memory/index.md` (branch, commit di riferimento, stato di verifica delle schede, punto di ripresa). Leggere poi `.claude/context/current-work.md` se c'è una sezione del CV in lavorazione. Invocare la skill `sync-context` per verificare il drift tra schede e sorgente LaTeX. Leggere solo le schede pertinenti al task, mai tutte insieme. Il work-log `.claude/memory/progress.md` e il registro `.claude/memory/decisions.md` (in particolare ADR-001 sull'engine e ADR-002 sulla classe CV) forniscono la storia e le decisioni quando servono.

Per sapere che cosa resta da fare: invocare `/roadmap`, che misura lo stato invece di ricordarlo e sostituisce la lettura incrociata di mappa dello stato, difetti noti e punto di ripresa. Per riprendere da zero: invocare `/onboard`. Per compilare il PDF: `/latex-build`.

## Indice dei file satellite tracciati

Memoria e meta-stato, sotto `.claude/memory/`, letti sempre a inizio sessione.

```
.claude/memory/index.md       snapshot e tabella di sincronizzazione, da leggere per primo
.claude/memory/progress.md    work-log append-only di passi e compilazioni
.claude/memory/decisions.md   registro ADR-lite (engine, classe CV, scelta PDF versionato)
```

Schede tecniche, sotto `.claude/context/`, con frontmatter di riconciliazione.

```
.claude/context/STACK.md                stack LaTeX, distribuzione, flussi di build
.claude/context/deployment.md           come buildare e distribuire il PDF
.claude/context/dev-testing.md          ciclo modifica-compila-verifica, errori comuni
.claude/context/current-work.md         sezione CV in lavorazione, definition of done
.claude/context/roadmap.md              fasi di sviluppo e direzione
.claude/context/external-links.md       inventario di ogni link esterno citato nel CV, per categoria
.claude/context/external-dependencies.md dipendenze verso skills-repo/projects/blog/Drive, come
                                         verificarle e cosa fare quando cambiano
.claude/context/architecture.md         architettura dell ecosistema in quattro bande, con grafo generato
```

Build LaTeX, sotto `scripts/` e nella radice.

```
scripts/build.ps1              compila i PDF stabili EN/IT/ES, a due colonne e ATS, sempre insieme (Windows)
scripts/build.sh               compila i PDF stabili EN/IT/ES, a due colonne e ATS, sempre insieme (Unix/macOS)
scripts/setup-tex.ps1          installa TinyTeX e i pacchetti (Windows)
scripts/setup-tex.sh           installa TinyTeX e i pacchetti (Unix/macOS)
scripts/check-links.ps1        verifica HTTP di tutti i link del CV, per categoria (Windows)
scripts/check-links.sh         verifica HTTP di tutti i link del CV, per categoria (Unix/macOS)
scripts/check-skill-links.ps1  involucro storico su check-links -Category skills (Windows)
scripts/check-skill-links.sh   involucro storico su check-links --category skills (Unix/macOS)
scripts/build-multilang.ps1    compila i tre PDF datati EN/IT/ES (Windows)
scripts/build-multilang.sh     compila i tre PDF datati EN/IT/ES (Unix/macOS)
build/                         derivati di compilazione, ignorato da git (dal 2026-09-04)
tex-packages.txt               manifesto dei pacchetti tlmgr (fonte riproducibile dell'ambiente)
```

Strumenti di verifica e normalizzazione, sotto `tools/`.

```
tools/extract-cv-links.py     estrae inventario e grafo dei link dal sorgente, rigenera le schede
tools/extract-ecosystem.py    misura l ecosistema e rigenera il grafo di architettura
tools/roadmap.py              rigenera la roadmap operativa dallo stato corrente, anche da stampare
tools/roadmap-items.yml       le voci aperte, ordinate per costo: l unico file della roadmap scritto a mano
tools/session-check.sh        i controlli di coerenza, invocati dall hook SessionStart
tools/check-blog-topics.py    il CV linka solo i topic del blog con articoli
tools/check-crescita-progetti.py  avvisa quando i progetti sono cresciuti dall ultimo censimento
tools/ascolto-progetti.py     dice a ogni apertura che cosa è cambiato nei progetti in ascolto (elenco privato)
tools/fonti-registro.py       dice a ogni apertura quali fonti sono invecchiate e quali atti nuovi toccano la normativa (registro privato)
tools/md-unwrap.py            applica e verifica la convenzione Markdown a riga sorgente unica
tools/lint-md-commands.py     linter dei comandi di shell nei blocchi Markdown
tools/fix-accents.py          converte gli accenti scritti con l'apostrofo in accenti veri
tools/fix-missing-accents.py  ripristina gli accenti mancanti del tutto, dove sono decidibili
tools/fix-dashes.py           normalizza i trattini lunghi in trattini brevi
tools/dashes-exclude.txt      percorsi esclusi dalla normalizzazione dei trattini
tools/latest-screenshot.ps1   percorso dell'ultimo screenshot, per la revisione visiva
tools/lint-memoria.py         segnala i commit su codice senza voce di work-log (pacchetto memoria-di-progetto)
tools/Test-Anonymization.py   cerca dati identificanti reali nei file pubblicabili, valori in _notes/ (pacchetto anonymization)
tools/lint-prosa.py           segnala i segni del testo generato, senza riscrivere (pacchetto anti-slop, guida in docs/anti-slop/)
tools/misura-istruzioni.py    misura i caratteri caricati a ogni sessione e fallisce oltre la soglia di 100.000
```

Skill richiamabili, sotto `.claude/skills/`.

```
.claude/skills/latex-build/SKILL.md    build e setup dell'ambiente LaTeX
.claude/skills/sync-context/SKILL.md   verifica drift schede vs sorgente
.claude/skills/onboard/SKILL.md        spiegazione completa del progetto
.claude/skills/roadmap/SKILL.md        che cosa resta da fare, misurato invece che ricordato
.claude/skills/repo-status/SKILL.md    riepilogo di branch, commit recenti e modifiche non committate
.claude/skills/riprendi/SKILL.md       ripresa veloce mirata alla prossima azione (sezione 12 di PROJECT-SYSTEM.md)
.claude/skills/git-sync/SKILL.md       prepara i comandi git manuali, non li esegue
.claude/skills/gate-pacchetti/SKILL.md gate dei pacchetti opzionali del template, invocato dall'utente
.claude/skills/separazione-ambienti/SKILL.md  gate della separazione fra test e produzione, invocato dall'utente
.claude/skills/init-project-system/SKILL.md   inizializzazione e allineamento al sistema di progetto
.claude/skills/prove-che-misurano/           norma su richiesta, con RIFERIMENTO.md
.claude/skills/fonti-non-recuperabili/       norma su richiesta, con RIFERIMENTO.md
.claude/skills/alberi-di-lavoro/             norma su richiesta, con RIFERIMENTO.md
```

Norme caricate su richiesta, una riga per situazione con le parole con cui si presenta. Dal 2026-09-28 non stanno più sotto `.claude/rules/`, dove entrerebbero in contesto a ogni sessione: vivono come `RIFERIMENTO.md` dentro la propria skill, e questo indice dice quando invocarla.

- Si scrive o si valuta una prova automatica, si chiude un difetto, una verifica manuale smentisce una suite verde, si sta per aggiungere una guardia o un'esclusione a uno strumento, si sta per dichiarare completo un intervento il cui scopo era un effetto misurabile: skill `prove-che-misurano`.
- Un recupero web fallisce con 403 o con una pagina di verifica anti-bot, la fonte sta su Reddit o su Discord, serve la trascrizione di un video, si sta per annotare una fonte non letta: skill `fonti-non-recuperabili`.
- `git worktree list` mostra più di un albero, se ne crea o se ne rimuove uno, si deve decidere da dove leggere la memoria versionata: skill `alberi-di-lavoro`.
- Si inizializza o si allinea il progetto, oppure cambia il modo in cui si prova e si rilascia, e va deciso come separare test e produzione: skill `separazione-ambienti`, che porta la norma nel proprio `RIFERIMENTO.md`.
- Va modificato, ispezionato o convertito un artefatto visivo o documentale, cioè un'immagine, un PDF, un'animazione, un file audio o un impaginato, oppure si deve decidere se collegare uno di questi server a una sessione: skill `craft-apps`, solo se istanziata al gate dei pacchetti.
- Si imposta o si verifica user.name e user.email, si collega o si cambia il remoto o l'alias SSH, si inizializza un repository, un push fallisce per permessi, `/status` mostra un account Claude diverso da quello atteso, si autentica o si usa `gh`: skill `identita-git`.
- Apertura di sessione: le righe di `python .claude/templates/tools/verifica-pacchetti.py --riepilogo` entrano nella prima risposta; se dicono «Gate dovuto» si avvia la skill `gate-pacchetti`.
- Il progetto gira su una VM o su un server, si sta sviluppando sulla macchina remota, si sposta lo sviluppo sulla postazione, si rilascia sulla macchina, si ammette un client o un nome, si irrobustisce la macchina: skill `progetti-su-vm`.

Standard del sistema di progetto, importato da `E:\template-claude-developing` il 2026-09-24 e riallineato il 2026-09-28 al commit `9c54063` con `.claude/templates/tools/allinea-dal-template.py` (ADR-016). Per riallinearlo quando il template avanza si lancia quello strumento prima a vuoto e poi con `--applica --rimuovi`; restano a mano questo indice e la memoria.

```
.claude/PROJECT-SYSTEM.md    la fonte di verità della procedura (anatomia, motore, memoria, ripresa)
.claude/templates/           scheletri e pacchetti opzionali, da cui si istanziano schede e strumenti
.claude/rules/               le sette regole sempre attive del template, identiche, più anonymization.md istanziata dal pacchetto
```

## Vincoli di team

Le operazioni di `git add`, commit e push restano sempre manuali. L'identità git è quella personale: `alesop95` / `alessio.sopranzi.95@gmail.com` / alias SSH `github-personal`. Lo stile di documentazione e di interazione segue `.claude/rules/interaction-style.md`. Claude aggiorna i file di memoria e di contesto a ogni giro di lavoro sostanziale, senza chiedere ogni volta, per decisione dell'utente del 2026-09-24 (ADR-014). Il repository è pubblico: prima di consegnare i comandi git si eseguono `python tools/lint-memoria.py`, che deve uscire senza difetti, `python tools/Test-Anonymization.py`, che deve dare zero riscontri bloccanti, e `python tools/lint-prosa.py` sui file di prosa cambiati, le cui segnalazioni si rileggono e non bloccano.
