# Lezioni per il template

> Le lezioni nate in questo progetto che valgono oltre il progetto, cioè che passano le due domande della sezione 16 di `.claude/PROJECT-SYSTEM.md`: restano vere tolti i nomi propri, e non sono già nella testa di chi lavora bene. Una voce per lezione, creata con `python .claude/templates/tools/lezioni-template.py nuova` nel giro di lavoro in cui la lezione nasce. Lo stato non si scrive qui: una lezione è recepita quando il template la elenca in `.claude/templates/lezioni-recepite.json`, che arriva con l'allineamento.

Adottato il: 2026-12-02

## L-001 - 2026-12-02 - Il gate dovuto deve comparire all'apertura anche senza /riprendi, e la ricevuta di allineamento non deve dire il contrario

In un progetto istanziato la skill riprendi prescrive di avviare gate-pacchetti quando vede «Gate dovuto», ma il meccanismo è solo un'istruzione all'agente: una sessione aperta con una richiesta diretta, senza /riprendi, non vede mai la riga del gate, perché nessun hook di apertura esegue verifica-pacchetti.py --gate. In più la ricevuta generata .claude/ultimo-allineamento.md dice ancora che l'agente non può lanciare /gate-pacchetti da sé, in contraddizione con la skill riprendi del 2026-11-20. Correzione applicata nel progetto: l'hook SessionStart esistente esegue --gate, che esce con zero anche quando il gate è dovuto e va quindi letto nel testo, e mette in additionalContext l'istruzione di avviare la skill. Per il template: portare lo stesso controllo nell'hook di apertura di hooks-starter, o in uno sempre attivo, e allineare il testo della ricevuta generata da allinea-dal-template.py alla skill riprendi; valutare anche un codice di uscita distinto per --gate quando è dovuto.

## L-002 - 2026-12-02 - guardia-pubblicazione non ha un modo dichiarato per gli artefatti pubblicati di proposito

Un progetto che versiona di proposito dei PDF come prodotto pubblico (qui i tre PDF del CV, per decisione registrata) riceve dalla guardia tre riscontri permanenti, e lo strumento per scelta non accetta esclusioni: agganciato a chiudi ferma ogni commit, non agganciato non protegge niente. Il progetto ha risolto con un involucro proprio che filtra un elenco di percorsi esatti nella chiave ammessi della configurazione e fallisce se un ammesso non è più tracciato. Per il template: valutare una chiave ammessi nello strumento, per percorso esatto e mai per estensione, con lo stesso controllo di invecchiamento, così che l'involucro di progetto diventi superfluo.

## L-003 - 2026-12-02 - Il marcatore della consegna in sospeso blocca i file nuovi del progetto sotto una cartella generata

La passata di allineamento registra in .git/allineamento-in-sospeso.json il proprio perimetro, e una voce che termina con / vale per l'intera cartella. In un progetto istanziato la passata del 2026-12-02 alle 11:16 è stata committata alle 11:42, ma il marcatore è rimasto, perché si toglie solo alla prima chiusura in cui nessuno dei file elencati risulta modificato. Nella stessa giornata il gate dei pacchetti ha adottato comandi-ragionamento e codex-parita.py ha generato 32 adattatori nuovi sotto .agents/skills/: chiudi ha attribuito alla passata file che la passata non aveva scritto e ha fermato il commit, proponendo come prima via chiudi-allineamento -Applica, che non aveva niente da chiudere. Per il template: registrare nel marcatore i file esatti scritti, con la loro impronta, invece delle cartelle; considerare in sospeso solo un file il cui contenuto coincide ancora con quello consegnato; e togliere il marcatore quando HEAD contiene già la consegna.

## L-004 - 2026-12-02 - Il vault ereditato è ignorato solo dove lo crea lo strumento: la passata deve ignorare _vault/ e .obsidian/ ovunque

Un censimento del 2026-12-02 su tutti i repository di due unità ha trovato il vault del template (_vault/) sempre ignorato dove esiste, perché vault-progetto.py crea --ignora aggiunge la riga al .gitignore. Ha trovato però due progetti con configurazione di Obsidian versionata: uno con .obsidian/app.json nella radice, aperta a mano come vault, e senza _vault/ nel .gitignore; l'altro con un vault di ricerca proprio del progetto, cinque file di .obsidian/ committati. Obsidian scrive nella cartella del vault stato di lavoro, cartelle aperte di recente e plugin, che in un repository pubblico diventa pubblico. Per il template: portare con la passata di allineamento le righe _vault/ e **/.obsidian/workspace*.json, o .obsidian/ per intero, nel .gitignore di ogni progetto, e far segnalare a guardia-pubblicazione un .obsidian/ tracciato; il caso di un vault di ricerca versionato di proposito si dichiara nella configurazione della guardia, come gli artefatti ammessi.

## L-005 - 2026-12-03 - vault-progetto.py crea ancora _vault: un secondo progetto ha dovuto rinominare a mano

Il 2026-12-03 in my-cv il proprietario ha corretto il vault appena creato: la cartella deve chiamarsi _vault seguito dal nome della radice del progetto (qui _vaultmy-cv), convenzione già chiesta il 2026-11-30 in retrogame-mod-pok-dev (L-020 di quel progetto) e non ancora recepita, per cui vault-progetto.py crea continua a usare _vault per difetto e la riga del .gitignore resta _vault/, che non copre il nome nuovo. Correzione locale: cartella rinominata, .gitignore a _vault*/, verifica --vault a zero problemi. Correzione nel template: difetto di crea a _vault<nome radice>, --ignora che scrive _vault*/, test della passata che rinomina una _vault esistente.

## L-006 - 2026-12-03 - chiudi suggerisce chiudi-allineamento per una consegna che il suo registro non conosce

Il 2026-12-03 una passata del template delle 12:06 ha consegnato 10 file in my-cv e scritto .git/allineamento-in-sospeso.json; chiudi si è fermato indicando come primo rimedio chiudi-allineamento.ps1 -Applica dal template. Quello strumento, lanciato a vuoto, legge un registro fermo a una corsa del 2026-11-05 con il solo telegram-notifications e risponde «niente da chiudere», benché la cartella corse/20261203-115957 contenga il rapporto di my-cv. Il primo rimedio proposto dal messaggio non sblocca, e il proprietario resta con la sola scelta di cancellare il marcatore. Correzione locale: _notes/COMMIT-SCOPE.json con i soli file della sessione, verifica-milestone a zero errori. Correzione nel template: la passata registra la corsa dove chiudi-allineamento la legge, oppure chiudi-allineamento ricava i progetti dai marcatori in sospeso; e il messaggio di chiudi propone per primo il perimetro quando il registro non contiene la consegna.

## L-007 - 2026-12-03 - Le decisioni prese in un progetto per un altro non arrivano alla sessione dell'altro

Una sessione di my-cv ha raccolto dal proprietario decisioni che vanno eseguite in sette altri repository (dismissioni, fusioni in moduli, riscritture di storia, allineamenti). Oggi l'unico tramite è la roadmap del progetto che le ha raccolte: la sessione aperta nell'altro repository non le vede, e il lavoro dipende dal ricordo del proprietario. Proposta: un file di pendenze in arrivo per repository, scritto dal progetto che decide e letto all'apertura di sessione da Claude Code e da Codex con lo stesso strumento, chiuso dal progetto che esegue; nessun valore privato, solo il riferimento alla decisione. Idempotente: riscrivere la stessa pendenza non la duplica.

## L-008 - 2026-12-03 - Con due account gh l'account attivo decide permessi e destinatario del rinnovo

Su una postazione con l'account personale e quello aziendale entrambi autenticati in gh, l'account attivo era quello aziendale: gh repo delete su un repository personale ha risposto 403 chiedendo lo scope delete_repo, che l'account personale aveva già, e gh auth refresh ha rinnovato l'account aziendale mentre il proprietario accedeva nel browser con quello personale, fallendo. La skill identita-git non nomina gh auth switch. Proposta: ogni comando gh consegnato o eseguito su un repository dell'altro account si apre con gh auth switch -u <account> e si chiude tornando all'account predefinito della postazione; prima di diagnosticare uno scope mancante si legge gh auth status, che mostra account attivo e scope di ciascuno.

## L-009 - 2026-12-03 - Il marcatore della consegna sopravvive al commit della consegna

In un progetto una passata del template del 2026-12-03 alle 12:05 ha scritto il marcatore di consegna in sospeso con circa 300 percorsi; la consegna è stata committata alle 12:52, ma il marcatore è rimasto. Il commit successivo, che toccava CLAUDE.md per una ragione del progetto, è stato fermato come se la consegna fosse ancora in sospeso, e l'agente non può togliere il marcatore da sé. In my-cv, lo stesso giorno, il marcatore era invece sparito. Proposta: il commit della consegna toglie il marcatore, oppure chiudi lo dichiara superato quando i suoi file sono già nell'ultimo commit di allineamento.

## L-010 - 2026-12-03 - Una correzione di anonimizzazione nel template non raggiunge la storia dei progetti istanziati

Fino al 2026-10-29 lezioni-recepite.json del template riportava in chiaro il nome di un repository aziendale, e un esempio di configurazione portava il dominio dell'azienda. Il template li ha sostituiti, e oggi i suoi file tracciati non li contengono; ma la passata li aveva già propagati, e il 2026-12-03 compaiono nella storia di 28 repository personali, quasi tutti pubblici, dove nessun controllo sui file correnti li vede. Proposta: quando il template toglie un dato da un file che propaga, la stessa correzione elenca le istanze che lo hanno ricevuto e consegna uno strumento idempotente di sanatura della storia (filter-repo con sostituzioni, backup, verifica a zero residui e numero di commit invariato, riallineamento della cartella di lavoro con le modifiche aperte), da lanciare progetto per progetto con il consenso del proprietario.

## L-011 - 2026-12-03 - Riscrivere la storia stacca le ancore delle schede, e AGENTS.md generato nomina un file che il progetto non ha

Dopo una sanatura con git-filter-repo tutte le ancore delle schede puntano a commit che non sono più antenati di HEAD: 12 schede in un progetto, 6 in un altro, e verifica-schede ferma chiudi. La commit-map di filter-repo basta a rimapparle; lo strumento di sanatura proposto in L-010 deve farlo da sé, e trattare PENDING-NEXT-COMMIT come il commit che ha scritto il segnaposto. Nello stesso giro lint-doc-references di un progetto ha fermato chiudi su AGENTS.md riga 9, generato dal template, che nomina .claude/instradamento-modelli.json, un file che il progetto non ha: il modello AGENTS.md del template va condizionato alla presenza del file, oppure lint-doc-references deve classificare quel riferimento come propagato e non come da correggere.

## L-012 - 2026-12-04 - pulisci-scratchpad non toglie i file in sola lettura di un repository git

Il 2026-12-04 pulisci-scratchpad.py si è fermato con accesso negato su una cartella di prova che conteneva un repository git: git lascia in sola lettura gli oggetti e il commit-graph, e la rimozione non li sblocca. Lo scratchpad ospita spesso cloni e copie di prova, quindi lo strumento deve togliere l'attributo di sola lettura prima di rimuovere, come fa shutil.rmtree con un gestore di errore.

## L-013 - 2026-12-04 - Uno strumento del template non installa avvii automatici

Una versione di sanatura-storia.py programmava la rimozione differita delle copie scrivendo un file nella cartella di Esecuzione automatica. Scrivere in un percorso di avvio mette in esecuzione codice all'accesso senza che nessuno lo decida ogni volta. Una pulizia differita si affida a un promemoria datato con il comando da lanciare a mano.

## L-014 - 2026-12-04 - Una corsa a passi irreversibili deve poter riprendere da ogni stato intermedio

sanatura-storia.py pubblica si è interrotto dopo aver spinto e riallineato un repository; rilanciarlo falliva perché HEAD non era più quello della preparazione, anche se era esattamente quello atteso dopo la riscrittura, e rilanciare prepara avrebbe cancellato la copia mirror per rifarla dalla storia già riscritta. Uno strumento a passi irreversibili riconosce ogni stato intermedio previsto e riparte da lì, ritenta i passi che possono fallire per cause transitorie, e non cancella mai da sé una copia di sicurezza.

## L-015 - 2026-12-04 - Un repository pubblico alimentato da documenti estratti richiede una scansione delle credenziali per forma

Una pipeline che estrae testo da documenti di lavoro e lo pubblica in un sito pubblico ha copiato alla lettera una frase con nome utente e password di un pannello di amministrazione; il sanitizzatore ha sostituito nome host e indirizzo perché li conosceva, e ha lasciato le credenziali perché cercava valori noti e non forme. Il controllo di anonimizzazione a elenchi lo dichiara da sé: non sostituisce uno scanner di segreti. Ogni repository pubblico, e soprattutto ogni pipeline che pubblica testo estratto, esegue a ogni commit e sull'intera storia uno scanner di credenziali per forma, e chiudi si ferma su un riscontro.

## L-016 - 2026-12-04 - Le radici di una passata su tutta la macchina sono un dato della macchina, non un default

Uno strumento del template che percorre le cartelle di progetto non porta le lettere dei dischi di una postazione come valore predefinito: si propaga dove i dischi sono altri e una lista cablata non trova niente senza dirlo. Derivarle dai dischi fissi non basta, perché un disco in più, come una copia di riserva, entra nella scoperta e i progetti copiati verrebbero allineati come veri: misurato il 2026-12-04, la derivazione dava tre radici dove le vere erano due. Le radici stanno in un file privato del template, e senza quel file lo strumento si ferma invece di indovinare.

## L-017 - 2026-12-04 - Le prove fatte a mano dall'agente si lanciano con la cartella temporanea dentro lo scratchpad

Uno script di prova scritto in sessione che usa tempfile senza dire dove, o uno strumento lanciato a mano fuori dal suo autotest, crea cartelle nella Temp di sistema, fuori dallo scratchpad: pulisci-scratchpad non le accetta, rm -rf è negato, e la pulizia di fine lavoro le lascia. Caso del 2026-12-04: un debug con mkdtemp ha lasciato un repository di prova nella Temp dell'utente. Ne seguono due prescrizioni: le prove ad hoc girano con TEMP e TMP puntati a una sottocartella dello scratchpad, oppure con un try/finally che toglie ciò che creano; e uno strumento che pulisce dovrebbe accettare anche le cartelle temporanee create dalla sessione e registrate al momento della creazione.

## L-018 - 2026-12-09 - Una riscrittura della storia si verifica anche sul codice che cambia, non solo sui residui

Il 2026-12-09 una regola di sanatura scritta per la prosa (la menzione di una lettera di unità dopo una preposizione) era senza distinzione fra maiuscole e minuscole e ha cambiato codice in 26 repository: 'in d:' di Python e '\d\d:\d\d' di un'espressione regolare sono diventati 'X:', rompendo lo strumento di ripresa in ogni progetto. La prova a vuoto e la controprova misuravano soltanto i residui da togliere, quindi erano verdi. Il rimedio: la preparazione elenca ogni riga di file di codice che la riscrittura cambia, con la regola che l'ha cambiata, e non si pubblica senza averla letta; le regole pensate per la prosa si limitano per percorso ai file di prosa o si scrivono sensibili alle maiuscole.

## L-019 - 2026-12-11 - Credenziali scritte in prosa: gitleaks e presidio-segreti non le vedono

Il 2026-12-11 un repository pubblico conteneva da quattro mesi, in due pagine di documentazione, credenziali di amministrazione scritte come frase discorsiva (utente e password dentro una riga di prosa, senza chiave del tipo password= o token:). Né gitleaks con le regole predefinite né presidio-segreti --storia le hanno segnalate, su nove commit e cinque file-commit che le contenevano; le ha trovate una revisione a lettura per categorie. La forma che sfugge è quella in cui il segreto non ha la forma di un segreto ad alta entropia e non sta dopo un assegnamento, ma dopo una parola come password, pwd, credenziali o accesso seguita da due punti o da un verbo. Proposta al template: (1) una regola di presidio-segreti per la forma in prosa, cioè una parola chiave di credenziale seguita entro pochi caratteri da un token senza spazi di almeno sei caratteri, con elenco di eccezioni per i segnaposto; (2) la prova della regola su un caso costruito, in autotest, che deve fallire prima della regola e passare dopo; (3) nella norma di anonimizzazione, che l'audit periodico a lettura comprende la categoria credenziali in prosa, perché un verde degli scanner non la copre. La bonifica è costata riscrittura della storia, cancellazione e ricreazione del repository per togliere i commit raggiungibili per identificativo, e un giro di cambio password.

## L-020 - 2026-12-15 - Strumenti di automazione su piattaforme: si classifica la via di accesso prima di installare

Prima di adottare uno strumento che automatizza una piattaforma (social, portali di lavoro, servizi web) si leggono il modulo di autenticazione e il client HTTP, non solo il README, e lo si classifica per via di accesso: API ufficiale con consenso, servizio terzo che pilota l'account dell'utente, API interna con cookie di sessione ed elusione dei controlli (impronta TLS, cookie importati da un profilo reale, ritardi che simulano un umano). La classe decide prima di qualunque installazione: la terza non si installa, la seconda resta una scelta dell'utente sotto la sua responsabilità, e un account di appoggio è a sua volta un profilo falso vietato dai contratti d'uso. Caso: due CLI LinkedIn valutate il 2026-12-15 in un progetto istanziato; le fonti utili, pubbliche, non richiedevano nessuna delle due.

## L-021 - 2026-12-16 - Blocchi di comandi da incollare: righe sotto i 70 caratteri, senza rientro, cartelle invece di file

Il 2026-12-16 un blocco PowerShell con righe sotto gli 80 caratteri, ma rientrate di due spazi dal rendering della chat, è arrivato al terminale spezzato in due punti: un git add è diventato due righe (il secondo file non è entrato nello stage, senza errore visibile oltre a un suggerimento di git) e il messaggio di commit è proseguito su una seconda riga dentro le virgolette, producendo un messaggio di due righe. La soglia dei cento caratteri della regola git-commands-format non basta: il punto di rottura dipende dalla larghezza della chat, non dal terminale. Correzione proposta: righe sotto i 70 caratteri, git add per cartella quando la cartella contiene solo i file della milestone, messaggio di commit corto o in un file passato con -F, e un git status prima del commit nel blocco così che lo stage incompleto si veda.

## L-022 - 2026-12-16 - Allineamento progetto per progetto: chiudi-allineamento non vede la corsa e chiudi resta bloccato

Il 2026-12-16 l'allineamento di sei progetti è stato fatto con allinea-dal-template.py lanciato su ciascuno, non con allinea-tutti.ps1. Ogni corsa ha lasciato .git/allineamento-in-sospeso.json, quindi chiudi si è fermato sui file consegnati e ha indicato chiudi-allineamento.ps1 -Applica; ma chiudi-allineamento legge il rapporto dell'ultima corsa registrata da allinea-tutti (del 2026-12-04, 292 ore prima) e avrebbe committato 5 file vecchi per progetto lasciandone fuori 34-83. L'unica via è stata cancellare il marcatore a mano. Correzione proposta: allinea-dal-template.py --applica registra la propria corsa nello stesso formato letto da chiudi-allineamento, oppure chiudi riconosce che il marcatore è più recente della corsa registrata e propone il commit di quei file.

## L-023 - 2026-12-17 - Un commit fatto a mano fuori da chiudi salta il controllo di anonimizzazione

L'hook pre-commit globale della macchina esegue solo il controllo dell'identità git; Test-Anonymization e le guardie di pubblicazione girano soltanto dentro chiudi. Un commit dato a mano in un repository pubblico, o da un altro client, pubblica quindi senza il controllo che la regola anonymization dichiara obbligatorio. Osservato nell'audit di riservatezza del 2026-12-16. Proposta: l'hook di progetto .githooks/pre-commit esegue Test-Anonymization in modo bloccante quando il repository dichiara la regola, così il controllo vale qualunque sia la via del commit.

## L-024 - 2026-12-17 - Una cartella sostituita da una giunzione verso un volume cifrato si protegge solo se il backup non segue le giunzioni

Spostare dati sensibili in un contenitore cifrato e lasciare al loro posto una giunzione rende i percorsi invariati per gli strumenti, ma un backup che segue le giunzioni copia in chiaro i documenti mentre il volume è montato. Prima di spostare si verifica lo strumento di backup (robocopy con /XJ, che anche la seconda passata erediti le opzioni) e si dichiara che il volume va smontato prima del backup, perché da montato il file del contenitore è aperto e può risultare non copiato. Osservato il 2026-12-17 preparando il contenitore.

## L-025 - 2026-12-17 - La visibilità si censisce su tutti i repository dell'account, non solo su quelli istanziati dal template

check-visibilita confronta dichiarato e osservato nei progetti che lo istanziano; un repository di utilità personale, non istanziato, che contiene script di backup e configurazione della macchina era pubblico senza che nessun controllo lo notasse, ed è stato reso privato il 2026-12-17 su richiesta del proprietario. Proposta: uno strumento di macchina che elenca con gh i repository di ciascun account con la loro visibilità e segnala quelli pubblici non dichiarati tali.

## L-026 - 2026-12-17 - Un report per il proprietario fuori dal repository si consegna come PDF col design system, in copia unica

Il 2026-12-17 un report consegnato sul Desktop come Markdown è stato rifiutato: il proprietario vuole il documento finale, stampato in PDF con il design system del progetto, e una sola copia fuori dal repository, senza il sorgente accanto. La fonte di verità resta la nota nel livello privato; il PDF si rigenera da lì nello scratchpad, si verifica a video pagina per pagina e i file intermedi si tolgono. Le bozze destinate a essere incollate altrove, come una mail, restano testo semplice.

## L-027 - 2026-12-17 - Riquadri a colonne nei PDF: leggere per coordinate

Un riquadro tabellare di un PDF generato (righe etichettate, colonne di valori progressivi) estratto con pdftotext -layout può allineare i valori all'etichetta sbagliata, perché la riga dei valori sta qualche punto sopra la propria etichetta e il testo impaginato la attacca alla riga seguente; una lettura così è passata come corretta per un giorno, con i saldi che tornavano lo stesso. Si legge per coordinate (pdfplumber, parole con x e top), si attribuisce ogni riga dall'intestazione delle colonne in giù, e si convalida con un controllo indipendente dalla posizione: le unità (giorni contro ore), un rateo mensile noto e una voce di dettaglio che deve coincidere con un valore del riquadro. La somma di riga che torna non basta, perché torna anche su una riga sfalsata.

## L-028 - 2026-12-18 - Le decisioni private durature non sopravvivono alla compattazione se stanno solo nella cronologia del file di ripresa

Il file di ripresa si inietta solo nella testa, fino alla prima linea; le decisioni del proprietario che non possono andare nel registro pubblico delle decisioni finivano nella cronologia sotto la linea, e dopo una compattazione la sessione le ha contraddette (una decisione di tre giorni prima, riproposta diversa). Proposta: un registro privato dei punti fermi, una riga per decisione con il file di dettaglio, che l'hook di apertura inietta per intero all'avvio e dopo /clear e compattazione, come le domande ricorrenti; e l'istruzione di rileggere la voce prima di scrivere su quel tema. Attuato in my-cv in _notes/punti-fermi.md e tools/session-check.sh.

## L-029 - 2026-12-22 - Una copia con redirezione svuota la destinazione se l'origine non esiste

Il 2026-12-22, durante la risoluzione dei conflitti di allineamento, due file di progetto sono stati copiati da un percorso del template sbagliato con una redirezione di shell: la shell crea la destinazione prima di leggere l'origine, quindi l'origine mancante ha lasciato due file vuoti, senza errore bloccante. Ripristinati subito da git. Regola: ogni copia scritta da script verifica prima che l'origine esista e non sia vuota, e dopo la scrittura confronta il diff con le righe attese; meglio una funzione di copia che fallisce rumorosamente che una redirezione.

## L-030 - 2026-12-22 - La passata in blocco limitata a pochi progetti perde il consenso e inventa conflitti

allinea-tutti.ps1 riconosce come righe comuni quelle presenti in almeno tre progetti (Consenso=3). Il 2026-12-22, rilanciata con -Solo su tre progetti, non ha potuto formare il consenso e ha dichiarato cinque conflitti per progetto che la corsa completa classificava SUPERATO. Rimedio usato: rilanciare su tutti i progetti locali, che non cambia quelli già allineati. Proposta per il template: con -Solo il consenso si calcola comunque su tutti i progetti del registro, oppure lo strumento avvisa che i conflitti di testa possono essere falsi.

## L-031 - 2026-12-22 - I conflitti risolti a mano restano fuori dal commit dell'allineamento

chiudi-allineamento.ps1 committa i soli file che i rapporti delle corse dichiarano scritti. Un conflitto risolto a mano prima di rilanciare la passata risulta poi UGUALE, non compare in nessun rapporto e resta fuori dal commit, lasciando il progetto con il marcatore di allineamento committato e la risoluzione no. Il 2026-12-22 su undici progetti si è rimediato registrando una corsa a mano con i file risolti ed esito RISOLTO. Lo strumento ha già la guardia giusta per i file registrati con --risolto: se il loro contenuto fuso non sta in un rapporto come RISOLTO, il commit si ferma invece di prenderli da sé (provata dal suo autotest, che una prima correzione del 2026-12-22 aveva rotto ed è stata annullata). Il buco resta per i file riportati a mano alla versione del template, che non sono registrati: la procedura è dichiararli come RISOLTO in un rapporto di corsa. Proposta per il template: un comando che faccia questo passo, invece della corsa scritta a mano.

## L-032 - 2026-12-22 - Il presidio dei segreti fermava il commit sui propri esempi

presidio-segreti.py contiene gli esempi del proprio autotest, e l'allineamento lo porta in ogni progetto: dove le eccezioni private mancavano, il primo commit che lo riceveva si fermava con cinque riscontri (2026-12-22, due progetti). Corretto nel template: le cinque impronte degli esempi sono accettate solo dentro quel file, e l'autotest controlla che coincidano con gli esempi presenti, così un esempio nuovo non passa inosservato.

## L-033 - 2026-12-22 - La guardia dello sporco legge una cartella nuova come lavoro altrui

git status --porcelain senza -uall riporta una cartella non tracciata come «cartella/». La guardia di allinea-tutti la confrontava per prefisso con i file che la passata stava per scrivere: un file nuovo del template, dentro una cartella lasciata non committata dalla passata precedente, risultava lavoro di un'altra sessione e il progetto veniva fermato come albero-sporco. Il 2026-12-22 due progetti sono rimasti fuori dal commit per un solo test nuovo. Correzione: lo sporco si legge con -uall, file per file, con un caso nell'autotest. In generale: un confronto per prefisso su una forma abbreviata dello stato produce collisioni con file che non esistono ancora.

## L-034 - 2026-12-22 - Dichiarare nel progetto non basta se l'installazione resta dell'account

I plugin erano dichiarati nel progetto per Claude e Codex, ma installarli restava un gesto da fare su ogni account: un progetto aperto su un'altra macchina o con un altro abbonamento sapeva che cosa gli serviva e non lo aveva. Una capacità ereditata dal template è del progetto solo quando il progetto stesso la rende operativa all'apertura, in modo idempotente e per entrambi i client; altrimenti la dichiarazione resta un promemoria. Correzione: installa-plugin.py come hook SessionStart di progetto.

## L-035 - 2026-12-23 - Registrare una revisione dopo aver corretto certifica anche la correzione mai rivista

revisione-registro.py registra l'impronta del file com'è al momento della registrazione. Il 2026-12-23, nella sessione notturna sul template, una /code-review ha trovato rilievi; li ho corretti e poi ho registrato, e il registro ha certificato come revisionate anche le correzioni appena scritte, e in un caso un file che la revisione non aveva mai visto perché ne avevo toccato solo un commento. Due volte nella stessa notte. Proposta: registra accetta l'elenco dei file e il commit o l'impronta che la revisione ha visto, e avvisa quando il contenuto attuale differisce da quello rivisto; nella regola revisione-del-codice.md, dopo aver corretto i rilievi si rivede la correzione prima di registrare.

## L-036 - 2026-12-29 - Un generatore con riparazione automatica pubblica zeri quando la fonte manca

Il 2026-12-29, su una postazione dove i progetti stanno in un'altra cartella, il generatore del grafo ha misurato una radice inesistente come vuota e l'aggancio di apertura, che ripara le derive da solo, ha riscritto la scheda con tutti i conteggi a zero. La scheda è stata committata e pubblicata senza che nessuno se ne accorgesse. Nella stessa postazione mancava `jq`, con cui l'aggancio componeva la propria uscita, quindi nessun avviso è mai arrivato. Tre regole. Un generatore che misura fonti esterne al repository distingue fonte assente da fonte vuota e, se una manca, non scrive e lo dichiara. Un aggancio compone la propria uscita con l'interprete che il progetto richiede comunque, mai con un programma in più. Le radici dei progetti fratelli si ricavano dalla posizione del repository, non da una lettera di unità.

## L-037 - 2026-12-29 - Un manifesto di dipendenze è provato solo da un'installazione da zero

Il manifesto dei pacchetti LaTeX dichiarava di essere completo e la compilazione riusciva da mesi, perché sulla postazione di sviluppo il pacchetto mancante era già installato per altra via. Il 2026-12-29, alla prima installazione su una macchina pulita, la compilazione si è fermata al primo file. Lo script di installazione aveva appena detto che l'ambiente era pronto: la sua prova finale compila un documento vuoto, che non usa nessuna delle dipendenze dichiarate. Regola: la verifica di fine installazione usa il documento o il programma vero del progetto, o almeno il suo preambolo, e un manifesto non provato da zero si dichiara tale.

## L-038 - 2026-12-30 - I link di un documento composto si provano dal PDF, non dal sorgente

Il controllo dei link leggeva gli indirizzi dal sorgente LaTeX e li dava tutti buoni; nel PDF uno usciva in maiuscolo, per una macro che trasforma il titolo di sezione, e portava a una pagina inesistente in tre lingue. Quando un documento passa da un compositore o da un generatore, i link si estraggono dal prodotto finale e si provano quelli.
