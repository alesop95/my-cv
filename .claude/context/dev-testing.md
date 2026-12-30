---
generated-from-commit: 5d3c207
generated-from-branch: main
generated-date: 2026-06-23
covers-paths:
  - "main.tex"
  - "tools/**"
last-verified-commit: bbffda7
---

# Revisione e verifica del documento

## Ciclo di sviluppo tipico

Il ciclo è modifica-compila-leggi. Non esiste una test suite automatizzata: la verifica è visiva sul PDF prodotto.

1. Modificare `main.tex`.
2. Compilare: `scripts\build.ps1` (ADR-006: compila sempre tutte e tre le lingue in un colpo solo, sovrascrivendo `cv-sopranzi-alessio-{en,it,es}.pdf` nella radice; non esiste più una build a lingua singola separata).
3. Aprire uno dei tre PDF con il visualizzatore preferito (SumatraPDF su Windows è comodo perché ricarica automaticamente il file alla ricompilazione).
4. Verificare layout, spaziatura, link cliccabili, encoding dei caratteri accentati, e che il contenuto `\cvtext{}{}{}` sia coerente tra le tre lingue.

## Errori di compilazione

`scripts/build.ps1` compila con pdflatex direttamente (non latexmk, dal 2026-07-08): l'errore compare nell'output del comando con il numero di riga, oppure nel file di log della lingua che ha fallito, che dal 2026-09-04 sta in `build/cv-sopranzi-alessio-<lingua>.log` e non più in radice. Cercare la prima riga che inizia con `!`. Se un pacchetto non è trovato, il messaggio indica il file `.sty` mancante: aggiungere il pacchetto a `tex-packages.txt` e rieseguire il setup.

## Revisione del contenuto

La tassonomia delle competenze in `skills-repo` è la fonte di verità per i nomi delle skill incluse nel CV. Prima di aggiungere o rimuovere una competenza, verificare come è denominata nel sito `alesop95.github.io/skills/`, generato dalla mappa progetto-competenze del repository `projects`.

## Verifica visiva pre-distribuzione

Prima di inviare il PDF a un recruiter o di pubblicarlo:
- Verificare che tutti i link siano cliccabili e puntino agli URL giusti.
- Verificare che i dati di contatto siano presenti e corretti.
- Verificare che non ci siano overfull hbox visibili (righe che escono dal margine).
- Verificare che la spaziatura tra sezioni sia uniforme.
- Per le varianti ATS, due pagine e nessun titolo di sezione solo in fondo alla prima.
- Verificare che il documento stia ancora su una pagina sola in tutte e tre le lingue, non solo in inglese: è il formato raggiunto con i commit `07921cc`, `aef38eb` e `aa8284d`, e lo spagnolo, naturalmente più lungo, è la lingua che sconfina per prima.

## Controlli documentali prima di un commit

La verifica non riguarda solo il PDF. Le schede di contesto, le regole e le skill di questo repository seguono convenzioni vincolanti che hanno uno strumento di controllo ciascuna, e vanno eseguiti tutti prima di un commit che tocca file `.md` o i link del CV.

```
python tools/md-unwrap.py --check --only-tracked .
python tools/lint-md-commands.py
python tools/extract-cv-links.py --check
python tools/extract-ecosystem.py --check
```

Il primo applica la convenzione di `interaction-style.md`, cioè un paragrafo di prosa su una riga sorgente unica, ed esce con codice diverso da zero se qualche file non la rispetta. Il secondo applica `git-commands-format.md` percorrendo i blocchi di shell dei file Markdown e segnalando continuazioni di riga, heredoc e comandi git che proseguono sulla riga seguente: serve proprio perché md-unwrap per contratto non tocca il contenuto dei blocchi recintati, quindi un comando spezzato dentro un blocco di codice non lo corregge nessun altro.

Il quarto, aggiunto il 2026-09-04, fa lo stesso per il grafo di architettura di `architecture.md`, confrontandolo con lo stato misurato dell'ecosistema: conteggio dei repository accanto a questo, cartelle dell'unità di lavoro, post e topic del blog, pagine dei siti pubblicati. Va lanciato quando si sospetta che l'ecosistema sia cambiato, non a ogni commit di questo repository, perché misura anche cose che stanno fuori da qui.

Nota sull'invocazione di `md-unwrap`: si usa `--only-tracked` perché i file di `_notes/` sono in `.gitignore` e non sono documentazione del progetto, quindi segnalarli a ogni giro addestra a ignorare il controllo.

Dal 2026-09-04 questi quattro controlli, a cui se ne sono aggiunti altri cinque, girano anche da soli all'apertura di ogni sessione, tramite un hook `SessionStart` in `.claude/settings.json` che invoca `tools/session-check.sh`. Il motivo per cui esiste un hook e non una prescrizione: `CLAUDE.md` chiedeva già di verificare lo stato a inizio sessione, ma una prescrizione all'agente non è un meccanismo, e la differenza fra le due è ciò che ha prodotto la deriva dell'inventario dei link e le quattro affermazioni false del diagramma di architettura di luglio. Lo script modifica un solo file, `architecture.md`, di cui rigenera il grafo quando deriva; se una fonte manca sulla postazione non lo tocca e lo dichiara non misurato. I controlli partono insieme, 7 secondi misurati il 2026-12-29, e la convenzione Markdown si guarda qui sui soli testi del progetto, senza le skill e i file del template, che restano a `chiudi`. Quando un controllo fallisce porta il suo output reale nel contesto della sessione invece di limitarsi a segnalarlo. `scripts/check-links.ps1` resta deliberatamente fuori dall'hook: fa richieste HTTP verso una sessantina di URL, e un fallimento di rete non è una deriva del progetto.

Il terzo, aggiunto il 2026-09-03 con ADR-008, verifica che le regioni generate di `external-links.md` ed `external-dependencies.md` corrispondano ancora al sorgente: l'inventario dei link e il grafo delle dipendenze sono artefatti derivati da `main.tex`, quindi una modifica ai link del CV li rende obsoleti in silenzio. Quando segnala deriva, la correzione non è modificare le schede a mano ma rigenerarle con `python tools/extract-cv-links.py --write`. Come i due precedenti segnala e non modifica, quindi si può eseguire senza conseguenze in qualunque momento.

A questi controlli si affiancano tre strumenti di normalizzazione tipografica, che modificano i file invece di limitarsi a segnalare e vanno quindi lanciati deliberatamente, non a ogni commit. `tools/fix-accents.py` converte gli accenti scritti con l'apostrofo in accenti veri, scegliendo fra grave e acuto secondo grammatica e risparmiando gli apostrofi che accenti non sono, come in "un po'". `tools/fix-missing-accents.py` ripristina gli accenti dove mancano del tutto, ma solo sulle forme in cui la parola senza accento non esiste, perché sul caso generale nessuno strumento può decidere. `tools/fix-dashes.py` normalizza in trattino breve i cinque segni che a video somigliano a un trattino, come prescrive `interaction-style.md`, saltando i percorsi elencati in `tools/dashes-exclude.txt`.

Dal 2026-12-02 l'insieme dei controlli prima di un commit non si lancia più a mano uno per uno: lo esegue `chiudi`, e l'agente lo anticipa con `powershell -NoProfile -ExecutionPolicy Bypass -File tools/chiudi-sessione.ps1 -SoloControlli`, proponendo il commit solo se l'ultima riga dice «Controlli verdi». Oltre ai controlli del template, `chiudi` esegue quelli propri del progetto elencati in `tools/controlli-progetto.txt`, cioè l'autotest di `tools/guardia-pubblicazione.py` e `tools/guardia-cv.py`, l'involucro che ammette per nome i soli tre PDF versionati (ADR-017). Restano a mano, perché fanno richieste di rete, `scripts/check-links.ps1` e `node tools/check-proton-links.mjs`.

Dal 2026-12-03 l'hook di apertura esegue un quinto controllo, `python tools/check-blog-topics.py`, che confronta le righe `\blogconpost` di `main.tex` con gli articoli pubblicati di blog-alessio (ADR-018): fallisce quando un topic dichiarato non ha più articoli o quando uno nuovo ne ha e non è dichiarato. Se il blog non è sulla macchina, salta il confronto e lo dice.

Dal 2026-12-03 c'è anche un sesto controllo, `python tools/check-crescita-progetti.py` (ADR-019, voce 35): confronta la data del censimento privato in `_notes/` con i commit successivi dei repository di primo livello di E: e X:, esclusi quelli di allineamento del template, e avvisa quando un repository supera 30 commit, quando compare un progetto nuovo o quando il censimento supera 45 giorni. Dei progetti di X: stampa solo i numeri. Gira in circa due secondi e mezzo, misurati il 2026-12-03, ed esce 0 senza censimento, che su un'altra macchina può mancare.

Gli strumenti conservano il fine riga dal 2026-12-29, provati su file LF e CRLF. Resta utile il controllo nato quando non lo facevano: gli strumenti di normalizzazione tipografica sotto `tools/` riscrivono i file su cui passano, e almeno una volta hanno convertito le fini riga di `main.tex` da LF a CRLF, gonfiando il suo diff da 41 righe reali a 1462. Dopo una passata di normalizzazione conviene controllare con `git diff --stat HEAD` che il numero di righe cambiate sia plausibile, e confrontarlo con `git diff --stat --ignore-cr-at-eol HEAD`: se i due numeri divergono, il file ha cambiato fine riga e va riportato a LF prima del commit.

Prima di consegnare i PDF i link si provano estraendoli dai PDF stessi, per esempio con PyMuPDF, e non solo con `scripts/check-links.sh`, che legge gli indirizzi dal sorgente: il 2026-12-30 un indirizzo giusto in `main.tex` usciva in maiuscolo nel PDF e non si apriva.
