---
generated-from-commit: a749375cdec66ca15587675e9f27acce42dc3778
generated-from-branch: main
generated-date: 2026-09-03
covers-paths:
  - "main.tex"
  - "altacv.cls"
  - "tools/extract-cv-links.py"
last-verified-commit: bbffda7
---

# Inventario dei link citati dal CV

Inventario completo di ogni link raggiungibile dal CV, per categoria, con il numero di riga di `main.tex` e la sezione del documento in cui compare. Le tabelle di questa scheda sono un artefatto derivato: le genera `tools/extract-cv-links.py` leggendo il sorgente, e non si aggiornano a mano. La prosa attorno alle regioni marcate, invece, è scritta a mano e contiene le decisioni e gli stati di avanzamento che nessuno strumento può dedurre dal sorgente.

Il perimetro comprende due livelli. Il primo è `main.tex`, cioè i link che il CV contiene direttamente. Il secondo sono le pagine di dettaglio del repository `projects` a cui il CV delega quattro sezioni intere ("Progetti aziendali", "Progetti personali", "Progetti accademici", "Corsi ed eventi") più due pagine linkate singolarmente: sono la seconda sponda del percorso che il lettore del CV compie davvero quando clicca "Dettagli", e i documenti di archivio che vivono lì erano finora fuori da ogni tracciamento.

Come rigenerare l'inventario dopo una modifica a `main.tex`, e come verificarlo prima di un commit.

```powershell
python tools/extract-cv-links.py --write
python tools/extract-cv-links.py --check
```

```bash
python tools/extract-cv-links.py --write
python tools/extract-cv-links.py --check
```

Perché lo strumento esiste, dato che questa scheda fino al 2026-09-03 dichiarava già di essere stata ricostruita con uno script di estrazione. Quello script viveva nello scratchpad di sessione e andava ricreato ogni volta, quindi l'inventario era di fatto prosa scritta a mano, e la deriva era misurabile: dichiarava cinquantaquattro link contro i cinquantadue bersagli reali, attribuiva otto pagine a `projects` elencandone sette e sedici link al blog dove i tag sono tredici, nominava le cinque Capability tecniche senza il segmento di categoria che gli URL reali contengono, e soprattutto teneva in un'unica tabella di migrazione due insiemi disgiunti, i link ancora presenti nel CV e quelli che nel luglio 2026 si erano trasferiti sulle pagine di `projects`. Un artefatto derivato che nessuno strumento rigenera deriva: non è una questione di disciplina ma di meccanismo.

## Distinzione fra bersagli e stringhe URL

Le due colonne del riepilogo non misurano la stessa cosa, e confonderle è ciò che ha prodotto il conteggio sbagliato della versione precedente di questa scheda. Un bersaglio è una risorsa distinta a cui il CV punta; una stringa URL è una forma testuale che compare nel PDF compilato. I quindici tag del blog valgono quindici bersagli e trenta stringhe, perché ciascuno esiste in una variante italiana e in una inglese, e la compilazione spagnola ricade sulla seconda dato che il blog non ha una terza lingua. Nessun'altra categoria ha varianti di lingua, quindi altrove le due colonne coincidono.

<!-- BEGIN GENERATED cv-links: inventario -->

### Riepilogo per categoria

| Categoria | Bersagli | Stringhe URL |
|---|---|---|
| Contatti e identità | 4 | 4 |
| skills-repo | 6 | 18 |
| projects | 36 | 108 |
| blog | 16 | 46 |
| Proton Drive | 5 | 5 |
| Google Drive | 0 | 0 |
| Redirect tinyurl | 8 | 8 |
| Siti di terze parti | 4 | 4 |
| **Totale** | **79** | **193** |

### Contatti e identità (4)

| URL | Riga | Sezione del CV | Nota |
|---|---|---|---|
| `https://github.com/alesop95` | 333 | Header |  |
| `https://linkedin.com/in/alessio-sopranzi` | 332 | Header |  |
| `mailto:alessio.sopranzi.95@gmail.com` | 329 | Header |  |
| `tel:+393201950043` | 330 | Header |  |

### skills-repo (6)

| URL | Riga | Sezione del CV | Nota |
|---|---|---|---|
| `https://alesop95.github.io/skills/it/` | 419, 876 | Esperienza lavorativa, Skills | EN: `https://alesop95.github.io/skills/` - ES: `https://alesop95.github.io/skills/es/` |
| `https://alesop95.github.io/skills/it/technical/infrastructure/infrastructure-virtualization/` | 415 | Esperienza lavorativa | EN: `https://alesop95.github.io/skills/technical/infrastructure/infrastructure-virtualization/` - ES: `https://alesop95.github.io/skills/es/technical/infrastructure/infrastructure-virtualization/` |
| `https://alesop95.github.io/skills/it/technical/management/leadership-management/` | 416 | Esperienza lavorativa | EN: `https://alesop95.github.io/skills/technical/management/leadership-management/` - ES: `https://alesop95.github.io/skills/es/technical/management/leadership-management/` |
| `https://alesop95.github.io/skills/it/technical/management/project-planning-scheduling/` | 414 | Esperienza lavorativa | EN: `https://alesop95.github.io/skills/technical/management/project-planning-scheduling/` - ES: `https://alesop95.github.io/skills/es/technical/management/project-planning-scheduling/` |
| `https://alesop95.github.io/skills/it/technical/security/cybersecurity-it-governance/` | 418 | Esperienza lavorativa | EN: `https://alesop95.github.io/skills/technical/security/cybersecurity-it-governance/` - ES: `https://alesop95.github.io/skills/es/technical/security/cybersecurity-it-governance/` |
| `https://alesop95.github.io/skills/it/technical/software-engineering/fullstack-development-devops/` | 417 | Esperienza lavorativa | EN: `https://alesop95.github.io/skills/technical/software-engineering/fullstack-development-devops/` - ES: `https://alesop95.github.io/skills/es/technical/software-engineering/fullstack-development-devops/` |

### projects (36)

| URL | Riga | Sezione del CV | Nota |
|---|---|---|---|
| `https://alesop95.github.io/projects/` | 335 | Header | EN: `https://alesop95.github.io/projects/en/` - ES: `https://alesop95.github.io/projects/es/` |
| `https://alesop95.github.io/projects/academic/` | 554 | Progetti principali | EN: `https://alesop95.github.io/projects/en/academic/` - ES: `https://alesop95.github.io/projects/es/academic/` |
| `https://alesop95.github.io/projects/academic/channel-estimation-mimo/` | 563 | Progetti principali | EN: `https://alesop95.github.io/projects/en/academic/channel-estimation-mimo/` - ES: `https://alesop95.github.io/projects/es/academic/channel-estimation-mimo/` |
| `https://alesop95.github.io/projects/academic/nonlinear-devices-guitar-speakers/` | 563 | Progetti principali | EN: `https://alesop95.github.io/projects/en/academic/nonlinear-devices-guitar-speakers/` - ES: `https://alesop95.github.io/projects/es/academic/nonlinear-devices-guitar-speakers/` |
| `https://alesop95.github.io/projects/company/` | 517 | Progetti principali | EN: `https://alesop95.github.io/projects/en/company/` - ES: `https://alesop95.github.io/projects/es/company/` |
| `https://alesop95.github.io/projects/company/admin-access-log-collector/` | 528 | Progetti principali | EN: `https://alesop95.github.io/projects/en/company/admin-access-log-collector/` - ES: `https://alesop95.github.io/projects/es/company/admin-access-log-collector/` |
| `https://alesop95.github.io/projects/company/internal-generative-ai-platform/` | 524 | Progetti principali | EN: `https://alesop95.github.io/projects/en/company/internal-generative-ai-platform/` - ES: `https://alesop95.github.io/projects/es/company/internal-generative-ai-platform/` |
| `https://alesop95.github.io/projects/company/mailbox-monitoring-toolkit/` | 528 | Progetti principali | EN: `https://alesop95.github.io/projects/en/company/mailbox-monitoring-toolkit/` - ES: `https://alesop95.github.io/projects/es/company/mailbox-monitoring-toolkit/` |
| `https://alesop95.github.io/projects/company/network-infrastructure-documentation/` | 528, 760 | Progetti principali, Di cosa sono fiero | EN: `https://alesop95.github.io/projects/en/company/network-infrastructure-documentation/` - ES: `https://alesop95.github.io/projects/es/company/network-infrastructure-documentation/` |
| `https://alesop95.github.io/projects/company/rmm-alert-relay/` | 528 | Progetti principali | EN: `https://alesop95.github.io/projects/en/company/rmm-alert-relay/` - ES: `https://alesop95.github.io/projects/es/company/rmm-alert-relay/` |
| `https://alesop95.github.io/projects/company/translation-integration-backend/` | 527 | Progetti principali | EN: `https://alesop95.github.io/projects/en/company/translation-integration-backend/` - ES: `https://alesop95.github.io/projects/es/company/translation-integration-backend/` |
| `https://alesop95.github.io/projects/company/translation-qa-verifier/` | 527 | Progetti principali | EN: `https://alesop95.github.io/projects/en/company/translation-qa-verifier/` - ES: `https://alesop95.github.io/projects/es/company/translation-qa-verifier/` |
| `https://alesop95.github.io/projects/company/translation-service-portal/` | 521 | Progetti principali | EN: `https://alesop95.github.io/projects/en/company/translation-service-portal/` - ES: `https://alesop95.github.io/projects/es/company/translation-service-portal/` |
| `https://alesop95.github.io/projects/courses/` | 627 | Corsi ed eventi | EN: `https://alesop95.github.io/projects/en/courses/` - ES: `https://alesop95.github.io/projects/es/courses/` |
| `https://alesop95.github.io/projects/personal/` | 534 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/` - ES: `https://alesop95.github.io/projects/es/personal/` |
| `https://alesop95.github.io/projects/personal/analog-to-digital-vhs-converter/` | 544 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/analog-to-digital-vhs-converter/` - ES: `https://alesop95.github.io/projects/es/personal/analog-to-digital-vhs-converter/` |
| `https://alesop95.github.io/projects/personal/blog/` | 543 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/blog/` - ES: `https://alesop95.github.io/projects/es/personal/blog/` |
| `https://alesop95.github.io/projects/personal/civitanext/` | 543 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/civitanext/` - ES: `https://alesop95.github.io/projects/es/personal/civitanext/` |
| `https://alesop95.github.io/projects/personal/crosswords/` | 543 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/crosswords/` - ES: `https://alesop95.github.io/projects/es/personal/crosswords/` |
| `https://alesop95.github.io/projects/personal/diy-2way-monitors-home/` | 544 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/diy-2way-monitors-home/` - ES: `https://alesop95.github.io/projects/es/personal/diy-2way-monitors-home/` |
| `https://alesop95.github.io/projects/personal/feature-based-characterization-loudspeakers/` | 563 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/feature-based-characterization-loudspeakers/` - ES: `https://alesop95.github.io/projects/es/personal/feature-based-characterization-loudspeakers/` |
| `https://alesop95.github.io/projects/personal/fiscal-toolkit/` | 543 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/fiscal-toolkit/` - ES: `https://alesop95.github.io/projects/es/personal/fiscal-toolkit/` |
| `https://alesop95.github.io/projects/personal/frontend-evolution-drum-machine/` | 543 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/frontend-evolution-drum-machine/` - ES: `https://alesop95.github.io/projects/es/personal/frontend-evolution-drum-machine/` |
| `https://alesop95.github.io/projects/personal/gps-time-synchronization-arduino-stm32/` | 563 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/gps-time-synchronization-arduino-stm32/` - ES: `https://alesop95.github.io/projects/es/personal/gps-time-synchronization-arduino-stm32/` |
| `https://alesop95.github.io/projects/personal/harmonic-tension-vst3/` | 563 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/harmonic-tension-vst3/` - ES: `https://alesop95.github.io/projects/es/personal/harmonic-tension-vst3/` |
| `https://alesop95.github.io/projects/personal/harmony-book/` | 830 | Interessi | EN: `https://alesop95.github.io/projects/en/personal/harmony-book/` - ES: `https://alesop95.github.io/projects/es/personal/harmony-book/` |
| `https://alesop95.github.io/projects/personal/home-lab-cybersec-networking/` | 536 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/home-lab-cybersec-networking/` - ES: `https://alesop95.github.io/projects/es/personal/home-lab-cybersec-networking/` |
| `https://alesop95.github.io/projects/personal/legal-consultant/` | 540 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/legal-consultant/` - ES: `https://alesop95.github.io/projects/es/personal/legal-consultant/` |
| `https://alesop95.github.io/projects/personal/local-audio-transcriptor/` | 540 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/local-audio-transcriptor/` - ES: `https://alesop95.github.io/projects/es/personal/local-audio-transcriptor/` |
| `https://alesop95.github.io/projects/personal/my-wedding-day/` | 543 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/my-wedding-day/` - ES: `https://alesop95.github.io/projects/es/personal/my-wedding-day/` |
| `https://alesop95.github.io/projects/personal/pw-manager/` | 536 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/pw-manager/` - ES: `https://alesop95.github.io/projects/es/personal/pw-manager/` |
| `https://alesop95.github.io/projects/personal/rodrainaudio-reverse-eng/` | 544 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/rodrainaudio-reverse-eng/` - ES: `https://alesop95.github.io/projects/es/personal/rodrainaudio-reverse-eng/` |
| `https://alesop95.github.io/projects/personal/sony-xperia-1-iii-customization/` | 544 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/sony-xperia-1-iii-customization/` - ES: `https://alesop95.github.io/projects/es/personal/sony-xperia-1-iii-customization/` |
| `https://alesop95.github.io/projects/personal/spanish-learning/` | 787 | Lingue | EN: `https://alesop95.github.io/projects/en/personal/spanish-learning/` - ES: `https://alesop95.github.io/projects/es/personal/spanish-learning/` |
| `https://alesop95.github.io/projects/personal/template-claude-developing/` | 540 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/template-claude-developing/` - ES: `https://alesop95.github.io/projects/es/personal/template-claude-developing/` |
| `https://alesop95.github.io/projects/personal/windows-status/` | 536 | Progetti principali | EN: `https://alesop95.github.io/projects/en/personal/windows-status/` - ES: `https://alesop95.github.io/projects/es/personal/windows-status/` |

### blog (16)

| URL | Riga | Sezione del CV | Nota |
|---|---|---|---|
| `https://alesop95.github.io/blog` | 334 | Header |  |
| `https://alesop95.github.io/blog/it/tag/analisi-dati` | 842 | Interessi | tag `analisi-dati` / `data-analysis` - EN: `https://alesop95.github.io/blog/en/tags/data-analysis` - ES: `https://alesop95.github.io/blog/es/temas/analisis-de-datos` |
| `https://alesop95.github.io/blog/it/tag/android` | 840 | Interessi | tag `android` / `android` - EN: `https://alesop95.github.io/blog/en/tags/android` - ES: `https://alesop95.github.io/blog/es/temas/android` |
| `https://alesop95.github.io/blog/it/tag/audiofilia` | 831 | Interessi | tag `audiofilia` / `audiophile` - EN: `https://alesop95.github.io/blog/en/tags/audiophile` - ES: `https://alesop95.github.io/blog/es/temas/audiofilia` |
| `https://alesop95.github.io/blog/it/tag/collezionismo` | 834 | Interessi | tag `collezionismo` / `collecting` - EN: `https://alesop95.github.io/blog/en/tags/collecting` - ES: `https://alesop95.github.io/blog/es/temas/coleccionismo` |
| `https://alesop95.github.io/blog/it/tag/ecosistema-digitale` | 839 | Interessi | tag `ecosistema-digitale` / `digital-ecosystem` - EN: `https://alesop95.github.io/blog/en/tags/digital-ecosystem` - ES: `https://alesop95.github.io/blog/es/temas/ecosistema-digital` |
| `https://alesop95.github.io/blog/it/tag/finanza-personale` | 832 | Interessi | tag `finanza-personale` / `personal-finance` - EN: `https://alesop95.github.io/blog/en/tags/personal-finance` - ES: `https://alesop95.github.io/blog/es/temas/finanzas-personales` |
| `https://alesop95.github.io/blog/it/tag/linux` | 838 | Interessi | tag `linux` / `linux` - EN: `https://alesop95.github.io/blog/en/tags/linux` - ES: `https://alesop95.github.io/blog/es/temas/linux` |
| `https://alesop95.github.io/blog/it/tag/ottimizzazione-domestica` | 837 | Interessi | tag `ottimizzazione-domestica` / `home-optimization` - EN: `https://alesop95.github.io/blog/en/tags/home-optimization` - ES: `https://alesop95.github.io/blog/es/temas/optimizacion-domestica` |
| `https://alesop95.github.io/blog/it/tag/pedagogia` | 844 | Interessi | tag `pedagogia` / `education-theory` - EN: `https://alesop95.github.io/blog/en/tags/education-theory` - ES: `https://alesop95.github.io/blog/es/temas/pedagogia` |
| `https://alesop95.github.io/blog/it/tag/psicologia` | 836 | Interessi | tag `psicologia` / `psychology` - EN: `https://alesop95.github.io/blog/en/tags/psychology` - ES: `https://alesop95.github.io/blog/es/temas/psicologia` |
| `https://alesop95.github.io/blog/it/tag/puzzle` | 843 | Interessi | tag `puzzle` / `puzzles` - EN: `https://alesop95.github.io/blog/en/tags/puzzles` - ES: `https://alesop95.github.io/blog/es/temas/rompecabezas` |
| `https://alesop95.github.io/blog/it/tag/ripetizioni` | 835 | Interessi | tag `ripetizioni` / `teaching` - EN: `https://alesop95.github.io/blog/en/tags/teaching` - ES: `https://alesop95.github.io/blog/es/temas/docencia` |
| `https://alesop95.github.io/blog/it/tag/songwriting` | 845 | Interessi | tag `songwriting` / `songwriting` - EN: `https://alesop95.github.io/blog/en/tags/songwriting` - ES: `https://alesop95.github.io/blog/es/temas/composicion` |
| `https://alesop95.github.io/blog/it/tag/stampa-3d` | 841 | Interessi | tag `stampa-3d` / `3d-printing` - EN: `https://alesop95.github.io/blog/en/tags/3d-printing` - ES: `https://alesop95.github.io/blog/es/temas/impresion-3d` |
| `https://alesop95.github.io/blog/it/tag/videogiochi` | 833 | Interessi | tag `videogiochi` / `gaming` - EN: `https://alesop95.github.io/blog/en/tags/gaming` - ES: `https://alesop95.github.io/blog/es/temas/videojuegos` |

### Proton Drive (5)

| URL | Riga | Sezione del CV | Nota |
|---|---|---|---|
| `https://drive.proton.me/urls/7SBW3DYAHR#buQVD8BaWWFt` | 723 | Istruzione |  |
| `https://drive.proton.me/urls/7TATA1QNPM#no37osQdgl8W` | 694 | Istruzione |  |
| `https://drive.proton.me/urls/B21CAEJ2FC#PGIa6X2RwsOs` | 676 | Istruzione |  |
| `https://drive.proton.me/urls/BNH881T9J4#Qx6e2d0KNf2j` | 706 | Istruzione |  |
| `https://drive.proton.me/urls/VG4VKJEG7G#97SFMKdZe3OC` | 685 | Istruzione |  |

### Redirect tinyurl (8)

| URL | Riga | Sezione del CV | Nota |
|---|---|---|---|
| `https://tinyurl.com/Intrawelt-location` | 403 | Esperienza lavorativa |  |
| `https://tinyurl.com/cerolini` | 487 | Esperienza lavorativa |  |
| `https://tinyurl.com/clementoni-location` | 433 | Esperienza lavorativa |  |
| `https://tinyurl.com/clementoni-site` | 430 | Esperienza lavorativa |  |
| `https://tinyurl.com/elettromedia-location` | 453 | Esperienza lavorativa |  |
| `https://tinyurl.com/elettromedia-site` | 450 | Esperienza lavorativa |  |
| `https://tinyurl.com/h0mem1` | 331 | Header |  |
| `https://tinyurl.com/hundredwords` | 765 | Di cosa sono fiero |  |

### Siti di terze parti (4)

| URL | Riga | Sezione del CV | Nota |
|---|---|---|---|
| `https://intrawelt.com` | 400 | Esperienza lavorativa |  |
| `https://scenia.it/` | 521 | Progetti principali |  |
| `https://www.labilia.it/` | 486 | Esperienza lavorativa |  |
| `https://www.rgsound.it/stampa/p-id-45507.html` | 766 | Di cosa sono fiero |  |

### Secondo salto: pagine di dettaglio in `projects`

| Rimando dal CV | Cartella o pagina | File | Link esterni | |
|---|---|---|---|---|
| `/projects/` | `docs/index` | 3 | 6 |  |
| `/projects/company/` | `docs/company` | 69 | 15 |  |
| `/projects/personal/` | `docs/personal` | 105 | 108 |  |
| `/projects/academic/` | `docs/academic` | 12 | 9 |  |
| `/projects/courses/` | `docs/courses` | 9 | 42 |  |
| `/projects/company/network-infrastructure-documentation/` | `docs/company/network-infrastructure-documentation` | 3 | 0 | sottoinsieme della riga di sezione |
| `/projects/personal/harmony-book/` | `docs/personal/harmony-book` | 3 | 3 | sottoinsieme della riga di sezione |

Le due righe marcate come sottoinsieme sono pagine di dettaglio che il CV linka direttamente ma che stanno dentro una sezione linkata per intero: le loro colonne non si sommano alle altre, mentre i bersagli restano corretti perché deduplicati per URL.

I 33 repository `github.com` distinti (99 occorrenze nelle pagine `/personal/`, moltiplicate dalle varianti di lingua) sono generati da `scripts/update_personal_projects.py` e valgono un solo nodo aggregato: non sono manutenzione manuale del CV.

| Host | Bersagli |
|---|---|
| `drive.proton.me` | 7 |
| `ude.my` | 7 |
| `alesop95.github.io` | 3 |
| `youtube.com` | 2 |
| `contemporanea2-0.it` | 1 |
| `guide.univpm.it` | 1 |
| `intrawelt.com` | 1 |
| `klippel.de` | 1 |
| `scenia.it` | 1 |
| `github.com` (aggregato) | 33 |

| Bersaglio | Host | Pagine che lo citano |
|---|---|---|
| `https://alesop95.github.io/blog` | `alesop95.github.io` | `docs/personal/blog.en.md`, `docs/personal/blog.es.md`, `docs/personal/blog.md` |
| `https://alesop95.github.io/crosswords/` | `alesop95.github.io` | `docs/personal/crosswords.en.md`, `docs/personal/crosswords.es.md`, `docs/personal/crosswords.md` |
| `https://alesop95.github.io/skills/` | `alesop95.github.io` | `docs/index.en.md`, `docs/index.es.md`, `docs/index.md` |
| `https://www.contemporanea2-0.it/landing-dizione/` | `contemporanea2-0.it` | `docs/courses/humanities.en.md`, `docs/courses/humanities.es.md`, `docs/courses/humanities.md` |
| `https://drive.proton.me/urls/2AEP8NSDQM#SsbKG_-V4zjr` | `drive.proton.me` | `docs/courses/humanities.en.md`, `docs/courses/humanities.es.md`, `docs/courses/humanities.md` |
| `https://drive.proton.me/urls/6KWFM3136M#2bA2HKgmj8dX` | `drive.proton.me` | `docs/courses/humanities.en.md`, `docs/courses/humanities.es.md`, `docs/courses/humanities.md` |
| `https://drive.proton.me/urls/G8Q023T4DR#6EtHCGFZmZmC` | `drive.proton.me` | `docs/courses/technical-training.en.md`, `docs/courses/technical-training.es.md`, `docs/courses/technical-training.md` |
| `https://drive.proton.me/urls/JSZYEDPC3G#K4VKQjfLAbIa` | `drive.proton.me` | `docs/courses/technical-training.en.md`, `docs/courses/technical-training.es.md`, `docs/courses/technical-training.md` |
| `https://drive.proton.me/urls/KHMJ76J6RR#cSM_oJpX6Ky4` | `drive.proton.me` | `docs/personal/harmonic-tension-vst3.en.md`, `docs/personal/harmonic-tension-vst3.es.md`, `docs/personal/harmonic-tension-vst3.md` |
| `https://drive.proton.me/urls/TYRNWAFCW0#FA9w8CgUMvtG` | `drive.proton.me` | `docs/academic/eolo-tv-spot.en.md`, `docs/academic/eolo-tv-spot.es.md`, `docs/academic/eolo-tv-spot.md` |
| `https://drive.proton.me/urls/X17ZP29GR4#zwkFN_Cx9ipD` | `drive.proton.me` | `docs/academic/channel-estimation-mimo.en.md`, `docs/academic/channel-estimation-mimo.es.md`, `docs/academic/channel-estimation-mimo.md` |
| `https://guide.univpm.it/af.php?af=113475` | `guide.univpm.it` | `docs/academic/nonlinear-devices-guitar-speakers.en.md`, `docs/academic/nonlinear-devices-guitar-speakers.es.md`, `docs/academic/nonlinear-devices-guitar-speakers.md` |
| `https://intrawelt.com/` | `intrawelt.com` | `docs/company/company-website-migration-containerization.en.md`, `docs/company/company-website-migration-containerization.es.md`, `docs/company/company-website-migration-containerization.md`, `docs/company/index.en.md`, `docs/company/index.es.md`, `docs/company/index.md` |
| `https://www.klippel.de/fileadmin/klippel/Files/News/VIRTUAL%20LECTURE%20202...` | `klippel.de` | `docs/courses/technical-training.en.md`, `docs/courses/technical-training.es.md`, `docs/courses/technical-training.md` |
| `https://scenia.it/` | `scenia.it` | `docs/company/index.en.md`, `docs/company/index.es.md`, `docs/company/index.md`, `docs/company/translation-service-portal.en.md`, `docs/company/translation-service-portal.es.md`, `docs/company/translation-service-portal.md` |
| `https://ude.my/UC-0f55e647-3dab-44b3-b065-7ab20eb83bc8` | `ude.my` | `docs/courses/technical-training.en.md`, `docs/courses/technical-training.es.md`, `docs/courses/technical-training.md` |
| `https://ude.my/UC-18f31968-1f2e-418d-af60-b92abc9ec56d` | `ude.my` | `docs/courses/technical-training.en.md`, `docs/courses/technical-training.es.md`, `docs/courses/technical-training.md` |
| `https://ude.my/UC-30e573a0-6f4c-4323-acfd-e18d7081885f` | `ude.my` | `docs/courses/technical-training.en.md`, `docs/courses/technical-training.es.md`, `docs/courses/technical-training.md` |
| `https://ude.my/UC-80a4f7d4-eec6-4c0e-bc29-9c5f396ee2a8` | `ude.my` | `docs/courses/technical-training.en.md`, `docs/courses/technical-training.es.md`, `docs/courses/technical-training.md` |
| `https://ude.my/UC-b1c37b4d-1455-44b1-96a3-9b44e9966c8c` | `ude.my` | `docs/courses/technical-training.en.md`, `docs/courses/technical-training.es.md`, `docs/courses/technical-training.md` |
| `https://ude.my/UC-d2aa48c7-4248-4e3d-9bf1-55aecf7cd6b7` | `ude.my` | `docs/courses/technical-training.en.md`, `docs/courses/technical-training.es.md`, `docs/courses/technical-training.md` |
| `https://ude.my/UC-e3177e0c-7a81-467a-a39b-3c95af79d9e9` | `ude.my` | `docs/courses/technical-training.en.md`, `docs/courses/technical-training.es.md`, `docs/courses/technical-training.md` |
| `https://www.youtube.com/watch?v=RFfEyYXSV2s` | `youtube.com` | `docs/courses/humanities.en.md`, `docs/courses/humanities.es.md`, `docs/courses/humanities.md` |
| `https://www.youtube.com/watch?v=wB-U9s4ASQo` | `youtube.com` | `docs/personal/harmonic-tension-vst3.en.md`, `docs/personal/harmonic-tension-vst3.es.md`, `docs/personal/harmonic-tension-vst3.md` |

<!-- END GENERATED cv-links: inventario -->

## Migrazione da Google Drive a Proton Drive

Il flusso è confermato funzionante dal 2026-07-15: si carica su Proton Drive, dall'app desktop o mobile, nella cartella indicata; si condivide con "Share with anyone" e permesso "Can view", mai di modifica; nessuna password e nessuna scadenza per i documenti pensati per essere consultati liberamente da chi legge il CV. Avvertenza tecnica: ogni link Proton contiene un carattere `#`, che in LaTeX va scappato come `\#` altrimenti la build fallisce. Lo strumento di estrazione de-escapizza quel carattere, quindi l'inventario mostra la URL reale e non la forma scritta nel sorgente.

Il lavoro residuo è un solo insieme, i nove file nelle pagine del repository `projects`. Gli altri due si sono chiusi in due giorni e in due modi diversi, entrambi istruttivi. I tre link Drive che il CV citava direttamente sono usciti dal sorgente il 2026-09-03 senza passare da Proton, perché per tutti e tre la risposta giusta era rimandare a una pagina descrittiva invece che a un archivio: il dettaglio è nella sezione successiva e vale come precedente. I due elaborati di tesi sono invece migrati su Proton il 2026-09-04, perché sono documenti singoli e non alberi, ed è il caso in cui un allegato è la forma giusta.

Insieme chiuso il 2026-09-04, i due elaborati di tesi. Fino al 2026-09-04 erano raggiunti da due redirect tinyurl, e la scelta registrata è di ritirarli: i due `\href` di `main.tex` puntano direttamente ai link Proton e i redirect escono dal CV. La destinazione di un redirect si ispeziona con `powershell -NoProfile -File scripts/check-links.ps1 -Category tinyurl`, che segue i reindirizzamenti e riporta l'URL finale; è così che i due target di tesi sono stati risolti per la prima volta.

| Elaborato | Link nel CV prima | Link nel CV ora | ID Drive di provenienza |
|---|---|---|---|
| Magistrale, "Feature-based characterization of loudspeakers" | `tinyurl.com/Tesi-magistrale` | `drive.proton.me/urls/6FBQ5M2JG0` | `1IsA_k4n3kN-aN7k15qZ6RbwHvVzBFUJ4` |
| Triennale, "Study and development of synchronization systems performances for gps-based WSN" | `tinyurl.com/Tesi-trienn` | `drive.proton.me/urls/1YR8GEJF4M` | `1ImfQH5jVxXkvgVd8DHWF8VRAkjjDgSpa` |

Perché i redirect sono stati ritirati invece di essere riconfigurati. Il vantaggio dell'indirezione è che il link nel CV non cambia mai quando cambia la destinazione; il costo è che la destinazione reale è invisibile a chi legge il sorgente, ed è esattamente così che entrambi i link di tesi sono rimasti puntati per mesi a documenti non pubblici, uno con 401 e uno con reindirizzamento al login, senza che nessuno se ne accorgesse. Ora che `check-links` segue i redirect quel costo è mitigato ma non annullato, e un'indirezione in meno è un posto in meno dove la verità può nascondersi.

Trappola verificata su questo passaggio, da conoscere prima del prossimo link Proton. Il link della magistrale è arrivato con la chiave di decifratura troncata a nove caratteri invece di dodici, e una chiave troncata rende il link inservibile senza che alcun controllo automatico possa accorgersene, perché il frammento dopo il `#` non viene mai inviato al server. L'indizio disponibile è solo la lunghezza: tutte e cinque le chiavi Proton oggi nel CV sono di dodici caratteri, e `check-links -Category proton` la riporta per ciascuna proprio per rendere visibile un troncamento. Verificato inoltre che nel PDF compilato l'URI dell'annotazione contiene la chiave completa, che è il punto in cui un `\#` mal gestito si manifesterebbe.

Secondo insieme, nove file nelle pagine del repository `projects`: sono lavoro di quel repository, non di questo, e la loro migrazione va pianificata là. Quattro erano già tracciati come usciti dal CV nel luglio 2026 quando "Corsi ed eventi" e "Progetti accademici" sono state compattate; cinque non erano tracciati da nessuna parte prima del 2026-09-03, e li ha scoperti il secondo salto dell'estrattore.

| File Drive | Pagina che lo cita | Tracciato prima |
|---|---|---|
| Certificato public speaking e dizione | `docs/courses/humanities.md` | sì |
| Recensione personale del corso di public speaking | `docs/courses/humanities.md` | sì |
| Riferimento Sue Johnson, workshop EFT | `docs/courses/humanities.md` | sì |
| Certificato "Hold Me Tight", workshop EFT | `docs/courses/humanities.md` | sì |
| Documento del progetto harmonic-tension VST3 | `docs/personal/harmonic-tension-vst3.md` e varianti | no |
| Channel Estimation MIMO | `docs/academic/channel-estimation-mimo.md` | no |
| Spot televisivo EOLO | `docs/academic/eolo-tv-spot.md` | no |
| Due documenti di formazione tecnica | `docs/courses/technical-training.md` | no |

Nessuna cancellazione da Google Drive, per decisione del 2026-09-04 registrata come ADR-009: Drive resta l'archivio e conserva la raccolta completa, Proton riceve soltanto il singolo file che il CV linka. Il memo precedente, che chiedeva di cancellare gli originali a migrazione verificata, è ritirato. Ne segue che quando un link del CV punta a una raccolta e non a un documento, la domanda non è dove spostare la raccolta ma quale singolo file pubblicare, e se quel file non esiste il link deve puntare a una pagina descrittiva invece che a un archivio.

## Chiusura dei tre link Drive del CV, 2026-09-03

I tre link Google Drive che `main.tex` citava direttamente sono usciti tutti e tre dal sorgente, e nessuno dei tre è finito su Proton Drive. Vale registrare perché, perché è un precedente che si applica al prossimo caso simile: quando un link del CV punta a un archivio di materiali, la domanda giusta non è dove spostare l'archivio ma che cosa deve leggere chi clicca.

| Voce del CV | Dove puntava | Dove punta ora | Perché |
|---|---|---|---|
| Interessi, Stampa 3D | cartella Drive `13jewpp...` | topic del blog `stampa-3d` / `3d-printing` | il registro dei topic del blog conteneva già la voce, con la descrizione editoriale identica al testo tagliato dal CV il 2026-07-13 |
| Interessi, Bisogni Educativi Speciali | cartella Drive `1k-_Zgz...` | topic del blog `pedagogia` / `education-theory` | idem, e un albero di sottocartelle di materiale di studio non è leggibile da un estraneo mentre un abstract lo è |
| Lingue, studio in corso | cartella Drive `12Bgdsa...` con prefisso `/u/1/` | pagina di progetto `projects/personal/spanish-learning/` | lo studio dello spagnolo è diventato un repository con una pagina pubblicata e descrittiva |

Le due voci degli Interessi erano le uniche due eccezioni alla convenzione generale del CV, per cui il titolo di un interesse rimanda alla propria topic page: sono rientrate nella regola invece di essere migrate. Con questo `main.tex` non contiene più alcun link a Google Drive, e la categoria `gdrive` dell'inventario è a zero.

Nota sulle topic page del blog, che smentisce un allarme che sembrava fondato. Dodici dei quindici tag citati dal CV non hanno alcun post che li porti, verificato sul frontmatter dei tredici post esistenti e non sullo stato HTTP. Non è un difetto: `src/config/topics.ts` del repository del blog definisce un *topic* come area di interesse curata che riceve una descrizione editoriale sulla propria pagina anche prima che esista un articolo, per decisione registrata come ADR-018 in quel repository. Le pagine rendono quell'abstract, verificato su tutte e quattro le nuove.

## Proton Drive: struttura e opzioni di condivisione

Struttura fissata il 2026-09-07 e da non riorganizzare più, perché ogni spostamento invalida i link di condivisione già generati. Quattro cartelle sotto `My files`, tutte private: `Certifications` per attestati e corsi, `Research projects` per i progetti di ricerca con `Thesis` al suo interno per i due elaborati, `Education studies` per lo studio delle scienze dell'educazione, `Portfolio` per i lavori creativi. Il ruolo di Proton è quello fissato da ADR-010: archivia il perimetro del CV e pubblica, con link, soltanto i singoli documenti che il CV e le pagine di `projects` citano. Tutto il resto della struttura resta privato.

Tre opzioni dell'interfaccia di condivisione vanno impostate consapevolmente, e per un documento allegato a un CV la scelta giusta è la stessa per tutte tre.

L'opzione "Allow editors to change permissions and share" governa gli editor invitati, cioè le persone a cui si da' accesso in scrittura, e non ha alcun effetto su chi apre un link pubblico. Su questi file non esistono editor invitati, l'unico soggetto in "Who has access" è il proprietario, quindi l'opzione è irrilevante nei fatti e resta spenta per igiene: un'opzione accesa senza motivo è un permesso che nessuno ha deciso di dare.

La protezione con password e la data di scadenza restano spente, e la ragione non è pigrizia. Un allegato del CV deve aprirsi senza attrito per un lettore sconosciuto: una password dovrebbe viaggiare insieme al CV, e nel momento in cui viaggia con esso non protegge più nulla, aggiunge solo un passaggio in cui il lettore si perde. Una scadenza è peggio, perché rompe in silenzio ogni copia del PDF già inviata: è lo stesso difetto per cui i due redirect tinyurl delle tesi sono stati ritirati, cioè un cambiamento invisibile a chi ha in mano il documento.

Il caso in cui quelle due opzioni servono è diverso e vale distinguerlo: un documento mandato a un singolo destinatario in una conversazione, dove la password si comunica a voce e la scadenza chiude l'accesso a candidatura conclusa. Quello non è un allegato del CV ma un invio mirato, e se un giorno servirà andrà fatto con un link separato, generato per quell'occasione e non riusato nel documento.

## Verifica end-to-end dei link Proton

Un link condiviso di Proton non si verifica con una richiesta HTTP, e il motivo è strutturale: il percorso `/urls/<id>` appartiene a una single-page application che risponde 200 a qualunque identificativo, verificato passando l'identificativo inventato `ZZZZZZZZZZ`, e la chiave di decifratura dopo il `#` non viene mai inviata al server. L'unica verifica reale è aprire il link in una finestra di navigazione privata, senza essere autenticati a Proton, e controllare che compaia il documento giusto. `check-links -Category proton` controlla quindi solo la forma della URL e ne riporta la lunghezza della chiave, che è l'unico indizio automatico di un troncamento.

| Link | Documento | Citato da | Verifica end-to-end |
|---|---|---|---|
| `drive.proton.me/urls/7SBW3DYAHR` | Certificato Percorso formativo 24 CFU | `main.tex` | 2026-12-02, apre (`check-proton-links.mjs`) |
| `drive.proton.me/urls/B21CAEJ2FC` | Supplemento al diploma magistrale | `main.tex` | 2026-12-02, apre (`check-proton-links.mjs`) |
| `drive.proton.me/urls/BNH881T9J4` | Attestato Master ISTAO | `main.tex` | 2026-12-02, apre (`check-proton-links.mjs`) |
| `drive.proton.me/urls/VG4VKJEG7G` | Tesi magistrale | `main.tex` | 2026-12-02, apre (`check-proton-links.mjs`) |
| `drive.proton.me/urls/7TATA1QNPM` | Tesi triennale | `main.tex` | 2026-12-02, apre (`check-proton-links.mjs`) |
| `drive.proton.me/urls/2AEP8NSDQM` | Attestato corso dizione e public speaking | `courses/humanities.md` | 2026-12-02, apre (`check-proton-links.mjs`) |
| `drive.proton.me/urls/6KWFM3136M` | Video finale del corso di dizione | `courses/humanities.md` | 2026-12-02, apre (`check-proton-links.mjs`) |
| `drive.proton.me/urls/JSZYEDPC3G` | Certificato Masterclass arrangiamento | `courses/technical-training.md` | 2026-12-02, apre (`check-proton-links.mjs`) |
| `drive.proton.me/urls/G8Q023T4DR` | Certificato K-ACADEMY | `courses/technical-training.md` | 2026-12-02, apre (`check-proton-links.mjs`) |
| `drive.proton.me/urls/X17ZP29GR4` | Channel Estimation MIMO | `academic/channel-estimation-mimo.md` | 2026-12-02, apre (`check-proton-links.mjs`) |
| `drive.proton.me/urls/KHMJ76J6RR` | Modello Spiral Array, VST3 | `personal/harmonic-tension-vst3.md` (3 lingue) | 2026-12-02, apre (`check-proton-links.mjs`) |
| `drive.proton.me/urls/TYRNWAFCW0` | Spot televisivo EOLO | `academic/eolo-tv-spot.md` | 2026-12-02, apre (`check-proton-links.mjs`) |

I dodici link precedenti a questa tabella sono stati invalidati dalla riorganizzazione di Proton del 2026-09-07: un link è legato alla copia specifica del file, e spostare la copia lo rompe. Rigenerati e riverificati tutti insieme, il che ha anche chiuso il debito dei tre link del 2026-07-15 che non erano mai stati verificati end-to-end.

Tutti e dodici sono verificati. I tre migrati il 2026-07-15 non lo erano mai stati: all'epoca la conferma si era basata su uno stato HTTP 2xx, che per un link Proton non prova niente, e il difetto è emerso solo il 2026-09-04, quando sono stati aperti in finestra privata insieme ai due delle tesi. Vale conservare l'episodio come regola operativa: un link Proton nuovo si considera buono solo dopo essere stato aperto una volta senza autenticazione, e la lunghezza della chiave riportata da `check-links` serve a intercettare il caso più frequente di link inservibile, cioè il troncamento nel copia-incolla, che si è verificato davvero sulla tesi magistrale.

Dal 2026-12-02 la verifica end-to-end non è più solo manuale: `node tools/check-proton-links.mjs` apre ogni link in `chrome-headless-shell`, aspetta che la pagina decifri il file e dà OK solo se compare il comando di scaricamento. Con le pagine di `projects` come argomento in più copre tutti e dodici i link della tabella, e un identificativo inventato risulta FAIL. Il nome del file decifrato non si stampa.

## Raggiungibilità verificata il 2026-09-03

Prima verifica automatica estesa a tutte le categorie, eseguita con `scripts/check-links.ps1` e riverificata con `curl` in GET sui casi negativi, per escludere che un errore fosse il rifiuto del metodo HEAD invece di una risposta reale. Esito per categoria: raggiungibili tutti e 5 i contatti HTTP, i 6 link a `skills-repo`, le 7 pagine di `projects`, le 27 URL del blog e i 3 link Proton; raggiungibili anche tutti e 10 i redirect tinyurl, nel senso che il redirect funziona.

Il risultato che conta, però, è negativo, e riguarda i documenti di archivio.

| Link | Esito | Lettura |
|---|---|---|
| Cartella Stampa 3D (`13jewpp...`) | 404 in HEAD e in GET, nessun redirect; 404 anche per il proprietario | contenuto non più a quell'ID, link poi rimosso dal CV |
| Cartella Bisogni Educativi Speciali (`1k-_Zgz...`) | redirect alla pagina di accesso di Google, esiste per il proprietario | richiede autenticazione, link poi rimosso dal CV |
| Materiale di studio dello spagnolo (`12Bgdsa...`) | 404 in HEAD e in GET, 404 anche per il proprietario | non apribile, e la URL portava un prefisso `/u/1/`; link poi rimosso dal CV |
| I nove file Drive nelle pagine di `projects` | 401 tutti e nove | nessuno è pubblico; lavoro del repository `projects` |
| Target di `tinyurl.com/Tesi-magistrale` | 401 in GET su `drive.google.com/file/d/1IsA_k4n3kN-aN7k15qZ6RbwHvVzBFUJ4/view` | non pubblico |
| Target di `tinyurl.com/Tesi-trienn` | redirect alla pagina di accesso su `drive.google.com/file/d/1ImfQH5jVxXkvgVd8DHWF8VRAkjjDgSpa/view` | non pubblico |

Due note di lettura, perché la differenza fra ciò che è verificato e ciò che è inferito qui conta. Un 404 di Google Drive su una risorsa non condivisa è indistinguibile dall'esterno da una risorsa che non esiste più: si può affermare che chi legge il CV non apre quei documenti, non che i file siano stati cancellati. Il prefisso `/u/1/` della URL dello studio dello spagnolo, invece, è un difetto certo e diagnosticabile a vista: lega la URL all'account con indice 1 nella sessione di chi l'ha generata, quindi quel link non è mai stato condivisibile con nessuno.

I due ID Drive dietro i redirect di tesi sono stati risolti qui per la prima volta: non erano registrati da nessuna parte, e servono per ritrovare i file da caricare su Proton.

## Riverifica del 2026-09-22, e un falso positivo che va conosciuto

Passata completa su tutte e otto le categorie, eseguita due volte nella stessa giornata, prima con `scripts/check-links.sh` e poi con `scripts/check-links.ps1`: i due script concordano. Su sessantasette stringhe URL, cinquantanove rispondono, due sono saltate perché `mailto:` e `tel:`, cinque sono i Proton di cui si verifica la sola forma, e una sola risulta irraggiungibile.

Quella sola è `https://intrawelt.com`, e non è rotta: è un falso positivo di questa macchina. Il resolver locale non risolve il nome, mentre `nslookup intrawelt.com 8.8.8.8` restituisce `195.96.193.35` e una richiesta forzata su quell'indirizzo, con `curl --resolve`, risponde 200. Anche `www.intrawelt.com` risolve e reindirizza con un 301 verso il nome nudo, che è poi quello che la macchina non vede. La nota esiste perché senza di essa ogni sessione futura rifarebbe questa diagnosi da capo, ed è esattamente il caso che ha motivato la distinzione fra l'uscita 1 e l'uscita 2 dei due script, cioè fra un errore HTTP e un errore di rete.

Il precedente da non perdere, più generale del caso singolo: un link dichiarato irraggiungibile da una macchina sola non è un link rotto finché non lo si prova da una risoluzione indipendente. La macchina che verifica fa parte della misura.

## Tre link deliberatamente commentati

Il sorgente contiene tre righe commentate che portavano un link, e l'estrattore le scarta tutte per costruzione, neutralizzando i commenti prima di qualunque ricerca. Una sola delle tre è però un `\href`, ed è il certificato 24 CFU a `main.tex:605`: la riga Telegram a `:271` è un `\printinfo`, e della vecchia riga "Thesis" della magistrale a `:601` resta il solo testo senza alcun comando di link. La precisazione vale perché la stesura precedente di questa scheda ne dichiarava tre di `\href`, e chi cercasse gli altri due non li troverebbe. Non compaiono nell'inventario perché non sono link del CV, ma restano nel sorgente per essere riattivabili senza riscriverli.

## Nota sulla verifica dei tag del blog

Uno stato HTTP 2xx su una topic page del blog dice che la pagina esiste, non che il suo contenuto sia pertinente all'interesse che la linka. È stato verificato concretamente il 2026-07-15 sul tag "musica", raggiungibile ma privo di qualunque riferimento al progetto harmony-book a cui l'interesse "Chitarra e teoria armonica" puntava; da allora quell'interesse linka direttamente la pagina del progetto. Il controllo di pertinenza si fa sul sorgente del blog, cercando il tag nel frontmatter di `content/posts/<lingua>/*.mdx`, non sullo stato della pagina.
