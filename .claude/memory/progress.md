# Work-log (append-only, ordine cronologico inverso)

> Aggiungere voci in testa. Non modificare voci esistenti.

---

## 2026-12-30 (consegna) - Link ai corsi riparato, dati del PDF, materiale per l'altra macchina

Provati per la prima volta i link estratti dai sei PDF e non dal sorgente: 150 indirizzi diversi, di cui 145 web funzionanti, posta e telefono, e tre rotti. Era sempre lo stesso, il link ai corsi nelle tre lingue: il titolo di sezione lo metteva in maiuscolo e la pagina rispondeva 404. Corretto con `\NoCaseChange`; i tre indirizzi ora rispondono. I PDF non avevano né titolo né autore: ora li hanno. Ricompilati tutti e sei, una pagina a due colonne e due nella variante ATS, nessun testo fuori margine, versione italiana riguardata a video.

La copia di consultazione del materiale privato ha una guida per uso e una parte per ripartire sull'altra postazione, con le sole note cambiate dopo l'ultimo backup.

Schede: altacv-reference.md e dev-testing.md aggiornate. STACK.md: verificata, nessun cambio. architecture.md: verificata, nessun cambio. current-work.md: verificata, nessun cambio. deployment.md: verificata, nessun cambio. external-dependencies.md: verificata, nessun cambio. roadmap.md: verificata, nessun cambio.

**Template:** L-038

## 2026-12-30 (chiusura) - Pubblicazione verificata, allarmi ridimensionati, ripresa pulita

Dieci repository allineati a GitHub e tre siti pubblicati: 307 pagine richieste una per una, tutte rispondono. Il repository `lettore-doc` è ora privato per scelta del proprietario: la sua pagina in `projects` non porta più il link, e la pagina del blog non dice più che il lavoro del 29 è da pubblicare. Sito ricostruito con `--strict` senza errori.

Tre avvisi di sicurezza dati al proprietario erano più forti dei fatti e sono corretti: uno riguardava un incidente già chiuso ad agosto, uno un segreto mai pubblicato, uno un prototipo che secondo la documentazione della sua immagine non arriva nemmeno a collegarsi. L'errore comune è aver riportato l'allarme trovato in una scheda senza cercare se la memoria di quel progetto lo desse per chiuso.

Il file di ripresa è riscritto sul modello del template; la storia precedente resta in una nota privata, e le domande aperte sui progetti sono raccolte in un file solo.

Schede: external-links.md ed external-dependencies.md: verificate con l'inventario dei link.

**Template:** nessuna

## 2026-12-30 (mattina) - Pagine dei progetti tutte riscritte, competenze riallineate

Nel repository `projects` sono riscritte dalle fonti le pagine rimaste: ventidue aziendali, ventuno personali e tre accademiche, in tre lingue. Con le tredici del 29 sono tutte le pagine di progetto. Le aziendali poggiano soltanto su fatti già pubblici, perché i sorgenti non sono raggiungibili da questa postazione (voce 47 della roadmap): dove mancava una prova la frase è stata tolta. Rilettura del testo italiano pagina per pagina; inglese e spagnolo hanno passato i controlli automatici e non una rilettura intera.

Correzioni di sostanza: dichiarati prototipi mai entrati in funzione due progetti che le pagine davano per completi; una rete descritta come esistente è ora un progetto; tolta una deduzione sul benchmark non sostenuta dalla misura; corretta la raccomandazione su un protocollo che il produttore ha annunciato di ritirare, verificata sulla sua documentazione. Il titolo «Head of IT» è uguale nel CV, nelle pagine aziendali e nelle competenze. In `data/competenze.json` e `data/personal_meta.json` corrette le voci che dicevano più delle pagine; pagine delle competenze rigenerate, con le introduzioni corrette alla fonte (`contenuti/competenze` di `skills`).

Misure: 192 diagrammi in 168 pagine disegnati nel browser senza errori, undici troppo larghi per la colonna e ridisposti, scala minima ora 0,64; due riguardati a video. Build `--strict` verde per i due siti. Nessun indirizzo privato e nessun trattino lungo nelle pagine pubblicate; quattro segnalazioni di stile rilette.

Schede: STACK.md: verificata, nessun cambio. architecture.md: verificata, nessun cambio. current-work.md: verificata, nessun cambio. deployment.md: verificata, nessun cambio. external-links.md ed external-dependencies.md: rigenerate.

**Template:** nessuna

## 2026-12-30 - CV riletto nelle tre lingue, testo estratto corretto

Rilettura del testo estratto dai sei PDF. Tre correzioni in `main.tex`, tutte nel testo che un lettore automatico riceve e nessuna visibile nella versione a due colonne: il telefono usciva come «phone: tel:+39» spezzato su due righe e ora è una voce leggibile; le etichette nascoste di data e luogo sono nella lingua del CV; nella variante ATS il campo del luogo portava il nome dell'azienda e ora porta il comune, con la macro `\cvluogo`. PDF ricompilati: una pagina a due colonne, due pagine ATS, nessun overfull. Il conteggio «40 repository, 110 pacchetti» resta, per difetto: 13 repository di lavoro e 27 personali contati il 14 dicembre, 113 voci nel catalogo al 29.

Schede: STACK.md: verificata, nessun cambio. altacv-reference.md: aggiornata.

**Template:** nessuna

## 2026-12-29 (sera) - Link del CV per lingua, pagine dei progetti riscritte dalle fonti

In `main.tex` due macro, `\progetto` e `\competenza`, scelgono l'indirizzo nella lingua del CV. Correggono un errore: i CV inglese e spagnolo aprivano le pagine dei progetti in italiano, quello italiano apriva le competenze in inglese. Ora ogni progetto nominato ha il proprio link; 123 indirizzi dei due siti provati, tutti raggiungibili. Sei PDF ricompilati: una pagina a due colonne, due pagine ATS. `tools/extract-cv-links.py` riconosce le due macro e le due schede dei link sono rigenerate.

Nel repository `projects` tredici pagine personali su trentaquattro sono riscritte nelle tre lingue dai documenti e dal codice di ciascun progetto, con architettura, scelte scartate, misure e limiti; diagrammi mermaid attivati in `mkdocs.yml`, build `--strict` verde. La resa a video dei diagrammi non è stata guardata. Restano da riscrivere le altre pagine personali e le ventidue aziendali.

Schede rispetto a queste modifiche: `altacv-reference.md` aggiornata con le due macro. STACK.md: verificata, nessun cambio. architecture.md: verificata, nessun cambio. current-work.md: verificata, nessun cambio. deployment.md: verificata, nessun cambio.

**Template:** nessuna

## 2026-12-29 - Link pubblici verificati, pagine riallineate ai progetti, README, blog corretto

Verifica dei link, tutti raggiungibili. Perimetro: gli 81 indirizzi del CV (`scripts/check-links.sh`), i 496 indirizzi unici delle 405 pagine nelle mappe dei tre siti, i 52 indirizzi web e i rimandi locali nei README dei repository pubblici. I 12 link Proton sono stati aperti e decifrati con `check-proton-links.mjs`; i sette certificati Udemy, che ai controlli automatici rispondono 403, sono stati aperti nel browser. Restano senza riscontro automatico soltanto LinkedIn e pochi siti che rifiutano la connessione o i robot (npm, BCE, oosmetrics).

Pagine di `projects` confrontate con lo stato dei repository e corrette nelle tre lingue: `real-estate` (sei aree dell'applicazione web scritte, 350 prove Python e 526 dell'applicazione, misura della CI del 29/12), `fiscal-toolkit`, `home-lab-cybersec-networking`, `retrogame-mod-pok-dev`, `windows-status`, `template-claude-developing`. Tolti i conteggi che invecchiano da soli, un avviso redazionale interno visibile ai visitatori negli indici aziendali e una frase senza riferimento nella pagina del verificatore di traduzioni; il guanto è indicato come lavoro in collaborazione. Aggiornate le prove in `competenze.json` e rigenerate le pagine di `skills`. Filtri anti-slop sui testi: quattro segnalazioni residue, tutte sugli elenchi di tre elementi di `windows-status`, lasciate perché gli elementi sono quelli.

README: scritti dove mancavano (`my-cv`, `projects`, `pw-manager`, `rodrainaudio-reverse-eng`, `totocalcio`), riscritto quello di `fiscal-toolkit`, che negava l'esistenza del codice, e corretto quello di `telegram-drive-secure`, che non diceva di essere una copia personale di un progetto altrui e aveva sedici immagini e un rimando alla licenza rotti. I comandi di calcolo di `fiscal-toolkit` sono stati provati; quelli di `pw-manager` e la compilazione di `rodrainaudio-reverse-eng` no.

Blog: `<html lang>` segue la lingua della pagina, pagina 404 propria, indirizzo segnaposto tolto dai feed. Controllo dei tipi, 15 prove unitarie, costruzione e 30 prove Playwright verdi.

Roadmap: tolte le voci 19, 20, 41, 43 e 44, già risolte o chiuse in questo giro; per la 41 i due percorsi inesistenti nelle schede di `analog-to-digital-VHS-converter` sono stati tolti e le espressioni rotte di `diy-2way-monitors-home` non si trovano più.

Limite del giro: i progetti aziendali non sono raggiungibili da questa postazione. La loro descrizione resta quella letta il 2026-12-18; nelle pagine aziendali sono cambiati solo due punti di testo, nessun fatto. Aperta la voce 47.

Dati personali: `Test-Anonymization.py`, con i valori di questo progetto, è stato passato sui nove repository toccati. I riscontri bloccanti sono stati guardati uno per uno e sono falsi positivi, cioè soglie di legge, importi sintetici, costi di servizi, nomi di file di icone e numeri dentro un diagramma.

dev-testing.md: verificata, nessun cambio.

**Template:** nessuna

## 2026-12-29 - Pagina del corso frontend nel sito projects, competenze rigenerate

Scritta nel repository `projects` la pagina `frontend-evolution-drum-machine` nelle tre lingue, dai testi in `data/personal_overrides/` e dalla voce in `data/personal_meta.json`, con due competenze in `data/competenze.json`: sviluppo full-stack e test, CI/CD e rilascio. Rigenerate le pagine di `skills`: quindici file, `genera_competenze.py --check` allineato. I due siti si costruiscono con `mkdocs build --strict` senza errori. I numeri sono ricontati nel repository del corso e nel registro della sua ultima esecuzione su GitHub: 27 moduli, 26 laboratori, sette lavori riusciti.

Aggiunta, su indicazione del proprietario, l'origine del progetto: il corso Advanced Coding Tools and Methodologies del Politecnico di Milano, anno accademico 2018/19, lo stesso di `gesture_glove_harmonizer`, prima degli assistenti AI per il codice. Il nome viene dal documento originale del corso. L'affermazione vale per la prima drum machine e per il guanto, che ha commit pubblici del 2019; le tappe con React 18 e Next.js 14 usano versioni successive, e la pagina lo dice.

Tolto da entrambi i siti, per decisione del proprietario, un progetto personale di backup diventato privato: pagina, righe degli indici, competenze, testo di apertura della competenza sui backup e voce `robocopy` fra gli strumenti, che non aveva altre prove. Il generatore salta da sé i privati non dichiarati. Il CV non lo citava.

**File:** nei repository `projects` e `skills`, non committati; qui solo questa voce.

**Template:** nessuna

## 2026-12-29 - CV: tecnologie per nome, sillabazione corretta, ambiente LaTeX sulla postazione di casa

TinyTeX installato con `scripts/setup-tex.ps1`. La prima installazione da zero ha mostrato che il manifesto era incompleto: mancava `changepage`, richiesto da `altacv.cls`, presente sulle altre postazioni per storia e non per manifesto. Aggiunto. La versione italiana a due colonne ricompilata senza modifiche aveva le stesse 751 parole, nello stesso ordine, di quella pubblicata.

In `main.tex`, nelle tre lingue: Proxmox, Microsoft 365, Python, TypeScript, PowerShell, Docker e GDPR nell'esperienza attuale; il corso sull'evoluzione del frontend fra le web app; nella variante ATS la sezione «Competenze tecniche» (ADR-026). Per restare su una pagina sono state tolte ripetizioni e parole di riempimento, nessuna voce.

Corretto un difetto già pubblicato: italiano e spagnolo andavano a capo con le regole inglesi, per esempio «ammin-istrazione», perché la lingua non era mai stata impostata. Ora si caricano gli schemi di `hyphen-italian` e `hyphen-spanish`, e i nomi di prodotto non si spezzano. Corretti anche due punti dello spagnolo, un «Odoo ERP development» rimasto in inglese e «socio del ERP», e nella variante ATS i titoli di sezione, che chiedono ora lo spazio per la prima voce invece di restare soli in fondo alla pagina.

Misure sulle sei versioni finali: una pagina le tre a due colonne, due pagine le tre ATS, zero overfull nei sei registri; prima lo spagnolo ne aveva uno per variante. Guardate a video: le tre a due colonne e le ATS in italiano, inglese e spagnolo. `build.ps1`, che la voce precedente dava come non provato, e `build.sh` hanno compilato entrambi le sei versioni.

Chiuso il difetto noto sul fine riga degli strumenti tipografici: provati `fix-accents.py`, `fix-missing-accents.py` e `fix-dashes.py` su quattro file, due LF e due CRLF, il fine riga resta quello di partenza.

Non fatto: la revisione dello spagnolo da parte di un madrelingua; «Ongoing studies», che aspetta la voce 18 della roadmap.

Rilette sei schede e tolte tre affermazioni superate: `-Clean` che non puliva `build/`, la variante ATS «non ancora decisa», il fine riga alterato dagli strumenti. Non rilette per intero `altacv-reference.md` e `roadmap.md`; `architecture.md` non è misurabile su questa postazione.

**File:** `main.tex`, i sei PDF, `tex-packages.txt`, `.claude/memory/`, `.claude/context/`.

**Template:** L-037

## 2026-12-29 - Revisione retroattiva del codice proprio, grafo di architettura ripristinato

Il difetto principale era già uscito in pubblico. Gli strumenti cercavano i progetti in `E:`; su questa postazione stanno in un'altra cartella, e l'aggancio di apertura, che ripara il grafo da solo, ha riscritto `architecture.md` con i conteggi a zero, pubblicati con `eb2f8d4`. Ripristinata la regione generata dall'ultima misura buona, quella del 2026-12-23 in `ef46272`: non è una misura di oggi, perché qui manca l'unità di lavoro. Ora i progetti fratelli si cercano accanto a questo repository, e se una fonte manca i due generatori non scrivono e dichiarano di non aver misurato.

Sulla stessa postazione mancava `jq`, con cui `session-check.sh` componeva l'uscita: ogni avviso di apertura si perdeva in silenzio. L'uscita la scrive ora Python; i controlli partono insieme e il tempo è sceso da 61 a 7 secondi, misurati qui, anche perché la convenzione Markdown si guarda all'apertura sui soli testi del progetto.

Altre correzioni. `ascolto-progetti.py --segna` dimenticava i progetti non raggiungibili e contava zero commit dopo una storia riscritta. `fonti-registro.py --segna` segnava il controllo anche senza indice, e un atto firmato prima del controllo ma indicizzato dopo non sarebbe mai comparso. `check-crescita-progetti.py` contava zero quando git falliva. `build.sh` e `build.ps1` copiano i PDF in radice solo quando tutte le varianti sono riuscite. `check-links.*`, `check-skill-links.*`, `check-blog-topics.py`, `build-multilang.*` e `check-proton-links.mjs` letti senza trovare niente da correggere.

Prove: casi costruiti per atti in ritardo, progetto irraggiungibile, storia riscritta e compilazione che cade a metà con un compilatore finto; 74 link HTTP su 74 e 5 link Proton su 5, con un link Proton inventato che viene respinto. Non provato: `build.ps1`, e il lettore dell'indice normativo su un indice vero.

Schede aggiornate: `dev-testing.md`, `STACK.md`, `deployment.md`. Le regioni generate delle altre due sono allineate al sorgente, misurato con `extract-cv-links.py --check`.

external-links.md: verificata, nessun cambio

external-dependencies.md: verificata, nessun cambio

Voci della roadmap chiuse: la 34, perché il template porta ora le consegne fra repository, e la 45, il sito delle competenze rifatto con ADR-023. La 41 non cita più credenziali da ruotare: il proprietario le ha ruotate.

**File:** `tools/`, `scripts/build.sh`, `scripts/build.ps1`, `.claude/context/`, `.claude/memory/`.

**Template:** L-036

## 2026-12-29 - Allineamento al template 67de5f7

Il template ha tolto i valori dei design system dai file che distribuisce. Allineati my-cv, da `6918c66`, e fiscal-toolkit, da `524d5a8`: zero conflitti e seconda misura senza differenze in entrambi. Tolte anche le due copie dello stile privato in `.claude/templates/craft-apps/stili/`, che il template non porta più e che l'allineamento classifica come locali: nessun file le usava. Confrontati i colori del magazzino di macchina con i file pubblicabili dei due progetti: resta soltanto `main.tex`, che è la sorgente della palette. In fiscal-toolkit 141 prove su 141 su una copia dell'albero allineato.

**Template:** nessuna

## 2026-12-29 - Repository ricreati, gate dei pacchetti chiuso

my-cv e fiscal-toolkit sono stati cancellati e ricreati su GitHub dal proprietario con lo stesso nome, dopo la riscrittura della storia: riscriverla non bastava, perché GitHub continuava a servire i commit vecchi per SHA. Verificato chiedendo a GitHub ogni commit riscritto: 157 di my-cv e 84 di fiscal-toolkit, nessuno più raggiungibile. Le citazioni dei commit di fiscal-toolkit in questo work-log sono state aggiornate alla storia nuova.

Gate chiuso: il proprietario adotta `gancio-globale`, già attivo sulla macchina, `micro-passi` (ADR-025) e `obsidian-skills`, dichiarato in `.claude/settings.json` e `.codex/config.toml`. Il plugin non è ancora stato installato né provato.

**Template:** nessuna

## 2026-12-29 - Allineamento al template 6918c66, gate dei pacchetti, consegna della revisione presa in carico

Lavoro sul ramo `chore/allineamento-template-pending`. Il progetto è allineato al commit `6918c66` del template: seconda misura con zero conflitti, `tools/lint-memoria.py` fuso a mano e registrato. Il CV non è stato toccato: dopo l'ultima compilazione in `main.tex` è cambiata solo una riga di commento, quindi i sei PDF sono aggiornati e non serviva ricompilare.

Gate dei pacchetti: settori confermati fondamenta, scrittura e fonti; escluso comprensione, perché il progetto non ha una codebase propria da capire. Ventitré voci rifiutate perché le decidono i fatti del progetto, ciascuna con il motivo in `.claude/pacchetti.json`. Restano al proprietario `gancio-globale`, `micro-passi` e `obsidian-skills`.

Consegna 8c7ea388, revisione retroattiva del codice: le aree sono elencate per rischio in `memory/index.md`, con una casella ciascuna. Nessuna area è stata ancora revisionata. L'esito 1 di `guardia-pubblicazione.py` lanciata da sola sui sei PDF è atteso: `chiudi` usa la prova `--autotest` e `guardia-cv.py`, che conosce l'eccezione di ADR-006 e passa.

Il motore di calcolo è cresciuto in fiscal-toolkit, sul ramo `feat/costo-azienda`. Sulla postazione di casa mancano i percorsi `E:\<progetto>` e `D:`: finché non si montano, `session-check.sh` e i generatori con `--write` azzererebbero i conteggi delle schede e non vanno lanciati lì.

Su decisione del proprietario questo registro è stato corretto anche nelle voci passate, in deroga alla regola di sola aggiunta: tolte le descrizioni di note private che non servono al progetto. Gli stessi passaggi sono stati tolti da `memory/index.md`, `memory/lezioni-template.md` e `context/roadmap.md`. Secondo passaggio nello stesso giorno su `memory/decisions.md`, `context/roadmap.md`, `tools/fonti-registro.py` e la norma sulle fonti non recuperabili. Il proprietario ha poi riscritto la storia con `riscrittura-storia.py`: 169 commit prima e dopo, file correnti identici, ancore delle schede e citazioni dei commit rimappate. Nell'indice della memoria la tabella delle schede citava ancora un commit di una storia precedente, `7bf003a`: ora riporta `cd2dc34`, lo stesso delle schede.

**File:** `CLAUDE.md`, `.claude/`, `tools/`, `.claude/pacchetti.json`, `.claude/memory/index.md`, `.claude/memory/lezioni-template.md`, `.claude/context/current-work.md`, `.claude/context/roadmap.md`.

**Template:** nessuna.

## 2026-12-23 - Stato del progetto a fine giornata

Oggi il lavoro è andato al template, che il proprietario ha voluto chiuso prima di tornare qui: sei commit a code (01, 01b, 02, 03, gruppo A, gruppo B), con la correzione del passo di wipe di `chiudi` che non partiva. Il lavoro di my-cv resta dov'era il 2026-12-22 e riparte da tre punti in quest'ordine: la milestone di fiscal-toolkit, pronta e verificata, che aspetta il chiudi del proprietario; il profilo ricavato dai documenti canonici dei progetti; la sezione Competenze del CV.

**File:** `.claude/memory/progress.md`.

**Template:** nessuna.

## 2026-12-23 - Lezione per il template dalla notte di lavoro: la registrazione della revisione

Lavoro di questa sessione sul template, nel mandato notturno. Registrata la lezione L-035: `revisione-registro.py` certifica il file com'è quando lo si registra. Se si registra dopo aver corretto i rilievi, il registro certifica anche correzioni che nessuno ha rivisto. È successo due volte nella notte, ed entrambe le volte è stato rimediato rilanciando `/code-review` sui file in questione. Nessun file del CV toccato.

**File:** `.claude/memory/lezioni-template.md`, `.claude/memory/progress.md`.

**Template:** L-035.

## 2026-12-22 - Ascolto dei progetti e registro delle fonti riconciliati

L'apertura segnalava due progetti in ascolto con commit nuovi e due fonti da leggere. Letti entrambi, con l'esito nel livello privato. Stato registrato con `ascolto-progetti.py --segna`.

File toccati: registro privato delle fonti, stato di `tools/ascolto-progetti.py`.

## 2026-12-22 - Atti nuovi del registro delle fonti letti sul corpus locale

Il registro privato delle fonti segnalava da leggere tre atti del 2026, letti sul corpus normativo locale di legal-consultant e non su fonti secondarie. L'esito che riguarda i progetti collegati: il nuovo testo unico delle imposte sui redditi si applica dal 1° gennaio 2027 e cambia numero agli articoli, quindi le citazioni del 2026 restano valide e quelle dal 2027 vanno aggiornate. Il resto sta nel livello privato.

**File:** nessun file tracciato oltre a questa voce; nel layer privato il registro delle fonti e le note collegate.

**Template:** nessuna.

## 2026-12-22 - Hook di apertura indipendente dalla cartella, snapshot riancorato

L'hook SessionStart di `.claude/settings.json` lanciava `bash tools/session-check.sh` con un percorso relativo, quindi una sessione aperta da una sottocartella non lo trovava; ora è `bash "$CLAUDE_PROJECT_DIR/tools/session-check.sh"`, provato lanciandolo da `tools/` con uscita completa. Il ponte di Codex passa la stessa variabile. `.claude/memory/index.md` dichiarava 084f5ae, e `verifica-ripresa.py` lo segnalava come snapshot più vecchio del codice: fra quel commit e HEAD ci sono solo memoria e strumenti del template, nessun file del CV, quindi l'ancora passa a ed6f11b con la ragione scritta nel file; la divergenza non compare più.

La procedura di ripresa di `CLAUDE.md` nomina ora la skill `riprendi` come primo passo e i punti fermi privati iniettati dall'hook; istruzioni di progetto a 89.853 caratteri su 100.000.

File toccati: `.claude/settings.json`, `.claude/memory/index.md`, `CLAUDE.md`.

## 2026-12-22 - Decisioni rimaste solo nella cronologia della ripresa, riconciliate

Il nuovo `memoria-sessione.py fuori-testa --check` del template trovava 13 frasi in forma di decisione nella cronologia del file di ripresa e nelle sue versioni, che nessuna apertura inietta. Lette una per una: dodici erano già scritte altrove (ADR-022 per la pulizia della storia, roadmap per le copie di backup, work-log per il resto) o descrivevano lavoro concluso, e sono state chiuse con `--chiudi`; una era una decisione del proprietario mai scritta in memoria, sulla fixture con importi reali di un progetto pubblico collegato, ed è entrata nei punti fermi privati. Il conteggio ora è zero. La fixture è stata resa sintetica nel progetto che la ospita, senza commit.

File toccati: `_notes/punti-fermi.md` (privato), `_notes/recupero-ripresa/chiuse.txt` (privato).

## 2026-12-18 - Controllo delle fonti all'apertura, motore fiscale demandato a fiscal-toolkit

Lavoro sul livello privato, di cui qui restano solo i fatti di progetto. Ricognizione dei calcolatori della community per il motore fiscale, con l'archivio Arctic Shift per Reddit.

Nuovo `tools/fonti-registro.py`, aggiunto ai controlli di `tools/session-check.sh` (ADR-024): provato su una data di controllo anticipata, trova gli atti nuovi dell'indice normativo che citano le norme sorvegliate, ed esce in silenzio senza registro privato. Consegna depositata nel registro di fiscal-toolkit per le estensioni del motore.

Correzione di metodo: al proprietario sono state chieste piattaforme cloud e prodotti di virtualizzazione e backup che i dossier dei progetti nel livello privato contenevano già. È la violazione di `recupero-dei-fatti.md`, non una lezione nuova: un fatto sul profilo si cerca nei dossier, nel censimento e nei repository prima di chiederlo.

Censimento dei progetti rifatto nel livello privato: una prima ricognizione per gruppi aveva letto solo i file di ingresso, e la seconda ha letto per intero, progetto per progetto, i documenti che l'impianto del template indica come descrizione (CLAUDE.md, README, indice della memoria, STACK, current-work e titoli delle decisioni), 59 progetti in nove lotti, circa 3,5 MB. Cache, archivi e corpora esclusi di proposito: misurati, erano 6,6 GB di testo contro 124 MB di documentazione scritta. Il controllo di crescita dei progetti torna verde sul censimento nuovo.

Difetto di continuità trovato e corretto: una decisione privata del proprietario presa tre giorni prima stava solo nella cronologia del file di ripresa, che dopo una compattazione non si inietta, ed è stata contraddetta. Nuovo registro privato dei punti fermi, iniettato per intero da `tools/session-check.sh` all'apertura e dopo ogni compattazione; verificato che l'iniezione avviene.

**Template:** L-028

Seguito nello stesso giorno, su richiesta del proprietario di sistemare e propagare: la misura su tutti i progetti ha trovato che l'iniezione della ripresa dopo una compattazione esisteva in 5 progetti su 49 e in nessun account, che la testa si tagliava a seimila caratteri senza dire che cosa restava fuori e che nessuna versione passata del file di ripresa si conservava. Il rimedio è nel template, `memoria-sessione.py`, registrato come hook di account per Claude Code e per Codex: punti fermi e testa iniettati a ogni apertura, senza tagli silenziosi, storico di ogni versione, recupero delle decisioni rimaste solo nella cronologia e dei giorni con commit senza voce nel work-log. Le misure e lo stato stanno nel work-log del template quando si committa; qui resta il rimando.

---

## 2026-12-17 - Contenitore cifrato preparato, backup verificato, analisi fiscale nel livello privato

Le correzioni dell'audit sono entrate in `084f5ae`. Per i documenti sensibili del livello privato si è scelto un contenitore cifrato aperto solo al bisogno, invece della cifratura dell'intero disco dati: quel disco resta sbloccato per tutto il tempo di lavoro, quindi la cifratura completa protegge solo a macchina spenta, e quella del sistema operativo lascia la chiave al gestore remoto della macchina. Il programma è installato; la procedura e lo script di spostamento, con verifica per impronta di ogni file e collegamenti al posto delle cartelle, stanno nel livello privato e sono provati a vuoto: si eseguono quando il proprietario ha creato e montato il contenitore, operazione che richiede privilegi di amministratore. Lo strumento di backup del disco dati usa robocopy con esclusione delle giunzioni anche nella seconda passata, quindi copierà il solo file cifrato; il contenitore va smontato prima del backup. Il repository di quello strumento era pubblico ed è stato reso privato su richiesta del proprietario, con verifica.

Su richiesta del proprietario si è svolta un'analisi sul caso personale nel livello privato di fiscal-toolkit, con il materiale relativo archiviato nello stesso livello; consegne fuori dal repository e una voce pendente, tutto descritto nella nota privata. Nessun valore né dettaglio entra nei file tracciati.

**Template:** L-023, L-024, L-025, L-026, L-027

---

## 2026-12-16 notte - Audit di riservatezza del repository pubblico

Su richiesta del proprietario, controllo profondo prima della chiusura. Perimetro: 835 file tracciati, la storia completa (161 commit), i sei PDF pubblicati e il confine del livello ignorato. Test-Anonymization pulito sulle categorie bloccanti, gitleaks sulla storia senza riscontri, `git check-ignore` conferma ignorati il livello privato, i documenti di carriera e il file della chiave. Ricerca per valore letterale, senza stamparli, degli identificativi personali del livello privato su file correnti e storia: nessun riscontro, tranne i dati di contatto che il CV pubblica per scelta e due falsi positivi di testo comune. Lettura per categorie della memoria tracciata: tolti due percorsi della macchina con una cartella aziendale, un percorso del file di istruzioni dell'account, e alcune frasi che descrivevano note del livello privato, compreso un commento di `main.tex`. Le stesse frasi restano in tre commit passati: l'elenco delle sostituzioni per un'eventuale pulizia della storia sta nel livello privato, la decisione è del proprietario. Fuori perimetro, in un altro repository pubblico, una fixture di prova porta un importo reale senza nome: segnalato, da correggere in quel progetto. Seconda passata sul non versionato: zero file non tracciati e non ignorati in my-cv, fiscal-toolkit e legal-consultant; le cartelle dei documenti personali sono ignorate anche per gli anni futuri; il controllo esteso al livello ignorato (584 file) trova i valori reali dove devono stare e nessun bloccante, che prova che i pattern privati funzionano. Restano due punti deboli, segnalati al proprietario: l'unità che ospita il livello privato non è cifrata, e un commit fatto a mano fuori da `chiudi` non passa dal controllo di anonimizzazione.

**Template:** nessuna

## 2026-12-16 notte - Secondo allineamento, con la procedura ufficiale

Il template ha committato le consegne persistenti fra sessioni e agenti e ha riportato sotto soglia la regola sulla memoria. Passata con `allinea-tutti.ps1 -Solo` sui sei progetti personali, a vuoto e poi applicata: per ciascuno 16-21 file aggiornati, 4 nuovi (il motore delle consegne e le sue prove, la guida CONSEGNE della skill riprendi), una fusione su craft-apps e AGENTS.md riportato alla testa e poi rigenerato con codex-parita. Zero conflitti, controlli verdi tranne windows-status, fermo sugli stessi due segni tipografici nei file del suo lavoro aperto. Questa volta la chiusura passa da `chiudi-allineamento.ps1`, che riconosce la corsa e committa i soli file scritti, lasciando fuori il lavoro altrui (9 file in windows-status, il backup in spanish-learning).

**Template:** nessuna

## 2026-12-16 notte - Documenti di carriera spostati nel livello privato

Su decisione del proprietario i documenti di carriera non vivono più sull'unità esterna: 141 file copiati nel livello privato del progetto (cartella ignorata da git, verificata con check-ignore), confrontati uno per uno con SHA-256 e solo dopo tolti dall'origine, cartella compresa. Nessun file è stato aperto per lo spostamento.

**Template:** nessuna

## 2026-12-16 sera - Documenti di carriera letti in modo protetto

Su richiesta espressa del proprietario sono stati letti i documenti personali rimasti nella cartella esterna. Estrazione e OCR in locale nello scratchpad, poi rimosso; condensa e rimandi solo nel livello privato. Non aperti per scelta: credenziali, documenti d'identità, firma, fotografie, idoneità medica, casellario, coordinate bancarie. Un file creduto una nota conteneva una password in chiaro: non è stata riportata da nessuna parte e il proprietario è stato avvisato. Gli originali restano dove sono finché il proprietario non decide.

**Template:** nessuna

## 2026-12-16 - Allineamento al template b50cbe8

Passata di `allinea-dal-template.py` contro la testa del template (letta dal commit, non dall'albero di lavoro del template, dove un'altra sessione ha lavoro aperto): 64 file aggiornati da versioni storiche intatte, 10 nuovi, 3 fusi a tre vie, 1 rimosso perché tolto dal template. Fra i nuovi: il presidio dei segreti nel pre-commit, `presidio-segreti.py`, `riscrittura-storia.py`, il pacchetto documento-stampa e le correzioni di fix-typography che leggono soltanto i file visibili a git. Due conflitti comuni a tutti i progetti risolti e registrati con `--risolto`: `allinea-tutti.ps1` portato alla testa (la copia locale differiva solo per un esempio di prova riscritto dalla sanatura della storia e non leggeva le radici dal file della macchina), e `AGENTS.md` rigenerato con `codex-parita.py`. Due conflitti propri del progetto risolti a mano: le skill `latex-build` e `roadmap` restano specializzate per il CV (compilazione trilingue senza latexmk, PDF versionati, memoria aggiornata a ogni giro per ADR-014); dalla testa del template entrano il rimando alla sezione 13 del sistema di progetto e il paragrafo sul limite delle sonde. Dopo la passata: zero conflitti; resta da fare il gate dei pacchetti, perché il censimento segnala scelte mai registrate.

La chiusura si è fermata sul marcatore dell'allineamento in sospeso, che chiudi-allineamento non sa chiudere per una corsa fatta progetto per progetto: marcatore tolto di proposito (lezione L-022).

**Template:** L-022

## 2026-12-16 - Commit dei repository, pulizia del livello privato

Il proprietario ha committato my-cv (9d54124), legal-consultant (e75c42b), fiscal-toolkit (c7b1012) e projects (9ee6621). Il commit del template non è entrato: il controllo misura-istruzioni lo ha fermato perché una regola sempre attiva, modificata da un'altra sessione che sta portando al template la capacità di collaborazione persistente, supera il tetto di 15.000 caratteri; il push ha pubblicato soltanto un commit precedente di quella sessione. Nel blocco incollato una riga git add si è spezzata e il messaggio di commit è andato a capo: lezione L-021 nel registro per il template, righe sotto i 70 caratteri, add per cartella, git status prima del commit.

Pulizia del livello privato su direttiva del proprietario (cancellare ciò che è già assorbito): i testi estratti dai documenti di carriera sono condensati in un solo file privato, verificato con il confronto di tutti i link, e la cartella delle sorgenti è stata tolta; tolti anche i thread grezzi dell'archivio della comunità, assorbiti nella sintesi, mentre resta l'archivio completo come base del prossimo aggiornamento. In fiscal-toolkit, nel suo livello privato, tolti testi estratti già assorbiti in una tabella che resta. Ascolto dei progetti: nessun effetto sull'analisi privata, stato registrato.

**Template:** L-021

## 2026-12-15 sera - CV con il ruolo nuovo, corsi, ascolto dei progetti

Titolo del CV portato a «Head of IT & Information Security, Applied AI Engineer», su decisione del proprietario; la voce di esperienza usa la forma breve «Head of IT & InfoSec» perché la forma lunga spingeva lo spagnolo su due pagine. Il toolkit fiscale e previdenziale entra fra le web app (in spagnolo «fiscalidad», per la stessa ragione). Misura dopo la compilazione: i sei PDF compilano, le tre versioni a due colonne su una pagina, le ATS su due come prima; un solo overfull nello spagnolo, di 4,5 pt, che c'era già. Nuovi corsi online con verifica (quattro Udemy 2025, due LinkedIn Learning) aggiunti nelle tre lingue alla pagina dei corsi di `projects`, che il CV linka; nel CV non c'era spazio per nominarli. Rigenerati inventario e grafo dei link.

Nuovo `tools/ascolto-progetti.py`, chiamato da `tools/session-check.sh`: confronta HEAD, voci di calendario e file dei progetti elencati nel file privato con lo stato registrato, e a ogni apertura dice che cosa è cambiato e quale analisi privata aggiornare; `--segna` registra lo stato dopo averla aggiornata. Primo giro: un commit nuovo di un progetto in ascolto, riportato nell'analisi privata. Materiale di lavoro assorbito tolto dall'unità esterna; restano lì solo documenti personali mai letti, su cui decide il proprietario.

**Template:** nessuna; la correzione degli strumenti tipografici sta nel template stesso.

## 2026-12-15 - Competenza sulla finanza e certificazioni

Su decisione del proprietario la finanza diventa una competenza della mappa: in `projects/data/competenze.json` la voce `fin` («Finanza quantitativa, fiscalità e previdenza»), con prove fiscal-toolkit e real-estate e testo di apertura in `skills/contenuti/competenze/fin.json` sugli studi degli ultimi tre anni (educazione e matematica finanziaria, programma CFA letto come percorso, previdenza complementare), senza nomi di persona; il CV resta di una pagina e la competenza si raggiunge dai link al sito skills. Nel testo della competenza reti entrano le procedure proprie sulla gestione dei domini e della posta. Sito skills rigenerato e allineato (`genera_competenze.py --check`), pagina di fiscal-toolkit aggiornata nelle tre lingue con la previdenza complementare. Otto attestati nuovi censiti nel livello privato, letti dalle immagini. Corretta in legal-consultant la reindicizzazione del supplemento. Subagent: due in questo giro.

**Template:** nessuna

## 2026-12-15 - Censimento dei progetti rifatto, due strumenti esterni valutati

Su mandato del proprietario di procedere in autonomia, lavoro in gran parte nel livello privato. Due CLI di terzi per LinkedIn sono stati letti nel codice e non installati, perché uno è un servizio terzo che pilota l'account e l'altro usa l'API interna con elusione dei controlli; lezione L-020 per il template. Censimento rifatto al 2026-12-15: il «progetto nuovo» segnalato era un albero di lavoro del template, e `check-crescita-progetti.py` torna a zero. In fiscal-toolkit corretta la seconda aliquota IRPEF 2026 e aggiunto il calcolo della previdenza complementare. I materiali di studio sono stati inventariati per competenze da tre subagent in sola lettura, con l'elenco locale di esclusione dei documenti personali applicato prima di aprire ogni file; proposte nel livello privato, nessuna modifica al CV o alla mappa senza decisione del proprietario. Subagent: cinque in questo giro.

**Template:** L-020

## 2026-12-15 - Linea del tempo dai progetti

Due subagent di sola lettura hanno ricostruito una linea del tempo dai progetti, senza aprire dati. Esito solo nel livello privato. Rilievo di metodo: la memoria dei progetti è scritta in gran parte da agenti, quindi come prova servono documenti primari datati. Subagent: due.

**Template:** nessuna

## 2026-12-15 - Documenti personali nel livello privato, pattern di anonimizzazione estesi

Documenti personali, letti su richiesta espressa, spostati nel livello ignorato di fiscal-toolkit con verifica byte per byte (31 file su 31) e poi tolti dalla posizione di origine. Il file di pattern privato di Test-Anonymization ha ora anche gli identificativi personali del proprietario come valori letterali, e il controllo resta pulito (821 file tracciati, 0 bloccanti). Emerso un difetto in fiscal-toolkit: i parametri 2026 non recepiscono la seconda aliquota IRPEF al 33% della Legge di Bilancio 2026, da correggere in quel progetto. Subagent: uno.

**Template:** nessuna

## 2026-12-14 - Domande ricorrenti all'apertura, Portfolio privato

Il proprietario ha chiarito che non ha ancora svolto consulenza in forma formale: i diciannove documenti del Portfolio, convertiti in testo nel livello privato di lettore-doc, non vanno né nel CV né nei siti. Ha chiesto di conservare quanto letto e di chiedergli a ogni ripresa se ci sono aggiornamenti. Il riassunto sta in un dossier privato; tools/session-check.sh legge da questa sessione un file privato di domande ricorrenti, se esiste, e porta nel contesto di apertura le domande con l'istruzione di farle nella prima risposta. Il file manca su una copia nuova del repository, e allora il controllo non cambia comportamento. Provato lanciando lo script: il messaggio di apertura riporta le domande e i quattro controlli passano.

**Template:** nessuna

## 2026-12-14 - Pulizia dei residui di sanatura e bonifica

Su richiesta del proprietario, con uno script privato lanciato da lui: tolte 34 copie di backup delle riscritture di storia la cui pubblicazione risultava verificata sul remoto, con riscrittura-storia.py rimuovi --giorni 0, più le prove a vuoto, le preparazioni superate e gli script di pubblicazione già eseguiti; nel livello privato di my-cv tolti gli inventari della sanatura, i rapporti di gitleaks, gli inventari di credenziali, i file della voce 38, i log e gli script una tantum di settembre, le copie .bak e la coda notturna chiusa. Restano i file che gli strumenti leggono, i censimenti, le proposte per il CV e i dossier. Restavano due copie fuori dallo script, la copia della bonifica di skills e una prova a vuoto di my-wedding-day, consegnate a parte. Snapshot della memoria riancorato a 84a7aec.

**Template:** nessuna

## 2026-12-14 - CV: risposte del proprietario alle dodici domande

Il proprietario ha risposto alle dodici domande delle proposte del 2026-12-11. In main.tex nelle tre lingue: la voce del sistema RAG interno prende un nome generico al posto del nome interno, e il corpus resta senza numero, perché la documentazione del progetto registra un indice di nove documenti e settantuno chunk (fotografia del 2026-10-21) e nessuna misura di tremila pagine; la certificazione ISO/IEC 27001 diventa «conduco», su indicazione del proprietario; CompTIA Security+ tolto, nessun esame previsto; leadership con «referente tecnico del team»; Scenia con architettura, irrobustimento di sicurezza, coordinamento tecnico e rilascio, che la storia del repository conferma con circa duecento commit del proprietario, fra cui callback autenticate e riconsegna persistente del 2026-12-11; ripristino scritto come «backup e disaster recovery provati», sulle prove di ripristino registrate nel progetto della rete; sistema per agenti «in 40 repository, 110 pacchetti», contati il 2026-12-14 come repository git con il sistema di progetto (13 di lavoro e 27 personali) e righe del catalogo dei pacchetti. Restano invariati il periodo dei progetti personali, l'assenza di certificazioni di qualità, il password manager fra le tecnologie e il taglio dell'analisi dati. Lo spagnolo a due colonne è andato su due pagine e una riga accorciata lo ha riportato a una; pdfinfo dà una pagina per le tre versioni a due colonne e due per le ATS, come prima. Controlli: anonimizzazione pulita, check-links verde su projects e skills, pubblicazioni di projects (93fb1ff) e skills (b2e5153) verdi.

**Template:** nessuna

## 2026-12-14 - CV allineato alle pagine dei progetti

Il proprietario ha accettato le proposte del 2026-12-11 riservandosi una revisione complessiva. In main.tex sono cambiate 15 righe nelle tre lingue: titoli e contenuti delle cinque competenze aziendali allineati ai nomi della mappa (pianificazione e documentazione, leadership IT e fornitori, cybersecurity con governance e protezione dei dati; tolte certificazione qualità, licenze e presenze, management di team e imprenditorialità tecnica, che nessuna fonte registra), periodo aziendale da 09/2024 a 10/2024 e personale da 09/2023 a 07/2025, scenia come prodotto di squadra con decisioni architetturali, sicurezza e rilascio del proprietario, Intralino senza il corpus di 3.000 pagine (nessuna fonte) e con il server MCP in prova al posto del client, QA delle traduzioni con il banco di prova per lingua, password manager tolto dai progetti aziendali (è il progetto personale), monitoraggio caselle e avvisi RMM, sistema di progetto per agenti con 110 pacchetti, VHS e Android ridotti a ciò che c'è, disaster recovery sostituito da backup con prove di ripristino, commento della sezione Skills aggiornato. La prima build usciva su due pagine in inglese e spagnolo; tre giri di accorciamento hanno riportato le tre versioni a due colonne su una pagina, misurato con pdfinfo, e le ATS restano su due come al commit precedente. Controllo a vista della versione spagnola fatto.

Nel sito projects il link al documento sul modello di harmonic-tension-vst3 è tornato nelle tre lingue: l'allarme del 2026-12-11 era sbagliato, perché ogni link pubblico di Proton Drive porta la chiave nella parte dopo il cancelletto, compresi i dodici link Proton del CV, e quel documento descrive un progetto del proprietario. Pagine personali rigenerate, build strict verde, anonimizzazione pulita su projects e my-cv, inventario dei link rigenerato (conta le pagine di projects non ancora committate).

Convertite in testo, in locale e senza token, le due cartelle del Portfolio autorizzate per nome dal proprietario: 14 documenti di consulenza e 5 di idee, in lettore-doc/_notes/portfolio-2026-12-14, privato. Che cosa farne lo decide il proprietario.

**Template:** nessuna

## 2026-12-11 sera - Lavoro autonomo: dossier dei progetti, roadmap ISO, correzioni di fatto

Dalle 18:05, in autonomia su richiesta del proprietario, coda in `_notes/coda-weekend.md`. Snapshot della memoria riancorato a b0d0cbc; inventario dei link rigenerato; `tools/extract-ecosystem.py` disegnava ancora lettore-doc verso graphify verso skills e ora disegna la pipeline di ADR-023, con la frase corrispondente di `architecture.md` corretta. Scritti 56 dossier privati, uno per pagina del sito projects (34 personali, 22 aziendali), che confrontano la pagina con la documentazione del progetto; applicate solo le correzioni di fatto marcate sicure e ricontrollate alla fonte (78 fra pagine aziendali e testi personali, nelle tre lingue), escluse Scenia, il sito aziendale e windows-status, e riportate le stesse correzioni nelle prove di `projects/data/competenze.json`; tolti dal sito pubblico la descrizione della forma di una master password reale e un link cloud con chiave nell'indirizzo. Roadmap ISO/IEC 27001:2022 di network-design letta: la pagina della rete dava per deciso un perimetro che il registro dà in corso, corretta nelle tre lingue. Pagine personali e sito skills rigenerati, build strict verdi, anonimizzazione pulita su projects e skills. Lezione L-019 per il template (credenziali in prosa). Nessun commit: diff da rileggere in projects e skills.

**Template:** L-019

---


Blocco 3 alle 20:26: proposte per il CV scritte in un file privato da un subagent, main.tex non toccato. Tredici affermazioni da correggere o verificare, cinque mancanze, tredici nomi di competenza da allineare al sito, dodici domande; le tre principali riguardano Intralino (server MCP in test, non client; corpus di pagine non registrato), il ruolo ISO dichiarato e il QA delle traduzioni. Nessuna proposta è applicata: decide il proprietario, poi si prova la pagina unica nelle tre lingue.
## 2026-12-11 - Risposte del proprietario: prodotti pubblici, colleghi, pagine tolte e aggiunte

Applicate le risposte alle sette domande del mattino. Scenia: il middleware è descritto come scelta di progetto (controllo d'accesso come middleware globale, token separati per ambito). Le parti di lavoro altrui si attribuiscono al team e non a singole persone, nelle pagine aziendali e nei dati delle competenze (64 sostituzioni in `projects/data/competenze.json`, 25 nei testi di skills). La pagina sull'acquisizione di una conversazione è tolta dal sito, dall'indice e dalla mappa, e la cartella corrispondente è esclusa dal controllo dei cambiamenti con un elenco privato letto da `check_company_changes.py`. Scenia e il sito aziendale stanno in una sezione «Prodotti pubblici» con il loro nome; il settore delle 20 pagine anonime è ora generico. La pagina del sito è riscritta sui fatti verificati nel repository del sito e nel progetto di rete: co-autore, ambienti, rilascio, sicurezza, in produzione dal 16/11/2026; il testo precedente lo dava come non pubblicato. Le esperienze precedenti partono dal 2024, come il CV. In lettore-doc tolte una casella di posta di un fornitore e due indirizzi di clone SSH segnalati dal controllo, ora a zero riscontri bloccanti. In skills le soft skill confluiscono nella leadership, `soft/` è un rimando generato e il grafo della tassonomia vecchia è tolto; aggiornati i documenti di my-cv e di skills che lo descrivevano. `windows-status` ha ora una pagina personale e tre competenze collegate. Inventario dei link del CV rigenerato: le pagine aziendali passano da 66 a 69 file. Misure: `genera_competenze.py --check` allineato, `mkdocs build --strict` a 0 su projects e skills, Test-Anonymization pulito su projects, skills e lettore-doc.

**Template:** nessuna

---

## 2026-12-11 - skills: storia ripulita, repository ricreato

Su richiesta del proprietario il repository skills è stato bonificato per intero da un dato che non doveva essere pubblico, arrivato con le evidenze estratte in agosto. Sequenza: repository reso privato; commit locale del lavoro della notte; `riscrittura-storia.py prepara` su copie (8 occorrenze tolte, 10 commit, punte identiche), con un controllo a parte che conta zero residui nella copia riscritta e 36 file-commit nell'originale; `pubblica` lanciato dal proprietario; poi repository eliminato e ricreato, perché GitHub continuava a servire i commit vecchi per identificativo, e push della storia pulita (punta `ae57dde`). Il commit vecchio ora risponde 422. Repository tornato pubblico, Pages riattivato con build da workflow, pubblicazione verde, `check-links -Category skills` tutto a 200 e le pagine pubblicate senza il dato. gitleaks e `presidio-segreti --storia` non avevano riconosciuto quella forma: va proposta al template una regola per forma più larga.

**Template:** nessuna

---

## 2026-12-10 sera - Lavoro notturno: Scenia, vetrina, competenze rigenerate dai progetti

Schede private di 56 progetti (33 personali, 23 cartelle aziendali) scritte da tredici subagent in `_notes/competenze`, da documentazione e storia git di ogni progetto, con contributo del proprietario separato da quello dei colleghi e un campo di riservatezza per gli aziendali. Pagina di Scenia riscritta nelle tre lingue su quella base: il middleware globale attribuibile al proprietario è quello del backend Python di stima, l'impianto del portale e lo schema a porte e adattatori sono del collega. Vetrina di projects (voce 43): preferiti e progetti oscurati da `data/vetrina.json`, con hook MkDocs e modalità di modifica in pagina; provata in build stretta con dati di prova e riportata a vuoto.

Competenze (voce 45, ADR-023): tassonomia di 22 competenze in sette aree e mappa pagina -> competenze in `projects/data/competenze.json`, con totocalcio ignorata; testi di apertura e righe di prova in tre lingue scritti da sei subagent, riletti e corretti (cifre non verificate tolte, stato reale dei lead e del backup, nessun nome di fornitore), coppie deboli tolte dalla mappa. Generatore `skills/scripts/genera_competenze.py`: pagine, home, nav e traduzioni del nav, tredici pagine vecchie come rimando; `--check` aggiunto all'apertura di sessione di my-cv. Misure del 2026-12-10, su skills: build stretta verde, lint-prosa senza segnalazioni sulle pagine generate, nessun trattino lungo, Test-Anonymization con i pattern di my-cv pulito su skills e projects. Le pagine aziendali da aggiornare e due pagine nuove sono rimandate: i subagent sono bloccati dalla riserva del piano fino all'azzeramento della finestra.

**Template:** nessuna

Secondo giro, dopo l'azzeramento della finestra d'uso. Riscritte in projects tredici pagine aziendali nelle tre lingue, di cui due nuove (analisi d'impatto sul gestionale e inoltro degli avvisi RMM), con le righe d'indice e la mappa delle competenze; tre pagine a cura di subagent, rilette e corrette in sessione principale (tolti un dettaglio contrattuale, un'affermazione non verificata e un conteggio di commit che confrontava il proprietario con i colleghi). Il generatore di skills mostra ora una sezione di esperienze precedenti, 23 voci ricavate dai riepiloghi già prodotti da lettore-doc senza nuove letture di documenti, con il nome del gestionale reso generico. Misure: generatore allineato (108 file), build strict di projects e skills a rc 0, Test-Anonymization a 0 bloccanti su projects (312 file) e skills. lettore-doc: export verso skills rifiutato in applicazione, allineato al template (3 merge, 43 aggiornati, 5 nuovi, 1 rimosso) e debito tipografico chiuso, controlli di chiusura verdi; restano tre riscontri di Test-Anonymization su una casella funzionale pubblica in una voce vecchia del suo work-log, già presente in HEAD. Subagent di questo giro: sei.

Terzo giro: due revisioni indipendenti delle fughe di dati aziendali sullo stato pubblicabile, la prima con 22 punti e la seconda con 20, ciascuna seguita da correzioni nelle tre lingue di 21 pagine aziendali, in competenze.json e nei testi delle competenze (stato di sicurezza non risolto, backup, sistemi fuori supporto, conteggi che confrontano il proprietario con i colleghi, dettagli dell'ambiente, condizioni di licenza). Le scelte che toccano decisioni del proprietario (descrizione del middleware di Scenia, attribuzioni ai colleghi, pagina dell'acquisizione di conversazioni, posizione di Scenia nell'indice) restano domande nella coda privata. Misure finali: build strict di projects e skills a rc 0, Test-Anonymization a 0 bloccanti su entrambi, nessun trattino lungo, controlli di chiusura verdi in my-cv e lettore-doc. Subagent del terzo giro: sei.

## 2026-12-10 - projects: home riscritta, schede tradotte, logo più grande; ADR-023 sulle competenze

Su indicazione del proprietario, da uno screenshot della home: la scheda «Projects» diventa la pagina d'ingresso, rinominata Panoramica, Overview e Resumen, con le quattro sezioni descritte e collegate; tolta la sezione «Struttura», che diceva anche il falso sulle pagine personali (generate «dai metadati reali di ciascun repository», non più vero dal 2026-09-24). Le etichette delle schede di navigazione erano i nomi delle cartelle in inglese in tutte le lingue: ora `nav_translations` le traduce in italiano e spagnolo, e i titoli degli indici aziendale e personale, che erano in inglese anche nelle pagine italiana e spagnola, sono tradotti alla fonte (pagina scritta a mano per l'aziendale, etichette del generatore per il personale). Il logo del volto passa da 1,2 a 2,2 rem. Verifica: `mkdocs build --strict` pulito, etichette lette dalle pagine compilate nelle tre lingue, `lint-prosa.py` zero segnalazioni sulle tre home. Decisione del proprietario sul sito delle competenze in ADR-023, voce 45 aggiornata. Un secondo screenshot del proprietario era una cattura fallita di 11x4 pixel: da rifare.

**Template:** nessuna

---

## 2026-12-10 - projects: traduzioni delle pagine personali, favicon, tre voci nuove

Il proprietario ha segnalato con uno screenshot testi non tradotti nelle pagine inglese e spagnola dei progetti personali. Causa misurata: il campo `tecnologie` di `data/personal_meta.json` era una sola stringa italiana per tutte le lingue (13 progetti su 33 con parole italiane), e la descrizione breve veniva dalla descrizione GitHub del repository, in inglese in tutte e tre le lingue o vuota (18 su 33 vuote). Correzione alla fonte in `projects`: `tecnologie` accetta un oggetto `{it, en, es}` e il generatore lo legge con la funzione nuova `localized`; ogni progetto ha ora una `descrizione` in tre lingue scritta a mano dai paragrafi delle pagine. Rigenerando è emerso che il commit `8da67c2` di `projects` aveva aggiunto Terraform nelle pagine generate di `my-wedding-day` e non nelle fonti, quindi la rigenerazione lo toglieva: riportato in `personal_meta.json` e nei tre override. Misure dopo la correzione, sulle 192 pagine del sito: zero parole italiane residue nelle pagine inglesi e spagnole con l'elenco di parole usato per trovarle, `lint-prosa.py` zero segnalazioni su `docs/personal`, `mkdocs build --strict` pulito. Favicon e logo sono ora il volto del proprietario, ritagliato in cerchio dalla foto del CV (`docs/assets/face.png`, `favicon.png`). Tre richieste nuove nella roadmap: 43 preferiti e progetti oscurati (decisioni prese: selezione pubblica, salvataggio con commit manuale, oscurato significa non generato), 44 pagina di Scenia (contributo ricostruito dai commit nel livello privato, da far rileggere), 45 sito delle competenze da rifare con i progetti di E: e D: e le fonti. Pubblicato in `projects` con `cf9f2c2` dal proprietario; deploy di GitHub Pages verde, favicon raggiungibile (200) e testo inglese corretto letto dalla pagina pubblicata.

**Template:** nessuna

---

## 2026-12-10 - Censimento dei progetti rifatto: nessun progetto nuovo, CV invariato

Il controllo di apertura segnalava `my-wedding-day` con 37 commit dopo il censimento del 2026-12-07. Perimetro della misura: soggetti dei commit dal 2026-12-08, su tutti i rami, nei 27 repository personali e nei 2 aziendali con almeno un commit, esclusi allineamenti dal template e commit delle ancore. Diciannove repository hanno come unico commit nuovo il ripristino delle righe rotte dalla sanatura (voce 41), che non è lavoro sul progetto. Il resto è continuità: revisione di sicurezza, prove E2E e rilascio scriptato in `my-wedding-day` (990 commit), giri di prova in `retrogame-mod-pok-dev`, misure in `diy-2way-monitors-home`, sandbox del portale SaaS e grafo dei clienti nell'analisi ERP, entrambi già nel CV con etichetta anonima. Nessun progetto nuovo su nessuna delle due radici, quindi la figura professionale e `main.tex` restano invariati; il formato a una pagina non ha comunque spazio per righe nuove. Il censimento aggiornato e la nota al profilo stanno nel livello privato; `check-crescita-progetti.py` torna a uscire 0.

**Template:** nessuna

---

## 2026-12-10 - Ripresa e pulizia della radice

Ripresa con `verifica-ripresa.py`: nessun commit non raccontato, `progress.md` copre tutti i 17 commit da `9e109a4` a `c194b72`; arretrato era solo lo snapshot di `index.md`, riancorato a `c194b72`. L'unica modifica pendente trovata, il conteggio degli URL in `architecture.md` (66 diventa 81), coincide con lo stato misurato: `extract-ecosystem.py --check` la dichiara allineata, quindi è il residuo rigenerato e non committato della sessione del 2026-12-09. Rimossi dalla radice cinque file ignorati e privi di valore: `.B.log`, `.C.log`, `.D.log` ed `.E.log`, di 161 byte ciascuno, contenevano soltanto l'errore di Python «unknown option --out=B» di un comando del 2026-12-04, e `pdfa.xmpi`, del 2026-12-02, è un derivato di pdfx che la build scrive ormai in `build/`. Sulla radice tracciata il proprietario ha accettato la proposta: i sei PDF restano in radice perché sono link stabili (ADR-004), `main.tex` e `altacv.cls` restano dove sono, e `.latexmkrc`, che nessuno script leggeva dal 2026-07-08, è rimosso. Ne sono stati tolti i riferimenti vivi in `CLAUDE.md`, `STACK.md`, `deployment.md` (`covers-paths`) e nella skill `latex-build`, rigenerata per Codex con `codex-parita.py`; in `decisions.md` una precisazione datata ad ADR-001. Le voci storiche del work-log che lo citano restano come sono. La prima `chiudi` si è fermata su «stage già presente», perché la rimozione era stata fatta con `git rm`, che mette in stage: va fatta con una cancellazione semplice, lasciando lo stage a `chiudi`.

**Template:** nessuna

---

## 2026-12-09 - Voce 14 chiusa: il CV spagnolo linka le pagine spagnole dei temi del blog

Il blog ha ora lo spagnolo come lingua dell'interfaccia, senza articoli propri: home, indice dei temi, sedici pagine `/es/temas/<slug>` e archivio, decisi dal proprietario il 2026-12-09 e registrati nell'ADR-022 del blog (commit `0bc21f0`, deploy verde). Nello stesso commit il primo giro di design del blog con il design system del CV: Roboto Slab e Lato al posto di Fraunces e Inter Tight, i due blu secondari di `main.tex` al posto delle trasparenze grigie; prove di accessibilità e smoke da 18 a 27 su 27, `lint-ui` del template da 5 segnalazioni a 1. La rifinitura con impeccable non l'ha fatta l'agente: il classificatore dei permessi ha rifiutato `npx impeccable`, e il catalogo del template lo dice ora nella voce (template `4fddf38`).

In `main.tex` la tabella `\blogtages{<slug italiano>}{<slug spagnolo>}` copia quella di `src/config/topics.ts` del blog, e la macro nuova `\blogtopichref` sceglie l'URL nella lingua del CV prima di chiamare `\href`; `\bloglink` e `\bloglinkwrap` passano da lì. `tools/extract-cv-links.py` legge il template spagnolo da `\blogtopichrefesx` e la tabella, e conta tre varianti per tema: regioni generate di `external-links.md` ed `external-dependencies.md` rigenerate, `--check` allineato. Misura: nei PDF il solo tema linkato (`songwriting`, l'unico con articoli) punta a `/blog/es/temas/composicion` nello spagnolo, `/blog/it/tag/songwriting` nell'italiano, `/blog/en/tags/songwriting` nell'inglese, letti dai byte dei sei PDF; i due a colonne restano di una pagina. `check-links.ps1 -Category blog`: tutti raggiungibili, comprese le sedici pagine spagnole. Voce 14 tolta da `tools/roadmap-items.yml`.

**Template:** nessuna

---

## 2026-12-09 - Il grafo dei link passa dalle sostituzioni della sanatura

Il controllo di apertura segnalava deriva nella regione generata di `external-dependencies.md`: rigenerata, rimetteva nel file pubblico i nomi di due siti di terze parti che la sanatura aveva sostituito, perché il generatore li legge dai link del CV. Ora `extract-cv-links.py` applica alle regioni generate le stesse sostituzioni del file privato della sanatura, con le stesse esenzioni per percorso (l'inventario dei link resta esente, come nella storia); senza il file privato lo dichiara e il controllo segnala la differenza. Provato dalla radice, da fuori del repository e senza il file privato: schede allineate nei primi due casi, deriva dichiarata nel terzo.

**Template:** nessuna

---

## 2026-12-09 - Voce 41: altre tre rotture funzionali trovate e corrette

Una sessione di un progetto applicativo ha segnalato le radici predefinite di `allinea-tutti.ps1`, che nelle copie dei progetti puntano a `X:`. Lo strumento vivo del template legge già le radici da un file privato, quindi le copie si correggono con il prossimo allineamento. Misurate poi tutte le righe non di commento con `X:` nei file di codice tracciati di tutti i repository di E: (261 righe): sono esempi d'uso, tranne due casi. In projects `scripts/check_company_changes.py` aveva la radice predefinita `X:`; ora la legge da `_notes/radice-aziendale.txt`, privato, e senza quel file chiede `--source`. In home-lab-cybersec-networking i tre script Proxmox leggevano il file del token da un percorso riscritto; ora lo prendono da `PROXMOX_ENV_FILE` o da `_notes/proxmox-env.txt`, privato, ricostruito dalla copia di prima della sanatura. In my-cv `tools/latest-screenshot.ps1` era rotto da un correttore degli accenti, che aveva preso l'apice di chiusura di una stringa per un accento: corretto, e salvato con BOM perché PowerShell 5 legge come ANSI il testo UTF-8 senza BOM. La stessa rottura non c'è negli altri repository.

**Template:** nessuna

---

## 2026-12-09 - Voce 41: la sanatura aveva rotto righe di codice, riparate; voce 42 fatta

Ai controlli di chiusura del template è emerso che la riscrittura aveva cambiato codice. La regola per la prosa sulla lettera di unità dopo una preposizione non distingueva maiuscole e minuscole, e quella sui percorsi accettava una barra rovesciata prima della lettera: così `if chiave not in d:` è diventato `... in X:` nello strumento di ripresa di ogni progetto, e `\d\d:\d\d` è diventato `\d\X:\d` in due espressioni regolari di un progetto. Misura sulle punte prima e dopo di tutti i repository riscritti, file di codice per estensione: 83 righe rotte in 26 repository più il template, cioè lo strumento di ripresa (in `tools/` e nella copia dei modelli), un dato di prova di `allinea-tutti.ps1`, due espressioni regolari di diy-2way-monitors-home, uno script di home-lab-cybersec-networking e uno di retrogame-mod-pok-dev; 86 righe con un percorso di unità cambiato di proposito, quasi tutte commenti ed esempi; il resto commenti. Riparate le 82 righe nei file di lavoro con uno script che rimette la riga originale passata dalle altre regole, e controllata la sintassi di ogni file toccato; nel template corretta a mano. Le due regole ora valgono solo per la lettera maiuscola e non dopo una barra rovesciata, provate su otto casi, in tutti i 35 file di regole (copia di prima accanto). Lezione L-018 per il template: la preparazione deve elencare ogni riga di codice che la riscrittura cambia.

In my-cv `check-crescita-progetti.py` misurava una radice inesistente: ora legge le radici da `_notes/radici-progetti.txt`, privato, e senza il file misura solo la radice personale dichiarandolo (decisione del proprietario). Voce 42 fatta nel template: `presidio-segreti.py` (gitleaks con la configurazione del progetto, `--redact`, rapporto e eccezioni nel livello privato, tre regole per forma), lanciato da `chiudi` fra stage e commit e dal passo di pre-commit dei commit manuali, si ferma anche senza gitleaks; misurato sulle storie di un progetto applicativo, i nomi di variabile senza apici erano la metà dei riscontri per forma e si scartano. Controlli del template verdi.

**Template:** L-018

## 2026-12-09 - Voce 41: sanatura conclusa, nove riscritture pubblicate

Le nove riscritture rimaste sono pubblicate e verificate sul remoto: home-lab-cybersec-networking, legal-consultant, spanish-learning, diy-2way-monitors-home, my-cv, windows-status, template-claude-developing, my-wedding-day e retrogame-mod-pok-dev; con il lotto 1 sono 30 repository riscritti, più due senza riscontri e uno cancellato. La controprova indipendente sulle copie ha dato zero sostituzioni mancate su tutte e nove; restano soltanto i residui accettati (prodotti, percorso dei design system) e, in retrogame-mod-pok-dev, un nome proprio dentro un salvataggio di gioco che il proprietario ha deciso di lasciare perché non riguarda il contesto lavorativo. Al controllo finale tutti e nove coincidono con il remoto (diy-2way-monitors-home verificato dallo strumento alla pubblicazione, il controllo successivo non ha raggiunto GitHub per un timeout di rete).

Le sessioni aperte sugli stessi repository hanno committato mentre la sanatura procedeva, e ogni volta la pubblicazione si è fermata da sola senza perdere niente: my-wedding-day due volte, diy-2way-monitors-home e retrogame-mod-pok-dev una volta ciascuno, rifatti sulla punta nuova. Quattro difetti dello strumento `riscrittura-storia.py` del template, corretti nel giro: rifiutava un remoto indietro di un commit non spinto, ora lo accetta se il remoto è antenato della copia e spinge con `--force-with-lease`; un ramo presente solo sul remoto restava con la storia vecchia (my-wedding-day, due rami creati in locale prima della preparazione; verificato su GitHub che nessun altro repository ne avesse); un ramo locale indietro rispetto al remoto fermava la pubblicazione (fatto avanzare, era antenato); il riferimento `refs/original` di un vecchio filter-branch teneva viva la storia di prima in locale, ora lo strumento lo riallinea dalla copia. Il template aveva un secondo albero di lavoro fermo da ottobre, tolto dal proprietario. Restano ancore fuori storia anteriori alla sanatura in windows-status (sei schede su `7db4de7`), analog-to-digital-VHS-converter e holiday-template, da sistemare con sync-context in quei progetti. Copie di sicurezza in backup-storia, da togliere dal 2027-01-08 (voce 40).

**Template:** nessuna

## 2026-12-07 - Voce 41: chiusura immediata dei nove repository rimasti

Il proprietario chiede di concludere subito la sanatura. Lo strumento si ferma su modifiche tracciate aperte, e tutti e nove i repository ne hanno (da 1 a 98 file); quindi il proprietario committa il lavoro aperto in ciascuno senza push, poi la sessione prepara le nove riscritture, fa la controprova e consegna gli script di pubblicazione. Prima del commit, `gitleaks stdin` sulle modifiche aperte dei nove: un solo riscontro, in my-wedding-day, un alfabeto di generazione delle password segnalato come chiave generica, falso positivo. Sessioni aperte su my-wedding-day (account1) e retrogame-mod-pok-dev (account2): vanno fermate fino alla pubblicazione, altrimenti lo strumento rifiuta la testa cambiata. Le copie precedenti di my-cv (sanatura del 2026-12-04, voce 38) e di retrogame (preparazione superata) sono state rinominate nella cartella delle copie, perché lo strumento non riprepara sopra una copia già pubblicata. Da qui alla pubblicazione questa sessione non scrive file tracciati di my-cv: la cronaca prosegue in `_notes/resume-prompt.md` e si riporta qui dopo.

**Template:** nessuna

## 2026-12-07 - Voce 14 passata a blog-alessio; stato della sanatura chiarito

La voce 12 resta ferma sulla 18. Per la 14 letta in sola lettura l'impostazione delle lingue del blog: due lingue date per scontate in `routing.ts`, `otherLocale` in 19 punti, 29 confronti espliciti sulla lingua, cartelle statiche per lingua, tag dei temi tipizzati su due lingue. Decisione del proprietario: lavoro in una sessione su blog-alessio, solo interfaccia e pagine dei temi; passaggio di consegne scritto nel livello privato di quel repository. Stato della voce 41 riepilogato al proprietario: 22 repository riscritti e verificati (i 21 del lotto più skills), 2 senza riscontri, serp cancellato, 9 da fare, tutti pubblici su GitHub tranne my-wedding-day, la cui visibilità non è stata letta.

**Template:** nessuna

## 2026-12-07 - Voce 15: attestati letti, nessuna certificazione IT

Su permesso espresso del proprietario letti i sette attestati nelle cartelle di `attachments/` che li contengono, altre cartelle escluse: K-Array Certified Operator (2019), RCF Ease Focus 3 (2020), seminario Studio One (2019), tre corsi Udemy (SOLIDWORKS e Agile nel 2022, Excel nel 2023) e uno LinkedIn Learning (2022). Elenco con date e verifiche nel livello privato. Nessuno è una certificazione IT o di sicurezza; decisione del proprietario: nessuna sezione nel CV, gli attestati entrano nella pagina dei corsi tecnici di `projects` nelle tre lingue (RCF fra i seminari audio, una sezione nuova per i corsi online, link di verifica Udemy controllati con risposta 200). Su richiesta del proprietario controllato anche il resto di `attachments/`: le date del corso ISTAO nel CV sono spostate di un anno rispetto agli attestati (aprile 2022 - gennaio 2023, non 04/2023 - 01/2024) e gli attestati lo chiamano corso di alta formazione; decisione del proprietario: nome e date come negli attestati, quindi in `main.tex` «Corso di Alta Formazione in Strategia e Management» (ES «Curso de Alta Formación…», EN «Executive Course in Strategy and Management»), 04/2022 - 01/2023. Sei PDF ricompilati con `scripts/build.ps1`: le tre varianti a due colonne su una pagina, le ATS su due come prima; inventario dei link rigenerato, `Test-Anonymization.py` a zero bloccanti. Tirocinio in Elettromedia, voto della magistrale ed esame singolo di fisica restano fuori dal CV per decisione del proprietario. Commit `e72285f` in projects, uguale al remoto, sito ripubblicato: voce 15 chiusa e tolta da `tools/roadmap-items.yml`. Nella pagina dei corsi di `projects` il segnaposto della sanatura sul corso Odoo è diventato «un partner Odoo locale», senza link.

**Template:** nessuna

## 2026-12-07 - Censimento dei progetti aggiornato, nessun progetto nuovo

Il controllo di crescita segnalava 96 commit su `E:` e 8 su `D:` dopo il censimento del 2026-12-02. Letti i soggetti dei commit dal 2026-12-03 nei 23 repository segnalati più quello aziendale, esclusi allineamenti e ancore della sanatura: nessun progetto nuovo, la crescita è continuità, concentrata nell'app per matrimoni (36 commit) e nella progettazione di rete. Censimento nuovo nel livello privato, con il delta in testa e i conteggi ricontati con `git rev-list --count HEAD`; il controllo di crescita torna a zero. Il profilo professionale resta quello del 2026-12-02, già applicato a `main.tex`; la sola competenza nuova con prove è Terraform su Google Cloud. Decisione del proprietario: resta fuori dal CV e va soltanto nelle pagine del progetto sul sito `projects`, dove è stata aggiunta nelle tre lingue, frase e riga delle tecnologie; commit `8da67c2` in projects, uguale al remoto, pubblicazione del sito riuscita.

**Template:** nessuna

## 2026-12-07 - Lotto 1 della sanatura pubblicato: 21 storie riscritte sul remoto

Il proprietario ha lanciato i 21 script di pubblicazione: tutti dichiarano «pubblicato e verificato sul remoto». Controprova di questa sessione, con `git fetch` e confronto fra ramo locale e `origin`: 21 repository su 21 su `main`, testa locale uguale al remoto, zero modifiche tracciate. Ancore rimappate in 11 repository, commit delle ancore spinto in ciascuno. Due avvisi «ancora non nella mappa» sono difetti anteriori alla riscrittura e non prodotti da essa: in analog-to-digital-VHS-converter sei schede sono ancorate a un commit iniziale che esisteva nel vecchio remoto ma non era antenato della testa pubblicata (una storia precedente già riscritta), con un candidato di pari data e oggetto da verificare per contenuto; in holiday-template `current-work.md` porta un'ancora breve che non esisteva nemmeno prima. Si sistemano con `sync-context` nelle sessioni di quei progetti. Il reinstallatore degli agenti su account2 ha risposto «settings.json aggiornato» con le sessioni aperte: la correzione della scrittura sul posto funziona. Tolto serp.systems dagli elenchi privati del lotto, aggiornato il passo della voce 41, ripulito lo scratchpad.

**Template:** nessuna

## 2026-12-07 - SEO: tolta la skill propria, catalogata la suite già in uso; controprova delle 21 riscritture

Correzione della voce precedente, su obiezione del proprietario: la skill `seo-per-siti` duplicava una suite di terzi già usata in esercizio da un progetto di lavoro sul suo sito (Claude SEO, `AgriciDaniel/claude-seo`, v2.5.0 allora). Non era stata cercata prima di costruire, contro la procedura di `cerca-pacchetto`. Letta la suite alla v2.7.1 (MIT, 29 skill, 20 agenti, hook PreToolUse su lettura e scrittura di file, chiavi in `~/.config/claude-seo/`): copre tutto ciò che le fonti avevano di corretto, Indexing API e densità comprese. Nel template (nessun commit): pacchetto `seo-siti` cancellato, voce di catalogo `claude-seo` al suo posto (110 voci invariate), `riferimento-voci.json` e indice dei filoni aggiornati, `docs/filone-seo-per-siti.md` chiuso con la ragione e cinque alternative viste per descrizione e registrate come candidate fra le fonti a monte; controlli del template verdi. Nel template anche `merge-claude-settings.js`: se la sostituzione di `settings.json` fallisce con EPERM, EBUSY o EACCES riprova cinque volte e poi scrive sul posto il contenuto già verificato e lo rilegge, per l'account2 con sessioni aperte che il proprietario non può chiudere; provato su un file finto.

Controprova indipendente (scratchpad `controprova.py`, prova a vuoto ricaricata sulla copia riscritta) sulle 21 copie: restano solo categorie ammesse, cioè prodotti conservati (Bitdefender GravityZone, NinjaOne, Seeweb, OpenProject, in lettore-doc), Prodotto-A nelle sole pagine di projects, il percorso del magazzino dei design system e i nomi generici log-collector e password-manager fuori dagli apici inversi; due repository a zero. Tutti e 21 con HEAD uguale a quello della preparazione e nessuna modifica tracciata: pubblicazione consegnata al proprietario.

**Template:** nessuna

## 2026-12-07 - Skill SEO nel template dal materiale di serp.systems

Su mandato del proprietario il materiale SEO di serp.systems-full-early_mvp è diventato una skill del template, e il progetto si toglie dal disco. Lette le quattro guide di un forum SEO, procurate dal proprietario come PDF perché il sito rifiuta il recupero automatico, solo nel primo messaggio, e il post di Reddit sul RAG per un blog SEO, da tre schermate. Verificate sulla fonte primaria sei pagine di Google Search Central da un subagent: norme anti-spam, Indexing API (solo JobPosting e BroadcastEvent), contenuti generati con l'AI, testo dei collegamenti, contenuti utili (nessuna lunghezza preferita), idoneità a Google News (automatica). Nel template (nessun commit): pacchetto `seo-siti` con la skill `seo-per-siti` (`SKILL.md` e `RIFERIMENTO.md`, con la tabella delle tecniche vietate e la norma accanto, e i miti smentiti), `README.md` del pacchetto con l'estensione del consulente SEO sul proprio sito, documento del filone `docs/filone-seo-per-siti.md` con le fonti valutate e citate per indirizzo, riga di catalogo (110 voci), riga dell'indice dei filoni, voce di `riferimento-voci.json`, indici derivati rigenerati; `chiudi -SoloControlli` del template verde. Le copie scaricate delle fonti sono state cancellate dopo la lettura, come chiesto; nessuna copia conservata altrove.

**Template:** nessuna

## 2026-12-07 - Agenti reinstallati; serp.systems fuori dai progetti, materiale SEO non recuperato

Installatore degli agenti applicato dal proprietario (`scripts/Agenti.ps1 installa` del progetto di stato della macchina): hook della cassetta presente in `settings.json` di account1 e account3 (2 occorrenze ciascuno, contate con grep), assente in account2, dove la sostituzione del file è fallita con EPERM sul rename (file non in sola lettura, nessun temporaneo rimasto, originale intatto); da rilanciare. Codex: `AGENTS.md` riscritto sui tre account.

Decisione del proprietario: serp.systems-full-early_mvp non ha remoto e non è più un progetto da considerare, né per il CV né per la riscrittura (già saltato dalla preparazione per l'assenza di `origin`); se ne tiene solo ciò che serve a un sito, come possibile skill di SEO per il template. Misura del contenuto proprio, fuori dal template: descrizione del SaaS, un'idea di consulente SEO in-app, quattro collegamenti a discussioni di un forum SEO e un collegamento a un repository GitHub non raggiungibile. Il sapere SEO non sta nel repository ma nelle quattro discussioni: rifiutano il recupero automatico (403 su tutte e quattro); il recupero da riga di comando e dall'archivio pubblico è stato negato dal classificatore dei permessi e non è stato aggirato. Fonti non lette, nessuna skill scritta.

**Template:** nessuna

## 2026-12-07 - Iscrizione alla cassetta fra sessioni anche fuori dal comando di avvio

Causa misurata: una sessione si iscriveva alla cassetta solo passando da `Avvia-Claude.ps1` o `Avvia-Codex.ps1`, attraverso `Posta-Sessioni.ps1`; la sessione Codex su diy-2way-monitors-home è aperta dall'estensione di VS Code (`"source":"vscode"` nel suo registro) e non era iscritta, mentre le cinque iscritte erano partite da terminale. Nel template (nessun commit): nuovo `agenti-terminale/tools/posta-hook.py`, che iscrive all'apertura e congeda alla chiusura, ricava il nome del partecipante dall'identificativo della sessione (una ripresa non duplica), non fa niente se il comando di avvio ha già iscritto la sessione o fuori da un progetto del template, e registra il PID del client risalendo i processi padre (sui processi reali ha trovato il PID di questa sessione, 60396); 8 prove verdi. Claude Code: `merge-claude-settings.js` aggiunge alle impostazioni di account un hook SessionStart `startup|resume` e mette il congedo prima del wipe in SessionEnd, conservando gli altri hook dell'utente (provato due volte su un file finto: la seconda corsa non cambia niente); `Installa-Claude.ps1` copia `posta-hook.py` e `posta-sessioni.py` nella cartella degli hook di account. Codex: `codex-ponte.py` chiama lo stesso strumento all'apertura (26 prove verdi); il congedo in Codex resta affidato alla fine del processo, perché attivare SessionEnd chiederebbe di riapprovare gli hook in ogni progetto, limite dichiarato nella riga `avvio` della matrice di parità. Istruzioni di CLAUDE.md e AGENTS.md aggiornate; `verifica-parita.py --esegui` con 0 problemi, `chiudi -SoloControlli` del template con «Controlli verdi». La cassetta reale non è stata toccata dalle prove. Per avere effetto: `Installa-Claude.ps1` lanciato dal proprietario per le impostazioni di account, e l'allineamento dei progetti per il ponte nuovo.

**Template:** nessuna

---

## 2026-12-07 - Consegna alla sessione di diy, preparazione delle riscritture a lotti

Le due sessioni Codex che il registro dava vive su diy-2way-monitors-home sono una sessione sola e un suo subagent, partito alle 10:03 e finito subito, che il demone di VS Code tiene nell'elenco. Quella sessione non è registrata nella cassetta della posta fra sessioni, quindi la consegna è un file privato nel suo `_notes/` (`DA-MY-CV-2026-12-07-design-system.md`): commit del lavoro aperto, passaggio al design privato con la stessa corrispondenza di colori e caratteri delle regole di storia, rinomina del modulo dei caratteri e dell'intestazione LaTeX, rigenerazione di figure e PDF dai generatori, verifica finale con `git grep`, e nessuna scrittura fra il commit e la pubblicazione della riscrittura. Preparazioni: una prima corsa lanciata con le regole comuni al posto di quelle per repository è stata fermata prima di produrre copie, perché avrebbe lasciato fuori la regola su Prodotto-A e l'eccezione di projects. Le preparazioni non pubblicate del 2026-12-04 con HEAD superato (analog-to-digital-VHS-converter, e-scooter-diagnosys) sono state spostate in `_preparazioni-superate-20261204/` della cartella di backup. `prepara` rifiuta un albero con modifiche tracciate aperte, quindi restano fuori home-lab-cybersec-networking, legal-consultant, spanish-learning, my-wedding-day e retrogame-mod-pok-dev; restano fuori anche template, my-cv e windows-status, che hanno lavoro non committato di questa sessione, e diy, che aspetta il passaggio al design privato. Gli altri 22 si preparano uno per uno con il proprio file di regole.

**Template:** nessuna

---

## 2026-12-07 - Installatore dei design system applicato; regole del brand per la storia

Il proprietario ha lanciato `Installa-DesignSystem.ps1 -Applica`: verificato un solo blocco di istruzioni in tutti e sei gli account con entrambi i design system, il magazzino di macchina con i due pacchetti e quello dell'organizzazione identico alla sorgente, la variabile utente `DESIGN_SYSTEMS_DEPOSITO` impostata, e `craft-documento` che su skills sceglie da sé il design privato dal magazzino. Il generatore delle regole private ha una categoria nuova, i valori del brand dell'organizzazione: tredici colori distintivi, le famiglie di caratteri e il prefisso dei token, mappati sul design privato (245 regole comuni; provate a campione, un esadecimale dentro una stringa più lunga resta intatto). La credenziale del pannello non si trova più nella storia di skills, che è già riscritta, quindi il generatore ne conta zero righe. diy-2way-monitors-home non è stato toccato: due sessioni Codex risultano aperte su quel repository, con quindici file modificati e due nuovi non committati. Il suo ristilizzamento va fatto prima della riscrittura, perché la regola sul nome dell'organizzazione renderebbe non importabile il modulo Python che porta quel nome.

Prova a vuoto ripetuta con le 245 regole su tutti i repository: le sostituzioni salgono soprattutto in diy-2way-monitors-home (1423, 80 file correnti) per i colori delle figure, negli altri crescono di qualche decina per i file di analisi-codice arrivati dal template. Dopo le regole restano soltanto i prodotti tenuti, Prodotto-A e le pagine aziendali di projects (ammessi), il nome generico di una guida in pw-manager, il percorso dei profili di stile e un nome di allenatore in un salvataggio di gioco, nessuno dei quali è un riferimento al contesto lavorativo.

**Template:** nessuna

---

## 2026-12-07 - skills pubblicato; design system fuori dai repository pubblici

Il proprietario ha pubblicato la riscrittura di skills; il remoto è stato verificato allineato, con zero occorrenze della credenziale e del nome dell'organizzazione. Censimento dei valori di design in tutti i repository (`git log -G` e `git grep` sulla punta): i colori, i caratteri e i token del brand dell'organizzazione stavano in due file della skill analisi-codice del template, propagati in 30 repository, e in 22 file di diy-2way-monitors-home; la palette privata del proprietario sta nel template, nel CV e nel CSS dei siti skills e projects, dove per decisione del proprietario resta (ADR-022). Nel template (nessun commit): `documento.css` usa un vocabolario neutro `--ds-*` con il design privato come ripiego, e il componente a fisarmonica di `documento-genera.py` non porta più colori del brand; il generatore carica il `documento-ponte.css` del tema, che collega i token di un design system a quel vocabolario (24 prove verdi, fra cui una che sul foglio vecchio scatta); `craft-documento.py` prende lo stile predefinito dal magazzino di macchina (`DESIGN_SYSTEMS_DEPOSITO`, altrimenti `~/.design-systems`) e accetta in `.claude/craft-stile.json` di un progetto `{"design_system": "<nome>"}` (12 prove verdi); i due file di stile privati sono usciti dal pacchetto; documentazione e skill aggiornate, parità Codex rigenerata, `chiudi -SoloControlli` del template con «Controlli verdi». Nella parte non versionata del template, `_notes/design-systems/`, ci sono i due pacchetti: quello dell'organizzazione, copiato identico dal magazzino di macchina, e quello privato, con il proprio ponte e un `SKILL.md`. In windows-status (nessun commit) `Installa-DesignSystem.ps1` senza argomenti serve tutti i pacchetti di quella cartella, riallinea per contenuto un pacchetto già depositato, imposta la variabile `DESIGN_SYSTEMS_DEPOSITO` e scrive un solo blocco di istruzioni di account che elenca tutti i design system con la regola di scelta per progetto, perché con il marcatore unico l'ultimo pacchetto installato sovrascriveva il blocco degli altri. Verifica in sola lettura riuscita su entrambi i pacchetti; la prova con `-Applica` su un magazzino finto è stata fermata dal classificatore dei permessi, perché avrebbe cambiato la variabile utente, e resta da fare.

**Template:** nessuna

---

## 2026-12-07 - Sanatura di skills preparata e verificata sulla copia

`riscrittura-storia.py prepara` su skills con le regole private e `--consenti-punta`: 21 occorrenze tolte, 9 commit invariati, punta cambiata solo nelle sostituzioni; copia mirror e copia riscritta nella cartella di backup fuori dai repository. Controprova indipendente con la prova a vuoto sulla copia riscritta: zero sostituzioni residue, e restano soltanto i prodotti tenuti per decisione del proprietario (NinjaOne, OpenProject, Bitdefender GravityZone, Seeweb); la credenziale del pannello e il nome dell'organizzazione non compaiono in nessun commit della copia. La pubblicazione, che riscrive il remoto, resta al proprietario con lo script generato da `prepara` nella cartella di backup; le copie si tolgono dal 2027-01-06.

**Template:** nessuna

---

## 2026-12-07 - Segnaposto approvati, generatore di architettura anonimizzato

Il proprietario ha approvato i segnaposto della sanatura e lasciato il percorso generico della cartella dei profili di stile (ADR-022, precisazione del 2026-12-07). Correzione a un'affermazione del giro precedente: `tools/extract-ecosystem.py` non riscriveva i nomi delle cartelle di lavoro, che conta senza leggerli, ma portava cablata la lettera dell'unità nel codice, nelle etichette del grafo e nell'uscita JSON. Ora legge la radice da `MYCV_RADICE_LAVORO` o da `_notes/radice-lavoro.txt` (privato, ignorato da git) e scrive solo l'etichetta neutra; senza radice il nodo sparisce invece di inventare un conteggio. Rigenerata la regione di `architecture.md` (che ha assorbito anche la deriva del conteggio dei link del CV, 52 bersagli e 67 URL scesi a 51 e 66 dopo la rimozione del link all'account GitHub di lavoro) e neutralizzate le quattro menzioni in prosa. Verifiche: `extract-ecosystem.py --check` allineato, `session-check.sh` uscita 0, `md-unwrap.py --check` 0 da modificare, `Test-Anonymization.py` 0 bloccanti.

**Template:** nessuna

---

## 2026-12-04 - Sanatura: regole per categoria e prova a vuoto su tutti i repository

Scritto nel layer privato il generatore delle sostituzioni (`_notes/sanatura-strumenti/genera-regole.py`): 230 regole comuni per categoria, cioè segreti, caselle e domini, organizzazione, persone, luoghi, fornitori, cliente, rete, unità e cartelle di lavoro, più un file per ciascuno dei 34 repository con le eccezioni (in my-cv esenti `main.tex`, i PDF e la scheda dei link; in projects il nome del prodotto si toglie solo dai file arrivati dal template). La prova a vuoto (`prova-a-vuoto.py`, sola lettura, stessa funzione `applica` della riscrittura) misura per repository le occorrenze sostituite nella storia e nei messaggi, i file correnti che cambiano e ciò che resta dopo le regole. Esito con 228 regole: da 0 (real-estate, sync-dev) a circa 800 sostituzioni per repository, nessun residuo nei metadati degli autori. Restano soltanto i prodotti che il proprietario ha deciso di tenere (OpenProject, NinjaOne, Seeweb, Bitdefender GravityZone), il nome del prodotto nelle pagine di projects, ammesso, il percorso generico di profilo `.design-systems` e una cartella di lavoro citata fra apici inversi nel README degli strumenti del template, coperta da una regola aggiunta dopo e verificata sul solo template (restano OpenProject e `.design-systems`). Aperti per il proprietario: rilettura dei segnaposto, il generatore `extract-ecosystem.py` di my-cv che riscriverebbe in `architecture.md` i nomi delle cartelle di lavoro, e la scelta su `.design-systems`. Nessun repository è stato toccato.

**Template:** nessuna

---

## 2026-12-04 - Cartella temporanea di prova tolta, pulizia completa

Un debug dello strumento di riscrittura, scritto in sessione con `tempfile.mkdtemp` senza cartella indicata, aveva lasciato un repository di prova nella Temp di sistema, fuori dallo scratchpad e quindi fuori dalla portata di `pulisci-scratchpad.py`. Su richiesta del proprietario, che vuole tolto ogni temporaneo non utile allo storico, la cartella è stata tolta dopo averne verificato il contenuto (solo repository e copie di prova). Controllato che non restino altre cartelle `sanatura-*` dagli autotest, che si puliscono da sé. Scratchpad vuoto. La prescrizione per il futuro è L-017.

**Template:** L-017

---

## 2026-12-04 - Template sanato nei file correnti, regole per percorso nello strumento di riscrittura

File correnti del template, su 51 file. Lettere di disco negli esempi, nelle prove e nei commenti portate su segnaposto `X:` e `Y:`, compresi i prefissi degli slug; il nome di un progetto in un commento del wipe e una cartella con accento in `Installa-Comandi.ps1` tolti; i racconti con fatti dell'organizzazione di lavoro (numero di repository coinvolti, un collega) riscritti senza numeri e persone. Il lessico che descrive l'assetto del proprietario, cioè progetti, repository, macchine e design di lavoro, dice «di lavoro» in diciotto file; il lessico generale (strategia d'impresa, licenze, laboratorio di sicurezza) resta. Il dominio di prova degli strumenti di identità diventa `lavoro.example` e il modello di stile `design-system-lavoro.esempio.json`. `allinea-tutti.ps1` non ha più le radici cablate: le legge da `_notes/allineamento/radici.txt` del template, privato, e senza quel file si ferma; derivarle dai dischi fissi dava tre radici dove le vere sono due (L-016). Inventario dei termini privati sull'albero di lavoro del template, 740 file: restano cinque righe su OpenProject, prodotto che per decisione resta. Controlli di chiusura del template verdi dopo la rigenerazione di `docs/RIFERIMENTO.md`, `docs/COME-SI-USA.md` e `docs/guida-grafica.html` e la rinomina dello strumento in matrice di parità, fonti a monte, lezioni recepite e README.

`riscrittura-storia.py`: righe `esente:<schema>` e `in:<schema>::<regola>` nel file delle sostituzioni. Con regole per percorso i contenuti passano dal `--file-info-callback` di git-filter-repo, che chiama la stessa `applica` della verifica, e i messaggi seguono le sole regole globali da un file temporaneo tolto subito; `conta_residui` conta ogni riga con le regole del percorso del suo diff. Autotest verde con un caso nuovo: file esente intatto in tutta la storia, regola limitata a una cartella, messaggio riscritto, punte identiche. Docstring senza i fatti di lavoro. Nessun commit: il template si committa quando la sanatura è stabile.

**Template:** L-016

---

## 2026-12-04 - gitleaks registrato nel filone sicurezza del template, windows-status aggiornato

In windows-status la sezione 8 di `scripts/Controlla-Salute.ps1` segnala gitleaks assente e ogni configurazione globale (variabili `GITLEAKS_CONFIG` e `GITLEAKS_CONFIG_TOML` a qualunque livello, file nel profilo utente), provata con e senza la variabile; il doc 09 porta la voce con installazione, hash, precedenza e ripristino. La chiusura di windows-status resta ferma su `fix-accents.py` per otto strumenti arrivati dal template il 2026-11-05, preesistenti e non toccati: provati file per file, i quattro file modificati nell'albero sono puliti. Nel template il censimento del filone sicurezza ha la famiglia 7, segreti nei repository, con gitleaks e la modalità `secret` di Trivy, la misura sulle due tecniche e la ricetta di configurazione per progetto; `docs/FILONI.md` e l'intestazione del filone dicono sette famiglie, e `docs/attese-dai-filoni.json` registra l'attesa di my-cv sullo strumento di progetto, voce 42.

**Template:** L-015

---

## 2026-12-04 - gitleaks installato e confrontato con lo scanner per forma

Su decisione del proprietario è installato gitleaks 8.30.1 (winget, CLI con licenza MIT, nessun account: la chiave di licenza serve solo alla GitHub Action dalla v2 sui repository di un'organizzazione). Eseguito con valori oscurati sull'intera storia dei 38 repository di E:: 1.863 riscontri in cinque repository, riletti per regola e file. Nessun segreto vero: chiavi bibliografiche scambiate per chiavi API (1.842), alfabeti di generazione delle password, chiavi pubblicitarie e configurazioni web pubbliche per costruzione, l'intestazione standard di un JWT troncata in un esempio e un segnaposto in un esempio curl. gitleaks non ha visto la credenziale scritta in prosa del 2026-12-04, che lo scanner per forma aveva visto; lo scanner per forma non ha visto l'assegnazione con prefisso di variabile che gitleaks ha visto. Ne segue il disegno del presidio del template: gitleaks per token e chiavi, regole per forma per le credenziali in prosa, elenco locale delle eccezioni accertate, e chiudi che si ferma su un riscontro e non dichiara verde se gitleaks manca (voce 42).

File toccati: `.claude/memory/progress.md`, `tools/roadmap-items.yml`.

**Template:** L-015

---

## 2026-12-04 - Credenziale esposta tolta dal sito, scansione per forma sull'intera storia

La credenziale esposta nel repository pubblico delle competenze era quella del pannello di un server cloud del contesto lavorativo, entrata il 2026-08-03 con un contenuto estratto da un documento e copiato alla lettera: il sanitizzatore aveva tolto nome host e indirizzo, che conosceva, e lasciato utente e password. Il proprietario ha ruotato le credenziali e ha pubblicato un commit che toglie il paragrafo dal file corrente e dal sito; la storia si sana con il resto della voce 41.

Scansione delle credenziali per forma, in sola lettura, sulle righe aggiunte da ogni commit di tutti i 38 repository di E:, con regole per chiavi private, token dei principali servizi, URL con utente e password, assegnazioni a nomi di segreto e frasi di accesso con utente e password; valori sempre mascherati nel rapporto privato. Righe 581, rilette per classe: oltre alla credenziale già nota, nessuna credenziale vera; il resto sono segnaposto, dati di prova, password generate a runtime e configurazioni web pubbliche per costruzione. Lo scanner è a espressioni regolari e non sostituisce uno strumento dedicato, che va scelto per il presidio permanente (lezione L-015).

File toccati: `.claude/memory/progress.md`, `.claude/memory/lezioni-template.md`.

**Template:** L-015

---

## 2026-12-04 - Inventario della sanatura completa e CV senza l'account di lavoro

Il proprietario ha deciso che il CV conserva il link al sito del datore di lavoro, un progetto che ha sviluppato, e perde quello all'account GitHub di lavoro: tolta la riga da `main.tex`, ricompilati i sei PDF (a due colonne in una pagina, ATS in due come prima), verificato sul testo e sulle annotazioni dei PDF che l'account non c'è e il sito sì, rigenerato l'inventario dei link.

Inventario in sola lettura sui 37 repository personali di E:, storia intera (righe aggiunte da ogni commit, messaggi, autori, nomi di file e rami) più i file correnti, con 316 termini presi dalle mappe private di anonimizzazione e dall'elenco delle categorie; esclusi il contenuto del CV e i binari, contati a parte. Righe trovate 9.677, rumore riconoscibile tolto 994; restano riscontri in 34 repository su 37. Circa settanta righe per repository arrivano da file propagati dal template, quindi il template va sanato per primo nei file correnti, altrimenti ogni allineamento li ripropaga. Il riscontro più grave: un repository pubblico contiene in un file corrente le credenziali di accesso a un pannello di un servizio del contesto lavorativo; segnalato al proprietario per la rotazione, che precede ogni altra operazione. Il dettaglio per repository sta nel livello privato.

File toccati: `main.tex`, i sei PDF del CV, `.claude/context/external-links.md`, `.claude/context/external-dependencies.md`, `.claude/memory/decisions.md`, `.claude/memory/progress.md`.

**Template:** nessuna

---

## 2026-12-04 - ADR-022: sanatura completa prima di ogni nuova pubblicazione

La sanatura della voce 38 era parziale: ha cercato tre famiglie arrivate dal template, mentre nei file tracciati di my-cv restavano riferimenti al contesto lavorativo, e i testi sostitutivi lo richiamavano. Il proprietario ha deciso (ADR-022) un inventario completo prima di ogni nuova riscrittura, una sola riscrittura per repository e il blocco permanente nel controllo di `chiudi`; il contenuto del CV resta l'unica eccezione. L'elenco delle categorie sta nel livello privato, in attesa che il proprietario lo completi; la voce 38 è sospesa e assorbita dalla 41.

File toccati: `.claude/memory/decisions.md`, `.claude/memory/progress.md`, `tools/roadmap-items.yml`.

**Template:** nessuna

---

## 2026-12-04 - Voce 38: my-cv sanato, strumento da correggere prima degli altri

Il proprietario ha lanciato i due script di pubblicazione. my-cv è sanato: storia riscritta sul remoto, zero occorrenze delle cinque forme nella storia locale, commit `4293c2a` con nove ancore delle schede e il commit di riferimento dell'indice rimappati, `verifica-schede` a zero difetti; l'impronta di ripresa è rimappata, e `verifica-ripresa` segnala come nuovo il solo commit delle ancore. Lo strumento aveva già corretto il nome dello script di pubblicazione, che portava la sola data (template `4af90df`).

Dei 16 repository dello script, il primo si è fermato a metà pubblicazione e gli altri 15 non sono partiti; i dettagli stanno nel livello privato. La corsa ha mostrato tre difetti dello strumento, corretti in una versione pronta da mettere nel template: una pulizia differita affidata a un avvio automatico, sostituita da un comando `rimuovi` che il proprietario lancia con un promemoria datato (voce 40, dal 2027-01-03); una pubblicazione interrotta che non si poteva riprendere; e, emerso rileggendo il codice, una `prepara` rilanciata su un repository con HEAD cambiato che cancellava la copia mirror per rifarla, cioè su una pubblicazione interrotta l'unico backup. Ora si ferma, e l'autotest lo prova. Nessuna `prepara` è ripartita.

File toccati: `.claude/memory/progress.md`, `.claude/memory/lezioni-template.md`, `tools/roadmap-items.yml`.

**Template:** L-013, L-014

---

## 2026-12-04 - Voce 38: misura, decisioni, strumento nel template, 16 copie pronte

Il proprietario ha chiesto di fare la voce 38 adesso, di passare le lezioni al template e di aggiornare gli hash delle ancore dopo la riscrittura. Misura rifatta con lo stesso metodo del 2026-12-03, cioè righe aggiunte o tolte nella storia delle cartelle di E: con remoto personale: 25 repository invece di 28, perché home-lab e spanish-learning sono già sanati e discoteca-api non c'è più. Le righe si dividono in tre famiglie arrivate dal template e in contenuto proprio dei progetti, che resta fuori (ADR-021, dettaglio nel livello privato). Il proprietario ha scelto le tre famiglie insieme e lo strumento nel template. Le copie vanno in una cartella della postazione fuori da E: e dalle cartelle sincronizzate, e si rimuovono al primo avvio dopo trenta giorni, solo se la pubblicazione è verificata. L'etichetta «Tesi:» della variante ATS resta com'è.

Strumento: `.claude/templates/tools/sanatura-storia.py` nel template, non ancora committato. Due correzioni nate dall'autotest. La prima: la verifica che confrontava la punta del ramo con le sostituzioni applicate a mano passava anche con una regola troppo larga, perché è la stessa operazione due volte; ora la punta deve restare identica, salvo `--consenti-punta`. La seconda: git-filter-repo toglie il remoto origin dalla copia, e in una copia mirror spariscono anche i refs/remotes, quindi i confronti si fanno su rami e tag. Oltre alle ancore delle schede e al commit di riferimento dell'indice, lo strumento rimappa l'impronta di `verifica-ripresa` nel file di ripresa privato, che altrimenti la sessione successiva leggerebbe come storia riscritta. Autotest verde, ruff a zero, `chiudi -SoloControlli` del template verde dopo aver censito git-filter-repo fra le fonti a monte e rigenerato RIFERIMENTO e COME-SI-USA.

Corsa `prepara` su 16 repository puliti: tutti pronti, fra 13 e 35 occorrenze tolte ciascuno, numero di commit invariato, punte identiche; copie e script di pubblicazione nella cartella di backup, che pesa 660 MB. Fuori dalla corsa: my-cv, che ha questa voce da committare; legal-consultant, pw-manager, telegram-drive-secure-fork e windows-status, che hanno modifiche aperte; diy-2way-monitors-home e my-wedding-day, che hanno modifiche aperte e righe anche nei file correnti; blog-alessio, che ha il nome del repository aziendale in `.claude/context/current-work.md`; il template, da decidere a parte. Annotato: `pulisci-scratchpad.py` del template non rimuove i file in sola lettura degli oggetti git.

File toccati: `.claude/memory/decisions.md`, `.claude/memory/progress.md`, `tools/roadmap-items.yml`; nel template `sanatura-storia.py`, `tools/README.md`, `parita-client.json`, `fonti-a-monte.json` e `.md`, `docs/RIFERIMENTO.md`, `docs/COME-SI-USA.md`.

**Template:** L-012; L-010 e L-011 attuate da sanatura-storia.py nel template a f1c265a e registrate come recepite nello stesso giro

---

## 2026-12-04 - Variante ATS rivista a video: niente grafico, niente voci spezzate

Il proprietario ha aperto il PDF ATS italiano e ne ha mandato tre schermate. Avevano due difetti. Il primo: la voce della magistrale si spezzava fra le due pagine, con titolo e ateneo in fondo alla prima e date e tesi in cima alla seconda. Il secondo: il grafico di «Una giornata tipo», che in estrazione dà solo etichette sparse. Correzioni in `main.tex`, solo con `\CVats` a 1. Ogni `\cvevent` chiede prima cinque righe libere con `\cvatsneedspace`, che riscrive il `\needspace` del pacchetto omonimo con le primitive del nucleo, perché TinyTeX qui non ha `needspace.sty`. La sezione del grafico sta dentro `\ifnum\CVats=0`. Misura con `pdftotext -layout` sui tre PDF ATS: la prima pagina finisce ora con la voce intera della triennale e la seconda si apre con il titolo del master ISTAO; nel PDF ATS italiano «giornata» e «Sonno» compaiono 0 volte, nel PDF italiano a due colonne «Sonno» compare 1 volta. Pagine: ATS 2, a due colonne 1, in tutte e tre le lingue. Resta l'etichetta «Tesi:» seguita dalla sola icona del link, che in ATS si legge come un'etichetta vuota: non toccata, da decidere.

File toccati: `main.tex`, i sei PDF, `.claude/memory/progress.md`.

**Template:** nessuna

---

## 2026-12-03 - Voce 17 chiusa: variante ATS a colonna singola

main.tex accetta \CVats: a 1 rende neutri paracol e \switchcolumn, e il contenuto scorre in una colonna sola (ADR-020). Il primo tentativo ridefiniva \switchcolumn con \renewcommand e falliva, perché il comando esiste solo dentro l'ambiente paracol: ora si definisce con \def. build.ps1 e build.sh producono sei PDF, le tre varianti a due colonne di una pagina e le tre ATS di due pagine, cv-sopranzi-alessio-{en,it,es}-ats.pdf, versionate in radice e ammesse per nome in .guardia-pubblicazione.json. guardia-cv.py fermava i tre PDF nuovi come eccezioni invecchiate perché non ancora tracciati: ora un ammesso presente su disco è un candidato al commit, e resta riscontro solo se manca anche dal disco. Misura, con pdftotext -layout sulla versione italiana: 43 righe con le due colonne affiancate nel CV a due colonne, 10 nella variante ATS (le date allineate a destra). Aggiornati CLAUDE.md, STACK.md e deployment.md.

**Template:** nessuna

---

## 2026-12-03 - Voce 36 chiusa: Obsidian di cartella-lavoro-1 allineato al template

Chiusa la sessione su cartella-lavoro-1 (processo verificato assente, albero pulito), il suo .gitignore ignora ora .obsidian/ e _vault/ come il template, e .obsidian/app.json esce dall'indice con git rm --cached, consegnato al proprietario. Il file resta su disco con le stesse impostazioni, quindi il vault alla radice continua a funzionare; la ragione e il passaggio sono scritti nel work-log di cartella-lavoro-1, i cui controlli di chiusura sono verdi.

**Template:** nessuna

---

## 2026-12-03 - Voci 25 e 27 chiuse: sei pagine aziendali anonime

Su autorizzazione del proprietario il lavoro è proseguito nella conversazione principale, senza subagent, dopo che la riserva sul limite d'uso li aveva negati. Lette dei sei progetti aziendali solo le parti necessarie (README o CLAUDE.md, date e conteggio dei commit, autori, tecnologie verificate nel codice, misure scritte nei loro documenti), e scritte in E:/projects/docs/company sei pagine nelle tre lingue con il modello _template.md, più le righe nei tre indici: verifica di qualità delle traduzioni con LLM locali e via API, collettore degli accessi degli amministratori di sistema, benchmark di LLM locali su GPU, analisi dei dati commerciali con lead nel CRM (descritta come non in sola lettura, come chiesto dal proprietario, e con il collega che vi lavora senza nome), attestazione crittografica d'integrità (dichiarata prototipo di una proposta non adottata), acquisizione documentata di conversazioni (lo strumento, mai un caso). Nessun nome dell'azienda, del cliente, dei fornitori, di persone, host o indirizzi: verificato con una ricerca dei nomi riservati, che ha trovato soltanto un falso positivo in una pagina già esistente. La domanda C13 si chiude senza modifiche, perché la pagina di fiscal-toolkit già omette i dettagli personali.

**Template:** nessuna

---

## 2026-12-03 - Voce 39 chiusa: generatore delle pagine personali allineato a GitHub

Tre derive trovate rilanciando scripts/update_personal_projects.py in E:/projects. Il doppione di template-claude-developing veniva da E:/template-vulnerabilita-runtime, che ha lo stesso remoto: il generatore ora salta una cartella il cui repository è già stato contato (provato: SKIP stampato, indice a 33 progetti). home-recording-training-mixing-setup non esiste più su GitHub né su E:, eliminato dal proprietario: tolti testi, metadati, categoria e pagine. e-scooter-diagnosys e sync-dev entrano su decisione del proprietario, con testi nelle tre lingue scritti leggendo i loro README e il codice; le tecnologie di e-scooter sono state lette dagli import (RapidOCR, grafici SVG, PDF con chrome-headless-shell) dopo una prima stesura sbagliata. Per sync-dev verificato che la storia non contenga numeri di serie reali né percorsi della postazione. Il limite anonimo dell'API di GitHub era esaurito: il generatore gira con il token dell'account personale letto da gh, senza cambiare l'account attivo. Su richiesta del proprietario di tenere allineati tutti i livelli, censimento e profilo privati portano un paragrafo di aggiornamento; il CV non nomina nessuno dei tre progetti.

**Template:** nessuna

---

## 2026-12-03 - Voce 37 chiusa: corso di dizione e luogo del workshop

Risposte del proprietario su C28: nel video finale del corso di dizione recita un testo di cui aveva scritto soltanto la traccia, come esercizio pratico; il workshop EFT si indica a Fano. Le tre pagine humanities di E:/projects correggono la frase rotta e aggiungono il luogo, commit del proprietario 1e2ead5. La voce 37 esce dalla roadmap; la sua parte sulle pagine aziendali passa nel passo della voce 27.

**Template:** nessuna

---

## 2026-12-03 - Voce 37: correzioni di date e fatti nelle pagine dei progetti

Riportate in E:/projects le risposte del proprietario alle domande C15-C28 dell'audit, nelle tre lingue. C15 e C26 dicono il corso, Ingegneria delle telecomunicazioni, e che il progetto MIMO appartiene alla magistrale (pagina e indice accademico). C17 nomina il collaboratore di harmonic-tension-vst3 con il link fornito dal proprietario. C21 e C23 passano a «in corso» (legal-consultant senza data di fine, con l'obiettivo degli studi legali; pw-manager in uso, servizi gratuiti, master password ad alta entropia, dato ricavato dalla documentazione privata del progetto). C24 porta l'inizio di sony-xperia al 2025. C27 riscrive lo spot EOLO come progetto accademico del corso di music production del Politecnico, 09-12/2019, invece di lavoro su commissione. C28 dà allo spettacolo teatrale il periodo 06/2026. C25 e il workshop EFT erano già corretti. Commit del proprietario in projects: 97b9380.

Il generatore delle pagine personali, rilanciato per rigenerare le pagine, ha prodotto anche modifiche estranee: home-recording-training-mixing-setup non più trovato, un doppione di template-claude-developing nell'indice, due repository nuovi da categorizzare. Non sono state tenute: indici e pagine ripristinati, e le tre righe d'indice della voce corrette a mano. La deriva è la nuova voce 39. Restano della 37 la frase rotta del corso di dizione e le pagine aziendali.

**Template:** nessuna

---

## 2026-12-03 - Voce 33: app-cross-training reso privato e anonimizzato

Il repository esisteva già ed era pubblico, con nome e cognome della persona che ha avuto l'idea e il marchio della sua attività nei file tracciati. Reso privato con l'account personale di gh (verificato PRIVATE, ritorno all'account aziendale); persona sostituita con Persona-A e marchio con un nome generico in 14 file di documentazione, dati e codice, mappa in _notes/.anonymization-map.md del progetto; il materiale originale di terzi in sorgenti/ è ora ignorato; ricerca del nome sui 61 file da committare: nessun riscontro. In projects la pagina dichiara il repository privato. La voce 34 resta al template (L-007).

**Template:** nessuna

---

## 2026-12-03 - Voci 30 e 35 chiuse: storie sanate committate, controllo sulla crescita dei progetti

Commit del proprietario: spanish-learning 8e13503, home-lab 53803db, my-cv 722f618; cartella locale di paypal-transaction-data rimossa. Voce 30 tolta dalla roadmap; i backup mirror restano sulla postazione fuori da E:, le copie di lavoro nello scratchpad sono tolte. Nuovo `tools/check-crescita-progetti.py` nel controllo di apertura (voce 35): conta i commit dopo la data del censimento privato nei repository di primo livello di E: e X:, esclusi quelli di allineamento del template, e avvisa oltre 30 commit per repository, per un progetto nuovo o per un censimento di più di 45 giorni; dei progetti di X: stampa solo numeri. Misura del 2026-12-03: 18 commit su E: e 3 su X: dopo il censimento del 2026-12-02, nessun avviso; con soglie a 1 e 0 avvisa ed esce 1; due secondi e mezzo. Senza l'esclusione dei commit di allineamento i commit su E: erano 44, quasi tutti passate del template. In spanish-learning chiudi ha segnalato l'assenza di _notes/RESUME-PROMPT.md, non bloccante.

**Template:** nessuna

---

## 2026-12-03 - Voce 30: storie pubblicate, ancore rimappate

Il proprietario ha lanciato lo script corretto (la prima corsa si era fermata prima del push su un errore di PowerShell 5 con 2>$null): home-lab a 1bf1151 e spanish-learning a e4bbbb8 su GitHub, zero residui nella storia, profilo del learner presente su disco e ignorato. Le ancore delle schede puntavano ai commit di prima: rimappate con la commit-map di filter-repo, 12 schede in home-lab e 6 in spanish-learning, zero difetti in verifica-schede. In spanish-learning trattini normalizzati con lo strumento del progetto e perimetro di 14 file che lascia fuori .mcp.json e la sua copia di prima della separazione dei vault. In home-lab chiudi resta fermo su lint-doc-references per un riferimento di AGENTS.md generato dal template a un file assente, difetto anteriore: commit con comandi manuali dei soli 12 file delle schede.

**Template:** L-011

---

## 2026-12-03 - Voce 30: storie di home-lab e spanish-learning sanate su copia

Il template toglie dal registro le cartelle sparite (Pota-Registro in allinea-tutti.ps1, con prova interna): discoteca-api e paypal-transaction-data escono alla prossima corsa. Le 13 righe residue di home-lab e spanish-learning vengono da file del template propagati prima del 2026-10-29; la stessa traccia sta nella storia di 28 repository personali (voce 38, L-010). Backup mirror in una cartella della postazione fuori da E:, riscrittura con git-filter-repo su cloni: zero residui, 122 e 64 commit come prima, HEAD invariato salvo LEARNER_PROFILE.md, tolto da tutta la storia e ora ignorato con un modello versionato. Lo script di pubblicazione con push forzato e riallineamento delle cartelle è consegnato al proprietario.

**Template:** L-010

---

## 2026-12-03 - Voce 31 chiusa: repository paypal-transaction-data eliminato

fiscal-toolkit committato e pubblicato (0560c3e); verificati su GitHub i 13 file di moduli/paypal, poi eliminato il repository paypal-transaction-data con l'account personale di gh, verificato con gh repo view che risponde repository inesistente, e ritorno all'account aziendale. Voce 31 tolta dalla roadmap. Restano il commit di CLAUDE.md di fiscal-toolkit e la rimozione della cartella locale.

**Template:** nessuna

---

## 2026-12-03 - fiscal-toolkit fermato da un marcatore di consegna superato

La chiusura di fiscal-toolkit si è fermata sul marcatore della passata del template delle 12:05, benché la consegna fosse già committata alle 12:52 (fd6b11f): il marcatore elenca CLAUDE.md, che porta solo modifiche del progetto. La cancellazione del marcatore da parte dell'agente è stata negata dal controllo dei permessi; il commit passa con un perimetro dichiarato di 37 file che lascia fuori CLAUDE.md, da committare quando il proprietario toglie il marcatore. projects e my-cv sono committati (7614adf, 0a69220).

**Template:** L-009

---

## 2026-12-03 - Voce 31: PayPal confluito come modulo di fiscal-toolkit

In fiscal-toolkit, repository pubblico, nuovo `moduli/paypal/` con i nove file di codice, i due requisiti e le due prove; README e `.env.example` riscritti; credenziali, token, fogli e log del modulo ignorati; indice in CLAUDE.md e voce di work-log. I controlli di chiusura di fiscal-toolkit fallivano già prima per accenti con l'apostrofo e trattini lunghi in 25 file Markdown: normalizzati con gli strumenti del progetto, poi controlli verdi. In projects tolte le pagine del progetto e aggiunta una frase sul modulo alla pagina di fiscal-toolkit nelle tre lingue, negli override e nelle pagine generate.

**Template:** nessuna

---

## 2026-12-03 - Voce 29 chiusa: repository discoteca-api eliminato

Il proprietario ha committato e pubblicato projects (edc5121). La cancellazione da GitHub era fallita con 403 perché l'account attivo di gh era quello aziendale; l'account personale aveva già lo scope delete_repo. Eseguita con gh auth switch sull'account personale, verificata con gh repo view che risponde repository inesistente, e ritorno all'account aziendale. Voce 29 tolta dalla roadmap. Resta la cartella locale da rimuovere.

**Template:** L-008

---

## 2026-12-03 - Voce 29: discoteca-api ritirato come esercizio di studio

Copiati nell'archivio privato del proprietario, cartella di studio Full-stack, i 32 file di codice tracciati (radice, src, prisma senza database, public senza i due QR, frontend senza le sue 3.631 dipendenze tracciate) e i quattro file di appunti; ricerca di email sulla copia: nessun riscontro. In projects tolti le tre pagine, i tre override, la riga di metadati, la riga del generatore e le tre righe degli indici. Il template elenca i progetti dalle cartelle presenti, quindi smette di vederlo quando la cartella locale sparisce. Restano al proprietario il commit di projects, `gh repo delete` e la rimozione della cartella.

**Template:** nessuna

---

## 2026-12-03 - Decisioni del terzo giro (ADR-019), voci 29-37, GPU e modelli scelti

Commit f39718a fatto dal proprietario; rapporto di sicurezza rigenerato a quel commit, zero rilievi aperti, runtime non verificato. Il servizio Ollama di rete serve 4 modelli (misura di rileva-endpoint.py del 2026-12-03, indirizzo non stampato): per lettore-doc qwen3:14b per estrazione e sintesi e bge-m3 per gli embedding (voce 18). Verifica in sola lettura di A1-A8: A1 e A2 non pubblici (404 anonimo), A3, A5 e A6 con file ancora tracciati in repository pubblici, A4 con il nome del datore di lavoro solo nella storia. Il quarto progetto aziendale della voce 25 non è in sola lettura: porta su un server i dati di due gestionali e di caselle autorizzate, li omogeneizza e produce lead nel CRM. Decisioni del proprietario in ADR-019, lavoro negli altri repository nelle voci 29-37. COMMIT-SCOPE tolto: la consegna del template è stata committata a parte in e53810a.

**Template:** L-007

---

## 2026-12-03 - Chiusura fermata dalla consegna del template delle 12:06

`chiudi` si è fermato: una passata del template delle 12:06 ha consegnato qui 10 file (regole e norme dei comandi git, due skill, modelli e strumenti dell'allineamento, ricevuta), che aspettano `chiudi-allineamento`. Lanciato a vuoto dal template, `chiudi-allineamento.ps1` risponde «niente da chiudere», perché il suo registro è fermo a una corsa del 2026-11-05. Il commit della sessione passa quindi con `_notes/COMMIT-SCOPE.json`, che comprende i soli 13 file di questa sessione: `verifica-milestone.py` lo accetta e lascia fuori la consegna, intatta. I 10 file del template restano da committare a parte.

**Template:** L-006

File toccati: `.claude/memory/lezioni-template.md`, questo file, `_notes/COMMIT-SCOPE.json` (privato).

---

## 2026-12-03 - Decisioni sulla roadmap, CV che linka solo i topic del blog con articoli

Il proprietario ha risposto voce per voce al recap delle pendenze; le decisioni stanno in ADR-018. Chiuse e tolte dalla roadmap le voci 13 (spagnolo pubblicato, si rivede in seguito), 16 (Coaching e Consultant), 24 (topic del blog) e 28 (allegato con dato personale: rischio accettato). Riscritte con la decisione le voci 12, 14, 15, 18, 19, 20, 21 e 23; la 17 resta da spiegare al proprietario, la 25 e la 27 aspettano le sue risposte.

Voce 24 in pratica: `\bloglinkwrap` in `main.tex` crea il link solo se il topic è dichiarato con `\blogconpost{<tag>}`, altrimenti scrive il titolo come testo. Dichiarato solo `songwriting`, l'unico dei quindici con articoli in entrambe le lingue del blog. Nuovo `tools/check-blog-topics.py` nel controllo di apertura di `tools/session-check.sh`; provato nei due versi (esce 1 con `linux` dichiarato al posto di `songwriting`, con entrambe le derive) e con il blog assente (salta e lo dice). Build trilingue: una pagina, zero overfull; nei PDF restano due link al blog, la radice e `songwriting` (tre annotazioni nello spagnolo, dove il titolo va a capo). Inventario dei link rigenerato: cambiano solo i numeri di riga, e l'inventario continua a elencare come link anche i topic resi testo, approssimazione dichiarata.

Rapporto di sicurezza generato dopo il commit `4efb274`: `stato-vulnerabilita.py` dice «incompleto» per il solo runtime, con un rilievo aperto. Il rilievo ESP-001 è ora chiuso come rischio accettato nel generatore privato; il rapporto va rigenerato dopo il prossimo commit.

Voce 18: il proprietario indica una GPU sulla postazione da usare con Ollama, ma il 2026-12-03 Windows vede solo una grafica integrata Intel UHD e Ollama non è installato (`Get-CimInstance Win32_VideoController`, `Get-Command ollama`). Da chiarire prima di cominciare.

Due incidenti di scrittura, trovati rileggendo: frasi YAML con «: » dentro un valore non quotato rompono il file (corretto quotando), e una barra rovesciata passata attraverso la shell è arrivata in `dev-testing.md` come carattere di controllo davanti a `logconpost` (corretto per byte, nessun altro carattere di controllo nei file toccati).

**Template:** nessuna

File toccati: `main.tex`, i tre PDF, `tools/check-blog-topics.py`, `tools/session-check.sh`, `tools/roadmap-items.yml`, `.claude/context/dev-testing.md`, `.claude/context/external-links.md`, `.claude/memory/decisions.md`, `.claude/memory/index.md`, questo file.

---

## 2026-12-03 - Vault rinominato, allegato con dato personale, rapporto di sicurezza preparato

Il proprietario ha corretto il nome del vault: per sua convenzione del 2026-11-30, nata in un altro progetto e non ancora recepita dal template, la cartella si chiama `_vault` seguito dal nome della radice. Rinominata in `_vaultmy-cv/`, riga del `.gitignore` portata a `_vault*/`, `vault-progetto.py verifica --vault _vaultmy-cv` a zero problemi. Lo strumento del template crea ancora `_vault` per difetto: lezione L-005.

Il dato personale segnalato ieri è stato localizzato senza stamparlo: uno script temporaneo ha aperto i cinque link Proton di `main.tex` e ha cercato la forma del dato nel testo della pagina decifrata, riportando solo l'identificativo del link. Uno su cinque lo contiene. Il dettaglio sta nel rapporto privato in `_notes/sicurezza/`; nella roadmap è la voce 28, scritta senza dire quale file né quale dato.

Rapporto di vulnerabilità: preparato in `_notes/sicurezza/genera-rapporto.py`, privato, che raccoglie le prove e scrive `ultimo-controllo.json`. Non è scritto ancora perché `stato-vulnerabilita.py` invalida un rapporto preso con l'albero sporco; il generatore lo rifiuta da sé finché l'albero non è pulito. Perimetro dichiarato: dipendenze verificate (nessun manifest, solo libreria standard più PyYAML), runtime non verificato (versioni registrate, avvisi non confrontati), host e immagini non applicabili, esposizione e integrità verificate con un rilievo aperto di gravità bassa.

**Template:** L-005

File toccati: `.gitignore`, `tools/roadmap-items.yml`, `.claude/memory/lezioni-template.md`, `.claude/memory/index.md`, questo file.

---

## 2026-12-02 - Schede riallineate, roadmap rigenerata, vault del progetto

Passata di `sync-context` sulle nove schede, ancorate a `a6e85c3`. Drift committato solo in `dev-testing.md`, 29 file sotto `tools/` arrivati con gli allineamenti del template; drift nell'albero di lavoro su `main.tex` e sugli script di build e di verifica dei link. Edit di delta: `current-work.md` con lo stato del 2026-12-02 e il nuovo titolo, `deployment.md` con il controllo delle immagini e `check-proton-links.mjs`, `dev-testing.md` con `chiudi -SoloControlli` e i controlli di progetto, `architecture.md` ed `external-links.md` con la verifica Proton da strumento (le dodici righe della tabella portano ora la data 2026-12-02). Tutte e nove bumpate a `7bf003a`; `verifica-schede.py` dà zero difetti e zero schede superate, `extract-cv-links.py --check` pulito.

Roadmap: le fonti delle voci 12, 13, 14 e 15 citavano numeri di riga di `main.tex` ormai spostati dagli edit del CV, e ora citano ancore stabili (blocco della sezione, macro, riga della lingua); la voce 13 dichiarava lo spagnolo «a 1.5 su 5», il CV dice A1 autovalutato. Rigenerate le due viste in `build/roadmap-2026-12-02.md` e `.html`, quest'ultima da stampare. Restano aperte solo voci di livello 2 e 3, cioè decisioni dell'utente o lavoro in altri repository.

Vault Obsidian del progetto con `tools/vault-progetto.py` (pacchetto `vault-di-progetto`, adottato): `_vault/` con le giunzioni a memoria, contesto e documenti, ignorata da git, tre plugin fissati per SHA-256, `verifica` a zero problemi. Ricognizione degli altri repository: `_vault/` è ignorata ovunque esista; due repository tracciano invece una configurazione `.obsidian/`, uno di proposito per un vault di ricerca e uno senza esclusione, entrambi con lavoro di altre sessioni nell'albero e quindi solo segnalati.

Rapporto di vulnerabilità rimandato a dopo il commit: `stato-vulnerabilita.py` invalida un rapporto scritto su codice non committato.

**Template:** L-004

File toccati: le nove schede di `.claude/context/`, `tools/roadmap-items.yml`, `.gitignore`, `tools/vault-progetto.py`, `.claude/pacchetti.json`, `.claude/memory/index.md`, `.claude/memory/lezioni-template.md`.

---

## 2026-12-02 - CV dal censimento, voci 7, 9, 10, 11 e 26 chiuse

Il CV recepisce il profilo ricavato dal censimento dei progetti di `E:` e `D:` (privato, in `_notes/`). Titolo da «IT manager, Software architect, Sysadmin» a «IT Manager, Systems Architect, Applied AI Engineer»; due voci aziendali nuove, «AI e integrazioni» e «Sicurezza e conformità», con descrizioni anonime; fra i progetti personali la voce dell'app per matrimoni confluisce in «Web app e strumenti», e la voce di AI perde PayPal e il tracker delle carte e guadagna il framework di agent engineering, con il titolo corretto in «Strumenti di AI e automazione» perché i dati personali non ci sono più. La pagina unica ha richiesto quattro giri: inglese e spagnolo erano passati a due pagine, con la sola sezione dei corsi spinta oltre, e sono tornati a una accorciando le voci nuove e, nel solo spagnolo, la voce delle web app. Misura finale dai log di `build/`: una pagina e zero overfull in tutte e tre le lingue.

Voce 11: i due overfull dell'italiano erano «Odoo ERP development», testo inglese rimasto nella variante italiana dei corsi e ora tradotto, e «l'espansione» in ISTAO, che TeX non sillaba dopo l'apostrofo; risolto con un punto di sillabazione esplicito, testo invariato. Voce 10: le quattro build controllano prima di compilare che le immagini incluse da `main.tex` esistano e falliscono con un messaggio che nomina il file e ADR-003; provate su una copia di `main.tex` fuori dalla radice (tutte e quattro si fermano) e sulla build vera (passa). Voce 9: `build-multilang` rilanciato, l'archivio datato ha l'istantanea del 2026-12-02 nelle tre lingue. Voce 26: la correzione dei riquadri MkDocs è nel template e in `tools/md-unwrap.py` di questo progetto, con la fixture.

Voce 7: i dodici link Proton, cinque di `main.tex` e sette di `projects`, aperti con `chrome-headless-shell` pilotato via DevTools Protocol e decifrati tutti. La verifica è ora uno strumento, `tools/check-proton-links.mjs`, che accetta cartelle in più, esce 1 su un link che non si decifra (provato con un identificativo inventato) e non stampa i nomi dei file; `check-links` rimanda a lui. Il controllo HTTP degli altri link: 67 su 67 rispondono, dopo aver ripetuto da solo `tinyurl.com/hundredwords`, che aveva dato 429 per frequenza; la sua destinazione dà 403 a `curl` e si apre nel browser.

Due incidenti di scrittura, entrambi trovati dalla verifica e non dall'esito: una barra rovesciata seguita da `t` in una stringa Python è arrivata su disco come tabulazione davanti a `agline`, e le doppie barre rovesciate passate attraverso la shell arrivano singole, che nel `.ps1` ha prodotto `\p` e un'eccezione di .NET; corretti per byte e con `\x5C`.

**Template:** nessuna

File toccati: `main.tex`, i tre PDF, `scripts/build.ps1`, `scripts/build.sh`, `scripts/build-multilang.ps1`, `scripts/build-multilang.sh`, `scripts/check-links.ps1`, `scripts/check-links.sh`, `tools/check-proton-links.mjs`, `tools/roadmap-items.yml`, `.claude/context/external-links.md`, `progress.md`.

---

## 2026-12-02 - Ripresa dopo due mesi, gate dei pacchetti, gate automatico all'apertura

Ripresa con `/riprendi`. La verifica ha trovato lo snapshot fermo a `0fb8afc` del 2026-09-28 contro HEAD `c5ff9f8`: in mezzo ci sono 52 commit, tutti allineamenti dal template o «Strumenti di progetto aggiornati», nessuno sul CV, e nessuna voce di work-log li copre dopo quella del 2026-09-30. Gli intervalli non sono ricostruibili oltre i messaggi di commit, che dicono solo che sono passate le propagazioni del template fino a `f8fad53`. Nell'albero restava una modifica alla regione generata di `architecture.md`, prodotta dall'hook di apertura: `D:` da 21 a 27 cartelle, `E:` da 32 a 33 repository con remote.

Gate dei pacchetti, prima tornata registrata da macchina. Settori attraversati: fondamenta e igiene; scrittura, documentazione e tipografia; artefatti visivi e documentali; economia del contesto; fonti e corpus, aggiunto dall'utente. Adottati `guardia-pubblicazione`, `hooks-starter` (attivi `session-context` e `apertura-sessione`, gli altri cinque dormienti), `comandi-ragionamento` (sedici comandi, wrapper Codex rigenerati) e `ccusage` (nessun file). Registrati come già in uso `anti-slop`, `craft-apps`, `fix-typography`, `md-unwrap`, `memoria-di-progetto` e `roadmap`. Rimandato `doc-ingest`, fino a quando il censimento dei progetti troverà documenti office da leggere; rifiutati `notebooklm-bridge`, `verifica-link`, e come terreno già coperto `latex`, `humanizer`, `caveman`, `readme-sync`, `timeline-progetto` e `documentazione-didattica`. Esito: «Gate in pari», 106 voci viste.

La guardia segnala sempre i tre PDF versionati per ADR-006: eccezione di progetto in ADR-017, con `tools/guardia-cv.py` agganciato a `chiudi` attraverso `tools/controlli-progetto.txt`. Provata nei due versi: esce 0 con i tre ammessi, ed esce 1 se un ammesso non è tracciato.

Gate automatico. La skill `riprendi` avviava già `gate-pacchetti` su «Gate dovuto», ma solo nelle sessioni aperte con `/riprendi`. Ora `tools/session-check.sh` esegue `verifica-pacchetti.py --gate` a ogni apertura e, se il gate è dovuto, lo mette nel messaggio di sistema e nel contesto con l'istruzione di avviarlo. Provato prima della tornata (compare) e dopo (tace). La ricevuta `.claude/ultimo-allineamento.md` dice ancora il contrario: lezione L-001 per il template; L-002 per la chiave `ammessi` della guardia.

**Template:** L-001, L-002, L-003

Primo `chiudi` fermato dal marcatore della consegna del template: la passata delle 11:16 era già nel commit `c5ff9f8`, ma il marcatore elenca `.agents/skills/` come cartella e ha attribuito alla passata i 32 adattatori Codex generati qui per i comandi di ragionamento. Falso positivo, risolto cancellando il marcatore come prevede lo strumento per i file committati di proposito; lezione L-003.

File toccati: `tools/session-check.sh`, `tools/guardia-cv.py`, `tools/guardia-pubblicazione.py`, `tools/controlli-progetto.txt`, `.guardia-pubblicazione.json`, `.claude/settings.json`, `.claude/hooks/`, sedici cartelle sotto `.claude/skills/`, `.agents/skills/`, `.claude/pacchetti.json`, `decisions.md`, `lezioni-template.md`, `index.md`, `progress.md`.

---

## 2026-09-30 - Passata allinea-tutti al template ec124d7

Lanciata dall'utente `allinea-tutti.ps1 -Applica` con il template a `ec124d7`, che porta la correzione di `md-unwrap` sui riquadri MkDocs (`67e6408`) e la norma fonti aggiornata. Esito: 30 applicati, 2 con albero sporco (`cartella-lavoro-1`, `retrogame-mod-pok-dev`), 1 con conflitti (`my-wedding-day`), 2 esclusi (`progetto-lavoro-1`, `Prodotto-A®`). Verificato prima dei commit che nei 30 applicati, tutti sul ramo `main`, le modifiche siano le stesse sei: `allineamento-template.json`, i due `RIFERIMENTO.md` delle norme, `md-unwrap.py` nel pacchetto e in `tools/`, la fixture `riquadro-mkdocs`. Due progetti superano la soglia di 100.000 caratteri caricati: `progetto-lavoro-9` (109.914) e `blog-alessio` (107.439). Voce 26 della roadmap: resta da chiudere quando i commit sono fatti.

File toccati: `progress.md`.

---

## 2026-09-29 - md-unwrap riconosce i riquadri MkDocs, frase sul wipe corretta

Voce 26 corretta nel template, non ancora committata. Prova prima: fixture `riquadro-mkdocs` in `.claude/templates/md-unwrap/tests/fixtures/`, con un riquadro `!!!` subito dopo un paragrafo senza riga vuota, un `???` e un `???+`; sulla versione precedente falliva (paragrafo, titolo e corpo uniti su una riga), suite 108 su 109. Correzione in `tools/md-unwrap.py` del pacchetto: `RE_ADMONITION`, il tipo `admonition` fra quelli che interrompono un paragrafo, e `consume_admonition`, che emette verbatim il titolo e il corpo rientrato di almeno quattro spazi. Dopo: suite 109 su 109, `--check` sul template 0 da modificare su 181 file, `--check` su `E:/projects/docs/company` 0 da modificare su 49 file. Il corpo del riquadro resta verbatim, cioè non viene srotolato: scelta prudente, dichiarata qui.

Corretta alla riga 42 del `CLAUDE.md` globale di account3 la frase del promemoria per cui il wipe preservava i progetti `D--*` ed `E--*`: le trascrizioni si cancellano tutte, di X: ed E: restano solo permessi e fiducia. La frase compariva una volta sola, non due come detto in chat. Nella sessione il classificatore della modalità auto ha bloccato quella modifica come auto-modifica e poi anche letture successive; risolto dall'utente cambiando modalità. I `settings.json` degli account non sono stati toccati, per scelta dell'utente.

File toccati: nel template `md-unwrap.py` e la fixture nuova; qui `tools/roadmap-items.yml` (voce 26), `progress.md`, `_notes/RESUME-PROMPT.md`; il file di istruzioni globali dell'account.

---

## 2026-09-29 - Ripresa dopo la passata -Applica di allinea-tutti

Misurato all'apertura, dal registro `E:/template-claude-developing/_notes/allineamento/registro.json` (ultima corsa 2026-09-29 15:12, template a `6f1c257`): 29 progetti applicati, 4 reali fermi per albero sporco (`my-wedding-day`, `civitanext`, `retrogame-mod-pok-dev`, `cartella-lavoro-1`), 2 esclusi per decisione del proprietario in `esclusi.txt` (`progetto-lavoro-1`, `Prodotto-A®`). Il registro contiene anche tre voci di prova con percorsi nello scratchpad di una sessione precedente (`radice-prova/...`): le prove di `allinea-tutti.ps1` scrivono nel registro reale, difetto da correggere nel template. my-cv ha ricevuto tre commit di allineamento (`258c1b6`, `f5fd811`, `a64d6ac`), albero pulito, i quattro controlli di apertura passano. `/roadmap`: 18 voci aperte, nessuna chiusa dalla misura, schede indietro di 11 commit. Voce 26 ancora aperta: nessun commit del template tocca `md-unwrap` dopo il 2026-09-28. La frase sul wipe nel `CLAUDE.md` globale di account3 dice ancora che si preservano i progetti `D--*` ed `E--*`.

File toccati: `progress.md`, `_notes/RESUME-PROMPT.md`.

---

## 2026-09-28 - Prima passata su tutti i progetti: velocità, consenso, due difetti

La prima passata a vuoto sui 35 progetti istanziati ha richiesto circa venti secondi a progetto; il profilo ha mostrato 528 processi `git cat-file` da 35 ms l'uno. Sostituiti da un solo processo `git cat-file --batch` con cache: 18,7 secondi diventano 0,6 a parità di conteggi, e l'intera passata dura 28 secondi. Esito della prima passata: 24 progetti con conflitti, quasi tutti sugli stessi quattro file. L'analisi delle righe in conflitto ha mostrato che erano righe di una versione del template anteriore alla sua storia git, identiche in molti progetti: da qui due criteri deterministici, entrambi applicati solo quando il merge fallisce, cioè SUPERATO per un file senza righe assenti dalla storia, e il consenso di `allinea-tutti.ps1` per le righe assenti dalla storia ma identiche in almeno tre progetti. Il consenso ha riconosciuto 9 righe in 4 file, rilette una per una: la vecchia mappatura degli account e i due profili SSH concreti della vecchia regola sull'identità, che la regola attuale ha sostituito con il rilevamento. Nuovo esito: 1 allineato (`my-cv`), 19 pronti, 9 con modifiche non committate, 6 con conflitti veri, cioè righe proprie del progetto.

Difetti trovati e corretti. `docs/README.md` di un progetto veniva abbinato a `templates/README.md`: ora da `docs/` si considerano solo le guide sotto `docs/<pacchetto>/`. La prima stesura di SUPERATO scattava prima del merge, e su due file che si fondevano puliti avrebbe perso righe tolte di proposito: spostato dopo il merge fallito. Il blocco di una corsa interrotta ora porta il PID e si riprende da solo, provato con un PID inesistente.

File toccati: nel template `allinea-dal-template.py`, `allinea-tutti.ps1`, `README.md` sotto `.claude/templates/tools/`, copiati qui; `progress.md`.

---

## 2026-09-28 - allinea-tutti.ps1 diventa lo strumento del template per ogni sua evoluzione

Su richiesta dell'utente `allinea-tutti.ps1` è stato riscritto come strumento generico del template, da lanciare ogni volta che il template avanza: scopre da solo i progetti con `.claude/PROJECT-SYSTEM.md` sotto `D:` ed `E:`, senza nominarli. Guardie iniziali: git e python presenti, template riconosciuto, `.claude` del template committato (con `-Applica` è un arresto), `_notes/` del template ignorato, un solo processo per volta con file di blocco. Guardie per progetto: repository git, albero principale e non worktree aggiuntivo (norma `alberi-di-lavoro`), non clone del template per commit radice condiviso, nessuna operazione git a metà, branch in uscita, albero pulito, strumento senza errori, nessun conflitto. Verifiche dopo la scrittura: seconda misura a zero file da trattare, nessun file cambiato fuori da `.claude/`, `tools/`, `docs/`; solo allora il marcatore `.claude/allineamento-template.json` nel progetto, con commit e albero `.claude` del template. Avvisi: norme su richiesta non nominate nel `CLAUDE.md`, carico istruzioni oltre soglia. Registro privato in `_notes/allineamento/registro.json` del template, con log e rapporti per corsa. `allinea-dal-template.py` ora esce con 2 per un errore, distinto dall'1 dei conflitti.

Provato su una radice usa e getta nello scratchpad con tre cloni: un clone del template (saltato), un progetto al commit precedente l'allineamento (applicato, marcatore scritto, avviso sulle tre righe di innesco mancanti, seconda misura a zero) e lo stesso con un file non tracciato (albero sporco, non scritto). La guardia sul template sporco ha fermato `-Applica`. Due difetti trovati dalla prova e corretti: la funzione di supporto chiamata `Git` copriva `git.exe` e ricorreva all'infinito, e un riferimento `$blocco:` non era valido in PowerShell. Documentati entrambi gli strumenti in `templates/tools/README.md` del template.

File toccati: nel template `allinea-tutti.ps1`, `allinea-dal-template.py`, `README.md` sotto `.claude/templates/tools/`, copiati qui; `progress.md`, `_notes/resume-prompt.md`.

---

## 2026-09-28 - Allineamento in blocco di tutti i progetti

Commit dell'allineamento fatti dall'utente (`5be1949` qui, e nel template). Aggiunto al template `allinea-tutti.ps1`, che percorre le radici `D:` ed `E:`, prende i progetti con `.claude/PROJECT-SYSTEM.md` (35 esclusi il template, contati il 2026-09-28) e lancia su ciascuno `allinea-dal-template.py`: a vuoto per default, e con `-Applica` scrive solo dove l'albero git è pulito e non ci sono conflitti. Prova a vuoto su tre progetti: `my-cv` pronto, `blog-alessio` 6 conflitti su 82 file vecchi e 180 nuovi, `lettore-doc` saltato perché ha modifiche non committate. Aggiunto allo strumento l'esito ADATTATO, per un file modificato localmente che contiene già tutte le modifiche del template: su `my-cv` erano tre MERGE che si ripresentavano a ogni corsa senza niente da scrivere (`onboard`, `latest-screenshot.ps1`, `lint-memoria.py`, più `fix-dashes.py` fino al commit del template). Ora la corsa su `my-cv` stampa soltanto i totali.

File toccati: nel template `allinea-tutti.ps1` e `allinea-dal-template.py`, copiati in `.claude/templates/tools/`; `progress.md`, `_notes/resume-prompt.md`.

---

## 2026-09-28 - Allineamento al template con uno strumento deterministico

Allineamento seguendo `PROMPT-allinea-progetto-esistente.md` al commit `9c54063` del template. Su richiesta dell'utente, che vuole riusare la procedura su tutti i progetti di `X:\` ed `E:\` senza spendere token, il confronto è diventato uno strumento, `allinea-dal-template.py` (ADR-016), provato prima su un clone del repository nello scratchpad. Esito misurato su 339 file del perimetro: 267 uguali, 49 copie vecchie e intatte aggiornate, 14 nuovi, 5 fusioni a tre vie pulite, 4 norme spostate da `rules/` a `skills/*/RIFERIMENTO.md` e rimosse, 2 file solo locali lasciati (`anonymization.md`, `templates/CLAUDE.local.md`), 0 conflitti. La prima corsa aveva dato un conflitto su `tools/dashes-exclude.txt`, che è un file di dati del progetto: da lì lo strumento considera sotto `tools/` solo il codice. Nessuna delle quattro norme era stata estesa qui; `web-sources-not-fetchable.md` era soltanto più vecchia della versione spostata.

Carico degli instruction file misurato con `tools/misura-istruzioni.py`, nuovo: 156.656 caratteri prima, 88.719 dopo, soglia 100.000. Nessun altro spostamento proposto: `anonymization.md` vale in ogni sessione in un repository pubblico. Il passo `instruction-budget` non è installato perché il progetto non ha `.githooks/`. `CLAUDE.md` porta ora le righe di innesco delle quattro norme su richiesta.

Strumenti tipografici provati su una copia di `main.tex`, che è rimasta identica byte per byte. La prova ha trovato un difetto del template: `fix-dashes.py` cade con `ValueError` su un file in un'unità diversa da quella del repository, cioè proprio sulla copia di prova che la norma `prove-che-misurano` prescrive. Corretto qui e nel template, non ancora committato là; verifica di non vacuità fatta: la versione in testa al template cade, quella corretta passa. `test-tipografia.py` 0 controlli falliti.

Gate: igiene dell'account tre PASS, auto-memory spenta e magazzino nascosto vuoto (scelta a), nessun server MCP (ADR-014 confermato). Identità git conforme, alias `github-personal`. Sul wipe l'agente aveva proposto di preservare `D--` ed `E--` e l'utente aveva accettato; letta la motivazione nello script, la proposta era sbagliata e non è stata applicata (ADR-016, conseguenze). Il gate dei pacchetti e quello della separazione restano all'utente: il riepilogo delle novità del catalogo (`feynman`, `openalex`, `paperqa2` e `academic-researcher` riscritti, tutti di ricerca e fuori dai settori di questo progetto) e il presupposto invariato di ADR-015 sono stati mostrati senza lanciare le skill.

File toccati: 72 file sotto `.claude/` e `tools/` e `docs/` dallo strumento, `tools/misura-istruzioni.py`, `tools/fix-dashes.py`, `.claude/templates/tools/allinea-dal-template.py`, `CLAUDE.md`, `.claude/memory/decisions.md`, `progress.md`, `index.md`, `_notes/resume-prompt.md`; nel template `allinea-dal-template.py` e `fix-dashes.py`.

---

## 2026-09-28 - Pagine aziendali di projects chiuse, un difetto di md-unwrap, template di nuovo avanti

Ripresa dopo il limite di sessione che il 2026-09-24 aveva interrotto i due agenti delle pagine aziendali a metà. La misura su disco ha mostrato che avevano scritto tutte e dodici le pagine nelle tre lingue ma non le due pagine nuove, quindi prima di fidarsi le pagine sono state rilette una per una contro le decisioni dell'utente. Tre correzioni: tolto dal backend di integrazione il conteggio dei commit dell'utente, che sminuiva il ruolo senza informare; corretta la pagina delle presenze, che attribuiva all'elettricista anche il firmware, mentre l'utente aveva detto solo che il firmware non era suo; corretto un accento nel modello di pagina.

Scritte le due pagine nuove, in tre lingue: `security-questionnaire-compiler` (08/2026 - in corso, dalla cartella del compilatore dei questionari di qualifica fornitori, senza dati di clienti) e `translation-production-automation`, che aggrega gli script di preparazione dei testi (10/2024 - 09/2025, data confermata dall'utente perché i file del 09/2024 precedono l'assunzione) e il backup giornaliero delle memorie di traduzione (11/2025, ancora in esercizio per conferma dell'utente). Gli indici aziendali nelle tre lingue sono stati rigenerati dai campi delle pagine con uno script usa e getta, quindi titolo, periodo e ruolo dell'indice coincidono con la pagina per costruzione: quindici voci per lingua. Controlli: `fix-dashes` e `fix-accents` puliti su 178 file di `docs`, `Test-Anonymization` pulito su `projects`, `mkdocs build --strict` con codice 0.

Difetto trovato, ed è di uno strumento del template: `md-unwrap` unisce al titolo il corpo rientrato di un riquadro MkDocs, e MkDocs smette di riconoscerlo. La pagina di Prodotto-A era rotta così da agosto nelle tre lingue, mostrando il riquadro come una riga che comincia con i tre punti esclamativi. L'oracolo di rendering non lo vede perché markdown-it non conosce i riquadri. Il riquadro è stato ricomposto a mano; il difetto è la voce 26 della roadmap, da correggere nel template.

Il template è avanzato di dodici commit dal 2026-09-24 (`1e52808` contro `9c54063`), e due cambiano la forma del sistema: le norme lunghe passano da regole caricate sempre a skill caricate su richiesta, per tenere i file di istruzioni sotto budget, ed esiste lo strumento `chiudi-sessione`. Misura su disco: tre regole diverse (`chat-non-e-memoria`, `git-commands-format`, `interaction-style`), quattro regole di questo progetto che nel template sono diventate skill (`alberi-di-lavoro`, `prove-che-misurano`, `separazione-ambienti`, `web-sources-not-fetchable` diventata `fonti-non-recuperabili`), sei skill diverse, `PROJECT-SYSTEM.md` diverso, 44 differenze sotto `templates/`. L'utente ha detto che aggiornerà lui il template prima della prossima sessione e ha chiesto di chiudere questa senza perdere nulla: l'allineamento è quindi il primo lavoro della sessione successiva, su un divario da rimisurare, e il prompt di ripresa in `_notes/resume-prompt.md` lo elenca per intero.

File toccati: in `E:\projects`, le dodici pagine aziendali riscritte e le due nuove in tre lingue, i tre indici aziendali, `docs/company/_template.md`, e prima ancora `scripts/update_personal_projects.py`, `data/personal_meta.json`, `data/personal_overrides/`, `docs/personal/`, `docs/academic/`, `docs/courses/`; in `E:\my-cv`, `.claude/context/external-links.md` e `external-dependencies.md` rigenerate, `.claude/memory/progress.md`, `index.md`, `tools/roadmap-items.yml`, `_notes/resume-prompt.md`.

---

## 2026-09-24 - Pagine di projects corrette, grafo che si ripara, allineamento completo al template

Sessione aperta da due correzioni dell'utente alle pagine aziendali di `projects` e da una richiesta più larga: che tutte le pagine statiche descrivano lo stato corrente, che la tassonomia di `skills-repo` sia aggiornata e che questo progetto sia allineato a `E:\template-claude-developing`. L'hook di apertura segnalava deriva sul grafo di architettura.

Su `projects`, due pagine corrette nelle tre lingue e nei tre indici. La pagina della rete aveva il periodo `06/2026 - in corso`, sbagliato: è `10/2024 - in corso`, per dichiarazione dell'utente. La pagina del sito aziendale era ferma alla sola migrazione ed è stata riscritta come "Migrazione, containerizzazione ed evoluzione del sito aziendale", con l'indirizzo invariato perché i link esistenti restino validi. Le fonti sono il passaggio di consegne e il diario dell'impianto in `X:\progetto-lavoro-4`, e lo storico git della VM di sviluppo del nuovo sito, letto dall'utente e incollato in sessione: 28 commit dal 2026-08-12 al 2026-09-23, codice nell'organizzazione GitHub aziendale con ramo di staging e pull request. Il periodo `07/2026 - in corso` è una deduzione confermata dall'utente, non un dato: il diario dice che al 12/08 lo stack migrato girava da circa quattro settimane. Il ruolo "IT Manager, architettura degli ambienti, sistemista" è confermato dall'utente, perché impianto della VPS e schema del CMS sono di un collega. Dalla pagina pubblica restano fuori IP, fornitori, agenzia e nomi dei colleghi. `mkdocs build --strict` passa, dopo aver installato `mkdocs-material` e `mkdocs-static-i18n` da `requirements.txt`, che su questa macchina mancavano.

Il grafo di architettura ora si ripara da solo: `tools/session-check.sh` accetta un terzo campo per controllo, cioè il comando di riparazione, e lo usa per il solo grafo, che misura i dischi e non il repository. Verificato per non vacuità rimettendo la versione vecchia di `architecture.md`: l'hook l'ha rigenerata e il risultato coincide byte per byte con la rigenerazione manuale. La deriva di apertura era una sola cartella in meno su `D:`, da 22 a 21.

Allineamento al template, seguendo `PROMPT-allinea-progetto-esistente.md`. Il divario era più grande di quanto la memoria dicesse: l'allineamento del 2026-09-22 aveva toccato solo le regole, e `my-cv` non aveva mai importato `PROJECT-SYSTEM.md`, la cartella `templates/` né sei skill del motore. Importati tutti e tre, 291 file sotto `templates/` senza le cache Python, e le skill `gate-pacchetti`, `separazione-ambienti`, `git-sync`, `repo-status`, `riprendi`, `init-project-system`. Regole: undici su undici identiche al template, di cui quattro aggiornate e due nuove (`alberi-di-lavoro`, `separazione-ambienti`). `sync-context` presa intera dal template; `onboard` tenuta nella versione di questo progetto con le aggiunte del template. Strumenti tipografici e `md-unwrap` sostituiti con le versioni del template dopo averli provati su una copia: autotest verdi, stesso esito dei vecchi su `main.tex` lasciato identico byte per byte, fini riga LF e CRLF conservate. Quest'ultima prova chiude la voce 8 della roadmap, tolta dal file dati. Il file di esclusioni degli accenti del template non è stato installato perché qui non restringe niente: senza, nessun file viene modificato. Il template è avanzato di un commit durante la sessione (`1e52808`, una sola modifica al README di `documentazione-didattica`), preso anche quello.

Voci della roadmap: tolta la 22, superata dal commit `97ae9b7` di `projects`; corretta la 18, il cui passo zero era chiuso dal 2026-09-14, verificando che il passo uno non è mai partito dall'assenza di `graphify-out` nella cartella sanificata; aggiunta la 25, la passata sulle pagine di `projects`. Decisioni di oggi in ADR-014.

Gate dei pacchetti, il primo mai eseguito su questo progetto. Settori attraversati, confermati dall'utente: Fondamenta e igiene, Scrittura e tipografia. Esclusi con la ragione: Fonti e corpus, perché l'ingestione la fa `lettore-doc`; Voce e audio, Domini scientifici e Apprendimento guidato, fuori dall'obiettivo; Comprensione di una codebase e Sviluppo e qualità, perché il codice è un `.tex` e una ventina di script noti senza suite di test; Economia del contesto, perché nessun problema di consumo è stato osservato; Orchestrazione, perché si lavora su una sessione e un ramo alla volta. Già presenti e non riproposti: `latex`, `md-unwrap`, `fix-typography`, `roadmap`.

Attivati tre pacchetti. `memoria-di-progetto`: `tools/lint-memoria.py`, adattato con codice uguale a `main.tex`, `altacv.cls`, `scripts/`, `tools/`, controllo dei pendenti spento perché qui le voci aperte stanno in `tools/roadmap-items.yml`, e data di adozione 2026-09-24; prova di non vacuità su una copia del work log senza la voce di oggi, dove i tre commit di oggi su `tools/` sono risultati difetti. `anonymization`: `tools/Test-Anonymization.py`, la regola in `.claude/rules/anonymization.md` e il file dei valori reali in `_notes/.anonymization-patterns.json`, verificato ignorato da git prima di scriverlo; prima corsa su 357 file, due riscontri bloccanti entrambi falsi positivi (indirizzi di prova fittizi dentro il codice dei modelli) e dodici da valutare (resolver DNS pubblici e l'IP pubblico del sito aziendale, già pubblicato nei DNS), tutti ammessi con la ragione nel file dei valori; prova di non vacuità con un file non tracciato contenente un IP della LAN aziendale e il nome di un collega, bloccato su entrambi. `anti-slop`: `tools/lint-prosa.py` con guida e fonti in `docs/anti-slop/`, senza `lint-ui.py` perché non c'è un frontend e senza il passo di pre-commit perché dipende dall'hook di `readme-sync`, non installato; autotest 19 su 19, prima corsa su `CLAUDE.md`, `.claude/memory/` e `.claude/context/` con 15 segnalazioni in 7 file, 9 di triadi e 6 di prevalenza di elenchi a tre, da rileggere e non ancora corrette. I tre controlli sono prescritti in `CLAUDE.md` prima di ogni consegna di comandi git.

Rifiutati, restano istanziabili: `alignment`, perché l'unica misura datata qui sono i link Proton, già coperti dalla voce 7 della roadmap; `hooks-starter`, perché `tools/session-check.sh` e le regole di divieto ne coprono il valore principale; `operations-log`, perché il lavoro operativo della Fase 7 è chiuso; `automation-starter`, `stack-profiles`, `claude-code-handoff` e `subagent-template`, per assenza di compiti ricorrenti e di uno stack coperto e perché esiste già l'agente `latex-cv-assistant`; `documentazione-didattica`, perché work log e ADR bastano; `diagrams`, perché GitHub rende già il Mermaid delle schede; `docx-to-docs` e `knowledge-wiki`, senza documenti Word da convertire. Rimandati, cioè non ora e non no: `timeline-progetto`, utile solo per mostrare la storia a qualcuno; `humanizer`, perché il CV è breve e la skill serve di più in `skills-repo` e `projects` (voce 20). Non proposto: `readme-sync`, che il catalogo esclude dove non c'è un README. Il gate `/separazione-ambienti`, lanciato dall'utente lo stesso giorno, ha confermato il modello in uso: R0, P1 senza richieste di modifica, D non applicabile, L1, con il fatto che decide nella copia diretta dei PDF in radice da parte della build. Scartato lo staging dei PDF. Documentato nella sezione "Modello di separazione" di `context/deployment.md` e in ADR-015, con guida e fonti copiate in `docs/separazione-ambienti/`.

Passata sulle pagine di `projects` (voce 25), avviata lo stesso giorno: quattro agenti in sola lettura hanno confrontato le 48 pagine con le fonti in `X:\` e `E:\` e scritto i rapporti in `E:\projects\_notes\audit-2026-09-24\`. Il testo pubblico non contiene nomi reali, ma quasi tutte le pagine aziendali e metà delle personali hanno periodo o stato superati. Tre ritrovamenti cambiano il metodo: le pagine personali sono generate da `scripts/update_personal_projects.py` e il testo a mano sopravvive solo in `data/personal_overrides/`; per diversi progetti aziendali git attribuisce gran parte del codice a colleghi; otto repository sorgente espongono dati che forse non devono essere pubblici. Le 43 decisioni aperte sono raccolte, con la proposta di default, in `DECISIONI.md` della stessa cartella, divise in privacy dei repository (A), scelte trasversali (B) e date e fatti per pagina (C).

Decisioni trasversali della passata, date dall'utente: attribuzione come contributo proprio più lavoro di squadra, senza nomi; generatore delle pagine personali da correggere; stato reale dichiarato in forma sobria; traduzione di academic e corsi; pagine nuove personali e aziendali; `my-wedding-day` tenuta senza link. Il generatore `scripts/update_personal_projects.py` di `projects` è stato corretto: tecnologie, periodo, stato e descrizione breve si leggono ora da `data/personal_meta.json`, scritto a mano, invece che da GitHub e da git; spariti il campo Linguaggi, il segnaposto "Nessuna descrizione su GitHub", le due date e la cartella locale; l'intestazione dell'indice non dichiara più il falso. Protezione nuova: con un token l'API restituisce anche i repository privati, e lo script ora pubblica un privato solo se il file dei metadati lo dichiara, senza collegamento; così sono usciti `civitanext`, risultato privato durante la verifica, e `my-wedding-day`. Tolti dalle esclusioni `template-claude-developing` e `lettore-doc`, aggiunti `real-estate` e `retrogame-mod-pok-dev`: 34 progetti, 12 file nuovi, `mkdocs build --strict` pulito. Le tecnologie di quattordici progetti sono state verificate sui manifesti e sui README dei repository, perché una prima stesura le aveva dedotte dai rapporti; quattro periodi restano nulli finché l'utente non li conferma.

Pagine personali, accademiche e dei corsi di `projects` chiuse nella stessa giornata. Quattro date confermate dall'utente (Gesture Glove 2019, tesi triennale GPS 2017, holiday-template ancora in corso, home-lab dal 01/2026) e applicate a `data/personal_meta.json`. Tre agenti hanno riscritto i testi lunghi: 102 override in `data/personal_overrides/`, di cui quindici nuovi (fiscal-toolkit e le quattro pagine nuove), e le pagine di `docs/academic/` e `docs/courses/` corrette in italiano e tradotte in inglese e spagnolo. Controlli sulla cartella degli override: `fix-dashes`, `md-unwrap` e `lint-prosa` puliti. Due affermazioni dei rapporti sono state smentite dalle fonti e corrette: la macchina di home-recording usa il kernel generico con `preempt=full` e `threadirqs`, non uno a bassa latenza; l'audit sulla compravendita di legal-consultant ha colmato due lacune su tre. Il controllo di anonimizzazione ora gira anche su `projects`, con il file dei valori di questo progetto (`--radice E:/projects --patterns`): 288 file, zero riscontri, e un file di prova con un IP della LAN aziendale e il nome di un collega bloccato su entrambi. Pagine aziendali: l'utente ha dato le date mancanti (Prodotto-A 10/2024, dove avvio del prodotto e arrivo coincidono; piattaforma AI 03/2025 senza il rapporto GPU/CPU; fatturazione 11/2024; portale asset 06/2026, dal primo commit verificato sulla VM; backend di integrazione 11/2025; monitoraggio caselle 05/2026; gestionale legacy 02/2026), ha chiarito che OpenProject è solo un deploy non in uso, che sulle licenze e sulle presenze il lavoro è suo salvo firmware e montaggio fisico, e che della migrazione dell'ERP alla versione 18 è solo referente tecnico in copia. Le risposte stanno in `DECISIONI.md` della cartella dei rapporti; due agenti riscrivono le pagine aziendali.

File toccati: in `E:\projects`, le tre versioni di `docs/company/company-website-migration-containerization`, `docs/company/network-infrastructure-documentation` e `docs/company/index`; in `E:\my-cv`, `CLAUDE.md`, `.claude/PROJECT-SYSTEM.md`, `.claude/templates/`, sette file in `.claude/rules/`, le skill `onboard`, `sync-context` e le sei nuove, `.claude/context/architecture.md`, `.claude/memory/progress.md`, `decisions.md`, `index.md`, `tools/session-check.sh`, `tools/roadmap-items.yml`, i cinque strumenti tipografici e `md-unwrap.py`, `tools/lint-memoria.py`, `tools/Test-Anonymization.py`, `tools/lint-prosa.py`, `docs/anti-slop/`, `docs/separazione-ambienti/`, `.claude/context/deployment.md`; fuori dal repository, `_notes/.anonymization-patterns.json`.

---

## 2026-09-22 - La roadmap diventa un derivato, allineamento al template nelle due direzioni

Sessione aperta da una domanda di merito dell'utente, cioè avere una roadmap pulita e puntuale di che cosa fare in ogni punto del progetto e su ogni link, e chiusa con uno strumento invece che con un documento. L'hook di apertura segnalava deriva sul grafo di architettura, ed è stata la prima cosa chiusa: `extract-ecosystem.py --write` ha cambiato una sola cifra, ventitre cartelle su `D:` diventate ventidue, che è il genere di numero che cambia da solo perché quella è la macchina del datore di lavoro.

Misure di apertura, tutte rifatte e non ereditate dalle schede. `check-links` su sessantasette stringhe URL: cinquantanove rispondono, due saltate perché `mailto:` e `tel:`, cinque Proton di cui si verifica la sola forma, una irraggiungibile. Quella una è `lavoro.example`, e non è rotta: il resolver di questa macchina non risolve il nome, mentre `nslookup lavoro.example 8.8.8.8` dà `203.0.113.35` e `curl --resolve` su quell'indirizzo risponde 200. Registrato in `external-links.md` con il precedente che ne discende, cioè che un link dichiarato irraggiungibile da una macchina sola non è un link rotto: la macchina che verifica fa parte della misura.

Il ritrovamento che ha dato forma al resto della sessione. Il difetto della virgoletta dritta di "Hold Me Tight" era elencato fra i difetti noti aperti in `index.md` e nella mappa dello stato dal 2026-07-06, ma `main.tex` non contiene più quella stringa dal 2026-07-15, quando la sezione dei corsi è stata ridotta a una riga, e nelle due occorrenze migrate in `projects/docs/courses/` le virgolette sono dritte sia in apertura sia in chiusura, quindi simmetriche. Il difetto non è stato corretto: è decaduto insieme al testo, e per due mesi e mezzo due file hanno dichiarato aperta una cosa che non esisteva. Nessuno aveva scritto il falso, la lista non aveva modo di accorgersi che il mondo era cambiato sotto di essa. Da qui ADR-013.

Costruito `tools/roadmap.py` con il suo file dati `tools/roadmap-items.yml` e la skill `/roadmap`. Il giudizio umano sta nel file dati, ventiquattro voci ordinate per costo crescente su quattro livelli; lo stato, cioè commit, distanza delle schede da HEAD, esito dei tre controlli documentali e raggiungibilità dei link, si misura a ogni invocazione. Una voce può dichiarare una sonda e chiudersi da sola: tre lo hanno fatto alla prima esecuzione. La resa HTML è pronta per la stampa, A4 con le voci non spezzate fra due pagine, e vive in `build/` perché è un derivato.

Chiuse le voci di livello 0 che non richiedevano decisioni. Il flag `-Clean` di `build.ps1` e `--clean` di `build.sh` spazzavano la sola radice mentre i derivati vivono in `build/` dal 2026-09-04, e annunciavano comunque la rimozione degli ausiliari: ora spazzano anche `build/`, compreso `pdfa.xmpi` che non porta il nome del jobname, e la prova è stata fatta su una copia finta con file estranei, rimasti intatti. Corretti i due conteggi superati, cioè i dieci redirect tinyurl nei commenti dei checker, che sono otto dal 2026-09-04, e i tredici tag del blog nella prosa di `external-links.md` e `external-dependencies.md`, che sono quindici come il generato già diceva. Corretta anche l'affermazione che il sorgente contenga tre `\href` commentati: le righe commentate con un link sono tre, ma l'unico `\href` è il certificato 24 CFU a `main.tex:605`, mentre la riga Telegram è un `\printinfo` e della vecchia riga della tesi resta il solo testo.

Allineamento a `E:	emplate-claude-developing`, richiesto dall'utente e risultato bidirezionale. Sette regole prese dal template, che era avanti, fra cui tre del tutto assenti qui: `chat-non-e-memoria.md`, `prove-che-misurano.md` e `web-sources-not-fetchable.md`. Una spinta nella direzione opposta, `security-permissions.md`, perché la copia di questo progetto aveva gli accenti corretti e quella del template no. Le nove regole ora coincidono carattere per carattere. Due cambiano la prescrizione e non solo il testo: i comandi git si consegnano nella sola sintassi della macchina su cui si lavora, con il `cd` sempre in testa al blocco, e i profili git si rilevano invece di essere elencati.

Promosso lo strumento a pacchetto del template come `templates/roadmap/`, con README, file dati di esempio e skill genericizzata, più la riga di catalogo in `PACKAGES.md` fra le fondamenta, accanto a `timeline-progetto` con cui è complementare: quella guarda indietro e genera la storia, questa guarda avanti e dice che cosa manca. La generalizzazione ha richiesto di rendere dichiarativi i controlli e la verifica dei link, che nella prima versione erano chiamati per nome.

Difetto trovato nel farlo, e vale conservarlo perché si ripresenterà su qualunque strumento che invochi una shell. Uno script invocato da Python su Windows non eredita la shell della sessione ma quella che il sistema risolve per prima, che è la bash di WSL e non quella di Git: percorsi in `/mnt/c/` invece che in `/c/`, e `python` non risolvibile. La verifica dei link tornava zero su ogni categoria invece di fallire, che è il modo peggiore di sbagliare perché somiglia a un risultato. Risolto dichiarando il comando per piattaforma nel file dati, con la variante PowerShell su Windows.

---

## 2026-09-14 - Chiusura di sessione: allineamento schede e prompt di ripresa

Quarta e ultima voce della giornata. Invocata `sync-context`: le nove schede di `.claude/context/` erano ancorate a `abb3ef4`, molti commit indietro rispetto a HEAD (`8f0f6f8`), ma `git diff --name-only abb3ef4..HEAD` sulle `covers-paths` di ciascuna (`main.tex`, `altacv.cls`, `tools/*.py`, `scripts/**`) è risultato vuoto per tutte e nove: nessun percorso coperto è stato toccato in questo periodo, il lavoro di oggi ha riguardato `.claude/context/` e `.claude/memory/` stessi, che nessuna scheda copre di se stessa. Bumpato `last-verified-commit` a `8f0f6f8` su tutte e nove, senza modifiche di contenuto oltre al bump: è un checkpoint di frontmatter, non una riverifica di merito.

Scritto `_notes/resume-prompt.md` per la ripresa su quattro repository (`my-cv`, `folder-sync-watcher`, `lettore-doc`, `blog-alessio`), su richiesta esplicita dell'utente di chiudere questa sessione e riaprirne una nuova senza perdere stato, come da convenzione di `template-claude-developing`. Non è versionato, quindi i fatti che contano restano duplicati qui.

Prodotta anche una stima a spanne del lavoro residuo su `lettore-doc`: sul corpus intero di `Ongoing studies` (347 file `.docx`/`.txt`/`.md`, non i 1004 del conteggio grezzo) il testo effettivo, calibrato campionando due file da 15 MB e 12,9 MB che si sono rivelati quasi tutto immagini incorporate, è stimato fra 2,2 e 8,9 MB, cioè un ordine di grandezza fra 2 e 22 milioni di token per l'intera pipeline se fatta tutta. Il dettaglio, con la tabella per area, sta in `_notes/resume-prompt.md` e non qui, perché contiene una stima e non un fatto verificato.

Stato dei quattro repository a questo punto: `my-cv` su `main` a `8f0f6f8` più il bump delle schede, da committare; `folder-sync-watcher` su `refactor/senior-architecture` a `b1f05d3`, pulito; `lettore-doc` su `main` a `92a9763`, pulito; `blog-alessio` su `main` a `806a0d8`, pulito.

## 2026-09-14 - Microstep 5 aperto, e un episodio di riservatezza scoperto controllandone lo stato

Terza voce della giornata. Aperto il microstep 5 (obiettivo B): verificato con `session_resume.ps1` che `lettore-doc` non ha mai ingerito nulla da questo perimetro, e trovato nel farlo un difetto latente indipendente dal lavoro di oggi, `LETTERDOC_SOURCE_PORTFOLIO` puntava ancora al percorso su `J:` rimosso dal microstep 1C del 2026-09-10. Ripuntata alla radice Proton che oggi contiene tutte e cinque le cartelle del portfolio, sullo stesso schema già in uso per la sorgente OneDrive di quel repository. Dettaglio nella memoria di `lettore-doc`, non qui: non è lavoro di questo repository, solo una dipendenza verificata mentre si apriva il passo successivo.

Il vero episodio della giornata, però, è un altro. Esplorando la cartella scelta per il primo ciclo (`Cybersec, BC, IT governance, DevOps, Programming, Networking`) sono emerse due cartelle quasi omonime, `NIST Cybersecurity Framework - CSF` (con spazio) e `NIST Cybersecurity Framework -CSF` (senza), quest'ultima creata dal primo avvio reale del watcher descritto nella voce sopra. Non un doppione preesistente: OneDrive aveva solo il nome senza spazio, il lato personale solo quello con spazio, e il watcher, confrontando per percorso esatto, le ha trattate come due cartelle distinte invece che come la stessa da riconciliare, copiando ciascuna sull'altro lato. Una delle due conteneva uno dei quattro file che ADR-011 aveva anonimizzato il 2026-09-08: la versione anonimizzata viveva solo sotto il nome con spazio, quella senza è arrivata su Proton per la prima volta con il nome della società ancora in chiaro, verificato aprendo lo screenshot e non dedotto dal nome del file.

Prima di rimediare, verificati anche sette file `.docx` che il watcher aveva lasciato non convergenti interrompendolo a metà: estratto e confrontato il testo vero (`word/document.xml`) di ciascuno contro l'hash dell'intero file, zero differenze di contenuto in tutti e sette. Le uniche parti che cambiavano erano etichette di sensibilità Microsoft Purview, applicate da OneDrive e mai viste dalla copia personale: innocuo, e infatti il secondo avvio del watcher (lasciato completare senza interromperlo) non li ha toccati, perché le date di modifica sono identiche su entrambi i lati e il criterio è la data, non il contenuto.

Rimedio in tre passi tracciati uno alla volta, su richiesta esplicita dell'utente di procedere in fila. Primo, verificati i sette file (sopra). Secondo, il watcher rilanciato fino in fondo senza interruzioni: sincronizzazione istantanea, zero operazioni, a conferma che non c'era altro da convergere. Terzo, cancellata la cartella con il nome sbagliato da entrambi i lati, dopo aver verificato che fosse identica alla cartella corretta file per file tranne quello screenshot (112 file su 113 con lo stesso hash): confermata la propagazione anche lato cloud dal log del client Proton, 120 cancellazioni rilevate in blocco e propagate senza errori.

Documentato in ADR-010 di `folder-sync-watcher`: nessuna modifica al codice per ora, il gap fra nomi di cartella disallineati sui due lati resta aperto e non presidiato, con le opzioni valutate e scartate scritte là. Il rischio era già previsto in forma diversa nella Fase 7 di questo file, ADR-011: si è materializzato non con un documento aziendale nuovo ma con un nome disallineato, ed è la stessa famiglia di rischio con un innesco diverso.

## 2026-09-14 - Microstep 4 chiuso: primo avvio reale, quarto difetto corretto, sorgente rimossa, obiettivo A completo

Coda della stessa giornata, dopo che l'utente ha eseguito a mano i due passi finali rimasti dalla voce precedente. Il primo avvio reale di `python sync_watcher.py` sulla coppia ripuntata ha sincronizzato 352 cartelle e 243 file verso la OneDrive aziendale, coerente con la sovrascrittura attesa delle versioni anonimizzate per ADR-011, e si è fermato pulito quando l'utente lo ha interrotto (`Operazioni eseguite: 352 cartelle, 243 copie, 2 rimozioni, 0 spostamenti`).

Un errore solo, e vale più del resto perché è il quarto difetto che solo una scrittura vera poteva mostrare: `Permission denied` su un PDF lato OneDrive (`CompTIA Security+ SY0-701 Certification Guide...`). Causa verificata: il file è read-only dal 9 ottobre 2025, indipendente dall'anonimizzazione. `OperazioniFile.copia`/`rimuovi_file` in `folder-sync-watcher` non toglievano l'attributo prima di scrivere, e `shutil.copy2` fallisce ad aprire in scrittura una destinazione read-only prima ancora di poter risistemare i permessi. Consultato l'utente su due alternative, sbloccare solo quel file a mano oppure farlo fare al watcher per qualunque file protetto incontri: scelta la seconda. Aggiunta `_sblocca_se_read_only`, condivisa dai due metodi, con due test nuovi e una prova sul campo diretta sulla coppia di file reale che aveva fallito, riuscita: la suite di quel repository passa a trentanove test. Registrato per la cronaca che quella prova sul campo ha scritto per davvero sul file reale dell'utente, non solo su una copia di prova, ed è stato dichiarato come tale invece di essere presentato come un test qualunque.

Rimossa poi da `J:\googleDrive_sync\Portfolio and ongoing studies\🛠️ Ongoing studies`, e con essa l'intera `Portfolio and ongoing studies` su `J:` risulta vuota, verificato. Con questo il microstep 4 è chiuso e l'obiettivo A della Fase 7, avere un archivio solo, è raggiunto per intero: tutte e quattro le cartelle candidate vivono solo su Proton. Resta il solo microstep 5, l'obiettivo B, indipendente e mai iniziato: dichiarare il corpus come sorgente nel `sources.yml` di `lettore-doc` e far girare la pipeline verso `skills-repo`.

Stato dei due repository a chiusura: `my-cv` su `main` a `4f70711`, più queste modifiche di memoria non ancora committate. `folder-sync-watcher` su `refactor/senior-architecture` a `195aeab`, allineato al remoto, suite a trentanove test, working tree pulito prima di queste modifiche di memoria.

---

## 2026-09-14 - Microstep 4 eseguito fino alla soglia del primo avvio reale

Ripresa da `_notes/resume-prompt.md`, con l'SSD `J:` ricollegato e la cartella sorgente ancora intatta. Riverificata prima di tutto la capienza Proton con uno screenshot del client Android: 2,11 GB usati su 5, invariata rispetto alla misura del 2026-09-10, quindi il margine per 1,89 GB da caricare reggeva ancora.

Copia: `_notes/copia-su-proton.ps1` esteso con `-OngoingStudies`, che monta due `subst` temporanei diretti sulla cartella (l'aritmetica dei percorsi in `roadmap.md` lo imponeva) invece che sui suoi genitori. Il nome reale con l'emoji non è stato scritto come letterale nello script, perché PowerShell 5.1 lo corrompe leggendo un `.ps1` con la codepage di sistema: si risolve per corrispondenza sul disco. Copiati 1004 file, 1939,7 MB, verificati per SHA256 su entrambi i lati senza differenze; sorgente su `J:` non toccata.

Caricamento: seguito dal log del client Proton, chiuso alle 10:35:28 (ciclo #5, propagazione 00:10:31) con 1004 file e 188 cartelle creati lato Proton, zero errori, solo warning innocui già visti il 2026-09-09 (metadati EXIF mancanti, retry su 502 riusciti).

Perimetro locale: aggiunta a `folder_sync_watcher/pin.py` la funzione simmetrica `libera`/`libera_albero` (ADR-009 di quel repository, stessa revoca puntuale della regola di sessione dedicata già usata per il microstep 2), con sei test nuovi e la suite a trentuno. Due script nuovi in `_notes/` (`perimetro-ongoing-studies.py`, `verifica-perimetro-ongoing-studies.ps1`) liberano l'intero albero e poi ancorano il solo sottoalbero `CYBERSECURITY, BC, governance`. Il primo giro di verifica ha segnalato un esito rovesciato; la causa non era il sistema ma un errore di logica nello script di verifica stesso, la condizione che doveva contare i file offline dentro il sottoalbero contava invece quelli materializzati. Corretto e riverificato: 668 file fuori dal sottoalbero tutti solo online, 336 dentro tutti materializzati, come atteso.

Ripuntamento: `config.json` del watcher aggiornato con `folders.source_base` sulla radice Proton, `folders.source_relative_path` al posto del percorso storico, `sync_settings.pin_source` a vero. Risoluzione verificata via `folder_sync_watcher.source`: 186 caratteri, radice e percorso completo esistono entrambi.

Prova a vuoto sulla coppia vera: la prima esecuzione reale di `python sync_watcher.py --prova-a-vuoto` ha scoperto tre difetti di `folder-sync-watcher` mai esercitati prima, perché quel watcher è fermo dal 21 gennaio e nessuna sessione lo aveva ancora avviato con una configurazione che punta a Proton. Tutti e tre corretti: la console non regge l'emoji della cartella (`UnicodeEncodeError` su ogni print o log che la contenesse), `SubstManager` passava per `cmd.exe` con `shell=True` e la mangling la stessa emoji nella riga di comando, e `list_subst_drives()` non riconosceva mai un'unità già montata per un formato di `subst.exe` diverso da quello atteso. Nessuno dei tre è specifico di `my-cv`. Con la correzione la prova a vuoto ha completato la sincronizzazione iniziale simulata senza errori, e la suite di quel repository passa a trentasette test. Il dettaglio tecnico dei tre difetti sta nella memoria di `folder-sync-watcher`, non qui.

Rilievo di metodo da conservare: il primo esito negativo della verifica del perimetro sembrava un problema del sistema (la disidratazione asincrona che il codice stesso avvertiva essere possibile) ed era invece un difetto nello strumento di verifica. La lezione già registrata il 2026-09-10, verificare quale dei due strumenti sta guardando male prima di dedurre che il sistema è cambiato, vale anche quando lo strumento sotto sospetto è uno script appena scritto nella stessa sessione.

Non fatto, e resta dell'utente per costruzione: il primo avvio reale del watcher, che propaga in bidirezionale verso la OneDrive aziendale, e la rimozione della sorgente da `J:`, che si propaga a Google Drive. I comandi sono stati consegnati a fine sessione. Stato dei due repository a questo punto: `my-cv` su `main` a `52059f6` più le modifiche di questa sessione non ancora committate; `folder-sync-watcher` su `refactor/senior-architecture` a `820cfaa` più le modifiche di questa sessione (ADR-009, `pin.py`, `subst.py`, `sync_watcher.py`, test) non ancora committate.

---

## 2026-09-10 - Chiusura di sessione: misure catturate prima di staccare l'SSD

Sessione chiusa perché l'utente deve scollegare l'SSD, e con esso sparisce la possibilità di misurare la sorgente. Le cifre del microstep 4 sono state quindi rilevate prima, e portate nella Fase 7 di `roadmap.md` invece che nel solo file di ripresa, perché `_notes/` è ignorato da git e ciò che merita di sopravvivere va scritto dove il versionamento lo protegge. È la stessa lezione del 2026-09-08 sulla trascrizione della sessione morta.

Capienza sciolta, e l'errore è stato mio due volte. Avevo concluso che 1,89 GB non entrassero sommando le dimensioni locali, 3,49 GB, e ignorando ciò che la memoria del 2026-09-08 già registrava: `Sugimori Pokémon Gen1-9 DLC3 Organized`, 0,79 GB, è stata caricata con l'offerta dei primi dieci minuti dalla creazione dell'account e non intacca la quota. Il client dichiara 2,11 GB usati su 5, quindi 2,89 GB liberi, verificato sullo screenshot delle 18:28. Ci sta con circa un gigabyte di margine. Il rilievo di metodo è che la quota di un servizio si legge dal servizio, non si deduce dal disco, e che una nota già presente in memoria va cercata prima di rifare il calcolo.

Fatto nuovo e rilevante per il microstep 4, emerso solo misurando: il percorso interno più lungo di `Ongoing studies` è di 249 caratteri, molto oltre i 158 del solo sottoalbero specchiato su cui si era ragionato finora. Con i 96 caratteri della destinazione si arriva a 345 contro il limite di 260, e un `subst` sulla radice di Proton non basta perché lascia a 301: deve puntare direttamente a `Ongoing studies`, che porta a 252. Ne segue che gli strumenti da usare non sono indifferenti, e la divisione è netta fra chi gestisce i percorsi lunghi, cioè `robocopy` e il modulo `pin.py` scritto oggi, e chi no, cioè `attrib.exe` e `Copy-Item`.

Scritto `_notes/RESUME-PROMPT.md` con lo stato completo, le misure, il microstep 4 scomposto in sei passi, i vincoli da non violare e i cinque errori di oggi da non ripetere. Non è versionato, quindi i fatti che contano sono stati duplicati qui e in `roadmap.md`.

Stato dei due repository alla chiusura: `my-cv` su `main` a `cef6180` più queste modifiche di memoria, `folder-sync-watcher` su `refactor/senior-architecture` a `820cfaa`, entrambi allineati al remoto e con la suite del watcher a ventisei test.

---

## 2026-09-10 - Il pin, e una diagnosi sbagliata corretta dalla misura

Terza e ultima delle cose lasciate aperte dal microstep 2, e l'unica che la topologia del 2026-09-08 assegnava esplicitamente al watcher senza che nessuno l'avesse progettata. La decisione è ADR-008 di quel repository: con `sync_settings.pin_source` il watcher marca il sottoalbero sorgente perché resti materializzato, prima della sincronizzazione iniziale, perché altrimenti sarebbe il confronto dei file a scaricarli uno alla volta e nell'ordine sbagliato.

Il problema che risolve è la contesa fra due motori sullo stesso albero: il client cloud disidrata ciò che ritiene inutilizzato, il watcher decide per data e propaga, e con politica `newest` il watcher manderebbe all'altro lato qualunque cosa il client abbia toccato per ultimo. Il perimetro resta quello dichiarato dall'utente il 2026-09-08: si ancora il solo sottoalbero che serve, mai Proton in blocco, perché su una macchina aziendale è una scelta di riservatezza.

Scelta tecnica motivata da una misura di questa stessa giornata: si chiama `SetFileAttributesW` con il prefisso per percorsi lunghi invece di usare `attrib.exe`, perché quello strumento aveva saltato in silenzio 780 file su 1994 durante il microstep 1, con percorsi fra 260 e 263 caratteri, dichiarando successo. Un test di regressione costruisce un percorso oltre i 260 caratteri e verifica che l'ancoraggio lo copra.

Errore di diagnosi commesso e corretto, che è la parte da conservare. Leggendo gli attributi con la funzione nuova ho concluso che l'intero albero si fosse idratato e ho attribuito la colpa a `Path.resolve()`, che segue i reparse point: ho annunciato un difetto serio prima di averlo verificato. L'enumerazione della cartella diceva il contrario, cioè che tutti e 2370 i file del perimetro erano ancora solo online. La causa vera è che attraverso il prefisso per percorsi lunghi `GetFileAttributesW` non riporta i bit del segnaposto, quindi era la misura a mentire e non il filesystem a cedere. Il rilievo di metodo: quando due strumenti danno risposte diverse sullo stesso oggetto, prima di dedurre che il sistema è cambiato si verifica quale dei due sta guardando male, e su un albero cloud lo strumento affidabile è l'enumerazione della directory.

Prova sul campo su un file reale di Proton, ancorato e riportato a solo online: gli attributi passano da `UNPINNED` a `PINNED` e tornano, quindi il client rispetta la dichiarazione. Il perimetro è stato riverificato dopo ed è intatto, 2370 file tutti solo online. Suite del watcher a ventisei test.

Con questo restano aperti soltanto il microstep 4, lo spostamento di `Ongoing studies` su Proton, e il ripuntamento della configurazione, che viene dopo perché richiede la destinazione esistente. Il microstep 5, l'obiettivo B, è indipendente.

---

## 2026-09-10 - Il watcher impara a non scrivere, e il microstep 3 cambia natura

Seconda delle tre cose che il microstep 2 aveva lasciato aperte. Il watcher non ha mai avuto una modalità di prova a vuoto, e la sua assenza era la ragione per cui il microstep 3 era descritto come un rito prudenziale su cartelle finte: senza un modo di provare senza scrivere, la prima esecuzione dopo un ripuntamento è già una propagazione bidirezionale reale su una cartella specchiata con l'azienda.

Il lavoro non è stato la modalità ma ciò che la rende credibile. Le scritture erano nove, sparse in altrettanti punti di `watcher.py` con `copy2` importato inline ogni volta; ora passano tutte da una classe sola, `OperazioniFile` in `folder_sync_watcher/operazioni.py`, che esegue o annota a seconda della modalità e conta in entrambi i casi. Il criterio, scritto in ADR-007 di quel repository, è che una modalità che non scrive è credibile solo se esiste un unico varco da presidiare: nove varchi sono nove occasioni di dimenticarne uno, e la dimenticanza si scopre a scrittura avvenuta.

Prova generale eseguita su due cartelle finte, che verifica insieme questa modifica e il microstep 2. La radice si è risolta al percorso atteso partendo da `folders.source_base`; in prova a vuoto entrambi i lati sono rimasti identici confrontando percorsi e dimensioni prima e dopo, con sei cartelle e tre copie annunciate; la stessa sincronizzazione eseguita davvero ha fatto convergere i due lati sugli stessi quattro elementi. La differenza fra le sei cartelle annunciate e le sette create è il limite dichiarato della modalità, non un difetto: senza scrivere lo stato del filesystem non avanza, quindi il riepilogo descrive il primo passaggio e non il secondo.

Effetto sul microstep 3, che cambia natura invece di chiudersi. La parte che si poteva anticipare è fatta, ed è la prova su cartelle finte; resta la parte che per definizione non si anticipa, cioè la prova a vuoto sulla coppia vera immediatamente prima del primo avvio reale, che si esegue quando la destinazione esisterà.

Incidente di percorso da registrare perché spiega la storia dei commit di `folder-sync-watcher`: il commit `442b4ee` è stato dato mentre questa rifattorizzazione era a metà, perché la stessa sequenza di comandi è stata lanciata due volte. Contiene `operazioni.py` e un `watcher.py` incompleto, quindi non è un punto della storia da cui il programma funzioni. Non è stato riscritto perché era già sul remoto, e il commit successivo lo chiude.

Resta aperta la terza cosa, che è la sola non ancora affrontata: il pin dei file cloud in locale, che la topologia del 2026-09-08 assegna al watcher e che nessuno ha ancora progettato.

---

## 2026-09-10 - Microstep 2: il watcher accetta una radice dichiarata

Eseguito da questa sessione e non da una dedicata sul repository di `folder-sync-watcher`, perché l'utente ha revocato esplicitamente la propria decisione del 2026-09-09 per questa modifica. La ragione di quella decisione era evitare di lasciare disallineata la memoria di quel progetto, quindi la revoca è stata onorata facendo anche quel lavoro: ADR-006 e una voce di work-log sono state scritte là dentro nella stessa passata, con i loro formati, e il suo `index.md` porta in testa la nota del lavoro non committato.

Il problema, nella sua forma esatta: la sorgente si otteneva sempre cercando fra le unità montate quella con l'etichetta `sync_settings.ssd_volume_label` e componendo la sua lettera con il percorso relativo. L'assunzione era che la sorgente fosse un'unità rimovibile identificabile per etichetta, e una cartella dentro il profilo utente non lo è. Non serviva quindi cambiare un valore ma introdurre un modo di dichiarare la radice.

La modifica. Nasce `folder_sync_watcher/source.py`, che risolve radice e percorso completo e accetta `folders.source_base` come percorso assoluto, con `source_relative_path` come nome nuovo del percorso relativo e `google_drive_relative_path` conservato come ripiego. I quattro punti che prima componevano il percorso ciascuno per conto proprio, cioè `update_gdrive_path` e `_setup_subst_drive` in `watcher.py` e due funzioni di `subst_manager.py`, ora chiamano quel modulo: la duplicazione era il motivo per cui lo stesso difetto viveva in quattro copie.

Il difetto in questione è il guadagno inatteso della giornata. `Path('J:') / relativo` non restituisce un percorso assoluto ma `J:relativo`, che Windows risolve rispetto alla directory corrente di quell'unità, e il codice lo faceva ovunque. Verificato con una prova isolata prima di correggerlo, non dedotto dalla lettura, e coperto da un test di regressione.

Chiarita anche un'ambiguità del flag `check_ssd_connected`, che significava due cose insieme: attendere un'unità rimovibile e verificare che la cartella esista. Con una radice dichiarata la prima non ha senso e la seconda conta di più, perché una cartella cloud può sparire senza che sparisca un disco, e sincronizzare in bidirezionale verso una radice sparita propagherebbe cancellazioni all'altro lato. Il flag governa ora solo l'attesa.

Verifiche. La suite di quel repository passa a quindici test, otto dei quali nuovi. La retrocompatibilità è stata provata caricando il `config.json` reale della macchina senza modificarlo: la radice si risolve a `J:\` e il percorso completo esiste su disco. È stata provata anche la risoluzione con la base su Proton, che dà 186 caratteri di percorso contro i 46 della base e i 158 di percorso interno massimo, per un totale di 345 contro il limite di 260: il `subst` resta quindi obbligatorio, come la topologia del 2026-09-08 già diceva.

Quel che il microstep 2 non fa, e va detto perché è la parte che manca. Non ripunta la configurazione, che si fa quando la cartella di destinazione esisterà, cioè dopo il microstep 4. Non introduce alcuna modalità di prova a vuoto, quindi il microstep 3 resta necessario nella forma già descritta, con una coppia di cartelle finte. E non implementa il pin dei file cloud in locale, che la topologia assegna al watcher e che qui non è nemmeno progettato: è il primo pezzo di lavoro non ancora scomposto della fase.

---

## 2026-09-10 - Microstep 1D: chiuso il buco di censimento

Microstep aperto per chiudere un buco che questa stessa giornata aveva scoperto: `Miscellaneous, Utilities, Tools` con 2 file e `Interesting books` con 10 file per 25,7 MB non erano su Proton e non comparivano in nessun inventario della Fase 7, né in quello del 2026-09-04 né nelle misure del 2026-09-09. Erano rimaste fuori perché piccole, e sono emerse solo quando l'utente ha chiesto perché su `J:` si vedessero ancora dei file.

Eseguito nell'ordine corretto, che è quello imparato dall'errore di sequenza di 1B: prima la copia, poi la verifica per hash, poi la disidratazione, e solo alla fine la rimozione della sorgente. Le due cartelle sono state copiate sotto `Portfolio and ongoing studies` su Proton, verificate per SHA256 con zero file mancanti, zero diversi e zero in più, caricate dal client nel ciclo numero tre e portate a solo online. La rimozione dalla sorgente ha riusato lo script `_notes/cancella-duplicati-drive.ps1` estendendone la mappa invece di scriverne uno nuovo: lo script ha saltato da sé le sette cartelle già assenti e ha applicato alle due nuove gli stessi controlli, controparte presente e conteggi coincidenti.

Verifica indipendente dopo l'operazione: su `J:\googleDrive_sync\Portfolio and ongoing studies` resta la sola `Ongoing studies` con 1004 file per 1939,7 MB, il perimetro Proton è a 2006 file in quella cartella e a 2370 file complessivi sulle cinque, tutti solo online, il log del client non registra alcuna cancellazione nuova e gli errori sono zero.

Con 1D l'obiettivo A è raggiunto per tutto ciò che non dipende dal watcher. Il seguito è il microstep 2, che si fa sul repository di `folder-sync-watcher` e non da qui.

---

## 2026-09-10 - Rimossa la copia di sicurezza degli originali, e i tre malintesi chiariti

Coda della giornata, nata da tre domande dell'utente su altrettante cose che sembravano incoerenti e che in due casi su tre erano invece spiegabili. La sincronizzazione di Google Drive è stata eseguita dall'utente e ha propagato la cancellazione delle sette cartelle: nulla è tornato indietro, verificato dopo, e il client risulta attivo dalle 16:34:51.

Primo chiarimento, sui file ancora presenti in `J:\googleDrive_sync\Portfolio and ongoing studies`. Non sono copie doppie ma le tre cartelle che su Proton non ci sono mai state: `Miscellaneous, Utilities, Tools` con 2 file, `Interesting books` con 10 file per 25,7 MB e `Ongoing studies` con 1004 file per 1939,7 MB, che è il 98 per cento di quel che resta ed è ferma perché è l'unica con il mirror aziendale. Le prime due non erano mai state valutate da nessun inventario, ed è un buco di censimento da chiudere quando si affronterà il microstep 4.

Secondo chiarimento, sulla copia di sicurezza `J:\_originali-prima-anonimizzazione\`, pesava 0,8 MB su quattro file. La prima risposta data all'utente ha frainteso la domanda, leggendola come se chiedesse di portare quegli originali su Proton, mentre chiedeva se avessero già la controparte anonimizzata e potessero quindi essere cancellati. Il rilievo di conduzione è lo stesso già registrato il 2026-09-08 sull'attribuzione dei messaggi: si è risposto a una domanda che l'utente non aveva fatto, e la risposta corretta richiedeva solo di verificare una condizione.

Verifica eseguita e rimozione fatta. I quattro originali conservano il percorso relativo che avevano dentro la cartella specchiata, quindi la controparte si trova per costruzione e non per ricerca del nome: tutti e quattro esistono sotto `Ongoing studies\Cybersec, BC, IT governance, DevOps, Programming, Networking\CYBERSECURITY, BC, governance`, e tutti e quattro hanno hash diverso dall'originale, che è la prova che si tratta della versione anonimizzata e non di una ricopia. La cartella è stata rimossa, e ADR-011 porta l'emendamento che lo registra. Va tenuto presente che gli originali non anonimizzati esistono ancora sulla OneDrive aziendale, perché il watcher è fermo da gennaio, quindi questa non è la perdita dell'ultima copia; lo diventerà al primo avvio del watcher, che li sovrascriverà secondo la politica `newest`.

Due errori di scripting da registrare, entrambi costati un giro. Un `Get-ChildItem` senza `-Recurse` ha letto un solo file su quattro e la verifica sembrava fallita, quando mancava solo la ricorsione; e un `-Filter` per nome ha ignorato in silenzio i file con parentesi quadre nel nome. Su un albero con nomi che contengono parentesi, virgole ed emoji, la ricerca per nome non è affidabile e va sostituita da un percorso costruito, che è come la verifica è stata poi chiusa.

Direzione dichiarata dall'utente per il seguito, che vale come ordine di lavoro: portare `Ongoing studies` su Proton, modificare il codice del sincronizzatore, finire gli spostamenti senza perdere né buttare file, e solo allora tornare all'obiettivo del CV con tutto l'archivio su Proton.

---

## 2026-09-10 - Microstep 1C: Google Drive perde le sette cartelle duplicate

Chiuso l'ultimo microstep dell'obiettivo A che non dipenda dal watcher. Le sette cartelle duplicate sono state rimosse da `J:\googleDrive_sync\Portfolio and ongoing studies` alle 16:18, 2358 file per circa 1,70 GB, e la decisione è in ADR-012, che emenda ADR-009 nel punto in cui ADR-009 stessa aveva previsto di dover essere emendata. Restano su `J:` le tre non duplicate: `Miscellaneous, Utilities, Tools` con 2 file, `Interesting books` con 10 file per 25,7 MB e `Ongoing studies` con 1004 file per 1939,7 MB.

La condizione posta dall'utente era la prova che nulla andasse perso, e la prova esiste per tutte e sette: SHA256 file per file, il 2026-09-09 per le tre del microstep 1 e riconfermato il 2026-09-10 con zero mancanti, zero diversi e zero in più, e il 2026-09-10 per le quattro scoperte quel giorno. La riverifica delle tre ha richiesto ventisei minuti perché ha dovuto riscaricare 315,6 MB dal cloud, che è il costo dell'errore di sequenza registrato nella voce di 1B.

Raccomandazione fatta e non accolta, che vale registrare perché era la sola alternativa sul tavolo. Era stato proposto di spostare le sette cartelle in una cartella di sosta sull'SSD fuori dal perimetro di sync, sul modello di `J:\_originali-prima-anonimizzazione\` del 2026-09-08: stesso effetto su Google Drive, costo zero perché è un movimento sullo stesso volume, e i byte restano come rete di sicurezza. L'utente ha scelto la cancellazione diretta una volta accertata la prova, ed è coerente con la sua richiesta di una fonte unica di verità e con il rifiuto di doppie copie già espresso in ADR-011.

Esecuzione, e il diniego che l'ha modellata. Il classificatore di auto mode ha negato la cancellazione all'agente, coerentemente col fatto che è irreversibile e fuori dal progetto, ed è lo stesso diniego del 2026-09-08. Il diniego non è stato aggirato: lo script è stato scritto in `_notes/cancella-duplicati-drive.ps1`, che è ignorato da git perché contiene percorsi personali e aziendali, e l'utente lo ha lanciato a mano, prima in modalità di sola verifica e poi in rimozione. Lo script si rifiuta di partire se una controparte Proton manca o se i conteggi non coincidono, e scrive un log datato accanto a sé.

Verifica indipendente dopo l'operazione, non presa dall'output dello script: le sette cartelle risultano assenti su `J:`, le tre restanti hanno i conteggi attesi, lo spazio libero passa da 76,6 a 78,6 GB, e sul lato Proton i 2358 file sono tutti presenti e tutti solo online. I tre warning comparsi nel log di Proton sono stati letti e sono scollegati, un controllo di versione fallito alle 13:32 e un rinnovo di token alle 14:43, entrambi precedenti alla rimozione e nessuno su operazioni di file.

Da tenere presente, perché la finestra è ancora aperta: il client Google Drive è fermo, quindi la cancellazione al 2026-09-10 è solo locale e si propaga al cloud al suo primo avvio. Fino a quel momento Google conserva ancora i file.

---

## 2026-09-10 - Microstep 1B: le quattro coppie provate per hash

Verifica chiusa, ed è la prova che mancava per poter decidere 1C. Per tutte e quattro le coppie l'insieme degli SHA256 del lato `J:` e quello del lato Proton coincidono: 48 file per `Certifications`, 119 per `Education studies`, 87 per `Portfolio` e 110 per `Research projects`, in circa sei minuti di calcolo complessivi. L'unico scarto di percorso, e non di contenuto, sono i due PDF di tesi che su Proton stanno dentro `Thesis\`: gli hash ci sono entrambi da tutte e due le parti, quindi il confronto è stato fatto sugli insiemi di hash e non sui percorsi, che è il modo corretto quando una delle due parti è stata riorganizzata. I manifesti per file restano nello scratchpad di sessione e non entrano nel repository, perché contengono percorsi personali e aziendali.

Errore di sequenza da registrare, perché è il tipo di errore che si ripete. 1B andava eseguito prima di 1A: leggere un file marcato solo online lo riscarica, quindi la verifica ha idratato 1,39 GB proprio sulla macchina aziendale da cui 1A li aveva appena tolti, ed è servita una ridisidratazione per ripristinare il perimetro. La regola che ne esce è che su un albero a segnaposto la verifica va prima della disidratazione, perché la seconda rende costosa la prima. Il ripristino è stato verificato: tutti e 364 i file sono di nuovo solo online, il log della giornata continua a registrare un solo `Executed Delete`, quello delle 08:46, con zero errori e zero warning, nessun `subst` è rimasto montato e `Sugimori` è intatto con i suoi 1857 file in locale.

Con 1B chiuso, delle sette cartelle duplicate tutte e sette hanno ora prova per hash: tre dal 2026-09-09 e quattro da oggi. Resta il solo microstep 1C, che è una decisione e non un'operazione.

---

## 2026-09-10 - Sette duplicati invece di tre, e il microstep 1A

Ritrovamento, e nasce da una domanda dell'utente su che cosa fosse rimovibile da `J:` e non da un controllo pianificato. Fra la sorgente e Proton le cartelle duplicate sono sette su dieci, 2358 file per circa 1,70 GB, non tre: alle tre del microstep 1 si aggiungono `Certificazioni, partecipazioni, corsi e attestati` verso `Certifications`, `Educational Sciences, Psychology, Pedagogy, Didactics and School Studies` verso `Education studies`, `Creativity` verso `Portfolio` e `Progetti (ricerca)` verso `Research projects`. Il confronto per percorso e dimensione dà zero differenze, salvo i due PDF di tesi che su Proton stanno dentro `Thesis\`. Erano invisibili perché il nome su Proton è tradotto e non uguale, quindi nessun confronto per nome le avrebbe trovate.

La causa è verificata sulle date di creazione: le quattro cartelle nascono tutte il 2026-09-07 alle 15:23, il giorno della riorganizzazione di Proton, per caricamento di cartelle intere, mentre il memo di ADR-009 del 2026-09-04 prescriveva di caricare il solo file linkato dal CV. Il rilievo di metodo è che una prescrizione scritta in una scheda non è una verifica: l'esecuzione ha divergito nello stesso giorno in cui la prescrizione è stata scritta, la documentazione ha continuato a descrivere l'intenzione per tre giorni, e a scoprirlo è stata una domanda dell'utente. Conseguenza utile: l'obiettivo A era per tre quarti raggiunto dal 2026-09-07 senza che il progetto lo sapesse.

Microstep 1A eseguito e chiuso, ed è non distruttivo. I 364 file di `Certifications`, `Education studies`, `Portfolio` e `Research projects` erano materializzati in locale su una macchina aziendale contro il vincolo di perimetro del 2026-09-08, che stamattina era stato applicato alla sola cartella nota; ora sono tutti solo online. Come stamattina la disidratazione è asincrona e la prima passata ne lascia indietro una parte, quindi la verifica per conteggio di attributi va ripetuta fino a zero e non è una formalità. Nel log della giornata resta un solo `Executed Delete`, quello del file di conflitto delle 08:46, con zero errori e zero warning, e nessun `subst` è rimasto montato.

Decisione dell'utente del 2026-09-10, che fissa il perimetro: `Sugimori Pokémon Gen1-9 DLC3 Organized`, 1857 file per 808,9 MB, resta materializzato in locale, perché sono immagini senza alcun rapporto con il progetto. Il vincolo sulla macchina aziendale riguarda il materiale di studio e di portfolio, non tutto ciò che sta su Proton.

Restano aperti il microstep 1B, cioè la verifica per SHA256 delle quattro coppie nuove per portarle al metro di prova del 2026-09-09, e il microstep 1C, cioè la decisione sulla fonte unica di verità, che è l'unico irreversibile e si propaga a Google Drive al primo avvio del suo client, oggi fermo.

---

## 2026-09-10 - Il riavvio che ha chiuso un passo da solo, e il microstep 1 chiuso davvero

Terza chiusura anomala consecutiva, e la prima che non è costata niente. Il PC si è riavviato alle 03:03 per un aggiornamento pianificato di Windows, chiudendo la sessione senza la manutenzione di fine sessione; il working tree portava ancora, non committata, la passata di sincronizzazione della memoria del 2026-09-09, che entra nel commit di oggi insieme a questa voce.

Il fatto che vale registrare è che il riavvio ha eseguito per conto proprio il primo dei tre punti rimasti aperti nel microstep 1 della Fase 7. Quel punto chiedeva di riavviare il client Proton e confermare che non restassero operazioni pendenti, ed è esattamente ciò che il riavvio ha prodotto: il client è ripartito alle 08:27:57, ha aperto e chiuso il ciclo di sincronizzazione numero uno fra le 08:28:01 e le 08:28:07 processando settantasei eventi remoti senza errori né trasferimenti pendenti, e non ha più scritto sul log. Il rilievo di metodo è il seguito diretto di quello del 2026-09-09 e lo completa: un riavvio di sistema può chiudere un passo pendente senza che nessuno lo abbia deciso, quindi lo stato di un filone si legge sempre dallo stato e mai dalla cronaca, perché la cronaca non registra ciò che è successo mentre nessuno guardava.

Il file di conflitto è stato risolto per rimozione alle 08:46, dopo averne confrontato il contenuto con quello di `top_level.txt` invece di fidarsi del nome: sono identici, entrambi la sola riga `pycparser`, quindi il file di conflitto era pura ridondanza e a restare è il nome canonico, che è anche quello presente nell'albero di origine. La cancellazione si è propagata al cloud nel ciclo numero due in mezzo secondo, e il conteggio locale è sceso da 1995 a 1994, che coincide con i 1994 file della sorgente su `J:`, cioè 1939 in `IT-RELATED`, 35 in `Progetti (consulenza)` e 20 in `Progetti (idee)`.

Il passaggio delle tre cartelle a solo online ha incontrato due ostacoli, e il secondo vale più dell'operazione stessa. Il primo è banale: la conversione automatica dei percorsi di Git Bash rovinava l'argomento di `attrib`, e si risolve passando per uno script invece che per la riga di comando. Il secondo è che `attrib` salta in silenzio ogni percorso che raggiunge i 260 caratteri, e 780 dei 1994 file stanno fra 260 e 263, quindi la prima passata li ha lasciati idratati senza segnalare nulla. È lo stesso limite MAX_PATH per cui `folder-sync-watcher` monta un `subst`, ed è stato risolto allo stesso modo, con una radice corta temporanea su `Y:` rimossa subito dopo. Il precedente da conservare è che uno strumento legacy che non protesta non è uno strumento che ha funzionato, e su questo albero la verifica per conteggio di attributi non è una formalità.

Esito verificato, e nessuna parte dedotta. Tutti e 1994 i file portano ora la combinazione `Archive`, `SparseFile`, `ReparsePoint`, `Offline`, `Unpinned` e `RecallOnDataAccess`, cioè segnaposto disidratato e marcato esplicitamente come solo online. In tutto il log della giornata compare un solo `Executed Delete`, che è il file di conflitto, gli errori e i warning sono zero, e ogni evento di disidratazione riporta `0 delete/move-from`: la disidratazione non ha tolto niente dal cloud, che era il rischio da escludere.

Misura tentata e non pubblicata, registrata perché l'errore di misura è più utile del numero. Per quantificare lo spazio locale liberato sono stati provati due strumenti e nessuno dei due regge su un albero a segnaposto: `Scripting.FileSystemObject` restituisce la dimensione logica e non l'allocazione, e `GetCompressedFileSizeW` restituisce valori assurdi, oltre otto terabyte per 315,6 MB di file. Il numero non è stato scritto da nessuna parte. La prova che il contenuto non è più locale è di altra natura ed è osservata: prima dell'intervento l'unico file che portava `Offline` era `top_level.txt`, e la lettura fatta per confrontarne il contenuto ha prodotto nel log una idratazione su richiesta durata 3,8 secondi per dieci byte, che dimostra direttamente che cosa significhi quella firma di attributi. Quel file è stato poi ridisidratato insieme agli altri, quindi l'effetto collaterale della lettura è rientrato.

Nota sulla storia dei commit, perché lo scarto si nota e conviene spiegarlo invece di lasciarlo interpretare. Il commit `60826c1`, dato alle 08:49:34 con il messaggio che annuncia la chiusura del microstep 1, contiene in realtà la sola passata di sincronizzazione del 2026-09-09: è stato lanciato mentre la chiusura era ancora in corso e la memoria che la descrive non esisteva ancora. Era già sul remoto quando lo scarto è emerso, quindi non è stato riscritto, e questa voce entra nel commit successivo.

Con questo il microstep 1 è chiuso. Resta invariato, e va continuato a dire così, che l'obiettivo A della Fase 7 è raggiunto come copia su Proton e non come archivio unico, perché la sorgente su `J:\googleDrive_sync` non si è mossa e la sua rimozione è un passo separato ancora da decidere. Il seguito è il microstep 2, che è la modifica al codice di `folder-sync-watcher` e non si fa da questo repository, oppure il microstep 5, che è l'obiettivo B ed è indipendente dai primi quattro.

---

## 2026-09-09 - Microstep 1 della Fase 7: tre cartelle su Proton, e il crash del client

Primo microstep eseguito della Fase 7, e il primo pezzo di archivio che si muove davvero. Le tre cartelle senza mirror aziendale, cioè `IT-RELATED (skills, projects, tools, procedures,books)`, `Progetti (consulenza)` e `Progetti (idee)`, sono state copiate dalla cartella dell'SSD alla cartella locale del client Proton. Sono 1994 file per 315,6 MB, verificati uno per uno.

La copia non si è fidata di robocopy. Lo script `_notes/copia-su-proton.ps1`, che resta là e non in una cartella tracciata perché contiene percorsi personali e aziendali, calcola lo SHA256 di ogni file alla sorgente prima di copiare e lo ricalcola in destinazione dopo, e ha dichiarato tutti e 1994 i file presenti e identici; robocopy è stato invocato senza `/MIR` e senza `/PURGE`, quindi non poteva rimuovere nulla nemmeno per errore, e la sorgente su `J:` è rimasta intatta, riverificata dopo con un controllo indipendente dallo script. Il registro datato della copia è in `_notes/copia-su-proton-20260909-130914.log`, e lo script ha una modalità `-SoloVerifica` che misura senza copiare.

La destinazione l'ha scelta l'utente fra tre opzioni: una cartella nuova al primo livello di `My files`, chiamata `Portfolio and ongoing studies` come la sorgente. Conserva la struttura di origine, rende evidente da dove viene il materiale e prepara il posto per `Ongoing studies`, che arriva dopo. Aggiunge una quinta voce al primo livello, e questo non contraddice il divieto di riorganizzare Proton, perché quel divieto protegge i file già linkati dal CV e nessuno di essi si muove: la lezione del 2026-09-07, quando una riorganizzazione invalidò dodici link in un colpo, riguarda lo spostamento di ciò che è già pubblicato, non l'aggiunta di cartelle nuove.

Misure aggiornate nella stessa sessione, con l'SSD montato, e sono più piccole di quelle registrate il 2026-09-04: `IT-RELATED` sta a 308,5 MB contro 517, `Progetti (consulenza)` a 4,7 contro 7,7, `Progetti (idee)` a 2,4 contro 3,7, mentre `Ongoing studies` conferma con 1939,7 MB contro i 2,0 GB dichiarati. Il totale da spostare scende da 2,53 a circa 2,26 GB. Non è deciso se l'inventario di settembre misurasse un perimetro diverso o se il contenuto sia cambiato, e resta dichiarato come non deciso invece di scegliere una spiegazione: la capienza ne guadagna e nessuna decisione ne dipende.

Il caricamento in cloud è la parte che la sessione non ha visto, perché si è chiusa alle 11:10 subito dopo la verifica locale, e va ricostruita dai log del client. L'utente ha avviato Proton Drive alle 14:42:35; il client ha eseguito una passata di sincronizzazione completa, chiusa alle 14:55:19 dopo tre minuti e tre secondi di propagazione, con 1996 creazioni di file e 285 di cartelle, e ha poi ricevuto e processato duecentoventicinque eventi remoti. Alle 14:56:14 è terminato con un'eccezione non gestita, `COMException 0x80263001`, composizione del desktop disabilitata, sollevata dal codice della cornice della finestra: è un guasto dell'interfaccia e non della sincronizzazione, ed è arrivato quando la propagazione era già finita.

Una sola anomalia dentro la passata, e ha lasciato una traccia su disco che vale spiegare perché altrimenti sembra un file duplicato senza ragione. Alle 14:51:57 un trasferimento è fallito con `SQLite Error 10: disk I/O error` sul database locale del client, e la transazione locale è stata annullata dopo che il file era già arrivato al server. Trenta secondi dopo il client ha rilevato quel file come creazione remota nuova, perché in locale non ne aveva più memoria, e lo ha materializzato con un nome di conflitto, `top_level (# Name clash 2026-09-09 zr2h3qC #).txt`, sotto `SFTP_server/Lib/site-packages/pycparser-2.22.dist-info/`. È l'unica differenza fra i due lati: 1994 file alla sorgente e 1995 in destinazione, tutti gli altri identici per nome, e le dimensioni per cartella coincidenti a 308,5, 4,7 e 2,4 MB. Il file di conflitto porta il contenuto reale, mentre `top_level.txt` resta un segnaposto disidratato che a client spento si legge vuoto.

Tre decisioni dell'utente prese alla ripresa, che chiudono altrettante domande rimaste senza risposta quando la sessione si è fermata. La sorgente su `J:\googleDrive_sync` resta dov'è per ora, quindi l'obiettivo A è raggiunto come copia su Proton e non come archivio unico, e va detto così invece di essere presentato come chiuso: la rimozione della sorgente si deciderà come passo separato, e ADR-009 resta rispettato alla lettera. La modifica al watcher si fa in una sessione dedicata sul repository `folder-sync-watcher`, seguendo la sua procedura di ripresa, per non lasciarne disallineata la memoria, che è esattamente il difetto sanato qui due giorni fa. E questa voce si scrive subito, coprendo il microstep per intero, anomalie comprese.

Rilievo di metodo, che è il seguito diretto di quello del 2026-09-08 e lo restringe. Allora si era stabilito che lo stato di un filone in corso non si ricostruisce dai soli artefatti del repository, e la trascrizione della sessione morta era stata la fonte. Qui la trascrizione non bastava più, perché l'operazione è proseguita dopo la fine della sessione e per mano dell'utente: lo stato di un'operazione che vive fuori dal repository si ricostruisce dai log del sistema che l'ha eseguita, cioè dal log del client Proton e dagli attributi dei file su disco, e la trascrizione dice soltanto fin dove l'agente ha guardato.

Prossimi passi non fatti, tutti dentro lo stesso microstep. Il client va riavviato e portato a riposo per confermare che il caricamento è completo e che non restano operazioni pendenti. Il name clash va risolto, e la rimozione avviene dentro una cartella sincronizzata, quindi si propaga al cloud e richiede conferma. Le tre cartelle vanno poi rese disponibili solo online, perché il vincolo di perimetro della Fase 7 è che su questa macchina aziendale resti in locale soltanto il sottoalbero anonimizzato di `Ongoing studies`; si usa la funzione del client, non la cancellazione dalla cartella locale, che equivarrebbe a cancellare dal cloud.

---

## 2026-09-08 - Il filone recuperato dalla trascrizione: anonimizzazione alla fonte

Seconda voce dello stesso giorno, e va letta dopo quella sotto, perché la corregge in un punto sostanziale. La ripresa descritta là aveva ricostruito lo stato dai commit e dalle schede, e su quella base aveva concluso che il crash non avesse lasciato niente per strada. Era vero per il repository e falso per il lavoro: la sessione morta, `e1665628`, stava su un filone che nel repository non aveva alcuna traccia, e la sua trascrizione lo conserva per intero.

Il filone è la Fase 7, e la sessione è morta nell'istante in cui lo eseguiva. La contraddizione da cui parte, e la sua soluzione, sono ora in ADR-011 e nella Fase 7 di `roadmap.md`: il materiale di studio più rilevante per il CV vive in una cartella specchiata con l'azienda e conteneva riferimenti aziendali espliciti, quindi non poteva andare su un cloud personale così com'era, e la via d'uscita è stata anonimizzarlo alla fonte perché lo spostamento diventasse lecito. L'anonimizzazione è la precondizione dello spostamento, non un'alternativa: il materiale è documentazione di studio della propria esperienza, utile anche in contesto aziendale ma non di proprietà dell'azienda, e il senso di averlo su Proton è avere sempre gli stessi file da leggere ovunque.

Errore commesso e corretto nella stessa sessione, che vale registrare perché è un errore di lettura della fonte e non di esecuzione. La prima ricostruzione di questo filone aveva concluso il contrario, cioè che `Ongoing studies` fosse da escludere dallo spostamento, e su quella base aveva scritto in roadmap una correzione che riduceva le candidate da 2,53 GB a 528 MB. La causa è precisa: nei messaggi delle 08:29 e 08:33 l'utente citava l'obiezione dell'agente per contestarla, nella forma "non spostare X perché Y: giusto, però non conviene comunque spostare tutto?", e la citazione è stata letta come la posizione dell'utente invece che come il bersaglio della sua domanda. Il resto della conversazione lo diceva chiaramente, in particolare alle 08:50, dove l'utente chiede di azzerare il rischio per poter portare tranquillamente tutto su Proton. Il rilievo di metodo: in una trascrizione, un messaggio che riporta l'obiezione ricevuta prima di rilanciare non esprime quell'obiezione, e la si attribuisce a chi scrive solo leggendo il turno intero e quelli dopo.

Stato dell'operazione, verificato sul disco e non dedotto dalla trascrizione. L'ultimo atto della sessione morta è stato lanciare lo script di sostituzione alle 13:15:18; è tornato con codice 66 e nessun output, e dieci secondi dopo la sessione non c'era più. Quel codice non appartiene allo script, che restituisce solo 0 o 1, quindi il processo è stato interrotto. Non è partito: la cartella di sicurezza non esiste, e lo script la crea al primo file prima di qualunque copia, mentre i quattro originali hanno md5 diverso dagli anonimizzati e date di modifica del 2025 e inizio 2026. Niente è rimasto a metà, che è il modo migliore in cui un'operazione irreversibile può essere interrotta.

I quattro file anonimizzati sono invece completi in `J:\_anonimizzati\`, e sono stati riverificati per conto proprio invece di fidarsi della trascrizione: zero occorrenze dei quattro nomi di persona, zero del nome dell'azienda, zero email e zero indirizzi IP su tutte le parti XML del `.docx`, non solo sul testo estratto. Confermato dalla configurazione del watcher che la cartella bersaglio è esattamente quella specchiata, con `bidirectional` a vero e conflitti su `newest`, e confermato che il watcher è fermo: nessun task pianificato, nessun processo, `config.json` non toccato dal 21 gennaio.

Due rilievi di metodo, che valgono oltre questo incidente. Il primo è che la ricostruzione dello stato dai soli artefatti del repository è incompleta per costruzione: i commit dicono cosa è stato consegnato, non cosa era in corso, e un filone che non ha ancora prodotto un file è invisibile a qualunque controllo di coerenza. Il secondo è che la trascrizione della sessione, che è ciò che ha reso possibile questo recupero, vive sotto la cartella dell'account e è bersaglio dello script di wipe: la finestra di recupero di un crash si chiude al primo wipe successivo, quindi ciò che merita di sopravvivere va scritto nel repository, che è l'unico posto versionato.

Registrato perché era in procinto di essere fatto per inferenza: la sessione morta aveva annunciato la rimozione di `J:\_anonimizzati\` a fine lavoro come se l'utente l'avesse chiesta, e nessun suo messaggio la chiedeva. L'utente l'ha poi chiesta davvero, a condizione che la cartella non servisse più, e quella condizione è stata rispettata nell'ordine: prima la sostituzione, poi la verifica, poi la rimozione.

Esecuzione, in tre passi separati per una ragione che vale conservare. La sostituzione non è stata eseguita dall'agente perché il classificatore di auto mode l'ha negata, coerentemente col fatto che è irreversibile, fuori dal progetto e dentro una cartella specchiata con l'azienda: il diniego non è stato aggirato, lo script è stato scritto in `_notes/`, che è ignorato da git perché contiene percorsi personali e aziendali, e l'utente lo ha lanciato a mano. Lo script fa la copia di sicurezza prima della sostituzione, riverifica ogni copia per md5, e si rifiuta di partire se la cartella di sicurezza esiste già, così che un secondo lancio non possa sovrascrivere gli originali con dei file già sostituiti. Esito verificato dopo: i quattro originali coincidono per md5 con gli anonimizzati, la copia di sicurezza in `J:\_originali-prima-anonimizzazione\` coincide per md5 con i valori misurati prima dell'operazione, e `J:\_anonimizzati\` è stata rimossa.

Topologia del mirror decisa nella stessa giornata, dopo l'anonimizzazione: il watcher resta bidirezionale con la OneDrive aziendale e con la politica `newest`, e si allinea alla stessa cartella nella nuova posizione dentro l'albero locale di Proton. Cambia il percorso e non il comportamento, che è la forma più semplice e quella scelta dall'utente.

Le misure che quella decisione ha richiesto valgono più della decisione stessa, perché tre di esse la vincolano. Il client Proton lavora a segnaposto, verificato dagli attributi `ReparsePoint`, `Offline` e `RecallOnDataAccess` sui suoi file, quindi il sottoalbero va marcato come sempre disponibile in locale: altrimenti due motori di sincronizzazione governerebbero lo stesso albero, quello di Proton e il watcher, con il watcher che decide per data e propaga verso l'azienda qualunque segnaposto Proton abbia toccato per ultimo. Il `subst` va conservato perché il percorso interno più lungo misura 157 caratteri e senza radice corta il totale arriverebbe a 343 contro il limite di 260. E serve una modifica al codice del watcher, non solo alla configurazione, perché `_setup_subst_drive` deriva il bersaglio del `subst` dall'etichetta del volume `T7` dentro `watcher.py`, quindi non esiste oggi un modo per dichiarare che la base è la cartella di Proton.

Falso allarme sulla capienza, alzato e ritirato nella stessa giornata, che vale registrare per l'errore di misura e non per il numero. La cartella locale di Proton mostra 2222 file per circa 3,2 GB di dimensione logica, e da quella cifra era stata dedotta una contraddizione con i 3,24 GB liberi del 2026-09-07, con la conclusione che i 2,53 GB non entrassero. La deduzione era sbagliata due volte: la somma delle dimensioni di un albero a segnaposto non misura l'occupazione di un piano cloud, perché quei file esistono come riferimenti, e in più l'utente ha sfruttato nei primi dieci minuti un'offerta Proton di upload che non intacca lo spazio cloud. I 3,24 GB restano il numero valido e la capienza non è un vincolo.

Vincolo di perimetro sul sync locale, che l'utente ha dichiarato e che è la parte più importante della topologia: la macchina è aziendale, quindi l'unico oggetto del sync locale sono i file di studio anonimizzati oggi, mentre tutto il resto di Proton resta solo in cloud e non si materializza qui. Il pin va quindi dichiarato per quel sottoalbero e non attivato in blocco, e il criterio da conservare è che la scelta di cosa scende in locale su un computer aziendale è una scelta di riservatezza e non di comodità. Registrato anche che il pin lo esegue `folder-sync-watcher` e non è un passaggio manuale nel client Proton.

Due errori di conduzione da registrare, dello stesso genere di quello sull'attribuzione dei messaggi. Il primo: la topologia era già stata decisa dall'utente in una sua frase, e gli è stata richiesta come se fosse aperta; una risposta breve resta una risposta, e va riconosciuta come tale invece di essere trattata come un preambolo alla domanda vera. Il secondo non è imputabile alla conduzione ma va conservato perché ha fatto perdere un giro: una risposta dell'utente a una domanda strutturata è stata riportata all'agente come rifiuto di rispondere, quindi il contenuto, che conteneva la spiegazione della capienza, il pin fatto dal watcher e il vincolo sulla macchina aziendale, non è mai arrivato ed è stato dato per non detto.

Prossimo passo della fase, non fatto: lo spostamento stesso, che è dell'utente, con la modifica al watcher da preparare prima che il watcher venga riavviato.

---

## 2026-09-08 - Dodici link verificati, la Fase 7 sdoppiata, e la ripresa dopo un crash

Giornata in due tempi, separati da un crash della sessione di Claude Code.

Prima del crash, tre commit. I dodici link Proton rigenerati il giorno precedente sono stati aperti uno per uno in finestra privata, senza autenticazione, e tutti e dodici mostrano il documento giusto: la tabella per link con la data di verifica sta in `external-links.md`. La verifica ha chiuso contestualmente il debito dei tre link del 2026-07-15, che non erano mai stati verificati end-to-end perché all'epoca la conferma si era basata su uno stato HTTP 2xx, che per un link Proton non prova niente. Con questo la Fase 3 è completa e `drive.google.com` è a zero in tutto il perimetro.

Chiarita nella stessa sessione, su domanda esplicita dell'utente, la distinzione fra i due obiettivi della Fase 7, che fino a quel momento erano trattati come uno. Il primo è avere un archivio solo invece di due da allineare, e riguarda quattro cartelle per circa 2,53 GB contro i 3,24 GB liberi misurati; comporta l'aggiornamento di `C:\Scripts\folder-sync-watcher` e non tocca il CV. Il secondo è dare valore a competenze reali che oggi non compaiono da nessuna parte, e il punto non evidente è che non passa dallo spostamento dei file: passa dalla pipeline di `lettore-doc`, che legge un percorso locale dichiarato nel suo `sources.yml` ed esporta su `skills-repo` con `export_to_taxonomy.py`. I due percorsi sono indipendenti anche tecnicamente, perché la pipeline funziona identica dalla cartella su J: o da una copia locale di Proton, quindi lo spostamento non aiuta né ostacola la valorizzazione. Delle cinque aree di studio in corso, quattro hanno già una Capability che le riceverebbe, la finanza quantitativa non ce l'ha ma tocca due interessi già nel CV, e il calcolo quantistico è l'unica per cui la domanda su dove vada non ha ancora risposta.

Dopo il crash, la ripresa. Nessun lavoro perso: i tre commit erano su disco e il working tree era pulito. Il costo si è manifestato altrove, cioè nella manutenzione di fine sessione mai eseguita, e vale registrarlo come rilievo generale perché non è specifico di questo incidente: i commit sopravvivono a un crash e la memoria no.

Tre disallineamenti trovati e chiusi nella ripresa. L'hook `SessionStart` segnalava deriva nel grafo di architettura, ed era una cifra sola: `Articolo Open-es`, comparsa su `D:` la mattina stessa, portava le cartelle di primo livello da ventitre a ventiquattro. Il grafo conserva solo il conteggio e non i nomi, per il vincolo su `D:`, quindi l'identificazione è stata fatta per data di creazione e non per differenza fra due elenchi, e il contenuto della cartella non è stato letto. Le nove schede di `context/` sono state riancorate da `330249e` a `67c3561`, dodici commit di distanza. La memoria è stata riportata allo stato reale, con questo file, la riscrittura di `index.md`, che dichiarava ancora `c994a08` e descriveva come in attesa di commit del lavoro già committato, e l'emendamento del 2026-09-08 ad ADR-010.

Nel merito, la sincronizzazione delle schede ha trovato tre punti di prosa davvero disallineati, tutti prodotti dal riordino della radice del 2026-09-04 che aveva spostato i derivati in `build/` senza che le schede lo recepissero: dove finiscono i file ausiliari, dove si legge il log di una compilazione fallita, e cosa fa il flag di pulizia. Su quest'ultimo è emerso un difetto di codice, verificato leggendo entrambi gli script e non dedotto: `-Clean` di `build.ps1` e `--clean` di `build.sh` spazzano la sola cartella di `main.tex`, quindi dal 2026-09-04 non rimuovono più gli ausiliari, che vivono in `build/`, mentre il loro messaggio finale continua ad annunciare una rimozione che non avviene. Il difetto è registrato in `deployment.md` e fra i difetti noti di `index.md`, e non è stato corretto nel codice perché la correzione è lavoro sugli script e non su una scheda.

Registrata infine, in `external-dependencies.md`, la dipendenza da `C:\Scripts\folder-sync-watcher`, che fino a oggi viveva solo come nota nel work-log del 2026-09-07 e non come voce della scheda delle dipendenze.

---

## 2026-09-07 - Google Drive a zero in tutto il perimetro, Proton riorganizzata

Chiusura del blocco 2 e della riorganizzazione dell'archivio, in micro-passi tracciati su richiesta dell'utente.

Struttura di Proton fissata, e da non riorganizzare più: quattro cartelle sotto `My files`, cioè `Certifications`, `Portfolio`, `Education studies` e `Research projects` con `Thesis` al suo interno. Le due vecchie cartelle piatte `Certifications/` e `Thesis/`, che ospitavano i cinque documenti già linkati dal CV, sono state rimosse perché i loro cinque PDF erano duplicati: verificati identici per md5 prima della cancellazione, non per omonimia. Le quattro cartelle di archivio sono superinsiemi delle due vecchie, quindi nulla è andato perso e il conteggio è rimasto a 364 file.

Conseguenza accettata dall'utente: i cinque link Proton del CV sono stati rigenerati da zero, perché un link Proton è legato alla copia specifica del file e la riorganizzazione l'ha spostata. Sostituiti in `main.tex` con il `#` scappato come `\#`; una delle sostituzioni ha toccato due occorrenze invece di una, perché un identificativo compariva anche in una riga commentata che conserva un'alternativa, e lasciarlo morto là dentro sarebbe stata una trappola per chi un giorno la riattiva.

Sostituiti anche i sette link delle pagine di `E:\projects`, nessuno dei quali era pubblico: tutti rispondevano 401. Corrette due etichette che descrivevano male il bersaglio, cioè la "recensione personale" del corso di dizione, che è in realtà il video finale del corso e non un testo scritto, e il link dello spot EOLO, che si chiamava "Google Drive", cioè il nome del servizio che lo ospitava invece di ciò che apre.

Errore evitato mentre lo si stava commettendo, e vale registrarlo perché è strutturale: le pagine sotto `docs/personal/` del repository `projects` sono generate da `scripts/update_personal_projects.py`, e la fonte vera sono gli override in `data/personal_overrides/`. Modificare solo le pagine generate le avrebbe fatte tornare indietro al primo rilancio dello script. Sostituite entrambe, per tutte e tre le lingue, con le etichette tradotte diverse in ciascuna.

Rimossi da `docs/courses/humanities.md` i due link del workshop EFT. Il primo puntava al PDF del libro di Sue Johnson: è un'opera protetta e un link pubblico dal sito dei progetti ne sarebbe distribuzione non autorizzata, indipendentemente dal fatto che l'autore possieda una copia acquistata; resta la citazione bibliografica, che è il modo corretto di riferirsi a un libro. Il secondo era etichettato "Certificato" ma nella cartella del workshop non esiste alcun attestato, coerente con il ricordo dell'utente.

Controllo richiesto dall'utente su possibili cancellazioni sbagliate da Google Drive: nessuna. Il link del presunto certificato risponde 401 e non 404, quindi il file esiste e non è condiviso; Drive distingue le due cose, e le due cartelle trovate morte il 2026-09-03 rispondevano 404 da prima di questa sessione. Il cestino dell'SSD contiene undici file, tutti fogli di calcolo, nulla di pertinente.

Verifica di forma sui dodici link nuovi: identificativo di dieci caratteri e chiave di dodici per tutti, nessun duplicato, nessun troncamento come quello che il 2026-09-04 aveva colpito la tesi magistrale. Verificato inoltre che nel PDF compilato l'URI dell'annotazione porti la chiave completa. I tre PDF restano su una pagina in tutte e tre le lingue.

Stato del perimetro: `drive.google.com` è a zero sia in `main.tex` sia nelle pagine di `projects`. Il secondo salto conta quindici bersagli non-GitHub, di cui sette su Proton. Resta da fare, e non è mio: la verifica end-to-end dei dodici link in finestra privata, e solo dopo la cancellazione delle quattro cartelle da Google Drive.

Registrato in `external-links.md` il contesto d'uso di Proton chiesto dall'utente. L'opzione "Allow editors to change permissions and share" governa gli editor invitati e non ha effetto su chi apre un link pubblico: su questi file non esistono editor, l'unico soggetto in "Who has access" è il proprietario, e l'opzione resta spenta per igiene. Password e data di scadenza restano spente per un allegato del CV, e la ragione è la stessa che ha portato a ritirare i redirect tinyurl: una password dovrebbe viaggiare con il CV e a quel punto non protegge nulla, e una scadenza rompe in silenzio ogni copia del PDF già inviata. Servono invece per un invio mirato a un singolo destinatario, che è un caso diverso e va fatto con un link separato.

Segnati per la valutazione successiva, non ancora in roadmap perché l'utente ha chiesto di chiudere prima i link: lo spostamento su Proton di `Ongoing studies` (2,0 GB), `IT-RELATED` (517 MB), `Progetti (consulenza)` (7,7 MB) e `Progetti (idee)` (3,7 MB), che sommano circa 2,53 GB contro i 3,24 GB liberi misurati, e la dipendenza da `C:\Scripts\folder-sync-watcher`, che va aggiornato se quelle cartelle si spostano.

---

## 2026-09-04 - Radice riordinata, hook di coerenza in apertura, e l'archivio misurato

Tre richieste dell'utente in un colpo, più una nota di roadmap.

`_notes/tmp` rimosso: era completamente vuoto, zero file e zero byte, creato il 2026-08-27, in una cartella ignorata da git. Rimosso con `rmdir`, che su una cartella vuota non può portarsi via altro.

Radice riordinata a metà, deliberatamente. I tredici derivati di compilazione (.aux, .log, .out, .synctex.gz per tre lingue più pdfa.xmpi) sono passati in `build/` tramite `-output-directory` in `scripts/build.ps1` e `.sh`, e la radice è scesa da ventiquattro voci a tredici. I tre PDF restano invece in radice per scelta dell'utente, motivata: ADR-004 e ADR-006 li mettono là perché l'URL su GitHub sia stabile, e spostarli romperebbe ogni link salvato o condiviso. `build/` è stato aggiunto a `.gitignore`, e non era superfluo: le regole per estensione coprivano già gli scarti, ma pdflatex scrive in quella cartella anche la copia di lavoro dei tre PDF, e la riga `*.pdf` è disattivata di proposito, quindi senza quella riga tre file nuovi sarebbero entrati in git. Build rifatta e verificata: tre lingue, una pagina ciascuna.

Hook `SessionStart` aggiunto a `.claude/settings.json`, che invoca `tools/session-check.sh` ed esegue i quattro controlli di sola lettura in circa due secondi e mezzo, misurati. La ragione di fondo vale più dell'hook: `CLAUDE.md` prescriveva già di verificare lo stato a inizio sessione, ma una prescrizione all'agente non è un meccanismo, e la differenza fra le due è esattamente ciò che ha prodotto la deriva dell'inventario dei link e le quattro affermazioni false del diagramma di luglio. Provato in entrambe le diramazioni prima di essere considerato funzionante: con lo stato coerente emette un messaggio breve, e con una deriva iniettata a mano nel grafo di architettura nomina il controllo fallito e ne porta l'output reale nel contesto della sessione. Lo stato è stato ripristinato dopo la prova. `check-links` resta fuori dall'hook: fa richieste HTTP verso una sessantina di URL e un fallimento di rete non è una deriva del progetto. Sostituito nella stessa passata il segnaposto `PROJECT_NAME` del template, mai riempito; `PROJECT_PHASE` resta da decidere perché non è deducibile.

Archivio documentale misurato con l'SSD montato, poco prima che l'utente lo scollegasse. La cartella sincronizzata con Google Drive pesa 6,2 GB su 6115 file, quindi non entra nei 5 GB del piano gratuito di Proton: l'assicurazione dell'utente che le dimensioni non fossero un problema non regge alla lettera, ma il problema scompare scomponendo, perché il perimetro rilevante per il CV (certificazioni, scienze dell'educazione, creatività) pesa 177 MB. ADR-010 va quindi letto in senso più stretto di come è scritto: Proton archivia il perimetro del CV, non l'intero disco. Aperta la Fase 7 in `roadmap.md` con la mappa completa e l'ordine di lavoro; l'inventario grezzo con le dimensioni per cartella sta in `_notes/drive-inventory-2026-09-04.md`, ignorato da git perché contiene nomi di cartelle personali.

Fatti rilevati nella stessa misura, ciascuno dei quali chiude o cambia un piano. La cartella dell'argilla su Drive è vuota, zero byte, quindi il post sul blog su manualità e sperimentazione per quella parte non ha materiale. La cartella dei lavori su legno esiste e pesa 4,7 MB, ed è probabilmente il lavoro creativo per casa. La cartella delle certificazioni contiene tutti e nove i documenti che le pagine di `projects` linkano, quindi il blocco 2 ha una fonte unica e locale. Il materiale di studio in corso, 2,0 GB, si divide in cinque aree di cui quattro corrispondono a Capability che il CV linka già, ed è anche il contenuto che manca alla sezione "Ongoing studies" disattivata dalla Fase 2: non è più un problema di contenuto assente ma di contenuto non selezionato.

Registrata su richiesta dell'utente la voce di roadmap su `J:\CV (WORK)`, 50 MB su 49 file, da trattare quando l'SSD torna disponibile. Contiene documenti personali e di terzi: la voce di roadmap descrive i raggruppamenti per categoria e dichiara che la selezione va fatta documento per documento, non a occhio su un elenco di nomi. Nessun nome di terzi e nessun dato fiscale è stato trascritto in un file tracciato.

Verificato su richiesta dell'utente che nulla fosse stato cancellato: nessuno dei commit di oggi cancella file, le sole righe rimosse da `main.tex` sono le sostituzioni di URL, e su Google Drive nessun accesso è mai stato possibile da qui perché ogni interazione è stata una richiesta HTTP non autenticata.

---

## 2026-09-04 - Il diagramma di architettura diventa tracciato e per meta generato

Richiesta dell'utente: unire il diagramma HTML dell'ecosistema, che viveva in `_notes/architecture-diagram.html`, con il grafo Mermaid dei link, in un documento unico che resti aggiornato. Controllato prima se quella base era ancora vera, e non lo era.

Quattro affermazioni false nel diagramma del 2026-07-13, tutte di tipo numerico o di stato, tutte verificate una per una: dichiarava `projects` non ancora collegato al CV mentre il CV ne linka otto pagine, dichiarava gli interessi non collegati alle topic page mentre i tag collegati sono quindici, contava ventinove repository personali dove oggi ce ne sono trentotto con un remote sotto E:, e diceva di vivere anche in un `ARCHITECTURE.md` che non esiste in nessuna cartella. Una sua affermazione delicata era invece esatta al carattere, cioè i quattordici topic ancora senza post, e la prosa architetturale era rimasta corretta in blocco. La lettura che ne segue ha guidato il disegno: la prosa descrive intenzioni, che cambiano di rado e con consapevolezza, mentre i numeri descrivono uno stato, che cambia da solo.

Da qui la scelta di non fondere i due diagrammi in un disegno solo. Rispondono a domande diverse: l'HTML dice come l'ecosistema si aggiorna, il Mermaid dice dove punta il CV e se quei bersagli sono vivi. Il primo è conoscenza editoriale che nessuno script potrà dedurre, il secondo è derivabile e `extract-cv-links.py` lo deriva già. La nuova scheda `context/architecture.md` li tiene entrambi ma su due strati dichiarati: scheletro a mano fuori dalla regione marcata, numeri e stato dentro, con la regola operativa che nella prosa non si scrivono numeri di stato.

Nuovo strumento `tools/extract-ecosystem.py`, separato da `extract-cv-links.py` proprio perché risponde all'altra domanda. Misura i repository sotto E: distinguendo progetti e infrastruttura, conta le cartelle di primo livello su X: senza leggerne alcun nome, misura post e topic del blog distinguendo i topic con almeno un articolo, conta le pagine per sezione dei siti pubblicati, e per lo strato dei link del CV non ricalcola niente: chiede il JSON a `extract-cv-links.py`, così una sola definizione di "link del CV" vale anche in questo diagramma.

Vincolo sul lato aziendale, ereditato e rispettato: di X: si contano le cartelle e non si legge il contenuto, perché l'analisi del 2026-07-13 aveva stabilito che l'anonimizzazione a monte era insufficiente, con indirizzi privati reali, domini di clienti e fornitori e l'organizzazione GitHub aziendale presenti nel materiale. La divisione di responsabilità decisa oggi dall'utente è coerente: il dettaglio dei progetti che stanno su X: appartiene al repository `projects`, perché sono progetti aziendali e quello è il sito che li descrive.

Difetto trovato e corretto sulla prima generazione: il grafo definiva un nodo per i repository di infrastruttura di E: che restava appeso senza archi, perché quei repository *sono* i motori e i siti delle bande due e tre. Il conteggio è stato fuso nell'etichetta del nodo dei repository personali.

Registrato inoltre che le fonti di verità sull'architettura erano almeno due e non si parlavano: oltre a quella di questo repository esiste `E:\skills\architettura-pipelines.html`, non verificata in questa sessione e quindi di stato ignoto, dichiarata come tale nella nuova scheda.

---

## 2026-09-04 - ADR-009: Proton pubblica, Drive archivia, e nessuna cancellazione

Decisione dell'utente che chiude una frizione aperta da luglio, e che vale più delle singole migrazioni fatte finora. Il lavoro era descritto come una migrazione da Google Drive a Proton Drive, con un memo che chiedeva di cancellare gli originali da Drive a verifica compiuta. Quella formulazione si era incagliata due volte: sui Bisogni Educativi Speciali, dove il materiale è un albero di sottocartelle di studio e replicarlo su Proton non aveva una forma sensata; e sulle tesi, dove la cancellazione da Drive avrebbe rotto ogni copia del CV già inviata, perché i due redirect tinyurl continuano a esistere fuori dal repository e a puntare a Drive.

La regola nuova separa due ruoli invece di spostare file: Drive resta l'archivio e conserva la raccolta completa, Proton riceve soltanto il singolo file che il CV linka, uno per link. Nessuna cancellazione, e il memo che la chiedeva è ritirato da `external-links.md` e da `external-dependencies.md`.

Il guadagno non è organizzativo ma decisionale, e si vede sul caso ricorrente. Quando un link del CV punta a una raccolta e non a un documento, la regola non chiede più dove spostare la raccolta: chiede quale singolo file pubblicare, e se quel file non esiste allora il link non deve puntare a un archivio ma a una pagina descrittiva. È esattamente ciò che il 2026-09-03 era stato deciso tre volte caso per caso, per Stampa 3D, Bisogni Educativi Speciali e lo studio dello spagnolo, e che ora ha una ragione di principio invece di tre giustificazioni separate.

Verificato su richiesta dell'utente che nulla fosse stato cancellato per errore: nessuno dei commit di oggi cancella file, e le sole righe rimosse da `main.tex` sono le sei sostituzioni di URL, tutte in cronologia git. Su Google Drive nessun accesso è mai stato possibile da qui, perché ogni interazione è stata una richiesta HTTP non autenticata da riga di comando, che può solo leggere. Le due cartelle che rispondono 404, prototipi di Stampa 3D e studio dello spagnolo, rispondevano 404 alla primissima sonda del 2026-09-03, prima di qualunque azione: erano già andate.

Chiuso nella stessa passata: tutti e cinque i link Proton oggi nel CV sono verificati end-to-end, compresi i tre del 2026-07-15 che non lo erano mai stati. La tabella di stato in `external-links.md` lo registra per ciascuno con la data.

Resta utile e indipendente da tutto il resto: riconfigurare `tinyurl.com/Tesi-magistrale` e `tinyurl.com/Tesi-trienn` sui link Proton, perché quei due redirect sono usciti da `main.tex` ma non dal mondo e ogni copia del CV inviata prima di oggi li contiene.

---

## 2026-09-04 - Revisione visiva del grafo: due archi a conteggio zero

Il blocco Mermaid di `external-dependencies.md` era stato generato e verificato sintatticamente, mai guardato renderizzato. La revisione visiva, fatta su screenshot dell'utente come prescrive `rules/manual-screenshots.md`, ha trovato quel che nessun controllo sul sorgente poteva trovare: il diagramma disegnava un nodo "Google Drive residuo in main.tex" raggiunto da un arco etichettato "0 cartelle da migrare", e un arco "0 target di tesi ancora su Drive", entrambi residui delle chiusure del 2026-09-03 e del 2026-09-04. Una freccia etichettata zero è peggio del silenzio in un diagramma di dipendenze, perché suggerisce un lavoro che non esiste e il lettore deve scartarla da sé.

`render_mermaid` omette ora nodi e archi la cui categoria è vuota, e la frase di chiusura si adatta al numero di insiemi residui invece di elencare zeri. Corretti nella stessa passata due difetti introdotti dalla correzione stessa: la congiunzione produceva "cioè e 9 nelle pagine" quando l'insieme residuo era uno solo, perché univa una lista vuota con l'ultimo elemento, e restava una riga vuota doppia dove stava il nodo rimosso. Provate entrambe le diramazioni, con uno e con due insiemi residui.

Il resto del diagramma regge: il sottografo del secondo salto con sette nodi affiancati è leggibile, che era il rischio da verificare, e non ci sono errori di sintassi né etichette troncate.

Lezione operativa, già scritta nella regola ma qui dimostrata: un artefatto visivo generato non è verificato finché non lo si guarda. `--check` confrontava il blocco con il sorgente e lo dichiarava allineato, ed era vero: il blocco era esattamente quello che il generatore produceva, e il generatore produceva due archi sbagliati.

---

## 2026-09-04 - Riancoraggio delle schede, accenti nelle regole, e onestà del checker sui link Proton

Microstep 1.2, riancoraggio. Le otto schede di `.claude/context/` erano ferme a `c994a08`, sei di esse, e a `1ac5d00` le due sui link, mentre HEAD era `330249e`: alla prima esecuzione di `sync-context` quei file sarebbero risultati cambiati dopo il proprio commit di ancoraggio, producendo una deriva segnalata dove non ce n'era. Tutte e otto sono ora a `330249e`, e con esse le undici righe della tabella di `index.md`. Le due schede che questa sessione non aveva mai letto, `altacv-reference.md` e `current-work.md`, sono state lette prima di essere riancorate invece di essere bollate come verificate a scatola chiusa: la prima descrive `\bloglinkwrap` con la definizione invariata e registra che `\bloglink` è definita ma non più chiamata, entrambe ancora vere; la seconda dichiara nessuna sezione in lavorazione, una pagina in tre lingue e tre punti di contenuto aperti, tutti confermati.

Microstep 1.3, accenti. Quattro forme del verbo essere scritte senza accento, individuate cercando in tutto il repository lo stesso errore che avevo commesso io il giorno prima: due in `rules/git-identity-and-repo.md` e due nella stessa frase di `rules/security-permissions.md`. Sono di quelle che `fix-missing-accents.py` per contratto non decide, perché "e" senza accento è anche una congiunzione legittima.

Misurato e non risolto, quindi nuovo elemento di roadmap: nelle sei regole di `.claude/rules/` restano circa quaranta forme dello stesso tipo, più tre "cio" da accentare. `fix-accents --check` e `fix-missing-accents --check` riportano zero file da modificare su quella cartella, perché tutte quelle occorrenze cadono nel loro insieme ambiguo, 409 occorrenze di dieci forme. Servono lettura e giudizio, non uno strumento.

Difetto corretto in ciò che avevo consegnato il giorno prima, ed è il punto più importante di questa voce. Il checker riportava "OK 200" sui tre link Proton Drive, e quel verdetto non significava niente. Un link condiviso di Proton ha due parti con proprietà diverse: il percorso `/urls/<id>` appartiene a una single-page application che risponde 200 a qualunque identificativo, verificato passando l'identificativo inventato `ZZZZZZZZZZ`, e la chiave di decifratura dopo il `#` non viene mai inviata al server, quindi nessuna richiesta HTTP può dire se sia corretta o troncata. `check-links` ora stampa `FORMA ok` invece di uno stato, riporta la lunghezza della chiave perché un link troncato nel copia-incolla si riconosce da quella, e dichiara esplicitamente che la verifica end-to-end è aprire il link in una finestra privata. È esattamente ciò che il memo di `external-links.md` intendeva chiedendo la verifica end-to-end prima di cancellare l'originale da Google Drive, e fino a oggi la scheda affidava quella verifica a uno strumento che non la faceva.

Altri due difetti nella documentazione scritta da me il giorno prima, entrambi corretti: le schede invocavano `pwsh`, che su questa macchina non è installato dato che l'unico PowerShell presente è Windows PowerShell 5.1, e citavano un parametro `-FollowRedirects` che non esiste, il cui nome reale è `-ShowFinalUrl`. Un comando documentato e non eseguito è una documentazione non verificata, e questi due lo dimostrano.

Tesi migrate su Proton nella stessa sessione, con una trappola che vale registrare. I due link sono arrivati con le impostazioni giuste, confermate da screenshot ("Share with anyone", "Anyone with this link", "Can view"), ma quello della magistrale aveva la chiave di decifratura troncata a nove caratteri contro i dodici di tutti gli altri quattro osservati. Il sospetto è nato solo dal confronto delle lunghezze, ed era fondato: la chiave completa è `s_IgqhLKnby-`, dodici caratteri. Una chiave troncata rende il link inservibile senza che alcun controllo automatico possa accorgersene, perché il frammento non raggiunge mai il server, ed è per questo che `check-links` ora riporta la lunghezza della chiave per ogni link Proton.

Sostituiti quindi i due `\href` in `main.tex` con i link Proton diretti, scappando il `#` come `\#`, e ritirati i redirect `Tesi-magistrale` e `Tesi-trienn`: `tinyurl` scende da dieci a otto, Proton sale da tre a cinque, e i due elaborati sono gli unici documenti di archivio linkati direttamente dal CV. Lo script di sostituzione porta un controllo che rifiuta di scrivere se resta un `#` non scappato dentro un `\href`, e ha effettivamente bloccato la prima esecuzione con un falso positivo sui template del blog, che contengono `#1` e `#2` come parametri di macro: esentati i parametri, il controllo è passato. Verificato che nel PDF compilato l'URI dell'annotazione contenga la chiave completa, che è il punto in cui un `\#` mal gestito si manifesterebbe, e che i tre PDF restino su una pagina sola. L'utente ha poi confermato la verifica end-to-end aprendo entrambi i link in finestra privata: aprono il documento atteso.

Conseguenza che vale più della conferma stessa: i tre link Proton migrati il 2026-07-15 non sono mai stati verificati end-to-end. All'epoca la conferma si è basata su uno stato HTTP 2xx, che per un link Proton non prova niente, e il difetto è emerso solo oggi. La loro forma è corretta e le chiavi sono di dodici caratteri, quindi non c'è motivo di sospettare un troncamento; resta che nessuno ha mai controllato che aprano il documento atteso. Registrato in una tabella di `external-links.md` con lo stato di verifica per ciascuno dei cinque link Proton, perché il memo che chiede la verifica end-to-end prima di cancellare gli originali da Google Drive non è soddisfatto finché quei tre non sono aperti.

---

## 2026-09-03 - I tre link Google Drive del CV chiusi senza passare da Proton

Seguito diretto della sessione dello stesso giorno, che aveva scoperto con `check-links` che nessuno dei tre link Google Drive citati da `main.tex` era apribile da un lettore anonimo. Il passo era stato impostato come migrazione verso Proton Drive; si è chiuso in un altro modo, e il modo conta più del risultato.

Primo fatto, dall'utente: due delle tre cartelle Drive rispondono 404 anche al proprietario, quindi il contenuto non è più a quegli ID. Solo la cartella dei Bisogni Educativi Speciali esiste, semplicemente non condivisa. Le tre cartelle sostitutive indicate dall'utente esistono e chiedono l'accesso, quindi il materiale è vivo.

Secondo fatto, verificato: lo studio dello spagnolo è diventato un repository a sé, `E:\spanish-learning`, e il repo `projects` ha già una pagina pubblicata e sostanziosa su `projects/personal/spanish-learning/`. Il link di "studio in corso" nella sezione Lingue punta là, con lo stesso trattamento già usato per "Chitarra e teoria armonica" verso `harmony-book`. Verificato anche che le pagine di `/personal/` sono generate dai repository GitHub scoperti sotto `E:\` e che `data/personal_overrides/` sostituisce solo il testo di una pagina che esiste già per un repo: non c'è modo di avere una pagina `/personal/` senza un repository dietro, quindi quella strada non era replicabile per i Bisogni Educativi Speciali.

Terzo fatto, quello che ha risolto le altre due voci. Cercando dove collocare argilla e lavoro creativo per casa, che l'utente ha deciso vadano sul blog come discorso di manualità e sperimentazione, è emerso che `src/config/topics.ts` di `E:\blog-alessio` contiene già i topic `stampa-3d`/`3d-printing` e `pedagogia`/`education-theory`, e che le loro descrizioni editoriali sono parola per parola il testo tagliato dal CV il 2026-07-13 e archiviato in `_notes/cv-content-archive-2026-07-09.md`. Stampa 3D e Bisogni Educativi Speciali erano le uniche due voci degli Interessi rimaste fuori dalla convenzione generale, che rimanda il titolo di un interesse alla propria topic page: sono rientrate nella regola con due `\bloglinkwrap`, e non è stato caricato niente su Proton né scritto alcun documento indice.

Allarme sollevato e poi smentito, che vale registrare perché la smentita è la parte utile. Dodici dei quindici tag del blog citati dal CV non hanno alcun post che li porti, misurato sul frontmatter dei tredici post esistenti e non sullo stato HTTP. Sembrava un difetto grave, tredici titoli cliccabili verso pagine vuote; è invece un comportamento deliberato, perché ADR-018 del repository del blog definisce un topic come area di interesse curata che riceve una descrizione editoriale sulla propria pagina anche prima che esista un articolo. Verificato scaricando le quattro pagine nuove e cercandovi il testo della descrizione: c'è.

Precedente che ne deriva, da applicare al prossimo caso simile: quando un link del CV punta a un archivio di materiali, la domanda giusta non è dove spostare l'archivio ma che cosa deve leggere chi clicca. Spostare su Proton un albero di sottocartelle avrebbe risolto la condivisione lasciando intatto il problema vero, cioè che un estraneo non capisce cosa sta guardando.

Stato del sorgente: `main.tex` non contiene più alcun link a Google Drive, l'inventario è passato da tre a zero nella categoria `gdrive` e da tredici a quindici tag del blog, con cinquantadue bersagli invariati e sessantasette stringhe URL. I tre PDF sono stati rigenerati e restano su una pagina sola in tutte e tre le lingue; gli overfull residui sono i due preesistenti di 0,65pt e 1,82pt alle righe 507 e 585, più gli underfull del wheelchart, e la riga degli Interessi non ne produce nonostante i titoli atomici. Nessun link Google Drive compare più nel layer testuale del PDF italiano.

Deciso e non ancora eseguito, perché bloccato su azione manuale: i due elaborati di tesi vanno su Proton in `Thesis` e i loro link diventano link Proton diretti in `main.tex`, ritirando i redirect `Tesi-magistrale` e `Tesi-trienn`. Motivazione della scelta contro il mantenimento del redirect: il vantaggio dell'indirezione è che il link nel CV non cambia mai, il costo è che la destinazione reale è invisibile a chi legge il sorgente, ed è esattamente così che entrambe le tesi sono rimaste puntate a documenti non pubblici senza che nessuno se ne accorgesse. I due ID Drive dietro i redirect, risolti per la prima volta in questa sessione, sono registrati in `external-links.md`.

Verificato inoltre che tutti e nove i file Drive nelle pagine del repository `projects` rispondono 401, quindi nessuno è pubblico. È lavoro di quel repository, non di questo, ma la misura è registrata perché nessuna scheda la conteneva.

---

## 2026-09-03 - Inventario e grafo dei link resi derivati, checker esteso a tutte le categorie

Richiesta: l'elenco completo dei link del CV e un grafo delle dipendenze verso gli altri progetti, in una forma che si aggiorni a ogni giro, poi gli aggiornamenti conseguenti. Perimetro scelto dall'utente: `main.tex` più le pagine di dettaglio del repository `projects` a cui il CV delega quattro sezioni.

Misura del perimetro reale, che ha corretto quasi tutti i conteggi in circolazione: 52 bersagli unici e 65 stringhe URL distinte, dove le due colonne differiscono perché i tredici tag del blog esistono in variante italiana e inglese. Per categoria: 5 contatti, 6 link a `skills-repo`, 7 pagine di `projects`, 13 tag del blog più la home, 3 link Proton, 3 link Google Drive, 10 redirect tinyurl, 4 siti di terze parti. Il secondo salto porta 17 bersagli non-GitHub nelle pagine di `projects` più 31 repository GitHub distinti generati da `update_personal_projects.py`, aggregati in un nodo solo perché non sono manutenzione manuale del CV.

Nuovo strumento `tools/extract-cv-links.py`, motivato in ADR-008: legge il sorgente e genera le tabelle dell'inventario e il blocco Mermaid del grafo dentro regioni marcate delle due schede, con `--check` non distruttivo provato prima in fallimento e poi in successo. `scripts/check-links.ps1` e `.sh` generalizzano `check-skill-links`, che verificava 5 bersagli su 52, e seguono i redirect riportando la destinazione finale; i due script storici restano come involucro sulla categoria `skills`.

Scoperta operativa più rilevante della sessione, e non prevista dal piano: nessuno dei tre link Google Drive citati da `main.tex` è apribile da un lettore anonimo del CV. Le cartelle Stampa 3D e Bisogni Educativi Speciali e il materiale di studio dello spagnolo rispondono rispettivamente 404, reindirizzamento alla pagina di accesso di Google e 404; quest'ultimo porta anche un prefisso `/u/1/` che lega la URL all'account con indice 1 di chi l'ha generata, quindi non è mai stato condivisibile. Verificato con `check-links` e riverificato con `curl` in GET per escludere un rifiuto del metodo HEAD. Il seguito dei redirect ha inoltre risolto per la prima volta i due target di tesi, `1IsA_k4n3kN-aN7k15qZ6RbwHvVzBFUJ4` per la magistrale e `1ImfQH5jVxXkvgVd8DHWF8VRAkjjDgSpa` per la triennale, entrambi non pubblici. La Fase 3 della roadmap cambia priorità di conseguenza: non è più igiene documentale ma riparazione di link che oggi non funzionano.

Falso allarme evitato e registrato: `check-links` segnalava `lavoro.example` come non raggiungibile, ma l'apex risolve regolarmente a 203.0.113.35 via 8.8.8.8 e 1.1.1.1, mentre il resolver del router locale non restituisce l'indirizzo. Da qui la separazione fra `WARN` con codice di uscita 2 per i fallimenti di rete e `FAIL` con codice 1 per gli errori HTTP.

Due difetti trovati negli strumenti esistenti mentre li si usava. `tools/fix-missing-accents.py` trasforma la sequenza `c'è` in `c'è'`, lasciando orfano l'apostrofo che era il segnaposto dell'accento: tre occorrenze corrette a mano in questa sessione, lo strumento non è stato modificato. `converti_python` di `fix-accents.py` non tocca le stringhe letterali ma solo commenti e docstring, il che è difendibile per un file di codice ma va conosciuto quando quelle stringhe finiscono come prosa in un file Markdown generato, altrimenti la convenzione tipografica e il rigenero dell'artefatto si contendono lo stesso file.

Corretto anche un bug nel nuovo strumento durante il test di deriva: `os.path.relpath` solleva `ValueError` fra unità diverse su Windows, quindi passare un sorgente fuori da `E:` faceva terminare lo script con un'eccezione invece di lavorare.

Resta fuori: la migrazione Proton dei tre link e la riconfigurazione dei due redirect, entrambe bloccate su azione manuale dell'utente.

Chiuso su richiesta esplicita, nello stesso giro, il debito registrato il 2026-08-27 sulla convenzione a riga sorgente unica: `CLAUDE.md` è passato sotto `md-unwrap`, sedici righe unite in cinque paragrafi, diff di sole unioni con l'oracolo di rendering attivo e fine riga LF conservata. `python tools/md-unwrap.py --check --only-tracked .` è ora verde su tutti e ventidue i file tracciati. I tre file di `_notes/` che ancora violano la convenzione restano fuori per costruzione, perché `_notes/` è in `.gitignore` e non è documentazione del progetto. Chiuso nello stesso giro anche l'altro debito della stessa nota, gli accenti di `CLAUDE.md` resi come apostrofo: dodici sostituzioni con `fix-accents.py`, tutte con accento grave perché il file non contiene composti di che, ne o se, verificate leggendo i codepoint e non la resa del terminale. Una tredicesima è stata fatta a mano, la riga di `.latexmkrc` dentro il blocco recintato dell'indice, che lo strumento salta per contratto insieme a tutto il contenuto dei blocchi: era l'ultima occorrenza di `più` e la sua gemella in `STACK.md` era già corretta. `fix-missing-accents.py` non ha trovato altro da fare e ha dichiarato ventotto occorrenze di sei forme ambigue, tutte lette una per una in contesto e tutte corrette senza accento, cioè congiunzioni, articoli, preposizioni e particelle. `fix-dashes.py` non ha trovato trattini da normalizzare. La fine riga LF, l'assenza di BOM e il newline finale sono conservati, il che va verificato ogni volta perché questi strumenti hanno già convertito `main.tex` da LF a CRLF in passato.

---

## 2026-08-27 - Seconda passata di sync: schede riancorate a c994a08

Eseguita subito dopo i tre commit `05a035f`, `7ea1955` e `c994a08`, che hanno versionato il working tree accumulato dopo `828275c`. Tutte e otto le schede di `.claude/context/` sono ora ancorate a `c994a08`, comprese `external-links.md` ed `external-dependencies.md`, che nella prima passata erano rimaste ad `aa8284d` perché non ancora tracciate da git.

Delta di merito, non solo riancoraggio. La Fase 3 di `roadmap.md` non è più "non affrontata": la migrazione a Proton Drive è avviata, tre link su dieci sono passati e sono tutti di categoria `Certifications`, con il flusso di condivisione confermato e l'avvertenza sul carattere `#` da scappare in LaTeX; i sette rimanenti restano tracciati riga per riga nella tabella di `external-links.md`, che è la fonte operativa della fase. La Fase 6 resta rimandata per l'ordine di lettura delle colonne, ma registra che il problema distinto del layer testuale è risolto.

Aggiunta ADR-007 in `decisions.md`, sull'accessibilità del layer testuale del PDF: ogni icona porta un `ActualText` esplicito, vuoto tramite `\decoicon` se è ornamentale, un'etichetta vera passata a `\printinfo` se accompagna un dato reale come Email o Indirizzo. La decisione registra anche il tentativo intermedio scartato, `ActualText={#1: }`, che senza etichetta esplicita ricadeva sul `\detokenize` del comando icona e riproduceva il bug che doveva risolvere. I dettagli tecnici sono in una sezione nuova di `altacv-reference.md`.

`STACK.md` e `dev-testing.md` documentano ora i tre strumenti di normalizzazione tipografica (`fix-accents.py`, `fix-missing-accents.py`, `fix-dashes.py` con `dashes-exclude.txt`), con la distinzione fra i controlli che segnalano e vanno lanciati a ogni commit e gli strumenti che modificano e vanno lanciati deliberatamente. L'indice di `CLAUDE.md` ha guadagnato la sezione `tools/`, che mancava del tutto pur essendoci sette strumenti, e la riga su `.latexmkrc` non lo presenta più come il file che fissa l'engine.

Rilevato e non risolto: la normalizzazione tipografica del 2026-08-27 ha saltato `CLAUDE.md`, che resta l'unico file di documentazione scritto con gli accenti resi come apostrofo mentre tutto il resto usa gli accenti veri. Rilevato e non risolto anche il fallimento di `python tools/md-unwrap.py --check .` su `CLAUDE.md`, `external-links.md` ed `external-dependencies.md`, ora tutti e tre in git: sono violazioni preesistenti della convenzione a riga sorgente unica, non introdotte dal sync.

---

## 2026-08-27 - Passata di sync-context: schede riancorate a 828275c

Eseguita la skill `sync-context` contro HEAD `828275c`. Tutte e sei le schede tracciate risultavano fuori allineamento, tre di esse (`STACK.md`, `deployment.md`, `dev-testing.md`) ancora sul segnaposto `PENDING-FIRST-COMMIT` nonostante diciotto commit dal bootstrap: applicato il passo 0 della skill e ancorate a `828275c`, insieme alle altre tre.

Prima di ogni edit, correzione di un problema meccanico: `main.tex` era l'unico file tracciato del repository con fini riga CRLF, convertito da LF dalla passata di normalizzazione tipografica in corso nel working tree. Il suo diff risultava di 1462 righe cambiate invece delle 41 reali, mascherando le modifiche vere. Riportato a LF senza toccare il contenuto, verificato che `git diff --stat HEAD` e `git diff --stat --ignore-cr-at-eol HEAD` coincidano. La causa a monte non è stata corretta: `tools/fix-accents.py`, `tools/fix-dashes.py` e `tools/fix-missing-accents.py` riscrivono i file senza preservare la fine riga originale, e resta un intervento da fare.

Delta applicati alle schede. `STACK.md` era la più fuori asse ed è stata riscritta: descriveva un albero `cv.tex`, `sections/`, `assets/` mai esistito in questo progetto e dichiarava la classe CV ancora "da scegliere" nonostante ADR-002. Il nuovo testo riporta l'albero reale, registra che `.latexmkrc` è ormai vestigiale (nessuno script lo invoca dal 2026-07-08), e documenta un fatto architetturale prima non scritto da nessuna parte: la foto della testata sta sotto `attachments/`, ignorato da git per ADR-003, quindi un clone pulito del repository non compila finché quel file non viene rimesso a mano. `deployment.md` è risultata corretta nel merito e ha ricevuto solo la sezione mancante su `scripts/check-skill-links.ps1`, che era dentro i suoi `covers-paths` ma documentato solo nella roadmap. `dev-testing.md` ha guadagnato i controlli documentali pre-commit (`md-unwrap.py --check` e `lint-md-commands.py`), l'avvertenza sulle fini riga, e il vincolo di formato a una pagina nella checklist pre-distribuzione. `altacv-reference.md` non nominava le macro locali di collegamento: aggiunta una sezione su `\NewInfoField` per `blog`, `projectsSite` e `githubCorp` e su `\bloglinkwrap`, con il vincolo tecnico per cui la scelta fra i due URL deve avvenire prima di chiamare `\href` e non dentro il suo argomento; registrato anche che `\bloglink` è codice morto, definito ma mai chiamato dopo il passaggio a `\bloglinkwrap`. `current-work.md` presentava come lavoro attivo la cronaca di cinque revisioni grafiche del 2026-07-06 e ripeteva cinque volte "3 pagine": aggiunta una sezione di stato in testa e marcato il resto come cronologia archiviata, rimossa la sezione sull'infrastruttura multilingua "non ancora scritta" che citava `\ifCVitalian`, macro non più esistente. `roadmap.md` ha ricevuto due correzioni di fatto: la pagina dei progetti della Fase 2 è stata costruita davvero, come repository separato e su ventinove progetti invece degli otto della shortlist, e l'esito della Fase 5 non è più tre pagine ma una.

Riscritto `memory/index.md`, che era il file più sbagliato del progetto: dichiarava testualmente che nessun commit era stato fatto dal bootstrap e che tutto il lavoro viveva nel working tree, con una sezione "Da committare" che elencava come pendente materiale versionato da mesi.

Non fatto in questa passata, deliberatamente: `context/external-links.md` e `context/external-dependencies.md` restano ancorate ad `aa8284d` perché non sono ancora tracciate da git e descrivono già il working tree, quindi si riancorano al commit che le introdurrà. In `decisions.md` nessun ADR nuovo, solo due note di precisazione datate: ad ADR-001, perché la frase "fissato in .latexmkrc" non descrive più il meccanismo reale, e ad ADR-003, perché la foto citata non è più quella in uso. Quello sull'accessibilità del layer testuale del PDF (`\decoicon`, `ActualText` vuoto, etichette esplicite di `\printinfo`) va scritto quando quel lavoro sarà committato.

---

## 2026-08-27 - Recupero del work-log fra il 2026-07-08 e il 2026-08-07

Voce retrospettiva, scritta per colmare un buco: l'ultima voce reale era del 2026-07-08 e nel frattempo sono arrivati diciotto commit dal bootstrap, nessuno dei quali loggato qui. Ricostruzione dai soli messaggi di commit e dal diff, non da memoria di sessione.

Il CV è entrato in git per davvero l'8 luglio, con `dd35523` che porta la struttura altaCV e il contenuto trilingue, seguito dagli script di build trilingue, dall'archivio datato, dalla verifica dei link skill e dai tre PDF compilati. Da lì il lavoro è stato quasi tutto di compattazione: `07921cc` scende a due pagine tagliando contenuto e correggendo un overflow di paracol, `68d853c` compatta ancora e collega le voci della sezione Interessi alle topic page del blog tramite `\bloglinkwrap`, `aef38eb` porta l'italiano a una pagina sola rifinendo contenuti e link, `aa8284d` allinea inglese e spagnolo allo stesso formato. In mezzo, la foto della testata sostituita con uno scatto nuovo e la decisione, registrata in `roadmap.md` con `b81af63`, di lasciare "Ongoing studies" disattivata trattandola come contenuto sempre disponibile invece che come item scaduto.

Due commit del 10 luglio (`170111a` e `e0a3cb0`) registrano lavoro fatto fuori da questo repository: la nascita di `E:\fiscal-toolkit` e lo scarto motivato di uno scraper per LinkedIn.

Gli ultimi quattro commit, fra il 6 e il 7 agosto, non toccano il CV ma la disciplina documentale del repository: `ad1f46a` introduce la convenzione dei paragrafi su una riga sorgente continua, `15949be` la propaga insieme agli strumenti di verifica, e `163ea16` con `828275c` raffinano il linter dei comandi togliendo due falsi positivi, il backslash finale e l'heredoc idiomatico in bash.

---

## 2026-07-08 - main.pdf sostituito da tre PDF stabili per lingua (ADR-006)

`main.pdf` eliminato dalla radice del progetto insieme ai suoi ausiliari. Sostituito da `cv-sopranzi-alessio-en.pdf`, `cv-sopranzi-alessio-it.pdf`, `cv-sopranzi-alessio-es.pdf`, tutti e tre versionati in git e sempre rigenerati insieme. Motivazione: l'unico riferimento stabile versionato era in inglese (default di `\CVlanguage`), le versioni italiana e spagnola esistevano solo come istantanee datate non versionate in `dated-builds/` (ADR-005), mai garantite allineate al contenuto corrente. Riscritti `scripts/build.ps1` e `.sh`: non usano più latexmk né compilano una sola lingua di default, compilano sempre le tre lingue con pdflatex diretto (stessa tecnica di `build-multilang.ps1`/`.sh`, che restano invariati per l'archivio datato separato). Root del progetto ripulita da 12 file ausiliari sparsi lasciati da esecuzioni precedenti di `build-multilang` (bug: spostava solo il `.pdf` nella sottocartella di lingua, non gli ausiliari; corretto). Dettagli completi in ADR-006 (`memory/decisions.md`); schede aggiornate di conseguenza: `context/deployment.md`, `context/dev-testing.md`, `context/roadmap.md`, `context/current-work.md`.

Nella stessa sessione, non ancora loggate qui in dettaglio: icona footer del blog cambiata da `\faRss` a `\faBlog` (più pertinente), aggiunto footer con icone social (LinkedIn/GitHub/Telegram/ email) sia su questo repository sia su `E:\skills`, corrette le date di inizio dei progetti aziendali nel navigator `E:\projects` su indicazione dell'utente, uniformati i trattini doppi a singoli in tutto `E:\projects`.

---

## 2026-06-23 - Setup iniziale del progetto

Inizializzato il progetto my-cv con il template di sviluppo standard. Creati: struttura .claude/ (rules, agents, skills, memory, context), scripts LaTeX (build.ps1/sh, setup-tex.ps1/sh), .latexmkrc, tex-packages.txt, tools/latest-screenshot.ps1. Il progetto è vuoto: nessun file .tex ancora presente. Prossimo passo: scegliere la classe CV e creare cv.tex.
