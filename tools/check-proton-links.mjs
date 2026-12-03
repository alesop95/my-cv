#!/usr/bin/env node
// Verifica reale dei link di condivisione Proton Drive, quella che check-links non puo' fare.
//
// Perche' esiste. Un link Proton porta la chiave di decifratura dopo il cancelletto, che non
// raggiunge mai il server: /urls/<id> risponde 200 a qualunque identificativo, quindi una richiesta
// HTTP non distingue un link valido da uno rotto (voce 7 della roadmap, verificata a mano l'ultima
// volta il 2026-09-08). L'unica prova e' aprire il link in un browser e aspettare che la pagina
// decifri il file. Dal 2026-12-02 lo fa questo strumento, con chrome-headless-shell di Playwright,
// che la regola browser-senza-finestra.md ammette al posto del Chrome di sistema.
//
// Uso:
//   node tools/check-proton-links.mjs                 link di main.tex
//   node tools/check-proton-links.mjs E:/projects/docs  link di main.tex e di una cartella in piu'
//
// Esito per link: OK se la pagina mostra il comando di scaricamento del file decifrato, FAIL
// altrimenti, con le prime parole della pagina. Il nome del file non si stampa: puo' contenere dati
// personali. Codici: 0 tutti OK, 1 almeno un FAIL, 2 browser non trovato o nessun link.

import { spawn } from 'node:child_process'
import { existsSync, readdirSync, readFileSync, statSync, mkdtempSync, rmSync } from 'node:fs'
import { join, dirname, resolve } from 'node:path'
import { tmpdir } from 'node:os'
import { fileURLToPath } from 'node:url'

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..')
// In un sorgente LaTeX il cancelletto si scrive \#: la barra si accetta e si toglie.
const RE = /https:\/\/drive\.proton\.me\/urls\/[A-Z0-9]+\\?#[A-Za-z0-9_-]+/g
const ATTESA_MS = 25000

function trovaBrowser () {
  const base = join(process.env.LOCALAPPDATA || '', 'ms-playwright')
  if (!existsSync(base)) return null
  const cartelle = readdirSync(base).filter(d => d.startsWith('chromium_headless_shell-'))
    .sort((a, b) => Number(b.split('-')[1]) - Number(a.split('-')[1]))
  for (const d of cartelle) {
    for (const sub of ['chrome-headless-shell-win64/chrome-headless-shell.exe', 'chrome-headless-shell-linux64/chrome-headless-shell', 'chrome-headless-shell-mac-arm64/chrome-headless-shell']) {
      const p = join(base, d, sub)
      if (existsSync(p)) return p
    }
  }
  return null
}

function raccogli (percorso, insieme) {
  const st = statSync(percorso)
  if (st.isDirectory()) {
    for (const n of readdirSync(percorso)) if (!n.startsWith('.') && n !== 'node_modules' && n !== 'site') raccogli(join(percorso, n), insieme)
  } else if (/\.(tex|md|html)$/.test(percorso)) {
    for (const m of readFileSync(percorso, 'utf8').matchAll(RE)) insieme.add(m[0].replace('\\#', '#'))
  }
}

const sleep = ms => new Promise(r => setTimeout(r, ms))
const link = new Set()
raccogli(join(ROOT, 'main.tex'), link)
for (const extra of process.argv.slice(2)) raccogli(resolve(extra), link)
if (link.size === 0) { console.log('[check-proton] nessun link Proton trovato'); process.exit(2) }

const browser = trovaBrowser()
if (!browser) {
  console.log('[check-proton] chrome-headless-shell non trovato: npx playwright install chromium-headless-shell')
  process.exit(2)
}

const profilo = mkdtempSync(join(tmpdir(), 'check-proton-'))
const porta = 9300 + Math.floor(Math.random() * 500)
const ch = spawn(browser, ['--headless', '--disable-gpu', '--no-first-run', `--user-data-dir=${profilo}`, `--remote-debugging-port=${porta}`, 'about:blank'], { stdio: 'ignore' })
let versione
for (let i = 0; i < 60 && !versione; i++) {
  try { versione = await (await fetch(`http://127.0.0.1:${porta}/json/version`)).json() } catch { await sleep(250) }
}
if (!versione) { ch.kill(); console.log('[check-proton] il browser non ha aperto la porta di debug'); process.exit(2) }

const ws = new WebSocket(versione.webSocketDebuggerUrl)
await new Promise(r => { ws.onopen = r })
let id = 0
const attese = new Map()
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && attese.has(m.id)) { attese.get(m.id)(m); attese.delete(m.id) } }
const invia = (method, params = {}, sessionId) => new Promise(r => { const i = ++id; attese.set(i, r); ws.send(JSON.stringify({ id: i, method, params, sessionId })) })

let falliti = 0
for (const url of [...link].sort()) {
  const { result: { targetId } } = await invia('Target.createTarget', { url: 'about:blank' })
  const { result: { sessionId } } = await invia('Target.attachToTarget', { targetId, flatten: true })
  await invia('Page.enable', {}, sessionId)
  await invia('Page.navigate', { url }, sessionId)
  await sleep(ATTESA_MS)
  const r = await invia('Runtime.evaluate', { expression: 'document.body ? document.body.innerText : ""', returnByValue: true }, sessionId)
  const testo = (r.result?.result?.value || '').replace(/\s+/g, ' ').trim()
  const ok = /\b(Scarica|Download)\b/.test(testo) && !/(non esiste|not exist|expired|scadut|Caricamento in corso|Loading)/i.test(testo.slice(0, 200))
  const breve = url.split('#')[0]
  if (ok) console.log(`  OK    ${breve}`)
  else { falliti++; console.log(`  FAIL  ${breve}  (${testo.slice(0, 120) || 'pagina vuota'})`) }
  await invia('Target.closeTarget', { targetId })
}
ws.close()
ch.kill()
await sleep(500)
try { rmSync(profilo, { recursive: true, force: true }) } catch {}
console.log(`[check-proton] ${link.size - falliti} su ${link.size} link Proton aperti e decifrati.`)
process.exit(falliti ? 1 : 0)
