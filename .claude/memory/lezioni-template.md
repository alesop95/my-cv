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
