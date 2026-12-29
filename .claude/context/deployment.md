---
generated-from-commit: 5d3c207
generated-from-branch: main
generated-date: 2026-06-23
covers-paths:
  - "main.tex"
  - "scripts/**"
  - "tex-packages.txt"
last-verified-commit: cd2dc34
---

# Build e distribuzione

## Prerequisiti

TinyTeX installato user-local. Se assente, eseguire una volta:

```
powershell -ExecutionPolicy Bypass -File scripts\setup-tex.ps1
```

## Compilare il PDF (ADR-006)

`main.tex` è parametrizzato per lingua tramite `\CVlanguage` e la macro `\cvtext{italiano}{spagnolo}{inglese}`. Non esiste più un `main.pdf` singolo: `scripts/build.ps1` compila sempre tutte e tre le lingue in un'unica esecuzione e sovrascrive tre file stabili nella radice del progetto.

```
powershell -ExecutionPolicy Bypass -File scripts\build.ps1
```

Produce (sovrascrivendoli) `cv-sopranzi-alessio-en.pdf`, `cv-sopranzi-alessio-it.pdf`, `cv-sopranzi-alessio-es.pdf` nella radice, tutti e tre versionati in git. Dal 2026-12-03 produce anche le tre varianti ATS a colonna singola, `cv-sopranzi-alessio-{en,it,es}-ats.pdf`, dallo stesso `main.tex` con `\CVats` a 1 (ADR-020): sono versionate allo stesso modo e ammesse per nome in `.guardia-pubblicazione.json`. Da lanciare prima di ogni commit che tocca `main.tex`, così le tre lingue non si disallineano mai tra loro. Compila con pdflatex direttamente (due passaggi fissi), non con latexmk: l'argomento `-jobname` iniettato per selezionare la lingua non è un vero nome di file e comprometterebbe l'analisi delle dipendenze di latexmk.

Dal 2026-12-02 i quattro script di build, prima di compilare, cercano in `main.tex` le immagini incluse con `\photo`, `\photoL`, `\photoR` e `\includegraphics`, escludendo le righe commentate, e si fermano con l'elenco di quelle assenti: la foto vive in `attachments/`, ignorata da git per ADR-003, quindi un clone nuovo non la ha, e prima del controllo l'errore arrivava a metà compilazione come messaggio di pdflatex poco leggibile.

Dal 2026-12-29 i sei PDF arrivano in radice solo quando tutte le varianti sono state compilate: se una lingua fallisce, in radice restano tutti quelli di prima. I derivati di compilazione non finiscono in radice: dal 2026-09-04 gli script passano a pdflatex un `-output-directory` che punta a `build/`, quindi i tredici file ausiliari delle tre lingue stanno là dentro, e i tre PDF vengono copiati in radice a compilazione finita. Un errore di compilazione si legge di conseguenza in `build/cv-sopranzi-alessio-<lingua>.log` e non in radice.

## Pulire i file ausiliari

```
powershell -ExecutionPolicy Bypass -File scripts\build.ps1 -Clean
```

Rimuove dalla radice i tre PDF stabili. Non esiste più un flag `-CleanAll` separato (rimosso insieme al vecchio flusso a lingua singola basato su latexmk).

Avvertenza verificata il 2026-09-08, e non ancora corretta nel codice: dal riordino della radice del 2026-09-04 questo flag non rimuove più gli ausiliari, perché entrambi gli script spazzano la sola cartella di `main.tex` mentre `.aux`, `.log`, `.out` e `.synctex.gz` vivono ormai in `build/`. Il nome del flag e il suo messaggio finale, che continua ad annunciare la rimozione degli ausiliari, promettono quindi più di quanto facciano. Per svuotare davvero i derivati si cancella `build/`, che essendo ignorata da git non porta con sé nulla di versionato.

## Istantanee datate multilingua (archivio storico, separato)

```
powershell -ExecutionPolicy Bypass -File scripts\build-multilang.ps1
```

Scopo diverso dal build standard sopra: produce PDF datati (`cv-sopranzi-alessio-<lingua>-<data>.pdf`) in `dated-builds/<lingua>/`, un archivio locale **non versionato** (`dated-builds/` è in `.gitignore`, ADR-005), utile per conservare uno storico di cosa è stato inviato e quando. Non sostituisce `scripts/build.ps1`: quello resta l'unico comando da lanciare prima di un commit.

## Verifica dei link prima di una build definitiva

Il CV cita 52 bersagli esterni e quasi tutti possono rompersi senza che il sorgente cambi: le Capability page di `alesop95.github.io/skills/` appartengono a una tassonomia che continua ad aggiornarsi e che può rinominare o rimuovere pagine, i documenti di archivio possono perdere la condivisione pubblica, i redirect possono puntare a una destinazione sbagliata. Fino al 2026-09-03 il controllo automatico copriva 5 di quei 52 bersagli; ora li copre tutti, raggruppati per categoria, con `scripts/check-links.ps1` e il gemello `.sh`.

```
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\check-links.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\check-links.ps1 -Category skills,projects
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\check-links.ps1 -Category tinyurl -ShowFinalUrl
```

```bash
bash scripts/check-links.sh
bash scripts/check-links.sh --category skills,projects
bash scripts/check-links.sh --category tinyurl --show-final-url
```

L'elenco dei link non viene ricavato da una regex propria dello script ma dalla proiezione tabellare di `tools/extract-cv-links.py`, la stessa fonte che genera l'inventario e il grafo delle dipendenze: esiste una sola definizione di cosa sia un link del CV, e aggiungerne uno nel sorgente lo mette automaticamente sotto controllo.

Quattro comportamenti da conoscere per leggere il rapporto. I link Proton Drive non vengono verificati via HTTP e il rapporto lo dichiara stampando `FORMA ok` invece di uno stato: il percorso `/urls/<id>` appartiene a una single-page application che risponde 200 a qualunque identificativo, verificato con l'identificativo inventato `ZZZZZZZZZZ`, e la chiave di decifratura dopo il `#` non viene mai inviata al server. Il checker ne controlla quindi solo la forma e riporta la lunghezza della chiave, utile a riconoscere un link troncato nel copia-incolla; l'unica verifica reale è aprire il link in un browser senza essere autenticati, che dal 2026-12-02 fa `node tools/check-proton-links.mjs` (aggiungendo `E:/projects/docs` come argomento copre anche i link del navigatore), e la tabella di `external-links.md` registra per ciascun link Proton se quella verifica è stata fatta e quando. I redirect vengono seguiti un salto alla volta e la destinazione finale viene riportata, che è il modo per sapere senza aprire un browser dove atterrano davvero i dieci link `tinyurl`. Un fallimento a livello di rete, stampato come `WARN` e con codice di uscita 2, non è la stessa cosa di un errore HTTP, stampato come `FAIL` e con codice di uscita 1: il primo può dipendere dal resolver locale, come verificato il 2026-09-03 su `lavoro.example`, che il DNS del router non risolveva mentre i resolver pubblici restituivano regolarmente il suo indirizzo. Un 2xx su una topic page del blog, infine, dice che la pagina esiste e non che il suo contenuto sia pertinente.

Non fa parte della build: `scripts/build.ps1` non lo invoca. Va eseguito a mano prima di ogni build che produce un PDF destinato a essere inviato o pubblicato, e periodicamente anche senza modifiche al CV, perché a rompersi è la destinazione remota, non il sorgente locale.

## Distribuzione del CV

I tre PDF stabili (`cv-sopranzi-alessio-{en,it,es}.pdf`) sono versionati deliberatamente nel repository (ADR-004, esteso alle tre lingue in ADR-006): danno un link diretto e sempre aggiornato al CV compilato in ciascuna lingua, direttamente su GitHub. Verificare che non contengano dati sensibili (indirizzo di casa, telefono) prima di rendere il repository pubblico, se non lo è già.

## Modello di separazione

Deciso al gate `/separazione-ambienti` del 2026-09-24 e registrato in ADR-015. Riconosciuto dai fatti, confermato dall'utente, nessuna modifica agli script.

```
R  R0              in esercizio: un solo ambiente, i PDF compilati sono quelli pubblicati
P  P1 senza PR     in esercizio: una sola branch, main, commit diretti, push manuale dell'utente
D  non applicabile nessuna base dati; il contenuto sono dati personali pubblici per scelta
L  L1              in esercizio: un solo albero di lavoro, E:\my-cv
```

Il fatto che decide è che `scripts/build.ps1` e `build.sh` copiano i tre PDF direttamente nella radice, cioè nei file versionati che GitHub pubblica e che `projects`, `skills-repo` e il blog linkano: la produzione è `origin/main`, e ci si arriva con un push. La prova esiste ma è locale, cioè compilare, aprire il PDF e solo dopo committare, e la rete di sicurezza di R0 è la storia git, con `git revert` per tornare indietro. Nessun ambiente è previsto e non ancora creato.

Dei rischi trasversali della regola, quelli legati a servizi in esecuzione non si applicano, perché qui non gira niente: ambiente di prova esposto in rete, identità condivisa, staging dimenticato dai backup, configurazione fissata in costruzione. Resta un solo rischio reale, pubblicare un PDF compilato da un `main.tex` non finito, per esempio con un `git add -A` fatto a metà lavoro. Lo presidiano oggi la build che compila sempre le tre lingue insieme, il push che resta un gesto manuale, e i controlli prescritti in `CLAUDE.md` prima di ogni consegna di comandi git; nessuno di questi impedisce il commit dei PDF da sorgente non finito, ed è accettato. L'alternativa discussa e non scelta è lo staging dei PDF, con la build che scrive solo in `build/` e un flag di pubblicazione che copia in radice. Si passa a L2, con la regola `alberi-di-lavoro.md`, quando serviranno due varianti del CV aperte insieme, per esempio quella a colonna singola della voce 17 della roadmap.

La guida e il registro delle fonti stanno in `docs/separazione-ambienti/`.

## Aggiunta di un pacchetto

1. Aggiungere il nome tlmgr a `tex-packages.txt`.
2. Rieseguire `scripts\setup-tex.ps1` (installa solo ciò che manca).
3. Aggiungere `\usepackage{...}` nel preambolo del `.tex`.
