# Registro delle decisioni (ADR-lite)

> Una voce per decisione rilevante. Includere contesto, opzioni valutate, scelta fatta e motivazione.

---

## ADR-001 - Engine LaTeX: pdflatex

Data: 2026-06-23

Opzioni valutate: pdflatex, lualatex, xelatex.

Scelta: pdflatex, fissato in .latexmkrc.

Motivazione: massima compatibilità con le classi CV più diffuse (moderncv, europasscv) e con TinyTeX su Windows. lualatex e xelatex sono superiori per la gestione dei font OpenType, ma richiedono pacchetti diversi e alcune classi CV non li supportano pienamente. Se si sceglie altacv (che preferisce lualatex), aggiornare .latexmkrc a `$pdf_mode = 4` e `$lualatex = ...`.

Conferma del 2026-07-06: con altaCV scelta in ADR-002, il timore che servisse lualatex non si è concretizzato. Il preambolo di `main.tex` gestisce il ramo pdflatex esplicitamente (pacchetti `roboto`/`lato` invece di `fontspec`), e la prima build reale con `scripts/build.ps1` produce `main.pdf` senza errori sotto pdflatex. Nessuna modifica a `.latexmkrc` necessaria.

Precisazione del 2026-08-27: la scelta di pdflatex resta valida, ma la frase "fissato in .latexmkrc" qui sopra non descrive più il meccanismo reale. Dal 2026-07-08 (ADR-006) la build invoca pdflatex direttamente e nessuno script legge `.latexmkrc`, che resta in radice solo come comodità per chi compila a mano con latexmk. L'engine è oggi fissato dal preambolo di `main.tex` e dalla riga di comando degli script di build.

Precisazione del 2026-12-10: `.latexmkrc` è stato rimosso dalla radice nella riorganizzazione della cartella accettata dal proprietario, perché nessuno script lo leggeva più. Chi compila a mano usa la riga di comando di `scripts/build.ps1`; la scelta di pdflatex resta invariata.

---

## ADR-002 - Classe CV: altaCV

Data: 2026-06-23 (aperta), chiusa il 2026-07-06.

Opzioni candidate: moderncv (matura, ampiamente testata, template molto usato nei portali HR), europasscv (standard europeo, riconoscibile), altacv (più moderna, richiede lualatex), custom (massima flessibilità, più lavoro).

Scelta: altaCV.

Motivazione: la decisione è stata presa empiricamente, non per confronto delle opzioni sopra. L'utente ha fornito il 2026-07-06 un `main.tex` già sostanzialmente completo (599 righe, layout a due colonne con `paracol`, palette blu personalizzata, wheelchart) scritto con `\documentclass[10pt,a4paper,ragged2e,withhyper]{altacv}` come punto di partenza per continuare lo sviluppo. Il preambolo gestisce sia il ramo `pdflatex` sia il ramo `xelatex`/`lualatex` tramite `\iftutex`, quindi il vincolo "altacv richiede lualatex" ipotizzato quando l'ADR era aperta non si applica a questo sorgente: ADR-001 (pdflatex) resta valida, vedi `.claude/context/roadmap.md` Fase 1. Dettagli di sintassi e pattern d'uso della classe sono in `.claude/context/altacv-reference.md`.

---

## ADR-003 - Collocazione degli allegati personali: dentro al repo, gitignored

Data: 2026-07-06

Contesto: la cartella `[TBC] ATTACHMENTS/` contiene diplomi, attestati e la foto usata in `main.tex` (`\photoR{4.8cm}{...}`), alcuni file con dati sensibili nel nome (es. codice fiscale nel nome di un attestato). Non deve mai essere committata, ma alcuni suoi file sono referenziati da path relativi nel sorgente LaTeX.

Opzioni valutate: tenere la cartella dentro il repository ma esclusa da git tramite `.gitignore`, oppure spostarla interamente fuori da `E:\my-cv` (es. una cartella sorella) per rendere strutturalmente impossibile un commit accidentale.

Scelta: dentro il repository, rinominata `attachments/` e aggiunta a `.gitignore`.

Motivazione: `main.tex` referenzia già un file al suo interno con un path relativo (`attachments/Template e photos/photo_2024-08-07_09-31-03.jpg`); tenerla fuori dal repository avrebbe richiesto un path assoluto specifico di questa macchina o una copia manuale sincronizzata del singolo file usato, entrambe più fragili di una singola voce di `.gitignore`. Il rischio residuo, la possibilità di rimuovere per errore la riga da `.gitignore` e committare la cartella, si mitiga verificando `git status` prima di ogni `git add` esteso, già prassi indicata in `.claude/rules/security-permissions.md` e nelle istruzioni di sistema.

Aggiornamento del 2026-08-27: la decisione regge invariata, ma i riferimenti concreti citati sopra sono cambiati. La foto in uso non è più `photo_2024-08-07_09-31-03.jpg` a 4.8cm ma `attachments/Template e photos/photo-me-gemini.jpeg` a 2.6cm, sostituita con uno scatto nuovo il 2026-07-10 e ridotta durante la compattazione del CV. La conseguenza operativa della scelta va tenuta presente e non era stata scritta: poiché `attachments/` è ignorato da git, un clone pulito del repository non compila finché quel file non viene rimesso a mano al suo posto.

---

## ADR-004 - main.pdf versionato nel repository; main.md eliminato

Data: 2026-07-06

Contesto: dopo la prima build reale (Fase 1 di `roadmap.md`), `main.pdf` esiste come file generato. Il `.gitignore` aveva una riga `*.pdf` già presente ma commentata, cioè la decisione era esplicitamente rimandata fin dal bootstrap del progetto. Esisteva inoltre `main.md`, mirror pandoc di `main.tex` fornito insieme al sorgente iniziale, già disallineato dal contenuto reale del `.tex` dopo le prime modifiche (correzione path foto, graffa mancante) e senza uno scopo attivo dichiarato, se non un'ipotesi non confermata legata all'architettura multi-output della Fase 6.

Opzioni valutate per il PDF: versionarlo (link stabile su GitHub, storia con revisioni binarie ad ogni modifica di contenuto) oppure lasciarlo solo generato on-demand (repository più pulito, nessun link diretto scaricabile).

Scelta: versionare `main.pdf`. Motivazione: per un CV personale, la comodità di un link stabile al PDF compilato direttamente su GitHub (utile per condividere il repository come riferimento) pesa più del costo, trascurabile per un repository di queste dimensioni, delle revisioni binarie accumulate nella storia. La riga `*.pdf` in `.gitignore` resta commentata, non rimossa: il `.gitignore` sotto altre condizioni (es. build automatizzata in CI) potrebbe voler tornare a escluderlo.

Scelta collegata: `main.md` eliminato invece di essere risincronizzato. Motivazione: la Fase 6 (ATS-safety), unica ragione dichiarata per una futura architettura multi-output che avrebbe dato un ruolo a un mirror Markdown, è stata esplicitamente rimandata a data da destinarsi nella stessa sessione ("domanda di principio per il futuro", non un'esigenza attiva secondo l'utente). Mantenere un file già disallineato e senza consumatore reale sarebbe stata igiene di repository negativa; si rigenera in un minuto con pandoc se e quando la Fase 6 verrà effettivamente ripresa.

---

## ADR-005 - PDF multilingua datati: nome file e non tracciati in git

Data: 2026-07-06

Contesto: estesa la Fase 5 (multilingua) a tre lingue (EN/IT/ES) su richiesta esplicita, con l'intenzione dichiarata di avere sempre tre PDF paralleli, uno per lingua, generati da `main.tex`. Serviva uno schema di nome che distinguesse i tre file e gestisse le rigenerazioni dello stesso giorno.

Scelta: `scripts/build-multilang.ps1`/`.sh` (nuovi script) producono `cv-sopranzi-alessio-<lingua>-<AAAA-MM-GG>.pdf` (`<lingua>` = `en`/`it`/`es`). Assenza deliberata della componente oraria nel nome: rilanciare la build più volte lo stesso giorno sovrascrive semplicemente il file di quel giorno (stesso nome = stessa destinazione), mentre le date diverse restano distinte come istantanee storiche, senza bisogno di confrontare timestamp esplicitamente.

Aggiornamento del 2026-07-07: i tre PDF inizialmente finivano tutti nella root del progetto: dopo la prima traduzione completa e i primi cicli di build ripetuti, l'utente ha notato che si sarebbero mescolati nella root dopo settimane di uso. Spostati in sottocartelle per lingua, `dated-builds/en/`, `dated-builds/it/`, `dated-builds/es/`, mantenendo comunque la lingua anche nel nome file (ridondante con la cartella, ma utile se il PDF viene estratto dalla cartella, es. per essere allegato a un'email). `OutDir` di default è passato da "radice del progetto" a "dated-builds/ nella radice".

Scelta collegata: questi PDF datati NON sono tracciati in git (l'intera cartella `dated-builds/` aggiunta a `.gitignore`, non più un pattern sul nome file), a differenza di `main.pdf` che resta versionato in root (ADR-004). Motivazione: `main.pdf` è un singolo file che si aggiorna; i PDF datati per lingua si accumulano nel tempo (fino a tre file nuovi per ogni giorno di build), lo stesso ragionamento sul costo trascurabile delle revisioni binarie fatto in ADR-004 per un file singolo non regge più quando il numero di file cresce senza limite. Restano un archivio locale/personale delle istantanee inviate nel tempo, non un artefatto da versionare.

Implementazione tecnica: `main.tex` usa `\providecommand{\CVlanguage}{en}` (non `\newcommand`) proprio per permettere agli script di iniettare `\providecommand\CVlanguage{<lingua>}\input{main.tex}` come argomento di pdflatex al posto del nome file, sovrascrivendo il default senza errori di "comando già definito". Gli script compilano con pdflatex direttamente (due passaggi fissi), non con latexmk, perché l'argomento iniettato non è un vero nome di file e comprometterebbe l'analisi delle dipendenze di latexmk.

---

## ADR-006 - main.pdf sostituito da tre PDF stabili, uno per lingua, sempre rigenerati insieme

Data: 2026-07-08

Contesto: dopo ADR-004 (main.pdf versionato, solo inglese perché `\CVlanguage` di default vale "en") e ADR-005 (PDF trilingue datati, non versionati, in `dated-builds/`), l'utente ha notato che per avere una versione stabile in italiano o spagnolo doveva sempre andare a cercarla tra le istantanee datate di `dated-builds/`, mai allineata per costruzione con `main.pdf` perché prodotta da uno script diverso in un momento diverso. Ha inoltre richiesto esplicitamente che ogni ricompilazione prima di un commit aggiorni sempre e comunque tutte e tre le lingue insieme, così che un commit non possa mai lasciarne una disallineata dalle altre.

Opzioni valutate: (a) rigenerare `main.pdf` in una lingua scelta di volta in volta - scartata, produrrebbe una storia git incoerente (un commit in inglese, il successivo in italiano, senza che il contenuto segnali il cambio di lingua); (b) eliminare il riferimento stabile in root a favore del solo archivio in `dated-builds/` - scartata, `dated-builds/` è deliberatamente escluso da git (ADR-005): perderebbe l'intero scopo di ADR-004, un link diretto e stabile su GitHub; (c) tre file stabili, uno per lingua, sempre versionati e sempre rigenerati insieme - scelta.

Scelta: `main.pdf` non esiste più. I tre file stabili si chiamano `cv-sopranzi-alessio-en.pdf`, `cv-sopranzi-alessio-it.pdf`, `cv-sopranzi-alessio-es.pdf`, nella radice del progetto, versionati in git (stesso ragionamento sul costo trascurabile di ADR-004, esteso a tre file che si sovrascrivono invece di uno: bounded, non cresce nel tempo come i PDF datati di ADR-005). `scripts/build.ps1`/`.sh` non compilano più una singola lingua di default via latexmk: ora compilano sempre le tre lingue in un'unica esecuzione (stessa tecnica pdflatex diretto a due passaggi di `build-multilang.ps1`/`.sh`, jobname iniettato via `\providecommand\CVlanguage`), e vanno lanciati prima di ogni commit che tocca `main.tex`. Il flag `-Clean`/`--clean` rimuove ora i tre PDF stabili e i loro ausiliari invece di invocare `latexmk -c`.

`scripts/build-multilang.ps1`/`.sh` restano invariati e continuano a coesistere: producono le istantanee DATATE in `dated-builds/<lingua>/`, archivio storico locale non versionato (ADR-005), uno scopo diverso e volutamente separato dal riferimento stabile in root.

Conseguenza sul `.gitignore`: nessuna modifica alla riga `*.pdf` (resta commentata/non attivata, come in ADR-004); il commento è stato aggiornato per riflettere i tre nomi file invece di uno solo. `dated-builds/` resta escluso come da ADR-005.

---

## ADR-007 - Accessibilità del layer testuale del PDF: ActualText esplicito su ogni icona

Data: 2026-07-15, versionata con `7ea1955` il 2026-08-27.

Contesto: la Fase 6 di `roadmap.md` (ATS-safety del layout) è rimandata a data da destinarsi, ma durante la compattazione del CV è emerso un problema vicino e molto più economico da risolvere, distinto dall'ordine di lettura delle colonne. Estraendo il testo del PDF compilato, cioè simulando quel che fa un parser o un semplice copia-incolla verso un modulo di candidatura, le icone FontAwesome comparivano come glifi grezzi senza mappatura Unicode sensata: `Z`, `\'B9` e `\DH` al posto delle icone della sezione "Di cosa sono fiero". Nella riga dei contatti il danno era peggiore, perché `\printinfo` chiamato senza etichetta produceva la stringa letterale `\faEnvelope :` accanto all'indirizzo email.

Opzioni valutate: (a) lasciare così, sul presupposto che nessuna candidatura in corso passi da un parser automatico - scartata, la correzione costa poche righe di preambolo e il rumore nel testo estratto danneggia anche il semplice copia-incolla manuale; (b) togliere le icone dalle sezioni critiche - scartata, sono parte dell'identità visiva del CV e il problema sta nel layer testuale, non in quello grafico; (c) dichiarare esplicitamente con `accsupp` che cosa ogni icona rappresenta nel testo estratto - scelta.

Scelta: ogni icona porta un `ActualText` esplicito, con un valore che dipende dal suo ruolo. Le icone ornamentali passano per il nuovo comando `\decoicon`, che imposta `ActualText={}`, stringa vuota e non attributo assente: vuoto dichiara che l'elemento non contribuisce alcun carattere, assente lascia il parser ricadere sul glifo. Le icone che accompagnano un dato reale, cioè Email e Indirizzo nella riga dei contatti, ricevono invece un'etichetta vera passata come primo argomento opzionale di `\printinfo` e tradotta con `\cvtext` insieme al resto del documento.

Motivazione della distinzione: un'etichetta vuota su un campo di contatto perderebbe informazione utile a chi legge il testo estratto, mentre un'etichetta piena su un'icona ornamentale aggiungerebbe rumore. Un tentativo intermedio del 2026-07-13, `ActualText={#1: }` con il contenuto stesso come etichetta, è stato rimosso perché senza etichetta esplicita ricade sul `\detokenize` del comando icona, cioè produce esattamente il bug che doveva risolvere.

Verifica: estrazione reale del testo dai PDF compilati, non ispezione del sorgente. Frammenti e dettagli tecnici in `context/altacv-reference.md`, sezione sul layer testuale.

Conseguenza per il lavoro futuro: ogni icona aggiunta al documento va classificata come ornamentale o portante prima di essere inserita, e non resta senza `ActualText`. Questa decisione non chiude la Fase 6, che riguarda l'ordine di lettura delle colonne e resta rimandata.

## ADR-008 - Inventario e grafo dei link come artefatti derivati dal sorgente

Data: 2026-09-03.

Contesto: `.claude/context/external-links.md` dichiarava di essere stata ricostruita con uno script di estrazione, ma quello script viveva nello scratchpad di sessione e andava ricreato ogni volta, come la scheda stessa ammetteva in fondo. L'inventario era quindi prosa scritta a mano che descriveva un artefatto derivato, e la deriva era misurabile su HEAD `1ac5d00`: cinquantaquattro link dichiarati contro cinquantadue bersagli reali, otto pagine `projects` annunciate ed elencate sette, sedici link attribuiti al blog dove i tag sono tredici, le cinque Capability tecniche nominate senza il segmento di categoria che gli URL reali contengono. La deriva peggiore era di perimetro: la tabella della migrazione verso Proton teneva in un solo insieme i link ancora citati da `main.tex` e quelli che nel luglio 2026 si erano trasferiti sulle pagine del repository `projects`, così la Fase 3 della roadmap prometteva sette link residui su un insieme che non esisteva. Nello stesso perimetro c'erano cinque documenti Drive che nessuna scheda aveva mai tracciato.

Opzioni valutate: (a) riscrivere le schede a mano con i numeri corretti, costo minore subito e deriva garantita alla prossima modifica di `main.tex`, perché il meccanismo che l'ha prodotta resterebbe intatto; (b) generare le tabelle da uno strumento versionato e verificabile, con una modalità di controllo non distruttiva sulla falsariga di `md-unwrap --check`; (c) rinunciare all'inventario e consultare il sorgente ogni volta, scartata perché il sorgente non dice a quale categoria appartiene un link, quale sia il suo stato di migrazione, né cosa lo rompe.

Scelta: la (b). `tools/extract-cv-links.py` legge `main.tex` e `altacv.cls`, non li scrive mai, e genera le tabelle dell'inventario e il blocco Mermaid del grafo dentro regioni marcate delle due schede, lasciando intatta la prosa scritta a mano attorno. La prosa continua a portare ciò che nessuno strumento può dedurre dal sorgente, cioè le decisioni, gli stati di avanzamento e le cause di rottura; le tabelle portano i fatti misurabili.

Tre vincoli di progetto che vale registrare, perché non sono evidenti. I template URL delle topic page del blog e i prefissi dei campi info non sono scritti nello strumento ma letti dalle definizioni `\newcommand` e `\NewInfoField` del sorgente: scriverli a mano riprodurrebbe in forma nuova lo stesso difetto di un inventario che sembra derivato e non lo è. I commenti LaTeX si neutralizzano conservando ogni offset di carattere, perché i numeri di riga dell'inventario si calcolano da quelli e perché altrimenti i tre `\href` che il documento tiene deliberatamente commentati entrerebbero nell'inventario come attivi. Le regioni generate non contengono né la data di estrazione né il commit di riferimento: sarebbero metadato volatile e renderebbero `--check` rosso dopo qualunque commit successivo, anche non pertinente, addestrando a ignorarlo.

Verifica: `--check` è stato provato deliberatamente in fallimento, iniettando un `\href` finto in una copia di `main.tex` nello scratchpad, prima di essere considerato funzionante. Uno strumento di verifica che non ha mai fallito una volta non è verificato.

Conseguenza per il lavoro futuro: dopo ogni modifica ai link di `main.tex` si esegue `python tools/extract-cv-links.py --write`, e `--check` entra fra i controlli documentali pre-commit accanto a `md-unwrap --check` e `lint-md-commands`. Le tabelle delle due schede non si modificano a mano: una modifica manuale viene sovrascritta al primo rigenero, ed è per questo che i marcatori di regione lo dichiarano nel testo.

## ADR-009 - Proton come superficie di pubblicazione, Google Drive come archivio

Data: 2026-09-04.

Contesto: dal 2026-07-15 questo lavoro era descritto come una migrazione da Google Drive a Proton Drive, e la scheda `context/external-links.md` portava un memo che chiedeva di cancellare gli originali da Drive a migrazione verificata end-to-end. Quella formulazione ha prodotto due frizioni concrete. La prima è apparsa sui Bisogni Educativi Speciali, dove il materiale è un albero di sottocartelle di studio: spostarlo su Proton significava replicare un archivio, e la domanda su come gestirlo là era senza risposta buona. La seconda è apparsa sulle tesi, dove la cancellazione da Drive avrebbe rotto ogni copia del CV già inviata, perché i due redirect tinyurl continuano a esistere fuori dal repository e a puntare a Drive.

Opzioni valutate: (a) migrare l'archivio, cioè replicare su Proton la struttura completa e poi cancellare da Drive - scartata dall'utente, perché costringe a gestire su Proton una raccolta che su Drive è già organizzata, e perché la cancellazione distrugge i link delle copie del CV in circolazione; (b) tenere tutto su Drive e limitarsi a sistemare le condivisioni - scartata implicitamente, perché non risolve la percezione di privacy che aveva motivato Proton nel 2026-07-15; (c) separare i due ruoli, scelta.

Scelta: Google Drive resta l'archivio e conserva la raccolta completa, senza cancellazioni. Proton riceve soltanto il singolo file che il CV linka, uno per link, e ha quindi il ruolo di superficie di pubblicazione e non di destinazione di migrazione. Nessun documento va cancellato da Drive come parte di questo lavoro, e il memo che lo chiedeva è ritirato.

Conseguenza che semplifica una decisione ricorrente. Quando un link del CV punta a una raccolta e non a un documento, questa regola non chiede più dove spostare la raccolta: chiede quale singolo file pubblicare, e se quel file non esiste allora il link non deve puntare a un archivio ma a una pagina descrittiva. È esattamente ciò che il 2026-09-03 è stato deciso caso per caso per Stampa 3D, Bisogni Educativi Speciali e lo studio dello spagnolo, e che da qui in avanti ha una ragione di principio invece di tre giustificazioni separate.

Conseguenza sui redirect. Ritirare un redirect da `main.tex` non lo ritira dal mondo: `tinyurl.com/Tesi-magistrale` e `tinyurl.com/Tesi-trienn` esistono ancora e puntano ancora a Drive, e ogni copia del CV inviata prima del 2026-09-04 li contiene. Riconfigurarli sui link Proton ripara tutte quelle copie in una volta, ed è quindi un'azione che conviene indipendentemente dalla cancellazione, che non ci sarà.

Verifica: la forma di un link Proton è controllabile automaticamente, il suo contenuto no. `check-links -Category proton` verifica la forma e riporta la lunghezza della chiave, perché il percorso `/urls/<id>` risponde 200 a qualunque identificativo e la chiave dopo il `#` non raggiunge mai il server. La verifica reale resta aprire il link in una finestra privata, ed è stata fatta su tutti e cinque i link oggi presenti nel CV.

## ADR-010 - I tre ruoli dell'archivio: Proton archivia e pubblica, attachments è la copia di lavoro

Data: 2026-09-04. Amenda ADR-009 sul solo ruolo di archivio; il resto di ADR-009 resta in vigore.

Contesto: ADR-009, deciso poche ore prima, assegnava a Google Drive il ruolo di archivio e a Proton quello di superficie di pubblicazione. Discutendo dove tenere la raccolta completa è emerso che stavamo trattando tre funzioni come se fossero una, ed è quella confusione ad avere prodotto quasi tutta la difficoltà di questi due giorni. La prima funzione è l'archivio, cioè dove sta la raccolta completa. La seconda è la pubblicazione, cioè cosa può aprire uno sconosciuto che clicca un link del CV. La terza è il backup, cioè una copia fuori sede.

Opzioni valutate. La proposta iniziale dell'utente era fare di `attachments/` la fonte di verità unica, cartella locale già ignorata da git per ADR-003 così da non mettere file pesanti su GitHub. Ha due difetti non rimediabili: una cartella locale non ha una URL, quindi non può servire la pubblicazione, perché nessuno al mondo può cliccarla; ed essendo ignorata da git nessuno ne conserva copia, quindi come fonte di verità unica un disco che muore porta via l'archivio intero, mentre oggi Drive svolge anche da copia fuori sede. Una seconda opzione teneva tre posti con tre ruoli espliciti, locale per lavorare, Proton per pubblicare e Drive solo come backup: coerente, ma mantiene una dipendenza da Google per un ruolo che Proton copre già.

Scelta: Proton Drive tiene la raccolta completa in cartelle private e genera link pubblici soltanto per il sottoinsieme che il CV e le pagine dei progetti citano, coprendo così archivio, pubblicazione e copia fuori sede con un solo servizio e nessun punto singolo di guasto. `attachments/` di questo repository resta la copia di lavoro locale, ignorata da git, comoda per LaTeX e per caricare su Proton. Google Drive esce dall'architettura.

Precisazione su "esce dall'architettura", perché l'espressione è ambigua e la lettura adottata è la più prudente. L'utente ha dichiarato esplicitamente, poche ore prima, di non volere cancellazioni da Google Drive, e ha poi scelto un assetto la cui descrizione diceva che Drive si ritira del tutto. Le due cose si conciliano in un solo modo: Drive smette di essere un ruolo dell'architettura, cioè nessun link vi punta e nessun processo ne dipende, ma nulla viene cancellato e resta come copia dormiente. Se l'intenzione era invece cancellare, va detto e questa ADR va emendata: non si deduce da un'opzione scelta ciò che una frase precedente aveva escluso.

Azione aperta che questa decisione comporta, e che ha un costo reale: la raccolta completa oggi su Drive va caricata nelle cartelle private di Proton, ed è più grande di `attachments/`, che pesa 8,4 MB su 29 file, perché include fra l'altro le cartelle di stampa 3D, argilla, lavoro creativo per casa e l'albero dei Bisogni Educativi Speciali. Il piano gratuito di Proton è 5 GB: prima di procedere conviene misurare quanto pesa davvero quella raccolta, perché è l'unico vincolo che potrebbe far cadere la scelta.

Conseguenza sul CV, che non cambia: ADR-009 resta valido nella parte che conta per il documento. Quando un link del CV punta a una raccolta e non a un documento, la domanda non è dove spostare la raccolta ma quale singolo file pubblicare, e se quel file non esiste il link deve puntare a una pagina descrittiva.

Emendamento del 2026-09-08, che restringe la scelta invece di ribaltarla. La misura che l'azione aperta chiedeva è stata eseguita il 2026-09-04 con l'SSD montato, e il suo esito nega la premessa nella forma in cui era scritta: la cartella sincronizzata con Google Drive pesa 6,2 GB su 6115 file e non entra nei 5 GB del piano gratuito, quindi Proton non può tenere la raccolta completa. La scelta regge invece nella forma stretta, ed è in questa che va letta da qui in avanti: Proton archivia e pubblica il perimetro del CV, che pesa 177 MB fra certificazioni, scienze dell'educazione e creatività, non l'intero disco. La frase "Google Drive esce dall'architettura" resta vera nel senso già precisato sopra, cioè che nessun link vi punta e nessun processo ne dipende, ed è stata raggiunta il 2026-09-07 quando `drive.google.com` è scesa a zero in tutto il perimetro; non è vera nel senso che Drive non contenga più nulla, perché nulla è stato cancellato e non deve esserlo. Il seguito operativo, cioè quali altre cartelle spostare e con quale vincolo sul watcher che le sorveglia, è la Fase 7 di `roadmap.md` e non un'altra decisione.

## ADR-011 - Materiale di studio in cartella aziendale: si anonimizza alla fonte, non si sposta

Data: 2026-09-08. Non amenda ADR-009 né ADR-010: risolve un caso che quelle due non coprivano.

Contesto: la Fase 7 vuole portare l'archivio di studio su Proton, `Ongoing studies` compresa, sia per avere un archivio solo invece di due da allineare sia perché quel materiale documenta competenze che fanno curriculum. La sua sottocartella `CYBERSECURITY, BC, governance` è però specchiata in bidirezionale con la OneDrive aziendale da `C:\Scripts\folder-sync-watcher` con risoluzione dei conflitti su `newest`, e conteneva riferimenti aziendali espliciti: nome dell'azienda, indirizzi email, indirizzi IP e nomi di persone. Portarla così com'era su un cloud personale avrebbe significato portarci informazione aziendale, che è la sola cosa che l'utente esclude.

Il punto di partenza, nella formulazione dell'utente, è che il problema si pone solo se c'è informazione aziendale: quel materiale è documentazione di studio della propria esperienza, utile anche in contesto aziendale ma non di proprietà dell'azienda, e il senso di averlo su Proton è avere sempre gli stessi file da leggere ovunque. La domanda diventa quindi come azzerare quel rischio, non se rinunciare allo spostamento.

Opzioni valutate. Rinunciare a spostare la cartella: scartata, perché è la parte più vicina alle Capability che il CV linka già, e lasciarla fuori svuotava entrambi gli obiettivi della fase. Tenere una copia personale anonimizzata accanto all'originale non anonimizzato: scartata su richiesta esplicita dell'utente, che non vuole doppie copie sbagliate, ed è una ragione solida perché due copie della stessa conoscenza con contenuto diverso sono una trappola per chi le legge sei mesi dopo. Spostare senza anonimizzare: mai in discussione, è il vincolo di partenza.

Scelta: si anonimizzano i documenti alla fonte, sostituendo gli originali nel sottoalbero specchiato con le versioni anonimizzate, e a quel punto la cartella si sposta su Proton come le altre. L'anonimizzazione non è quindi un'alternativa allo spostamento ma la sua precondizione: cade la premessa che rendeva quel materiale aziendale, e resta un archivio di studio unico, senza duplicati divergenti. Cosa si rimuove: nome dell'azienda, indirizzi email, indirizzi IP, nomi di persone aziendali o correlate all'azienda. Cosa non si rimuove: i nomi degli autori del materiale di studio, perché citare l'autore di una fonte è corretto e togliere quel nome peggiora il documento invece di proteggerlo.

Conseguenza dichiarata e accettata, che è la parte da non dimenticare: la cartella è specchiata con politica `newest`, quindi al riavvio del watcher le versioni anonimizzate sovrascriveranno anche le copie sulla OneDrive aziendale. Non è un effetto collaterale imprevisto ma il modo in cui questa scelta si propaga, e l'utente lo ha accettato dopo esserne stato avvisato. Ne segue l'unico presidio obbligatorio: gli originali si conservano in una cartella di sicurezza prima di essere sovrascritti, perché con il watcher fermo non esiste una seconda copia viva da cui recuperare.

Precedente che questa ADR stabilisce, ed è la ragione per cui è una decisione e non una nota operativa: quando un contenuto è conoscenza dell'utente ma vive in un contenitore aziendale, la domanda non è se rinunciarvi ma che cosa esattamente lo rende aziendale. Se quel che lo rende aziendale è rimovibile senza danneggiare il contenuto, si rimuove e poi il contenuto si tratta come proprio a tutti gli effetti, spostamento su cloud personale incluso; se non lo è, il contenuto resta dove sta e si racconta senza pubblicarlo. Il criterio è quindi permissivo per costruzione, non restrittivo, e va letto in quel senso: la restrizione riguarda l'informazione aziendale, non il contenitore in cui l'informazione si trovava.

Esecuzione, per il registro: i quattro file sono stati anonimizzati il 2026-09-08 e verificati a zero occorrenze su tutte le parti XML e non solo sul testo estratto; la sostituzione degli originali è stata interrotta da un crash e ripresa a mano lo stesso giorno, con gli originali conservati in `J:\_originali-prima-anonimizzazione\` e verificati per md5 contro i valori misurati prima dell'operazione. La cartella di lavoro `J:\_anonimizzati\` è stata rimossa a verifica compiuta, come chiesto dall'utente per non tenere doppie copie divergenti.

Emendamento del 2026-09-10: anche la copia di sicurezza `J:\_originali-prima-anonimizzazione\` è stata rimossa, su richiesta dell'utente e dopo la verifica che tutti e quattro i file hanno la controparte anonimizzata allo stesso percorso relativo dentro la cartella specchiata, con hash diverso dall'originale, il che prova che è la versione anonimizzata e non una ricopia. Il presidio che questa ADR imponeva ha quindi esaurito la sua funzione, e viene registrato che la sua rimozione è deliberata e non una svista. Resta vero che la OneDrive aziendale conserva ancora le versioni non anonimizzate finché il watcher è fermo, quindi la rimozione non è la perdita dell'ultima copia degli originali, ma diventerà tale al primo avvio del watcher, che le sovrascriverà con le anonimizzate secondo la politica `newest` già dichiarata qui sopra.

## ADR-012 - Fonte unica di verità: le cartelle duplicate escono da Google Drive

Data: 2026-09-10. Emenda ADR-009 nel punto che ADR-009 stessa aveva lasciato aperto.

Contesto: la ricognizione del 2026-09-10, nata da una domanda dell'utente e non da un controllo pianificato, ha stabilito che fra `J:\googleDrive_sync\Portfolio and ongoing studies` e Proton le cartelle duplicate erano sette su dieci, 2358 file per circa 1,70 GB, e non tre. Quattro di esse erano invisibili perché su Proton portano un nome tradotto: `Certificazioni, partecipazioni, corsi e attestati` sta là come `Certifications`, `Educational Sciences, Psychology, Pedagogy, Didactics and School Studies` come `Education studies`, `Creativity` come `Portfolio` e `Progetti (ricerca)` come `Research projects`. Le date di creazione dicono che nascono tutte il 2026-09-07 alle 15:23, cioè per caricamento di cartelle intere durante la riorganizzazione di Proton, mentre il memo di ADR-009 del 2026-09-04 prescriveva di caricare il solo file linkato dal CV.

Il punto che questa decisione scioglie era già previsto per iscritto. ADR-009 dice che se l'intenzione era invece cancellare va detto e quella ADR va emendata, perché non si deduce da un'opzione scelta ciò che una frase precedente aveva escluso. L'utente lo ha detto il 2026-09-10, ponendo come sola condizione la prova che nulla andasse perso.

Opzioni valutate. Lasciare tutto com'era, con Drive copia dormiente: scartata perché l'utente vuole una fonte unica di verità, e due copie della stessa cosa in due cloud sono esattamente la trappola che ADR-011 aveva già rifiutato per il materiale anonimizzato. Spostare le sette cartelle in una cartella di sosta sull'SSD fuori dal perimetro di sync, sul modello di `J:\_originali-prima-anonimizzazione\`: proposta come raccomandazione perché conserva una rete di sicurezza a costo zero, e scartata dall'utente, che ha chiesto la cancellazione una volta accertata la prova. Cancellare: scelta.

Scelta: le sette cartelle duplicate sono state rimosse da `J:\googleDrive_sync` il 2026-09-10, e Proton resta la fonte unica per il loro contenuto. Restano su `J:` le tre non duplicate, cioè `Miscellaneous, Utilities, Tools`, `Interesting books` e `Ongoing studies`, quest'ultima perché il suo spostamento dipende dal watcher.

Condizione che ha reso possibile la scelta, ed è la parte da non dimenticare: la prova per SHA256 file per file su tutte e sette le cartelle, ottenuta il 2026-09-09 per le tre del microstep 1 e riconfermata il 2026-09-10, e ottenuta il 2026-09-10 per le quattro scoperte quel giorno. Zero file mancanti, zero diversi, zero in più. Senza quella prova la scelta non sarebbe stata proposta, perché il confronto per nome e dimensione identifica ma non autorizza.

Conseguenze accettate, dichiarate prima di procedere. La copia resta una sola, nel cloud di Proton, perché il lato Proton è tenuto solo online e su questa macchina non esiste copia locale: si guadagna una fonte unica e si perde la ridondanza, ed è una scelta di ridondanza e non di ordine. La cancellazione si propaga a Google Drive al primo avvio del suo client, che al 2026-09-10 è fermo, quindi fino a quel momento il cloud di Google conserva ancora i file e la finestra di ripensamento resta aperta. E ADR-009 va letta d'ora in avanti così: Drive non è più nemmeno una copia dormiente per il contenuto duplicato, mentre resta intatto tutto ciò che su Proton non c'è.

Precedente che questa ADR stabilisce: una prescrizione scritta in una scheda non è una verifica. Il memo di ADR-009 diceva di caricare il solo file linkato, l'esecuzione ha caricato cartelle intere tre giorni dopo averlo scritto, la documentazione ha continuato a descrivere l'intenzione, e a scoprire lo scarto è stata una domanda dell'utente. Quando una scheda afferma che un sistema esterno si trova in un certo stato, quello stato va misurato periodicamente, perché la scheda registra ciò che si è deciso e non ciò che è successo.

## ADR-013 - La lista di che cosa resta da fare si misura, non si scrive

Data: 2026-09-22. Non emenda alcuna ADR precedente: aggiunge un terzo artefatto generato accanto a quelli di ADR-008 e del grafo di architettura.

Contesto: la domanda dell'utente era avere una roadmap pulita e puntuale di che cosa fare in ogni punto del progetto e su ogni link. La risposta non esisteva in un posto solo. `roadmap.md` porta la cronaca narrativa delle sette fasi, `index.md` il punto di ripresa, la mappa dello stato una tabella parziale, `decisions.md` il perché: quattro documenti scritti a mano, quindi quattro documenti che invecchiano insieme. Nel raccoglierli è emersa la prova che il problema non era teorico: il difetto della virgoletta dritta di "Hold Me Tight" era elencato fra i difetti noti aperti in due file da luglio, mentre il testo che lo conteneva era uscito da `main.tex` il 2026-07-15 e nelle occorrenze migrate in `projects` le virgolette sono simmetriche. Nessuno aveva scritto una cosa falsa: la lista non aveva alcun modo di accorgersi che il mondo fosse cambiato sotto di essa.

Opzioni valutate. Scrivere la lista a mano in una scheda nuova: scartata, perché sarebbe stata falsa entro la settimana per la stessa ragione delle altre quattro, e avrebbe aggiunto una quinta fonte di verità invece di toglierne quattro. Riscrivere la mappa dello stato di `roadmap.md` rendendola esaustiva: scartata perché cambia la dimensione del problema e non la sua natura, dato che resterebbe scritta a mano. Generarla da git e dai controlli senza alcun file dati: scartata perché nessuna misura può dedurre che una traduzione manca o che una decisione è sospesa, e una lista che contenesse i soli difetti meccanici sarebbe la parte meno importante spacciata per il tutto.

Scelta: separare il giudizio dalla misura, che è lo stesso principio di ADR-008 applicato a un oggetto diverso. Il giudizio umano, cioè quale lavoro resta, dove vive, perché e a che costo, sta in `tools/roadmap-items.yml`, versionato e modificato solo a mano. Lo stato, cioè il commit di riferimento, la distanza delle schede da HEAD, l'esito dei controlli documentali e la raggiungibilità dei link, non sta in alcun file e viene misurato da `tools/roadmap.py` a ogni invocazione. L'uscita vive in `build/`, ignorata da git, perché è un derivato come i PDF e come i log.

Due scelte di progetto dentro la scelta, entrambe deliberate. L'ordinamento è per costo crescente e non per importanza, su quattro livelli che vanno dai minuti al lavoro che non si chiude dentro questo repository: una lista ordinata per gravità si legge e non si usa, perché la prima voce richiede una settimana. E una voce può dichiarare una sonda, cioè come la macchina stabilisce da sola se il difetto c'è ancora, per presenza o assenza di una stringa in un file oppure per esito di un controllo: le voci che la misura smentisce finiscono in una sezione a parte e non spariscono, perché toglierle dal file dati è una decisione e resta di chi verifica.

Limite dichiarato, strutturale e non risolvibile con più codice: una sonda copre il solo lavoro che ha una traccia testuale, e la maggior parte del lavoro non ce l'ha. La revisione madrelingua dello spagnolo, una pagina da riscrivere, una decisione sospesa non lasciano una stringa che sparisce. Le sonde si mettono dove il difetto è meccanico, che è esattamente dove una lista tenuta a mano resta sbagliata più a lungo, perché un difetto meccanico è anche quello che nessuno rilegge.

Conseguenza per chi scrive nelle schede: quando una voce si chiude davvero, le cose da fare restano due e nessuna è automatica, cioè toglierla dal file dati e aggiornare la scheda che la citava. Lo strumento non scrive in alcun file tracciato, per la regola di team che vieta all'agente di toccare memoria e contesto senza richiesta esplicita.

Lo strumento è stato promosso lo stesso giorno a pacchetto del template come `templates/roadmap/`, e la generalizzazione ha richiesto di rendere dichiarativi anche i controlli e il comando di verifica dei link, che nella prima versione erano chiamati per nome. Nel farlo è emerso un difetto che vale registrare perché si ripresenterà: uno script di shell invocato da Python su Windows non eredita la shell della sessione ma quella che il sistema risolve per prima, che è la bash di WSL e non quella di Git, con percorsi e interprete diversi. La verifica dei link tornava zero su tutto invece di fallire, che è il modo peggiore di sbagliare. Da qui la forma per piattaforma nel file dati.

## ADR-014 - Memoria aggiornata a ogni giro, nessun server MCP, sistema di progetto importato per intero

Data: 2026-09-24. Emenda il vincolo di `CLAUDE.md` per cui Claude non scriveva autonomamente nei file di memoria e di contesto.

Contesto: la regola `chat-non-e-memoria.md` chiede che ciò che nasce in sessione vada su disco nello stesso giro, ma consente all'agente di scrivere memoria e schede solo su richiesta, salvo che la richiesta sia già stata data in forma generale. In questa sessione la richiesta di registrare il lavoro è arrivata dopo tre giri di lavoro rimasti solo nei commit, e l'utente ha segnalato di aver perso il filo delle domande a cui non aveva risposto.

Scelta, dell'utente. Primo: da qui in avanti l'agente aggiorna `memory/` e `context/` a ogni giro di lavoro sostanziale senza chiedere ogni volta, ed è questa la richiesta in forma generale prevista dalla regola; commit e push restano manuali. Secondo: nessun server MCP per questo progetto per ora, perché il codice è un `main.tex` e una ventina di script noti e un server di mappatura costerebbe token a ogni turno senza servire; resta aggiungibile con `code-context-provider-mcp` da `templates/mcp.windows.json`. Terzo: il progetto adotta il sistema del template per intero, cioè `PROJECT-SYSTEM.md`, `templates/` e le skill del motore, e non solo le regole come fino al 2026-09-22.

Conseguenza: ogni domanda rivolta all'utente e rimasta senza risposta va ripresa esplicitamente nel messaggio successivo, invece di restare sepolta in un messaggio precedente.

## ADR-015 - Modello di separazione fra test e produzione

- Data: 2026-09-24
- Stato: accettata
- Contesto: fatti dichiarati al gate `/separazione-ambienti`. La produzione sono i tre PDF versionati su `origin/main`, pubblici su GitHub e linkati da `projects`, `skills-repo` e dal blog; `scripts/build.ps1` li scrive direttamente in radice. Una persona, una macchina, nessun servizio in esecuzione, nessuna base dati, nessun fornitore di identità; il contenuto sono dati personali pubblici per scelta. Rilasci manuali e rari, nessuna pipeline, nessun file di composizione, proxy o variabili d'ambiente. Una sola branch e un solo albero di lavoro.
- Decisione: R0, P1 senza richieste di modifica, D non applicabile, L1, tutti in esercizio; nessun ambiente previsto.
- Alternative considerate: lo staging dei PDF, con la build che scrive solo in `build/` e un flag di pubblicazione che copia in radice, scartato dall'utente perché costa un gesto in più a ogni pubblicazione per presidiare un solo caso (sezione R0 di `GUIDA.md`, "Quando passare ad altro"); P1 con richieste di modifica, non necessario con una persona e senza pipeline (sezione P1); L2, rinviato a quando serviranno due varianti del CV insieme (sezione L2).
- Conseguenze: la rete di sicurezza è la storia git. Il solo rischio non escluso è il commit di PDF compilati da un sorgente non finito, presidiato dalla build trilingue unica, dal push manuale e dai controlli di `CLAUDE.md`, nessuno dei quali lo impedisce; è accettato. I rischi trasversali legati a servizi in esecuzione non si applicano.
- Fonti: [C8] [F13] [F09], dal registro `docs/separazione-ambienti/FONTI.md`.

## ADR-016 - Allineamento al template per identità di contenuto, non per lettura

- Data: 2026-09-28
- Stato: accettata
- Contesto: il template era avanti di dodici commit, con le quattro norme lunghe spostate da `rules/` a skill su richiesta e il carico degli instruction file di questo progetto a 156.656 caratteri contro la soglia di 100.000. L'utente ha chiesto una strategia deterministica da riusare su tutti i progetti sotto `X:\` ed `E:\` senza spendere token nel confronto.
- Decisione: l'allineamento dei file di sistema si fa con `allinea-dal-template.py`, scritto in `E:\template-claude-developing\.claude\templates\tools\` e copiato qui. Per ogni file del perimetro (`PROJECT-SYSTEM.md`, `rules/`, le undici skill di sistema, `templates/`, gli strumenti di codice sotto `tools/`, le guide sotto `docs/<pacchetto>/`) confronta l'hash di blob git a fini riga normalizzate con tutti i blob che quel percorso ha avuto nella storia del template, rinomine comprese: un riscontro significa copia intatta e si aggiorna, nessun riscontro significa copia modificata qui e si fonde a tre vie con `git merge-file` sulla versione storica più vicina. Legge soltanto la storia committata del template, quindi una modifica non committata al template non si propaga. Non tocca mai `memory/`, `context/`, `CLAUDE.md` né i file di dati istanziati sotto `tools/`.
- Esito su questo progetto: 49 copie vecchie aggiornate, 14 file nuovi, 5 fusioni pulite (fra cui `onboard`, che conserva la personalizzazione sul CV), 4 norme spostate e rimosse da `rules/`, 0 conflitti; carico sceso a 88.719 caratteri.
- Alternative considerate: il confronto a mano file per file, come il 2026-09-24, che costa token proporzionali al numero di file e non distingue una copia vecchia da una estesa; la sovrascrittura in blocco, che avrebbe perso la personalizzazione di `onboard`.
- Conseguenze: per ogni progetto resta a mano la sola parte che descrive il progetto, cioè le righe di innesco nel `CLAUDE.md` e la memoria. Lo slug dell'account non si preserva nel wipe: l'insieme vuoto di `keepPrefixes` è voluto (il commento dello script lo motiva), e il `CLAUDE.md` globale che dice il contrario è da correggere.

## ADR-017 - Eccezione di progetto alla guardia di pubblicazione per i tre PDF del CV

- Data: 2026-12-02
- Stato: accettata
- Contesto: al gate del 2026-12-02 è stato adottato `guardia-pubblicazione`. Lo strumento segnala ogni artefatto documentale tracciato fuori dal privato e per scelta non accetta eccezioni, quindi sui tre PDF versionati per ADR-004 e ADR-006 dà sempre tre riscontri: agganciato a `chiudi` avrebbe fermato ogni commit.
- Decisione, del proprietario: un'eccezione che vale solo per questo progetto e che nessun allineamento dal template sovrascrive. Lo strumento del pacchetto resta identico all'originale; il progetto aggiunge `tools/guardia-cv.py`, che il template non conosce, e la chiave `ammessi` di `.guardia-pubblicazione.json`, che elenca i tre PDF per percorso esatto. L'involucro toglie dai riscontri soltanto quei tre percorsi e fallisce se uno di essi non è più tracciato; `chiudi` lo esegue da `tools/controlli-progetto.txt`, insieme all'autotest dello strumento.
- Prova: con i tre ammessi esce 0; con un ammesso sostituito da un percorso inesistente esce 1 e riporta sia il PDF tornato fra i riscontri sia l'eccezione invecchiata.
- Alternative considerate: modificare lo strumento nel progetto, scartata perché l'allineamento lo riporterebbe all'originale o aprirebbe un conflitto; lasciarlo fuori da `chiudi`, scartata perché un controllo non agganciato non protegge niente.
- Conseguenze: se il template introdurrà una chiave equivalente nello strumento, l'involucro si potrà togliere; la lezione per il template è registrata in `.claude/memory/lezioni-template.md`.

## ADR-018 - Decisioni del proprietario sulla roadmap del 2026-12-03

- Data: 2026-12-03
- Stato: accettata
- Contesto: il proprietario ha risposto voce per voce al recap delle pendenze di fine giornata del 2026-12-02.
- Decisione, del proprietario: la versione spagnola del CV si pubblica e si rivede in seguito (ex voce 13); i frammenti Coaching e Consultant escono dalla roadmap (ex voce 16); il CV linka soltanto i topic del blog che hanno articoli, attraverso le dichiarazioni `\blogconpost` in `main.tex` e il controllo di apertura `tools/check-blog-topics.py` (ex voce 24); l'allegato pubblico con un dato personale nel nome resta com'è, rischio accettato, dettaglio nel rapporto privato di sicurezza (ex voce 28). Sulle voci in altri repository: si procede sulla pipeline di lettore-doc con modelli locali e senza tracce sulla macchina in rete, prendendo da un progetto aziendale solo l'impianto e mai il brand; si aggiunge lo spagnolo al blog; si traducono le pagine di skills; si fa la passata contro i segni di scrittura generata in skills e projects; il blog riceve una revisione completa; folder-sync-watcher si dismette.
- Prova: `check-blog-topics.py` esce 0 con il solo topic `songwriting` dichiarato ed esce 1 su una dichiarazione senza articoli e su un topic con articoli non dichiarato; le tre lingue compilano su una pagina con zero overfull.
- Alternative considerate: togliere dal CV gli interessi senza articoli, scartata perché gli interessi restano veri anche senza un articolo che li racconti; tenere i link e scrivere gli articoli mancanti prima, scartata dal proprietario.
- Conseguenze: un articolo nuovo nel blog compare all'apertura della sessione successiva di my-cv come deriva da correggere con una riga in `main.tex`; se il blog toglie l'articolo di `songwriting`, nessun interesse resta linkato.

## ADR-019 - Decisioni del proprietario del 2026-12-03, terzo giro

- Data: 2026-12-03
- Stato: accettata
- Contesto: risposte del proprietario alle domande aperte dopo ADR-018, compreso il registro delle decisioni della passata sulle pagine di projects del 2026-09-24 (A1-A8, C12-C28).
- Decisione, del proprietario: lettore-doc usa il servizio Ollama di rete per la generazione e gli embedding, e da progetto-lavoro-9 prende soltanto l'impianto (separazione fra codice e dati, tassonomia, dipendenze minime), mai contenuti o marchio; il CV a una colonna per la selezione automatica procede in parallelo; le certificazioni restano tutte nella pagina dei corsi e il CV non toglie nulla che non serva a stare su una pagina; il CV continua a linkare il blog, e la pulizia del blog lascia Pathosfera e songwriting; si adottano un file di pendenze in arrivo fra repository e un controllo di apertura sulla crescita dei progetti; cartella-lavoro-1 si allinea al template senza interrompere la sessione aperta. Privacy dei repository pubblici: A1, A2, A7, A8 chiuse; discoteca-api diventa esercizio di studio nell'archivio privato e il repository GitHub si elimina; paypal-transaction-data diventa un modulo di fiscal-toolkit e il repository si elimina; home-lab-cybersec-networking e spanish-learning si sanano nella storia, con controlli che impediscano il ripetersi. Pagine dei progetti: app-cross-training ottiene un repository privato anonimizzato e il gate dei pacchetti per lo sviluppo Android; pok-competitive-teambuilder confluisce come sottofilone in retrogame-mod-pok-dev, dopo la chiusura del filone in corso là; fanno fede le date e i fatti confermati per C15, C17, C21, C23-C28. Regola generale: un progetto privato senza repository ottiene un repository privato sull'account personale, reso pubblico solo dopo l'anonimizzazione; le pagine dei progetti aziendali sono anonime e mostrano il valore del lavoro e chi lo fa, mai l'organizzazione, i suoi dati o la sua ricerca e sviluppo.
- Conseguenze: voci 29-37 di tools/roadmap-items.yml; voci 12 e 25 aggiornate. Il dettaglio delle risposte puntuali sta nel file di ripresa privato.
- Prova: le risposte sono state date in sessione il 2026-12-03; la verifica di A1-A8 (visibilità e file tracciati) è stata fatta in sola lettura lo stesso giorno.

## ADR-020 - Variante ATS a colonna singola, dallo stesso sorgente

- Data: 2026-12-03
- Stato: accettata
- Contesto: il proprietario ha chiesto il 2026-12-03 di portare avanti in parallelo la voce 17, il CV leggibile dai sistemi di selezione automatica. Il CV a due colonne di paracol, estratto con un'analisi per layout come fanno gli strumenti che leggono la pagina riga per riga, affianca le due colonne in 43 righe della versione italiana (pdftotext -layout, righe con almeno sei spazi fra due testi).
- Decisione: nessun secondo sorgente. main.tex accetta \CVats, passato dagli script di build accanto a \CVlanguage; a 1 rende neutri l'ambiente paracol e \switchcolumn, e il contenuto scorre in una colonna sola. build.ps1 e build.sh producono per ogni lingua le due varianti, e le tre ATS (cv-sopranzi-alessio-{en,it,es}-ats.pdf) si versionano in radice come le altre (ADR-004, ADR-006), ammesse per nome nella guardia. La guardia del progetto considera candidato, e non eccezione invecchiata, un ammesso non tracciato ma presente su disco.
- Conseguenze: la variante ATS occupa due pagine invece di una; la variante a due colonne resta quella da inviare a una persona, la ATS quella da caricare nei portali. Ogni modifica a main.tex vale per entrambe, e la build le aggiorna sempre insieme.
- Prova: con la stessa misura la variante ATS italiana ha 10 righe con spazi larghi, cioè le date allineate a destra, contro 43; build.ps1 completo, sei PDF prodotti, una pagina per le varianti a due colonne e due per le ATS; bash -n su build.sh pulito; guardia-cv senza riscontri.

## ADR-021 - Voce 38: sanatura della storia dei repository personali, con strumento nel template

- Data: 2026-12-04
- Stato: accettata
- Contesto: la misura del 2026-12-04, sulle cartelle di primo livello di E: con remoto personale, trova nella storia di 25 repository righe arrivate dal template prima delle sue correzioni, mentre i file correnti ne sono puliti. Tre famiglie: il nome di un repository aziendale nel registro delle lezioni recepite (24 repository), il dominio aziendale in un esempio di configurazione (24), e la vecchia regola sull'identità git con la casella di lavoro, l'organizzazione GitHub e la corrispondenza fra account e caselle (16). Il contenuto proprio dei progetti, come il datore di lavoro nel CV, non ne fa parte. Il dettaglio per repository sta nel livello privato.
- Decisione: il proprietario sceglie le tre famiglie insieme, e che lo strumento nasca nel template, così che chiuda le lezioni L-010 e L-011 per ogni progetto. Lo strumento fa una copia mirror prima di toccare niente, riscrive con sostituzioni ancorate alla riga esatta e non al solo dominio, che in alcuni progetti compare a ragione, verifica zero residui, numero di commit invariato e albero di HEAD invariato salvo le righe sostituite, rimappa le ancore delle schede con la commit-map di git-filter-repo e consegna uno script di pubblicazione che il proprietario lancia. Le copie mirror stanno in una cartella della postazione fuori da E: e fuori da ogni cartella sincronizzata; un'attività pianificata le rimuove al primo avvio dopo il trentesimo giorno, e solo se la pubblicazione risulta verificata su GitHub.
- Conseguenze: la sanatura riscrive commit pubblici, quindi chi ha un clone deve riclonare; un repository con lavoro aperto di un'altra sessione si salta finché quel lavoro non è committato. Le ancore `last-verified-commit` e i commit di riferimento citati nella memoria cambiano hash: lo strumento li rimappa, e quelli citati nella prosa restano storici. Il proprietario ha confermato il 2026-12-04 che l'etichetta «Tesi:» della variante ATS resta così, perché basta che il link funzioni.

## ADR-022 - Sanatura completa dei riferimenti al contesto lavorativo, una sola riscrittura per repository

- Data: 2026-12-04
- Stato: accettata
- Contesto: la sanatura della voce 38 ha cercato soltanto tre famiglie di righe arrivate dal template, invece dell'intero insieme di riferimenti al contesto lavorativo, e ha usato testi sostitutivi che lo richiamano. my-cv è stato pubblicato con residui già presenti nei file tracciati. Un controllo a elenchi dichiara pulito ciò per cui nessuno ha scritto un pattern.
- Decisione: i progetti personali non contengono niente del contesto lavorativo, né nei file correnti né nella storia, né nei messaggi né nei metadati dei commit. Si procede in quest'ordine: elenco chiuso delle categorie nel livello privato, completato dal proprietario; inventario in sola lettura dell'intera storia di ogni repository personale più una lettura per categorie dei file correnti; sostituzioni neutre decise insieme; una sola riscrittura per repository con tutte le famiglie, accettata solo a zero occorrenze sull'intera storia; infine l'elenco completo entra nel controllo di anonimizzazione che `chiudi` esegue a ogni commit. Nessuna pubblicazione finché l'inventario non è completo e rivisto. Unica eccezione: il contenuto del CV in my-cv, cioè il sorgente e i PDF, che resta com'è perché descrive la carriera del proprietario.
- Precisazione dell'eccezione (2026-12-04): ciò che il CV e le pagine pubbliche collegate devono conservare è la sostanza professionale, cioè lo stack, la ratio di sviluppo, le tecnologie e i servizi usati, la comprensione concettuale, la gestione del tempo e la sicurezza, perché nominare tecnologie e servizi dimostra seniority e non è materia riservata. Si toglie solo ciò che identifica il datore di lavoro, i clienti, i fornitori, le persone, la rete e i percorsi della postazione. Le pagine projects e skills si sanano come gli altri repository, conservando quella sostanza e anonimizzando l'identità. La catalogazione dei progetti di X: ed E: e della tassonomia delle skill si rifà a ogni ripresa, così da cogliere progetti nuovi e aggiornamenti, e per lo scopo CV ciò che viene dal contesto lavorativo si anonimizza.
- Decisione del proprietario sul CV (2026-12-04): resta il link al sito del datore di lavoro, che il proprietario ha sviluppato ed è uno dei progetti in evoluzione da valorizzare come prodotto in uso; esce dall'intestazione il link all'account GitHub di lavoro. L'inventario dei link del CV, generato dal sorgente, segue il CV.
- Decisioni del proprietario sull'inventario (2026-12-04): i nomi di prodotti e piattaforme che il proprietario ha amministrato restano, come tecnologie che dimostrano esperienza; vanno via i rapporti dell'azienda con i fornitori, i fornitori locali, le persone, le date degli interventi, i nomi host e le credenziali. Il portale dell'azienda sviluppato dal proprietario resta nominato nelle pagine di projects, come il sito, ed esce dai file di sistema arrivati dal template. Nel repository del matrimonio i colleghi fra gli invitati e la cerchia con il nome dell'azienda si anonimizzano. Le sottoreti dell'ufficio comparse in repository personali si spostano su un blocco segnaposto.
- Decisioni del proprietario dopo la prova a vuoto (2026-12-07): i segnaposto proposti si adottano così come sono, cioè etichette neutre per organizzazione, account e dominio, numerazioni per persone, referenti dei fornitori, fornitori, cliente, luoghi e cartelle di lavoro, sottoreti d'ufficio su un blocco privato diverso e lettera di unità neutra; il percorso generico della cartella dei profili di stile resta, perché non identifica niente; il generatore del grafo di architettura si anonimizza prima della riscrittura, e dal 2026-12-07 legge la radice dei progetti di lavoro da un file privato o da una variabile d'ambiente e nell'uscita scrive solo un'etichetta neutra.
- Decisioni del proprietario sui design system (2026-12-07): il brand dell'organizzazione non si cambia, semplicemente non deve stare in nessun repository pubblico, né nei file correnti né nella storia; il template deve far convivere più design system, assegnabili a progetti diversi, senza portarne i valori. Il design privato del proprietario può restare pubblico dove è già, cioè CV e CSS dei siti, e non richiede riscritture; i suoi file di stile escono dal pacchetto del template e vanno nel layer privato del template, e windows-status, quando prepara una macchina nuova, sa dove andarli a prendere. diy-2way-monitors-home, che applicava il brand dell'organizzazione a un progetto personale, passa al design privato del proprietario.
- Conseguenze: my-cv e un secondo repository, già pubblicati con la voce 38, si riscrivono una seconda volta; gli altri una volta sola. Sostituisce, per la parte della rimozione delle copie, la frase di ADR-021 sull'attività pianificata: le copie si tolgono a mano con un promemoria (voce 40).

## ADR-023 - La tassonomia delle competenze si genera dalla mappa progetti-competenze

- Data: 2026-12-10
- Stato: accettata
- Contesto: il sito delle competenze, alesop95.github.io/skills, nasce dalla pipeline di lettore-doc che estrae testo dai documenti. Il proprietario lo giudica il 2026-12-10 del tutto inadeguato: elenchi generici, prove che rimandano a nomi di file estratti con segnaposto, nessun collegamento alle pagine dei progetti, nessun aggiornamento quando i progetti crescono.
- Decisione: ogni progetto del sito projects dichiara le competenze che dimostra, nei dati di projects; le pagine del sito delle competenze si generano da quella mappa e restano allo stesso indirizzo, così nessun link del CV si rompe. Il testo di ogni competenza lo scrive l'agente a partire dai progetti che la dimostrano, con network-design in primo piano per le reti, e il proprietario lo approva prima del commit; nessun testo estratto automaticamente dai documenti. Un controllo all'apertura di sessione segnala i progetti senza competenze e le pagine non rigenerate, come già fa il controllo di crescita per il censimento.
- Conseguenze: lettore-doc smette di alimentare le pagine pubbliche delle competenze; il repository skills cambia generatore e struttura delle pagine (voce 45). I progetti aziendali entrano solo con l etichetta anonima della loro pagina.
- Precisazione del 2026-12-10, dal proprietario: le fonti delle competenze sono due. La documentazione dei progetti, che dal momento in cui il sistema di progetto è stato adottato registra in ogni repository ratio, stack, scelte e cronologia, ed è la conoscenza dell agente di quel progetto; e le fonti documentali precedenti di lettore-doc, che vanno finite per completezza perché fanno parte della carriera. Il testo resta scritto dall agente e approvato dal proprietario; dai documenti si ricava l esperienza, non si copia testo estratto.

## ADR-024 - Il motore di calcolo fiscale vive in fiscal-toolkit; le fonti delle analisi private si controllano all'apertura

- Data: 2026-12-18
- Stato: accettata
- Contesto: per un'analisi privata del livello `_notes/` è stato costruito un foglio di calcolo che replica il motore di fiscal-toolkit e lo estende. Il proprietario vuole un motore più completo dei calcolatori della community e vuole che all'apertura si controllino non solo i progetti collegati ma anche le fonti e la normativa.
- Decisione: ogni estensione del motore di calcolo si sviluppa in fiscal-toolkit, con prove; my-cv la usa richiamandola e non la duplica. La richiesta è registrata come consegna nel registro di fiscal-toolkit. All'apertura della sessione `tools/fonti-registro.py` legge un registro privato delle fonti (`_notes/fonti-registro.json`), segnala quelle da leggere o da riverificare, la freschezza dell'indice normativo di legal-consultant e gli atti entrati nell'indice dopo l'ultimo controllo che contengono le frasi sorvegliate.
- Conseguenze: il foglio del livello privato resta un prototipo finché il motore non copre le stesse voci; lo strumento è generico ed esce in silenzio dove il registro non c'è, quindi un clone pubblico non vede niente; il registro si aggiorna a mano e l'ultimo controllo si segna con `--segna` dopo aver letto gli atti nuovi.

## ADR-025 - Micro-passi durante le sequenze operative

- Data: 2026-12-29
- Stato: accettata dal proprietario al gate dei pacchetti
- Contesto: quando il proprietario esegue comandi mentre l'agente guida, più passi consegnati insieme si eseguono anche quando l'esito del primo dovrebbe cambiare i successivi.
- Decisione: durante una sequenza operativa si consegna un micro-passo per volta con l'output atteso; ogni passo porta quanto basta a deciderlo, e se è una scelta porta le alternative con il rischio di ciascuna e una raccomandazione; il dettaglio va nei documenti versionati nello stesso giro.
- Conseguenze: fuori dalle sequenze operative vale `interaction-style.md`. Nessun file da installare.

## ADR-026 - Le tecnologie per nome nel CV, con una sezione dedicata nella sola variante ATS

- Data: 2026-12-29
- Stato: accettata dal proprietario, che ha chiesto di procedere in autonomia; i testi sono proposti dall'agente e li rilegge lui prima del commit
- Contesto: il CV descriveva le aree di lavoro senza nominare gli strumenti. Python, PowerShell, Proxmox, Microsoft 365, Docker e GDPR non comparivano in nessuna delle sei versioni, mentre i sistemi di selezione le cercano per nome. La versione a due colonne è su una pagina piena; la variante ATS aveva mezza pagina libera.
- Decisione: nella versione a due colonne i nomi sostituiscono parole generiche, a parità di righe. Nella variante ATS entra la sezione «Competenze tecniche», otto voci, dietro `\CVats`. Entra soltanto ciò che ha una prova nelle pagine pubbliche di `projects` o nella mappa delle competenze: Veeam Agent, TrueNAS e ZFS sono dichiarati come progetti personali, la NIS2 come studio e mappatura sui controlli ISO/IEC 27001. Restano fuori Intune, ITIL, AWS, Azure, valutazione del rischio e certificazioni, che non hanno una prova.
- Conseguenze: una tecnologia nuova si aggiunge prima alla pagina del progetto e poi al CV. La sezione «Skills» delle competenze trasversali resta com'era. Le due varianti non hanno più lo stesso contenuto: una modifica alle tecnologie si guarda in entrambe.
