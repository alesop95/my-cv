#requires -Version 5.1
<#
.SYNOPSIS
  Compila main.tex nelle tre lingue (EN/IT/ES), sovrascrivendo i tre PDF stabili versionati.
.DESCRIPTION
  Sostituisce la build a lingua singola (via latexmk) del 2026-07-06: da quando main.tex è
  parametrizzato per lingua (\CVlanguage), l'utente ha chiesto (2026-07-08) che ogni ricompilazione
  aggiorni sempre e comunque tutte e tre le lingue insieme, così che un commit non possa mai
  lasciarne una disallineata dalle altre.

  Produce cv-sopranzi-alessio-en.pdf, cv-sopranzi-alessio-it.pdf, cv-sopranzi-alessio-es.pdf nella
  radice del progetto: nomi stabili (nessuna data), pensati per essere versionati in git come link
  diretto e sempre aggiornato al CV in ciascuna lingua (estende ADR-004 alle tre lingue). Diverso
  da scripts/build-multilang.ps1, che produce invece istantanee DATATE in dated-builds/<lingua>/,
  un archivio storico locale non versionato (ADR-005): i due script coesistono per due scopi
  diversi, build.ps1 è quello da lanciare prima di ogni commit.

  Compila con pdflatex direttamente (due passaggi fissi), non con latexmk, per lo stesso motivo di
  build-multilang.ps1: l'argomento "-jobname" iniettato non è un vero nome di file e
  comprometterebbe l'analisi delle dipendenze di latexmk.
.PARAMETER Main
  File .tex principale. Default: main.tex nella radice del progetto.
.PARAMETER TexDir
  Cartella di TinyTeX (default: $env:APPDATA\TinyTeX).
.PARAMETER Clean
  Rimuove i PDF stabili e i loro ausiliari (aux/log/out/synctex.gz) dalla radice e termina.
.EXAMPLE
  pwsh scripts/build.ps1
#>
[CmdletBinding()]
param(
    [string]$Main,
    [string]$TexDir,
    [switch]$Clean
)

$ErrorActionPreference = 'Stop'
$ScriptDir   = Split-Path -Parent $MyInvocation.MyCommand.Path
$ProjectRoot = Split-Path -Parent $ScriptDir
if (-not $Main)   { $Main   = Join-Path $ProjectRoot 'main.tex' }
if (-not $TexDir) { $TexDir = Join-Path $env:APPDATA 'TinyTeX' }

$languages = @('en', 'it', 'es')
$mainDir   = Split-Path -Parent $Main
$mainName  = [System.IO.Path]::GetFileNameWithoutExtension($Main)

if ($Clean) {
    # I derivati vivono in build/ dal riordino della radice: spazzare il solo $mainDir
    # lasciava intatti gli ausiliari mentre il messaggio ne annunciava la rimozione.
    $cleanBuildDir = Join-Path $mainDir 'build'
    foreach ($lang in $languages) {
        foreach ($dir in @($mainDir, $cleanBuildDir)) {
            if (Test-Path $dir) {
                Get-ChildItem -Path $dir -Filter "cv-sopranzi-alessio-$lang*.*" -File -ErrorAction SilentlyContinue |
                    Remove-Item -Force
            }
        }
    }
    # pdfa.xmpi non porta il nome del jobname: e' un derivato di pdfx condiviso fra le tre lingue.
    $sharedAux = Join-Path $cleanBuildDir 'pdfa.xmpi'
    if (Test-Path $sharedAux) { Remove-Item -LiteralPath $sharedAux -Force }
    Write-Host "[build] Rimossi i PDF stabili in radice e gli ausiliari in build/ nelle tre lingue."
    return
}

if (-not (Test-Path $Main)) { throw "[build] File non trovato: $Main" }

# Le immagini incluse da main.tex stanno in attachments/, ignorato da git (ADR-003): in un clone
# pulito mancano e pdflatex fallisce con un errore oscuro. Dal 2026-12-02 si controllano prima,
# con un messaggio che dice quale file manca e perche' (voce 10 della roadmap).
$mainDirCheck = Split-Path -Parent $Main
$imagePattern = '\x5Cphoto[LR]?\{[^}]*\}\{([^}]+)\}|\x5Cincludegraphics(?:\[[^\]]*\])?\{([^}]+)\}'
$missingImages = @(Get-Content -LiteralPath $Main -Encoding UTF8 |
    Where-Object { $_ -notmatch '^\s*%' } |
    ForEach-Object { [regex]::Matches($_, $imagePattern) } |
    ForEach-Object { if ($_.Groups[1].Success) { $_.Groups[1].Value } else { $_.Groups[2].Value } } |
    Where-Object { -not (Test-Path -LiteralPath (Join-Path $mainDirCheck $_)) })
if ($missingImages.Count -gt 0) {
    throw "[build] Immagini incluse da main.tex e assenti: $($missingImages -join '; '). La cartella attachments/ non e' versionata (ADR-003): rimettere a mano i file prima di compilare."
}

function Find-Bin {
    param([string]$Name, [string]$Root)
    $cmd = Get-Command $Name -ErrorAction SilentlyContinue
    if ($cmd) { return $cmd.Source }
    foreach ($rel in @("bin\windows\$Name.exe", "bin\windows\$Name", "bin\win32\$Name.exe", "bin\win32\$Name")) {
        $p = Join-Path $Root $rel
        if (Test-Path $p) { return $p }
    }
    return $null
}

$pdflatex = Find-Bin -Name 'pdflatex' -Root $TexDir
if (-not $pdflatex) { throw "[build] pdflatex non trovato. Esegui prima scripts/setup-tex.ps1." }

# I derivati di compilazione (.aux, .log, .out, .synctex.gz, .xmpi) vanno in build/ invece di
# ingombrare la radice: sono tredici file per tre lingue, tutti gia' ignorati da git, quindi il
# riordino non tocca nulla di versionato. I tre PDF vengono invece riportati in radice a
# compilazione finita, perche' ADR-004 e ADR-006 li vogliono la' per avere un URL stabile su
# GitHub: spostarli romperebbe ogni link salvato o condiviso.
$buildDir = Join-Path $mainDir 'build'
if (-not (Test-Path $buildDir)) { New-Item -ItemType Directory -Path $buildDir | Out-Null }

Push-Location $mainDir
try {
    # Per ogni lingua due varianti: quella a due colonne e quella ATS a colonna singola
    # (voce 17, ADR-020), dallo stesso sorgente con \CVats a 1.
    $varianti = foreach ($l in $languages) { @{ Lang = $l; Ats = 0 }; @{ Lang = $l; Ats = 1 } }
    foreach ($v in $varianti) {
        $lang     = $v.Lang
        $jobname  = if ($v.Ats) { "cv-sopranzi-alessio-$lang-ats" } else { "cv-sopranzi-alessio-$lang" }
        $texInput = "\providecommand\CVlanguage{$lang}\providecommand\CVats{$($v.Ats)}\input{$mainName.tex}"
        Write-Host "[build] Compilo $mainName.tex in lingua '$lang' -> $jobname.pdf ..."
        for ($pass = 1; $pass -le 2; $pass++) {
            & $pdflatex -interaction=nonstopmode -halt-on-error -synctex=1 -file-line-error "-output-directory=$buildDir" "-jobname=$jobname" $texInput | Out-Null
            if ($LASTEXITCODE -ne 0) {
                throw "[build] Compilazione fallita (lingua $lang, passaggio $pass, exit $LASTEXITCODE). Vedi build/$jobname.log."
            }
        }
        $builtPdf = Join-Path $buildDir "$jobname.pdf"
        if (-not (Test-Path $builtPdf)) { throw "[build] PDF non prodotto per la lingua ${lang}: $builtPdf" }
    }
    # In radice si copia solo quando tutte le varianti sono riuscite: un errore a metà lascerebbe
    # nel commit successivo lingue di versioni diverse.
    foreach ($v in $varianti) {
        $jobname = if ($v.Ats) { "cv-sopranzi-alessio-$($v.Lang)-ats" } else { "cv-sopranzi-alessio-$($v.Lang)" }
        $producedPdf = Join-Path $mainDir "$jobname.pdf"
        Copy-Item -LiteralPath (Join-Path $buildDir "$jobname.pdf") -Destination $producedPdf -Force
        Write-Host "[build] Fatto: $producedPdf"
    }
}
finally { Pop-Location }

Write-Host ""
Write-Host "[build] Tutte e tre le lingue aggiornate nella radice del progetto, a due colonne e ATS."
