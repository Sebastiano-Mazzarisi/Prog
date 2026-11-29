# Nome.py: GeneraMenu.py
# Ultimo aggiornamento: 29/11/2026 (scelta lingua: sigla e nome in italiano)
# Descrizione: Legge menu-giornaliero-completo-autunno-2026.xlsx e genera Menu-IMT.html.
#              Generazione del file menu_siri.json con date multi-formato per evitare
#              qualsiasi formattazione lato iOS Shortcuts.
#              Contatore utenti: ogni dispositivo riceve un codice univoco nascosto;
#              ogni 5 secondi la pagina mostra "<n> utenti collegati adesso su <t>"
#              usando il database Firebase indicato in CONTATORE_URL.
#              Un clic su quella riga mostra la tabella dei dispositivi registrati
#              (prima i collegati in rosso, poi gli altri in blu; ognuno dal più recente).
#              Toccando la propria riga si può scrivere il nome del dispositivo.
#              A destra la lingua di ogni dispositivo (IT blu, predefinita; EN verde), comunicata
#              da ogni dispositivo ogni 5 secondi. Ai lati della riga del contatore
#              due bandierine (IT a sinistra, EN a destra) per scegliere la lingua.
#              All'avvio la pagina si apre nella lingua usata l'ultima volta.
#              Lettura vocale: per ogni pasto registra un MP3 in italiano (voce Serena)
#              e in inglese (voce Cori) con Piper, gratuito e senza Internet; la pagina
#              li riproduce e, se mancano, usa la voce del dispositivo. Dopo ogni riga
#              (introduzione, portata, piatto, saluto) c'è una pausa di mezzo secondo;
#              le alternative di una portata sono lette di seguito in un'unica frase,
#              senza pause: "Minestrone oppure spaghetti." ("or" in inglese).
#              Altoparlante a destra del confetto PDF (ora disattivato: MANUALE_VOCE = False): legge il manuale utente
#              (Manuale-IT.mp3 / Manuale-EN.mp3 secondo la lingua); un altro tocco
#              mette in pausa. I due MP3 si creano dai file Manuale-utente.txt e
#              Manuale-utente-EN.txt, solo quando il testo cambia.
#              Confetto PDF in basso a destra: mostra il pasto su un foglio A4
#              verticale con i tasti "Stampa / Salva PDF" ed "Esci"; in fondo al foglio
#              un QR code di 4 cm che porta alla pagina (serve  pip install qrcode).
#              Toccando PDF si sceglie: QRCode (avviso A4 da affiggere all'ingresso della mensa,
#              una riga in italiano, inglese, francese, spagnolo, tedesco e cinese e il QR code
#              di 5 cm al centro del foglio), Giorno (pranzo a sinistra e cena a destra, nella
#              lingua impostata, testo adattato da solo all'A4) o
#              Settimana (tutto il menu della settimana del pasto mostrato, nella lingua
#              impostata, su un A4 verticale: tabella giorni x pranzo/cena con i piatti del
#              giorno, le alternative fisse in fondo e il testo che si adatta da solo al foglio).
#              Crea anche i veri file PDF dei pasti (cartella pdf, uno per pasto) con
#              Playwright/Chromium, quello dell'avviso QRCode e quelli di ogni settimana in
#              italiano e in inglese: il confetto PDF apre il file scelto, che funziona
#              anche su iPhone/iPad (lì la stampa dalla pagina non va). Senza connessione
#              o senza Playwright il confetto mostra il foglio dentro la pagina.
#              Alla partenza cancella tutti i vecchi MP3 non più usati; crea solo
#              quelli nuovi. Ogni frase diversa è letta una volta sola (molte si
#              ripetono tra un giorno e l'altro), dividendo il lavoro tra più
#              processi in parallelo; poi i file si compongono unendo i pezzi.
#              Confetto QRCode (dopo il PDF): pagina bianca a tutto schermo con il
#              QR code della pagina al centro e il tasto "Esci" in alto a destra; tiene lo
#              schermo acceso anche se è impostato lo spegnimento automatico (Wake Lock e, come
#              riserva per iPhone/iPad, un video muto invisibile); i browser non permettono di
#              alzare la luminosità. Aprendo "by Mazzarisi" la pagina scorre da sola fino a
#              mostrare le note (almeno fino alla riga dei link) con due righe vuote in fondo.
#              I confetti PDF e QRCode e il pulsante Condividi restano
#              sempre sulla riga di "by Mazzarisi", anche quando le note sono aperte.
#              Sotto il contatore tre pulsanti: Cerca (trova un piatto e le sue prossime date),
#              Preferiti (piatti segnati con la stellina, salvati sul dispositivo ed evidenziati
#              con ⭐ nel menu; una riga gialla avvisa del prossimo pasto con un preferito) e
#              Settimana (una colonna, da lunedì a domenica: data, pranzo, cena; solo piatti del giorno).
#              C'è coda?: riga sotto i pulsanti con lo stato della coda in mensa segnalato dagli
#              utenti (nessuna / un po' / tanta, con i minuti trascorsi); toccandola si segnala
#              o si annulla la propria segnalazione.
#              Ogni dispositivo ha una sola segnalazione, valida 20 minuti (ramo coda di Firebase:
#              nelle regole del database serve "coda": {".read": true, "$id": {".write": true}}).
#              Pulsante Condividi (in basso a destra): condivide/copia il link e
#              spiega come salvare la pagina sulla Home (PC, Mac, iPhone, Android).
#              Genera anche manifest.webmanifest, sw.js e le icone (IMT-anteprima.jpg,
#              IMT-180.png, IMT-192.png, IMT-512.png) a partire da IMT.jpg.
#              LINGUE: italiano, inglese, francese, spagnolo, tedesco, greco, arabo e cinese
#              (in quest'ordine; l'arabo si legge da destra a sinistra). La bandiera a
#              sinistra del contatore apre la finestra di scelta (il tocco sul menu non cambia
#              più lingua). Piatti in francese/spagnolo/tedesco/cinese da dizionario_lingue.json
#              (piatto mancante = inglese; --traduci li traduce online). I fogli Giorno e
#              Settimana esistono in tutte le lingue. Nelle regole Firebase il ramo lingua deve
#              accettare it, en, fr, es, de, el, ar, zh.
#              VOCI: VOCI_ATTIVE = False disattiva la lettura vocale (nessun MP3 usato o creato).
#              Toccando il titolo (IMT - PRANZO / CENA) si torna al pasto di oggi.
# File di input: menu-giornaliero-completo-autunno-2026.xlsx
# File di output: Menu-IMT.html, cartella pdf, menu_siri.json, manifest.webmanifest, sw.js, icone IMT-*
# Parametri: --input FILE.xlsx, --traduci (traduzione online facoltativa),
#            --senza-audio (non genera/aggiorna i file audio)
#            --prova-audio (genera solo l'audio italiano e inglese del primo pasto
#            da oggi in poi, lo apre per l'ascolto e si ferma senza toccare
#            pagina e altri audio; con Genera-Audio.bat poi si riparte e quei due
#            file già pronti vengono riutilizzati)

import pandas as pd
import json
from datetime import datetime
import urllib.request
import urllib.parse
import os
import time
import argparse
import html
import re
import io
import wave
import hashlib
from pathlib import Path

# Indirizzo del Firebase Realtime Database usato dal contatore utenti
# (es. https://imt-menu-xxxxx-default-rtdb.europe-west1.firebasedatabase.app).
# Se resta vuoto, la riga del contatore non viene mostrata.
CONTATORE_URL = "https://imt-menu-default-rtdb.europe-west1.firebasedatabase.app"

PAGINA_URL = "https://sebastiano-mazzarisi.github.io/Prog/IMT/Menu-IMT.html"
CARTELLA_URL = PAGINA_URL.rsplit('/', 1)[0] + '/'

# Icone ricavate da IMT.jpg: nome file -> (lato in pixel, frazione occupata dal logo).
# L'anteprima ha ampi margini bianchi per non essere tagliata da WhatsApp e dai social.
ICONE = {
    'IMT-anteprima.jpg': (800, 0.62),
    'IMT-180.png': (180, 0.86),
    'IMT-192.png': (192, 0.80),
    'IMT-512.png': (512, 0.80),
}

def prepara_icone(base):
    """Crea (o ricrea se IMT.jpg è più recente) le icone quadrate con margini bianchi."""
    sorgente = base / 'IMT.jpg'
    if not sorgente.exists():
        print('Attenzione: IMT.jpg non trovato, icone non generate.')
        return
    da_fare = [n for n in ICONE if not (base / n).exists()
               or (base / n).stat().st_mtime < sorgente.stat().st_mtime]
    if not da_fare:
        return
    try:
        from PIL import Image, ImageChops
    except ImportError:
        print('Attenzione: Pillow non installato (pip install pillow), icone non generate: ' + ', '.join(da_fare))
        return
    im = Image.open(sorgente).convert('RGB')
    bianco = Image.new('RGB', im.size, (255, 255, 255))
    maschera = ImageChops.difference(im, bianco).convert('L').point(lambda p: 255 if p > 12 else 0)
    logo = im.crop(maschera.getbbox() or (0, 0, im.width, im.height))
    for nome in da_fare:
        lato, frazione = ICONE[nome]
        tela = Image.new('RGB', (lato, lato), (255, 255, 255))
        k = lato * frazione / max(logo.size)
        ridotto = logo.resize((round(logo.width * k), round(logo.height * k)), Image.LANCZOS)
        tela.paste(ridotto, ((lato - ridotto.width) // 2, (lato - ridotto.height) // 2))
        if nome.endswith('.jpg'):
            tela.save(base / nome, 'JPEG', quality=92)
        else:
            # 256 colori: aspetto invariato, file grandi la metà
            tela.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG).save(base / nome, 'PNG', optimize=True)
    print('Icone generate: ' + ', '.join(da_fare))

def scrivi_file_app(base, versione):
    """Scrive manifest.webmanifest e sw.js per poter installare la pagina come app."""
    manifest = {
        "name": "IMT - Menu",
        "short_name": "IMT Menu",
        "description": "Menu giornaliero Pranzo e Cena",
        "lang": "it",
        "start_url": "Menu-IMT.html",
        "scope": "./",
        "display": "standalone",
        "background_color": "#f2f2f7",
        "theme_color": "#007aff",
        "icons": [
            {"src": "IMT-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
            {"src": "IMT-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"}
        ]
    }
    with open(base / 'manifest.webmanifest', 'w', encoding='utf-8', newline='\n') as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
        f.write('\n')
    sw = """// sw.js - generato da Genera-IMT.py: permette l'installazione come app.
// Strategia "prima la rete": la pagina è sempre aggiornata; la copia salvata
// serve solo quando manca la connessione.
const CACHE = 'imt-menu-__VERSIONE__';
self.addEventListener('install', e => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(
    caches.keys().then(k => Promise.all(k.filter(n => n !== CACHE).map(n => caches.delete(n))))
        .then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
    const r = e.request;
    if (r.method !== 'GET' || new URL(r.url).origin !== self.location.origin) return;
    const chiave = r.url.split('?')[0].split('#')[0];
    e.respondWith(fetch(r).then(risposta => {
        if (risposta.ok) { const copia = risposta.clone(); caches.open(CACHE).then(c => c.put(chiave, copia)); }
        return risposta;
    }).catch(() => caches.match(chiave)));
});
""".replace('__VERSIONE__', versione)
    with open(base / 'sw.js', 'w', encoding='utf-8', newline='\n') as f:
        f.write(sw)

# ---- Lettura vocale con Piper (gratuito, locale) ----
# Voci: it_IT-serena-high (licenza CC BY 4.0) e en_GB-cori-high (pubblico dominio).
VOCI_AUDIO = {'it': 'it_IT-serena-high', 'en': 'en_GB-cori-high'}
CARTELLA_AUDIO = 'audio'          # file MP3 dei pasti, accanto all'HTML
# modelli Piper scaricati: fuori da Dropbox (sono grandi e non vanno pubblicati)
CARTELLA_VOCI = Path(os.environ.get('LOCALAPPDATA') or Path.home()) / 'IMT-Menu' / 'voci'
AUDIO_KBPS = 48

def _piatto_leggibile(testo):
    """PASTA AL POMODORO -> Pasta al pomodoro; PURE’ -> Purè."""
    t = html.unescape(re.sub(r'<[^>]+>', '', testo)).strip().lower()
    accenti = {'a': 'à', 'e': 'è', 'i': 'ì', 'o': 'ò', 'u': 'ù'}
    t = re.sub(r"([aeiou])[’'`](?=$|[\s,.;:)])", lambda m: accenti[m.group(1)], t)
    return t[:1].upper() + t[1:]

PAUSA_RIGA_S = 0.5      # pausa dopo ogni riga letta

def righe_lettura(block, lingua):
    """Frasi della lettura vocale, come coppie (testo, pausa dopo in secondi):
    introduzione, titolo di ogni portata, i piatti del giorno (in grassetto) di
    ogni portata in un'unica frase unita da "oppure", saluto finale."""
    it = lingua == 'it'
    pranzo = block['type'].lower() == 'pranzo'
    if it:
        righe = [(f"Ciao, ecco {'il pranzo' if pranzo else 'la cena'} della I M T per {block['date_it']}.", PAUSA_RIGA_S)]
    else:
        righe = [(f"Hello, here is the I M T {'lunch' if pranzo else 'dinner'} for {block['date_en']}.", PAUSA_RIGA_S)]
    portate = [('Primi', 'Primi', 'First courses'), ('Secondi', 'Secondi', 'Main courses'),
               ('Contorno', 'Contorni', 'Side dishes'), ('Frutta', 'Frutta e dessert', 'Fruit and dessert')]
    trovati = False
    for chiave, titolo_it, titolo_en in portate:
        piatti = [_piatto_leggibile(x) for x in block.get(f'{chiave}_{lingua}', []) if '<strong>' in x]
        if piatti:
            trovati = True
            righe.append(((titolo_it if it else titolo_en) + '.', PAUSA_RIGA_S))
            # alternative lette di seguito, senza pause: "Minestrone oppure spaghetti."
            congiunzione = ' oppure ' if it else ' or '
            frase = congiunzione.join((p if i == 0 else p[:1].lower() + p[1:]).rstrip('.').rstrip(' ,')
                                      for i, p in enumerate(piatti))
            righe.append((frase + '.', PAUSA_RIGA_S))
    if not trovati:
        righe.append(('Nessun piatto in grassetto.' if it else 'No bold items.', PAUSA_RIGA_S))
    righe.append((('Buon pranzo!' if pranzo else 'Buona cena!') if it else
                  ('Enjoy your lunch!' if pranzo else 'Enjoy your dinner!'), PAUSA_RIGA_S))
    return righe

def qr_svg(testo):
    """QR code del testo come SVG (moduli neri su bianco, scalabile). Serve il pacchetto qrcode;
    se manca restituisce una stringa vuota e la pagina funziona lo stesso, senza QR."""
    try:
        import qrcode
    except ImportError:
        print('QR code non inserito nel foglio PDF: installare con  pip install qrcode')
        return ''
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0)
    q.add_data(testo)
    q.make(fit=True)
    m = q.get_matrix()
    n = len(m)
    d = ''.join(f'M{x},{y}h1v1h-1z' for y, riga in enumerate(m) for x, scuro in enumerate(riga) if scuro)
    return (f'<svg viewBox="-2 -2 {n + 4} {n + 4}" xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges" '
            f'role="img" aria-label="QR code"><rect x="-2" y="-2" width="{n + 4}" height="{n + 4}" fill="#fff"/>'
            f'<path d="{d}" fill="#000"/></svg>')

def togli_silenzi(pcm, frequenza, canali, larghezza, soglia=300, margine_s=0.03):
    """Toglie il silenzio che Piper aggiunge all'inizio e alla fine di ogni frase,
    così le pause sono esattamente quelle impostate."""
    if larghezza != 2 or not pcm:
        return pcm
    import array
    campioni = array.array('h', pcm)
    n = len(campioni) // canali
    inizio = 0
    while inizio < n and abs(campioni[inizio * canali]) < soglia:
        inizio += 1
    fine = n - 1
    while fine > inizio and abs(campioni[fine * canali]) < soglia:
        fine -= 1
    margine = int(frequenza * margine_s)
    inizio = max(0, inizio - margine)
    fine = min(n - 1, fine + margine)
    return campioni[inizio * canali:(fine + 1) * canali].tobytes()

_VOCI_PROCESSO = {}

def _avvia_processo(thread):
    """Inizializza un processo di lavoro: carica le voci una volta sola,
    ognuna con un numero limitato di thread così i processi non si intralciano."""
    import onnxruntime
    from piper import PiperVoice
    for nome_voce in VOCI_AUDIO.values():
        modello = CARTELLA_VOCI / f'{nome_voce}.onnx'
        voce = PiperVoice.load(modello)
        opzioni = onnxruntime.SessionOptions()
        opzioni.intra_op_num_threads = thread
        opzioni.inter_op_num_threads = 1
        voce.session = onnxruntime.InferenceSession(str(modello), sess_options=opzioni,
                                                    providers=['CPUExecutionProvider'])
        _VOCI_PROCESSO[nome_voce] = voce

def _sintetizza_frase(lavoro):
    """Legge una frase con la voce indicata e restituisce l'audio grezzo senza i
    silenzi iniziali e finali (eseguita nei processi di lavoro)."""
    nome_voce, testo = lavoro
    buf = io.BytesIO()
    with wave.open(buf, 'wb') as wf:
        _VOCI_PROCESSO[nome_voce].synthesize_wav(testo, wf)
    buf.seek(0)
    with wave.open(buf, 'rb') as wf:
        formato = (wf.getframerate(), wf.getnchannels(), wf.getsampwidth())
        pcm = togli_silenzi(wf.readframes(wf.getnframes()), *formato)
    return lavoro, pcm, formato

def _scrivi_mp3(percorso, pezzi_pcm, formato):
    """Unisce le frasi già lette (con le loro pause) e salva l'MP3."""
    import lameenc
    frequenza, canali, larghezza = formato
    enc = lameenc.Encoder()
    enc.set_bit_rate(AUDIO_KBPS)
    enc.set_in_sample_rate(frequenza)
    enc.set_channels(canali)
    enc.set_quality(2)
    temporaneo = Path(str(percorso) + '.tmp')
    temporaneo.write_bytes(enc.encode(b''.join(pezzi_pcm)) + enc.flush())
    temporaneo.replace(percorso)   # il file compare solo quando è completo

def genera_audio(base, blocks, prova=False):
    """Crea/aggiorna gli MP3 dei pasti e aggiunge a ogni blocco block['audio'] = {'it': ..., 'en': ...}.
    Rigenera solo i file il cui testo o voce è cambiato; elimina gli MP3 non più usati.
    Ogni frase diversa è letta una volta sola (le frasi sono divise tra più processi,
    uno ogni due core del processore), poi i file si compongono unendo i pezzi."""
    try:
        from piper.download_voices import download_voice
        import lameenc  # noqa: F401
        import onnxruntime  # noqa: F401
    except ImportError:
        print('Audio non generato: installare con  pip install piper-tts lameenc')
        return
    import time
    from concurrent.futures import ProcessPoolExecutor, as_completed
    cartella = base / CARTELLA_AUDIO
    cartella.mkdir(exist_ok=True)
    CARTELLA_VOCI.mkdir(parents=True, exist_ok=True)
    for p in cartella.glob('*.mp3.tmp'):   # resti di un'esecuzione interrotta
        p.unlink()
    usati = set()
    lavori = []
    totale = len(blocks) * len(VOCI_AUDIO)
    for block in blocks:
        block['audio'] = {}
        for lingua, nome_voce in VOCI_AUDIO.items():
            righe = righe_lettura(block, lingua)
            chiave = '|'.join([nome_voce, str(AUDIO_KBPS), 'senza-silenzi'] +
                              [f'{testo}#{pausa}' for testo, pausa in righe])
            impronta = hashlib.sha1(chiave.encode('utf-8')).hexdigest()[:10]
            nome_file = f"{block['date']}-{block['type'].lower()}-{lingua}-{impronta}.mp3"
            percorso = cartella / nome_file
            usati.add(nome_file)
            if not percorso.exists():
                lavori.append((nome_voce, righe, str(percorso)))
            block['audio'][lingua] = f'{CARTELLA_AUDIO}/{nome_file}'
    # alla partenza: cancella tutti i vecchi MP3 (quelli non più usati dal menu attuale);
    # nella prova non si tocca niente oltre ai due file creati
    vecchi = [] if prova else [p for p in cartella.glob('*.mp3') if p.name not in usati]
    for p in vecchi:
        p.unlink()
    if vecchi:
        print(f'Cancellati {len(vecchi)} vecchi file audio.', flush=True)
    nuovi = 0
    if lavori:
        for nome_voce in VOCI_AUDIO.values():
            if not (CARTELLA_VOCI / f'{nome_voce}.onnx').exists() or \
               not (CARTELLA_VOCI / f'{nome_voce}.onnx.json').exists():
                print(f'Scarico la voce {nome_voce}...')
                download_voice(nome_voce, CARTELLA_VOCI)
        # Molte frasi si ripetono ("Primi.", "Buon pranzo!", gli stessi piatti in giorni
        # diversi): ogni frase diversa viene letta una volta sola, poi i file si
        # compongono unendo i pezzi già pronti.
        frasi = sorted({(nome_voce, testo) for nome_voce, righe, _ in lavori for testo, _ in righe})
        totale_frasi = sum(len(righe) for _, righe, _ in lavori)
        core = os.cpu_count() or 2
        processi = max(1, min(len(frasi), core // 2))
        thread = max(1, core // processi)
        print(f'Da leggere {len(frasi)} frasi diverse (su {totale_frasi}) per {len(lavori)} file audio, '
              f'con {processi} processi in parallelo...', flush=True)
        inizio = time.time()
        letto = {}
        formato = None
        with ProcessPoolExecutor(max_workers=processi, initializer=_avvia_processo,
                                 initargs=(thread,)) as pool:
            futuri = [pool.submit(_sintetizza_frase, f) for f in frasi]
            for n, futuro in enumerate(as_completed(futuri), 1):
                chiave, pcm, formato = futuro.result()
                letto[chiave] = pcm
                if n % 20 == 0 or n == len(frasi):
                    trascorsi = time.time() - inizio
                    mancanti = (len(frasi) - n) * trascorsi / n
                    print(f'  frasi lette {n}/{len(frasi)}  (mancano circa {mancanti / 60:.1f} min)', flush=True)
        frequenza, canali, larghezza = formato
        for nome_voce, righe, percorso in lavori:
            pezzi = []
            for testo, pausa in righe:
                pezzi.append(letto[(nome_voce, testo)])
                pezzi.append(b'\x00' * int(frequenza * pausa) * canali * larghezza)
            _scrivi_mp3(percorso, pezzi, formato)
            nuovi += 1
        print(f'Tempo per gli audio: {(time.time() - inizio) / 60:.1f} min.')
    if prova:
        print(f'Prova: {len(usati)} file in {cartella} ({nuovi} nuovi). Li apro per l’ascolto.')
        for nome in sorted(usati):
            print(f'  {nome}')
            if hasattr(os, 'startfile'):
                os.startfile(str(cartella / nome))
        return
    print(f'Audio: {totale} file, {nuovi} nuovi, {len(vecchi)} vecchi cancellati alla partenza.')

# Lettura vocale del menu (voci Piper e file MP3): False = disattivata, la pagina non usa
# nessun MP3 e lo script non li crea (pagina più leggera); True = la rimette.
VOCI_ATTIVE = False
# Lingue della pagina oltre a italiano e inglese: traduzioni dei piatti in dizionario_lingue.json
LINGUE_EXTRA = ['fr', 'es', 'de', 'el', 'ar', 'zh']

# Altoparlante del manuale sulla riga di "by Mazzarisi": False = disattivato (niente pulsante
# e niente MP3 del manuale da creare); True = lo rimette.
MANUALE_VOCE = False
CREDITI_VOCI = '<p>Voci della lettura / Reading voices: <a href="https://github.com/OHF-Voice/piper1-gpl">Piper</a> · Serena (<a href="https://huggingface.co/datasets/committa/serena-synthetic-it-27h">dataset serena-synthetic-it-27h</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>) · Cori (registrazioni <a href="https://librivox.org">LibriVox</a>, pubblico dominio / public domain).</p>'
BTN_MANUALE = '        <button class="manuale-btn" id="btn-manuale" onclick="manualeVoce(event)" aria-label="Ascolta il manuale / Listen to the user guide" title="Ascolta il manuale / Listen to the guide"><span aria-hidden="true">🔊</span></button>\n'

MANUALI_AUDIO = {'it': ('Manuale-utente.txt', 'Manuale-IT.mp3'),
                 'en': ('Manuale-utente-EN.txt', 'Manuale-EN.mp3')}
PAUSA_TITOLO_S = 0.9    # pausa dopo i titoli dei capitoli del manuale

SIGLE_LETTE = {'IMT': 'I M T', 'PDF': 'P D F', 'QR': 'QR', 'OK': 'OK', 'IT': 'IT', 'EN': 'EN', 'PC': 'PC'}

def frasi_manuale(testo):
    """Trasforma il manuale (testo a righe) in frasi da leggere, come coppie (testo, pausa dopo).
    Salta gli indirizzi web e unisce le righe spezzate. Le parole tutte in maiuscolo vanno in
    minuscolo (altrimenti la voce le compita), tranne le sigle di SIGLE_LETTE; nei titoli tutto
    in minuscolo tranne IMT, PDF e QR."""
    def pulisci(t, titolo):
        def parola(m):
            w = m.group(0)
            if w in SIGLE_LETTE and not (titolo and w in ('IT', 'EN', 'OK')):
                return SIGLE_LETTE[w]
            return w.lower() if w.isupper() and (titolo or len(w) > 1) else w
        t = re.sub(r"[A-Za-zÀ-ÿ]+", parola, t)
        t = re.sub(r'\s*\.\.\.', '', t).replace('"', '').replace(' | ', ', ')
        t = re.sub(r'\s+([,;:.])', r'\1', t)
        t = re.sub(r'\s+', ' ', t).strip()
        if t[:1].islower() and not t[1:2].isupper():
            t = t[:1].upper() + t[1:]
        return t
    blocchi, corrente = [], None
    for riga in testo.splitlines():
        r = riga.rstrip()
        x = r.strip()
        if not x or 'http' in r:
            corrente = None
            continue
        titolo = not r.startswith(' ') and bool(re.match(r'^(\d+\. )?[^a-zà-ÿ]{4,}$', x))
        domanda = corrente is not None and corrente[0].endswith('?')
        if titolo or x.startswith('- ') or domanda or (x.endswith('?') and not r.startswith(' ')):
            corrente = [x[2:] if x.startswith('- ') else x, titolo]
            blocchi.append(corrente)
        elif corrente is None or (not r.startswith(' ') and corrente[1]):
            corrente = [x, False]
            blocchi.append(corrente)
        else:
            corrente[0] += ' ' + x
    frasi = []
    for t, titolo in blocchi:
        t = pulisci(t, titolo)
        if not t:
            continue
        t = re.sub(r'[;,]$', '.', t)
        if t[-1] not in '.:!?':
            t += '.'
        frasi.append((t, PAUSA_TITOLO_S if titolo else PAUSA_RIGA_S))
    return frasi

def genera_audio_manuale(base):
    """Crea Manuale-IT.mp3 (Serena) e Manuale-EN.mp3 (Cori) dai manuali utente; li rifà solo se
    il testo è cambiato. Un MP3 già presente e non creato da qui (messo a mano) resta com'è. Restituisce {lingua: impronta} da usare per aggiornare la cache del browser."""
    impronte = {}
    registro_file = base / CARTELLA_AUDIO / 'manuale.json'
    try:
        registro = json.loads(registro_file.read_text(encoding='utf-8'))
    except Exception:
        registro = {}
    lavori = []
    for lingua, (nome_txt, nome_mp3) in MANUALI_AUDIO.items():
        sorgente = base / nome_txt
        if not sorgente.exists():
            print(f'Manuale audio {lingua}: manca {nome_txt}, salto.')
            continue
        frasi = frasi_manuale(sorgente.read_text(encoding='utf-8'))
        voce = VOCI_AUDIO[lingua]
        impronta = hashlib.sha1('|'.join([voce, str(AUDIO_KBPS)] + [f'{t}#{p}' for t, p in frasi]).encode('utf-8')).hexdigest()[:10]
        mp3 = base / nome_mp3
        if mp3.exists() and lingua not in registro:
            # MP3 messo a mano (non creato da questo script): non si tocca
            impronte[lingua] = str(int(mp3.stat().st_mtime))
            continue
        impronte[lingua] = impronta
        if registro.get(lingua) != impronta or not mp3.exists():
            lavori.append((lingua, voce, frasi, mp3))
    if lavori:
        try:
            from piper.download_voices import download_voice  # noqa: F401
            import lameenc  # noqa: F401
        except ImportError:
            print('Manuale audio non generato: installare con  pip install piper-tts lameenc')
            return impronte
        from concurrent.futures import ProcessPoolExecutor
        import time
        inizio = time.time()
        frasi_uniche = sorted({(voce, t) for _, voce, frasi, _ in lavori for t, _ in frasi})
        core = os.cpu_count() or 2
        processi = max(1, min(len(frasi_uniche), core // 2))
        print(f'Manuale audio: leggo {len(frasi_uniche)} frasi con {processi} processi...', flush=True)
        with ProcessPoolExecutor(max_workers=processi, initializer=_avvia_processo,
                                 initargs=(max(1, core // processi),)) as pool:
            letto, formato = {}, None
            for chiave, pcm, formato in pool.map(_sintetizza_frase, frasi_uniche):
                letto[chiave] = pcm
        frequenza, canali, larghezza = formato
        for lingua, voce, frasi, percorso in lavori:
            pezzi = []
            for t, pausa in frasi:
                pezzi.append(letto[(voce, t)])
                pezzi.append(b'\x00' * int(frequenza * pausa) * canali * larghezza)
            _scrivi_mp3(str(percorso), pezzi, formato)
            registro[lingua] = impronte[lingua]
            print(f'  creato {percorso.name}', flush=True)
        (base / CARTELLA_AUDIO).mkdir(exist_ok=True)
        registro_file.write_text(json.dumps(registro), encoding='utf-8')
        print(f'Manuale audio pronto in {(time.time() - inizio) / 60:.1f} min.')
    return impronte
CARTELLA_PDF = 'pdf'              # un file PDF A4 per pasto, accanto all'HTML


def assegna_pdf(blocks, impronta_modello):
    """Aggiunge a ogni blocco block['pdf'] = 'pdf/<data>-<pasto>-<impronta>.pdf'.
    L'impronta cambia se cambiano i piatti o l'aspetto del foglio: così il telefono
    non mostra mai una copia vecchia rimasta in memoria."""
    campi = ['date_it', 'date_en', 'meal_type_it', 'meal_type_en', 'Primi_it', 'Primi_en',
             'Secondi_it', 'Secondi_en', 'Contorno_it', 'Contorno_en', 'Frutta_it', 'Frutta_en']
    for block in blocks:
        chiave = json.dumps([block.get(c) for c in campi], ensure_ascii=False) + impronta_modello
        impronta = hashlib.sha1(chiave.encode('utf-8')).hexdigest()[:10]
        block['pdf'] = f"{CARTELLA_PDF}/{block['date']}-{block['type'].lower()}-{impronta}.pdf"


def chiave_lingue(testo):
    """Chiave del dizionario delle altre lingue: nome italiano maiuscolo, senza allergeni e asterischi."""
    testo = re.sub(r'\([^)]*\)', '', testo).replace('*', '').replace('’', "'").replace('‘', "'")
    return re.sub(r'\s+', ' ', testo).strip().upper()


def lunedi_di(data_iso):
    """Data ISO del lunedì della settimana di data_iso."""
    from datetime import date, timedelta
    d = date.fromisoformat(data_iso)
    return (d - timedelta(days=d.weekday())).isoformat()


LINGUE_PDF = ('it', 'en', 'fr', 'es', 'de', 'el', 'ar', 'zh')


def assegna_pdf_extra(blocks, impronta_pagina, diz_piatti):
    """File PDF veri: l'avviso con il QR code, il foglio di ogni giorno (pranzo e cena) e quello di
    ogni settimana, in tutte le lingue. Solo da oggi in avanti: per i giorni passati il foglio si
    apre dentro la pagina (così i file da caricare su GitHub restano pochi).
    Il nome contiene un'impronta dei fogli, dei piatti e delle traduzioni: cambiano insieme."""
    oggi = datetime.now().strftime('%Y-%m-%d')
    lun_oggi = lunedi_di(oggi)
    extra = {'qr': f"{CARTELLA_PDF}/avviso-qrcode-{impronta_pagina[:10]}.pdf", 'giorni': {}, 'settimane': {}}

    def impronta(pasti, lingua):
        voci = set()
        for p in pasti:
            for c in ('Primi_it', 'Secondi_it', 'Contorno_it', 'Frutta_it'):
                voci.update(re.sub(r'</?strong>', '', v) for v in p.get(c, []))
        trad = {v: diz_piatti.get(v, {}).get(lingua) for v in sorted(voci)}
        dati = json.dumps([[p.get(c) for c in sorted(p) if c not in ('audio', 'pdf')] for p in pasti], ensure_ascii=False)
        return hashlib.sha1((dati + json.dumps(trad, ensure_ascii=False) + impronta_pagina + lingua).encode('utf-8')).hexdigest()[:10]

    giorni = {}
    for b in blocks:
        giorni.setdefault(b['date'], []).append(b)
    for data, pasti in sorted(giorni.items()):
        if data < oggi:
            continue
        for lingua in LINGUE_PDF:
            extra['giorni'][f'{data}|{lingua}'] = f"{CARTELLA_PDF}/giorno-{data}-{lingua}-{impronta(pasti, lingua)}.pdf"
    settimane = {}
    for b in blocks:
        settimane.setdefault(lunedi_di(b['date']), []).append(b)
    for lun, pasti in sorted(settimane.items()):
        if lun < lun_oggi:
            continue
        for lingua in LINGUE_PDF:
            extra['settimane'][f'{lun}|{lingua}'] = f"{CARTELLA_PDF}/settimana-{lun}-{lingua}-{impronta(pasti, lingua)}.pdf"
    return extra


def lavori_pdf(blocks, extra):
    """Elenco dei PDF da stampare: (percorso, funzione della pagina da chiamare, argomenti)."""
    lavori = []
    for chiave, percorso in extra.get('giorni', {}).items():
        data, lingua = chiave.split('|')
        lavori.append((percorso, 'giorno', [data, lingua]))
    if extra.get('qr'):
        lavori.append((extra['qr'], 'qr', []))
    for chiave, percorso in extra.get('settimane', {}).items():
        lun, lingua = chiave.split('|')
        lavori.append((percorso, 'settimana', [lun, lingua]))
    return lavori


def genera_pdf(base, file_html, lavori):
    """Crea i veri file PDF dei pasti (uno per pasto) con lo stesso foglio A4 della
    pagina, stampato da Chromium tramite Playwright. Serve perché su iPhone/iPad la
    stampa dalla pagina (window.print) non funziona, soprattutto con l'app sulla Home;
    un file PDF vero invece si apre, si condivide, si salva e si stampa ovunque.
    Crea solo i PDF nuovi o cambiati e cancella quelli non più usati.
    Restituisce True se tutti i PDF sono pronti."""
    cartella = base / CARTELLA_PDF
    cartella.mkdir(exist_ok=True)
    for p in cartella.glob('*.pdf.tmp'):   # resti di un'esecuzione interrotta
        p.unlink()
    usati = {Path(percorso).name for percorso, _, _ in lavori}
    vecchi = [p for p in cartella.glob('*.pdf') if p.name not in usati]
    for p in vecchi:
        p.unlink()
    da_fare = [l for l in lavori if not (base / l[0]).exists()]
    if not da_fare:
        print(f'PDF: {len(usati)} file già pronti, {len(vecchi)} vecchi cancellati.')
        return True
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print('PDF non generati: installare con  pip install playwright  e poi  python -m playwright install chromium')
        return False
    print(f'PDF: creo {len(da_fare)} file...', flush=True)
    inizio = time.time()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            pagina = browser.new_page()
            # nessun collegamento esterno: il contatore utenti non deve contare questo programma
            pagina.route('**/*', lambda r: r.continue_() if r.request.url.startswith('file:') else r.abort())
            pagina.goto(Path(file_html).resolve().as_uri())
            pagina.wait_for_function('typeof menuData !== "undefined" && typeof apriPdf === "function"')
            for n, (percorso, tipo, argomenti) in enumerate(da_fare, 1):
                if tipo == 'giorno':
                    pagina.evaluate('([d, l]) => apriFoglioGiorno(d, l)', argomenti)
                elif tipo == 'qr':
                    pagina.evaluate('apriFoglioQr()')
                else:
                    pagina.evaluate('([l, g]) => apriFoglioSettimana(l, g)', argomenti)
                finale = base / percorso
                provvisorio = finale.with_name(finale.name + '.tmp')
                pagina.pdf(path=str(provvisorio), format='A4', print_background=True, prefer_css_page_size=True,
                           margin={'top': '0', 'right': '0', 'bottom': '0', 'left': '0'})
                provvisorio.replace(finale)
                if n % 20 == 0:
                    print(f'  PDF creati {n}/{len(da_fare)}', flush=True)
            browser.close()
    except Exception as e:
        print(f'PDF non generati: {e}')
        print('Se manca il browser di Playwright:  python -m playwright install chromium')
        return False
    print(f'PDF: {len(da_fare)} creati, {len(vecchi)} vecchi cancellati, in {time.time() - inizio:.0f} s.')
    return True


def genera_html(file_input=None, traduci=False, audio=True, prova_audio=False):
    base = Path(__file__).resolve().parent
    file_input = Path(file_input) if file_input else base / 'menu-giornaliero-completo-autunno-2026.xlsx'
    file_output = base / 'Menu-IMT.html'
    dizionario_file = base / 'dizionario_menu.json'
    file_siri = base / 'menu_siri.json'
    
    try:
        df = pd.read_excel(file_input)
    except FileNotFoundError:
        raise FileNotFoundError(f"Il file {file_input} non è stato trovato.") from None
        
    df = df.fillna('')
    required = ['Data', 'Pranzo Cena', 'Primi', 'Secondi', 'Contorni', 'Frutta e Dessert']
    missing = set(required) - set(df.columns)
    if missing:
        raise ValueError('Colonne obbligatorie mancanti: ' + ', '.join(sorted(missing)))
    if df.empty:
        raise ValueError('Il foglio Excel non contiene menu')
    df['Data'] = pd.to_datetime(df['Data'], errors='coerce').dt.normalize()
    if df['Data'].isna().any():
        raise ValueError('Una o più date sono mancanti o non valide')
    df['Pranzo Cena'] = df['Pranzo Cena'].astype(str).str.strip().str.capitalize()
    if not df['Pranzo Cena'].isin(['Pranzo', 'Cena']).all():
        raise ValueError('La colonna Pranzo Cena deve contenere solo Pranzo oppure Cena')
    if df.duplicated(['Data', 'Pranzo Cena']).any():
        raise ValueError('Menu duplicati per data e pasto')
    incomplete = df.groupby('Data')['Pranzo Cena'].nunique()
    if (incomplete != 2).any():
        dates = ', '.join(d.strftime('%d/%m/%Y') for d in incomplete[incomplete != 2].index)
        raise ValueError('Pranzo o cena mancante per: ' + dates)
    for col in ['Primi', 'Secondi', 'Contorni']:
        if df[col].astype(str).str.strip().eq('').any():
            raise ValueError(f'Una o più celle della colonna {col} sono vuote')
    
    unique_terms = set()
    for col in ['Primi', 'Secondi', 'Contorni', 'Frutta e Dessert']:
        for val in df[col]:
            if str(val).strip():
                lines = str(val).split('\n')
                for line in lines:
                    cleaned = line.strip().lstrip('•').strip()
                    if cleaned:
                        unique_terms.add(cleaned)
                        
    dizionario = {}
    if os.path.exists(dizionario_file):
        try:
            with open(dizionario_file, 'r', encoding='utf-8') as f:
                dizionario = json.load(f)
        except Exception:
            pass
            
    nuovi_termini = [t for t in unique_terms if t not in dizionario]
    
    if nuovi_termini and traduci:
        print(f"Trovati {len(nuovi_termini)} piatti da tradurre...")
        for i, term in enumerate(nuovi_termini):
            url = "https://translate.googleapis.com/translate_a/single?client=gtx&sl=it&tl=en&dt=t&q=" + urllib.parse.quote(term)
            try:
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                response = urllib.request.urlopen(req, timeout=15)
                data = json.loads(response.read().decode('utf-8'))
                tradotto = data[0][0][0]
                if term.isupper():
                    tradotto = tradotto.upper()
                dizionario[term] = tradotto
            except Exception as e:
                dizionario[term] = term 
            time.sleep(0.3) 
                
        with open(dizionario_file, 'w', encoding='utf-8') as f:
            json.dump(dizionario, f, indent=4, ensure_ascii=False)

    # Altre lingue (francese, spagnolo, tedesco, cinese): dizionario_lingue.json, chiave = nome
    # italiano normalizzato (maiuscolo, senza allergeni e asterischi). Con --traduci i piatti nuovi
    # vengono tradotti online; senza, un piatto mancante si mostra in inglese.
    file_lingue = base / 'dizionario_lingue.json'
    diz_lingue = {}
    if file_lingue.exists():
        try:
            diz_lingue = json.loads(file_lingue.read_text(encoding='utf-8'))
        except Exception:
            print('dizionario_lingue.json non leggibile: piatti in inglese nelle altre lingue')
    mancanti = sorted(k for k in {chiave_lingue(t) for t in unique_terms}
                      if not all(diz_lingue.get(k, {}).get(l) for l in LINGUE_EXTRA))
    if mancanti and traduci:
        print(f"Traduco {len(mancanti)} piatti in {', '.join(LINGUE_EXTRA)}...")
        for term in mancanti:
            voce = dict(diz_lingue.get(term, {}))
            for lingua in [l for l in LINGUE_EXTRA if not voce.get(l)]:
                url = ("https://translate.googleapis.com/translate_a/single?client=gtx&sl=it&tl="
                       + ('zh-CN' if lingua == 'zh' else lingua) + "&dt=t&q=" + urllib.parse.quote(term.capitalize()))
                try:
                    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                    data = json.loads(urllib.request.urlopen(req, timeout=15).read().decode('utf-8'))
                    voce[lingua] = ''.join(p[0] for p in data[0] if p and p[0])
                except Exception:
                    pass
                time.sleep(0.3)
            if voce:
                diz_lingue[term] = voce
        file_lingue.write_text(json.dumps(diz_lingue, ensure_ascii=False, indent=1, sort_keys=True), encoding='utf-8')
    elif mancanti:
        print(f'{len(mancanti)} piatti senza traduzione in francese/spagnolo/tedesco/greco/arabo/cinese (si vedono in inglese): '
              'lanciare con --traduci per tradurli')
    diz_piatti = {}   # testo italiano come appare nella pagina -> {lingua: traduzione}

    blocks = []
    
    giorni_it = ["Lunedì", "Martedì", "Mercoledì", "Giovedì", "Venerdì", "Sabato", "Domenica"]
    mesi_it = ["", "gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"]
    
    giorni_en = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    mesi_en = ["", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    
    def get_items(text, lang='it'):
        if not text: 
            return []
        lines = str(text).split('\n')
        cleaned = []
        for line in lines:
            line = line.strip().lstrip('•').strip()
            if line:
                val = line if lang == 'it' else dizionario.get(line, line)
                val = re.sub(r'\(\s*[\d\s,;*/–-]+\)', '', val)
                val = re.sub(r'\(\s*\*+\s*\)', '', val).replace('*', '')
                val = html.escape(re.sub(r'\s+', ' ', val).strip())
                if lang == 'it':
                    voce = diz_lingue.get(chiave_lingue(line))
                    if voce:
                        diz_piatti[val] = {l: html.escape(t) for l, t in voce.items() if t}
                if line.isupper():
                    val = f"<strong>{val}</strong>"
                cleaned.append(val)
        return cleaned

    for index, row in df.iterrows():
        pasto_val = str(row.get('Pranzo Cena', '')).strip()
        if not pasto_val:
            continue
            
        data_val = row.get('Data', '')
        d = None
        if isinstance(data_val, pd.Timestamp) or isinstance(data_val, datetime):
            d = data_val
        else:
            try:
                d = pd.to_datetime(data_val)
            except Exception:
                d = None
                
        if pd.notnull(d):
            iso_date = d.strftime("%Y-%m-%d")
            giorno_nome_it = giorni_it[d.weekday()]
            mese_nome_it = mesi_it[d.month]
            formatted_date_it = f"{giorno_nome_it} {d.day} {mese_nome_it} {d.year}"
            giorno_nome_en = giorni_en[d.weekday()]
            mese_nome_en = mesi_en[d.month]
            formatted_date_en = f"{giorno_nome_en} {mese_nome_en} {d.day}, {d.year}"
        else:
            iso_date = str(data_val)
            formatted_date_it = str(data_val)
            formatted_date_en = str(data_val)

        meal_type_it = pasto_val.upper()
        meal_type_en = "LUNCH" if pasto_val.lower() == "pranzo" else "DINNER"
            
        block = {
            'type': pasto_val,
            'date': iso_date,
            'meal_type_it': meal_type_it,
            'meal_type_en': meal_type_en,
            'date_it': formatted_date_it,
            'date_en': formatted_date_en,
            'Primi_it': get_items(row.get('Primi', ''), 'it'),
            'Primi_en': get_items(row.get('Primi', ''), 'en'),
            'Secondi_it': get_items(row.get('Secondi', ''), 'it'),
            'Secondi_en': get_items(row.get('Secondi', ''), 'en'),
            'Contorno_it': get_items(row.get('Contorni', ''), 'it'),
            'Contorno_en': get_items(row.get('Contorni', ''), 'en'),
            'Frutta_it': get_items(row.get('Frutta e Dessert', ''), 'it'),
            'Frutta_en': get_items(row.get('Frutta e Dessert', ''), 'en')
        }
        blocks.append(block)

    def sort_key(b):
        return (b['date'], 0 if b['type'].lower() == 'pranzo' else 1)
    blocks.sort(key=sort_key)

    # === NUOVA CREAZIONE FILE JSON PER SIRI (MULTIFORMATO A PROVA DI ERRORE) ===
    siri_data = {}
    pasti_per_data = {}
    
    for block in blocks:
        d = block['date']
        if d not in pasti_per_data:
            pasti_per_data[d] = []
        pasti_per_data[d].append(block)
        
    for data_iso, pasti in pasti_per_data.items():
        try:
            d_obj = datetime.strptime(data_iso, "%Y-%m-%d")
            
            data_it_str = pasti[0]['date_it']
            testo_siri = f"Ciao! Ecco il menu della IMT di oggi, {data_it_str}. "
            
            for b in pasti:
                is_pranzo = b['type'].lower() == 'pranzo'
                testo_siri += "A pranzo abbiamo: " if is_pranzo else "Mentre a cena c'è: "
                
                def estrai_testo(lista_html):
                    piatti = [html.unescape(item.replace("<strong>", "").replace("</strong>", "")) for item in lista_html if "<strong>" in item]
                    if piatti:
                        return " e ".join(piatti) + ". "
                    return ""
                
                primi = estrai_testo(b['Primi_it'])
                secondi = estrai_testo(b['Secondi_it'])
                contorni = estrai_testo(b['Contorno_it'])
                
                testo_siri += primi + secondi + contorni
                
            testo_siri += "Buon appetito!"
            
            # Genera TUTTE le possibili stringhe di data che l'iPhone potrebbe inviare
            formati_possibili = [
                data_iso,
                d_obj.strftime("%d/%m/%Y"),
                d_obj.strftime("%d/%m/%y"),
                f"{d_obj.day}/{d_obj.month}/{d_obj.year}",
                f"{d_obj.day:02d}/{d_obj.month:02d}/{d_obj.year}",
                f"{d_obj.day} {mesi_it[d_obj.month][:3]} {d_obj.year}",
                f"{d_obj.day} {mesi_it[d_obj.month][:3]}. {d_obj.year}",
                f"{d_obj.day} {mesi_it[d_obj.month]} {d_obj.year}",
                f"{giorni_it[d_obj.weekday()]} {d_obj.day} {mesi_it[d_obj.month]} {d_obj.year}",
                f"{giorni_it[d_obj.weekday()].lower()} {d_obj.day} {mesi_it[d_obj.month]} {d_obj.year}"
            ]
            
            for fmt in set(formati_possibili):
                siri_data[fmt] = testo_siri
                
        except Exception as e:
            pass

    with open(file_siri, 'w', encoding='utf-8') as f:
        json.dump(siri_data, f, indent=4, ensure_ascii=False)
    # === FINE CREAZIONE JSON ===

    html_template = """<!DOCTYPE html>
<html lang="it">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Menu IMT - Autunno 2026</title>
    <link rel="apple-touch-icon" href="IMT-180.png">
    <link rel="icon" href="IMT.jpg" type="image/jpeg">
    <link rel="manifest" href="manifest.webmanifest">
    <meta name="theme-color" content="#007aff">
    <meta name="apple-mobile-web-app-capable" content="yes">
    <meta name="mobile-web-app-capable" content="yes">
    <meta name="apple-mobile-web-app-title" content="IMT Menu">
    <meta name="apple-mobile-web-app-status-bar-style" content="default">
    <meta property="og:title" content="IMT - Menu">
    <meta property="og:description" content="Menu giornaliero Pranzo e Cena">
    <meta property="og:type" content="website">
    <meta property="og:url" content="__PAGINA_URL__">
    <meta property="og:image" content="__CARTELLA_URL__IMT-anteprima.jpg">
    <meta property="og:image:secure_url" content="__CARTELLA_URL__IMT-anteprima.jpg">
    <meta property="og:image:type" content="image/jpeg">
    <meta property="og:image:width" content="800">
    <meta property="og:image:height" content="800">
    <meta name="twitter:card" content="summary">
    <style>
        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background-color: #f2f2f7; margin: 0; padding: 6px; color: #1c1c1e; overflow-x: hidden; }
        .app-container { max-width: 500px; margin: 0 auto; padding-bottom: 2.4rem; }
        .header { display: flex; justify-content: space-between; align-items: center; padding: 8px 10px; position: sticky; top: 6px; z-index: 100; box-shadow: 0 2px 6px rgba(0,0,0,0.15); border-radius: 12px; margin-bottom: 10px; transition: background-color 0.3s ease, color 0.3s ease; }
        .header-pranzo { background-color: #007aff !important; color: white !important; }
        .header-cena { background-color: #d1b246 !important; color: #1c1c1e !important; }
        .header-side { display: flex; gap: 6px; align-items: center; }
        .header button { border: none; font-size: 28px; font-weight: bold; width: 48px; height: 48px; border-radius: 50%; cursor: pointer; display: flex; align-items: center; justify-content: center; flex-shrink: 0; transition: background-color 0.3s ease, color 0.3s ease; }
        .header-pranzo button { background: rgba(255, 255, 255, 0.2); color: white; }
        .header-cena button { background: rgba(0, 0, 0, 0.1); color: #1c1c1e; }
        .header button:disabled { opacity: 0.3; }
        .header-center { display: flex; flex-direction: column; align-items: center; flex-grow: 1; min-width: 0; min-height: 48px; justify-content: center; cursor: pointer; padding: 0 4px; }
        .header-top { font-size: 1.2rem; font-weight: bold; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 2px; }
        .altoparlante { font-size: 0.95em; margin-left: 4px; letter-spacing: 0; }
        .header h1 { margin: 0; font-size: 0.85rem; text-align: center; font-weight: 500; }
        .content-wrapper { position: relative; overflow: hidden; border-radius: 10px; }
        .content { cursor: pointer; position: relative; z-index: 2; background-color: #f2f2f7; width: 100%; box-sizing: border-box; }
        .course-card { background: white; border-radius: 10px; padding: 8px 12px; margin-bottom: 8px; box-shadow: 0 1px 2px rgba(0,0,0,0.05); }
        .course-title { color: #007aff; background-color: #e6f4ff; font-size: 0.95rem; margin-top: 0; margin-bottom: 6px; padding: 6px 8px; border-radius: 6px; text-transform: uppercase; font-weight: 600; letter-spacing: 0.5px; text-align: center; }
        ul { list-style-type: none; padding: 0; margin: 0; }
        li { padding: 2px 0; border-bottom: 1px solid #f2f2f7; position: relative; padding-left: 12px; line-height: 1.15; font-size: 0.9rem; }
        li:last-child { border-bottom: none; }
        li::before { content: "•"; color: #007aff; font-weight: bold; position: absolute; left: 0; font-size: 1.1rem; top: 0px; }
        .hidden { display: none !important; }
        .contatore-riga { display: flex; justify-content: center; align-items: center; gap: 10px; margin: 4px 0 12px; }
        .bandiera { border: none; background: none; padding: 0; cursor: pointer; line-height: 0; opacity: 0.35; transition: opacity 0.2s; flex-shrink: 0; }
        .bandiera.attiva { opacity: 1; }
        .bandiera svg { width: 26px; height: 17px; border-radius: 3px; box-shadow: 0 0 0 1px rgba(0,0,0,0.15); display: block; }
        .contatore { display: inline-block; margin: 0; padding: 5px 16px; background: #e6f4ff; color: #3a3a3c; border: 1px solid #b3d7ff; border-radius: 999px; box-shadow: 0 1px 2px rgba(0,0,0,0.06); text-align: center; font-size: 0.95rem; min-height: 1.2em; cursor: pointer; }
        .contatore:hover { text-decoration: underline; }
        .utenti-legenda { text-align: center; font-size: 0.85rem; color: #52525b; margin-bottom: 8px; }
        .utenti-tab { width: 100%; border-collapse: collapse; font-size: 0.9rem; font-variant-numeric: tabular-nums; }
        .utenti-tab th { text-align: left; padding: 6px 8px; border-bottom: 2px solid #e5e5ea; color: #52525b; font-weight: 600; }
        .utenti-tab td { padding: 6px 8px; border-bottom: 1px solid #f2f2f7; }
        .utenti-tab .online, .utenti-legenda .online { color: #d70015; font-weight: 600; }
        .utenti-tab .offline, .utenti-legenda .offline { color: #007aff; }
        .utenti-tab td:first-child, .utenti-tab th:first-child { white-space: nowrap; width: 1%; }
        .utenti-tab td.nome { word-break: break-word; width: 99%; }
        .utenti-tab tr.mio { cursor: pointer; background: #fff5f5; }
        .utenti-tab .lingua { width: 1%; white-space: nowrap; text-align: right; }
        .utenti-tab td.lingua span { font-size: 0.75rem; font-weight: 700; border: 1px solid currentColor; border-radius: 4px; padding: 0 4px; }
        .utenti-tab td.lingua span.l-it { color: #007aff; }
        .utenti-tab td.lingua span.l-en { color: #1a9e3a; }
        .utenti-tab td.lingua span.l-fr { color: #6d28d9; }
        .utenti-tab td.lingua span.l-es { color: #c2410c; }
        .utenti-tab td.lingua span.l-de { color: #3a3a3c; }
        .utenti-tab td.lingua span.l-zh { color: #d70015; }
        .utenti-tab td.lingua span.l-el { color: #0e7490; }
        .utenti-tab td.lingua span.l-ar { color: #92400e; }
        .bandiera.lingua-btn { opacity: 1; display: flex; align-items: center; gap: 4px; padding: 3px 6px; border-radius: 8px; border: 1px solid #c7c7cc; background: white; line-height: 1; }
        .bandiera.lingua-btn:hover { background: #e6f4ff; }
        .bandiera.lingua-btn span { font-size: 0.72rem; font-weight: 700; color: #3a3a3c; }
        .lingua-scelta { display: grid; grid-template-columns: 1fr auto 1fr; align-items: center; gap: 12px; width: 100%; padding: 11px 14px; margin-bottom: 8px; border: 1px solid #d1d1d6; border-radius: 12px; background: white; font-size: 1rem; cursor: pointer; text-align: left; }
        .lingua-scelta:hover { background: #f2f8ff; }
        html[lang="ar"] .content, html[lang="ar"] .share-panel, html[lang="ar"] .contatore, html[lang="ar"] .coda-stato, html[lang="ar"] .avviso-pref { direction: rtl; }
        html[lang="ar"] .content li { padding-left: 0; padding-right: 12px; }
        html[lang="ar"] .content li::before { left: auto; right: 0; }
        html[lang="ar"] .share-panel .share-close { right: auto; left: 8px; }
        html[lang="ar"] .lingua-scelta, html[lang="ar"] .piatto-ris, html[lang="ar"] .pdf-scelta { text-align: right; }
        .pdf-rtl .pdf-voce, .pdf-rtl .pdf-sett-riga, .pdf-rtl .pdf-sett-fissi > div, .pdf-rtl .pdf-data { direction: rtl; }
        .pdf-rtl .pdf-voce, .pdf-rtl .pdf-sett-riga, .pdf-rtl .pdf-sett-fissi > div { text-align: right; }
        .pdf-rtl .pdf-voce { padding-left: 0; padding-right: 15px; }
        .pdf-rtl .pdf-voce::before { left: auto; right: 2px; }
        .lingua-scelta.attiva { border-color: #007aff; background: #e6f4ff; font-weight: 700; }
        .lingua-scelta, html[lang="ar"] .lingua-scelta { direction: ltr; text-align: left; }
        .lingua-scelta .lingua-nome { display: flex; align-items: center; gap: 12px; min-width: 0; }
        .lingua-scelta .lingua-sigla { font-size: 0.85rem; font-weight: 700; letter-spacing: 0.06em; color: #52525b; text-align: center; min-width: 2.2em; }
        .lingua-scelta .lingua-it { font-size: 0.9rem; color: #52525b; text-align: right; }
        .lingua-scelta svg { width: 33px; height: 22px; border-radius: 3px; box-shadow: 0 0 0 1px rgba(0,0,0,0.15); flex-shrink: 0; }
        .nome-modifica { display: flex; gap: 4px; align-items: center; }
        .nome-input { flex: 1 1 auto; width: 0; min-width: 0; font-size: 0.9rem; padding: 4px 6px; border: 1px solid #c7c7cc; border-radius: 6px; box-sizing: border-box; }
        .nome-ok { flex-shrink: 0; padding: 4px 8px; border: none; border-radius: 6px; background: #007aff; color: white; font-weight: 600; cursor: pointer; }
        .footer-row { position: relative; }
        .footer-row .source-note { min-width: 0; }
        .footer-row .source-note summary { width: fit-content; cursor: pointer; }
        .share-btn { flex-shrink: 0; border: none; background: none; color: #007aff; width: 40px; height: 40px; margin-top: 1px; border-radius: 50%; cursor: pointer; display: flex; align-items: center; justify-content: center; }
        .share-btn:hover, .share-btn:active { background: #e6f4ff; }
        .footer-btns { position: absolute; top: 0; right: 0; display: flex; align-items: center; gap: 6px; }
        .pdf-btn, .manuale-btn { flex-shrink: 0; height: 30px; box-sizing: border-box; display: inline-flex; align-items: center; justify-content: center; padding: 0 12px; background: #e6f4ff; color: #007aff; border: 1px solid #b3d7ff; border-radius: 999px; font-size: 0.85rem; font-weight: 700; letter-spacing: 0.04em; line-height: 1; cursor: pointer; white-space: nowrap; }
        .pdf-btn:hover, .pdf-btn:active, .manuale-btn:hover { background: #cce6ff; }
        .manuale-btn { font-size: 17px; letter-spacing: 0; padding: 0 10px; }
        .manuale-btn.attivo { background: #007aff; border-color: #007aff; box-shadow: 0 0 0 3px #b3d7ff; }
        .share-overlay.pdf-overlay { display: block; padding: 0; background: #8e8e93; overflow: auto; -webkit-overflow-scrolling: touch; }
        .share-overlay.pdf-overlay.hidden { display: none !important; }
        .pdf-barra { position: sticky; top: 0; z-index: 2; display: flex; justify-content: center; gap: 10px; padding: 10px; background: #3a3a3c; }
        .pdf-barra button { border: none; border-radius: 999px; padding: 9px 20px; font-size: 0.95rem; font-weight: 600; cursor: pointer; }
        .pdf-stampa { background: #007aff; color: white; }
        .pdf-esci { background: #ffffff; color: #1c1c1e; }
        .pdf-area { padding: 16px 0 24px; }
        .pdf-cornice { margin: 0 auto; overflow: hidden; box-shadow: 0 4px 18px rgba(0,0,0,0.35); background: white; }
        .pdf-foglio { width: 794px; height: 1123px; box-sizing: border-box; padding: 64px 72px 56px; background: white; color: #1c1c1e; transform-origin: top left; display: flex; flex-direction: column; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; }
        .pdf-testa { border-radius: 14px; padding: 22px 28px; text-align: center; background: #007aff; color: white; border: 1px solid rgba(0,0,0,0.55); }
        .pdf-testa.cena { background: #d1b246; color: #1c1c1e; }
        .pdf-testa .pdf-tipo { font-size: 38px; font-weight: 800; letter-spacing: 0.03em; }
        .pdf-testa .pdf-data { font-size: 19px; font-weight: 600; margin-top: 6px; }
        .pdf-testa .pdf-sep { opacity: 0.6; padding: 0 0.35em; font-weight: 400; }
        .pdf-testa .pdf-en { font-weight: 500; opacity: 0.9; }
        .pdf-corpo { flex: 1; display: flex; flex-direction: column; gap: 16px; margin-top: 22px; }
        .pdf-portata { width: 100%; border-collapse: collapse; table-layout: fixed; font-size: 16px; line-height: 1.35; }
        .pdf-portata th { padding: 6px 10px; font-size: 16px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: #0056b3; background: #e6f4ff; text-align: left; }
        .pdf-portata th { border: 1px solid rgba(0,0,0,0.55); }
        .pdf-portata td { padding: 3px 10px 3px 24px; border-bottom: 1px solid #e5e5ea; vertical-align: top; position: relative; }
        .pdf-portata td:not(:empty)::before { content: ''; position: absolute; left: 10px; top: 0.85em; width: 6px; height: 6px; border-radius: 50%; background: #007aff; }
        .pdf-portata td + td { border-left: 1px solid #d1d1d6; }
        .pdf-portata td strong { font-weight: 800; }
        .pdf-piede { border-top: 1px solid #d1d1d6; padding-top: 10px; font-size: 13px; color: #52525b; display: flex; justify-content: space-between; gap: 16px; }
        .pdf-qr { display: flex; justify-content: center; margin-bottom: 10px; }
        .pdf-qr svg { width: 4cm; height: 4cm; display: block; }
        .pdf-scelta { display: flex; align-items: center; gap: 12px; width: 100%; padding: 12px 14px; margin-bottom: 8px; border: 1px solid #b3d7ff; border-radius: 12px; background: #e6f4ff; color: #1c1c1e; text-align: left; cursor: pointer; font-size: 0.95rem; }
        .pdf-scelta:hover { background: #cce6ff; }
        .pdf-scelta-icona { flex-shrink: 0; width: 34px; height: 34px; border-radius: 9px; background: #007aff; color: white; display: flex; align-items: center; justify-content: center; }
        .pdf-scelta b { display: block; font-size: 1.02rem; color: #0056b3; }
        .pdf-scelta span.pdf-scelta-desc { display: block; font-size: 0.82rem; color: #52525b; margin-top: 1px; }
        .pdf-foglio.pdf-qrfoglio { padding: 0; display: block; position: relative; overflow: hidden; }
        .pdf-qr-banda { position: absolute; left: 0; width: 100%; height: 14px; background: #007aff; }
        .pdf-qr-titolo { position: absolute; left: 56px; right: 56px; top: 50px; text-align: center; }
        .pdf-qr-titolo b { display: block; font-size: 44px; font-weight: 800; letter-spacing: 0.04em; color: #007aff; }
        .pdf-qr-titolo span { display: block; margin-top: 4px; font-size: 15px; font-weight: 600; letter-spacing: 0.12em; text-transform: uppercase; color: #52525b; }
        .pdf-qr-righe { position: absolute; left: 56px; right: 56px; display: flex; flex-direction: column; align-items: center; gap: 14px; text-align: center; }
        .pdf-qr-lingua { font-size: 13px; font-weight: 600; letter-spacing: 0.14em; text-transform: uppercase; color: #6b6b70; margin-bottom: 4px; }
        .pdf-qr-frase { font-size: 26px; font-weight: 600; line-height: 1.2; }
        .pdf-qr-box { position: absolute; left: 279px; top: 443px; width: 236px; height: 236px; box-sizing: border-box; padding: 22px; background: white; border: 3px solid #007aff; border-radius: 18px; }
        .pdf-qr-box svg { width: 189px; height: 189px; display: block; }
        .pdf-qr-freccia { position: absolute; left: 381px; width: 32px; height: 24px; color: #007aff; }
        .pdf-qr-piede { position: absolute; left: 56px; right: 56px; bottom: 44px; display: flex; justify-content: space-between; border-top: 1px solid #d1d1d6; padding-top: 12px; font-size: 13px; color: #52525b; }
        .pdf-foglio.pdf-settfoglio { padding: 40px 40px 34px; }
        .pdf-foglio.pdf-giornofoglio { padding: 48px 52px 40px; }
        .pdf-giorno-pasti { display: grid; grid-template-columns: 1fr 1fr; margin-top: 18px; }
        .pdf-giorno-pasti div { padding: 8px 12px; text-align: center; font-size: 19px; font-weight: 800; letter-spacing: 0.08em; text-transform: uppercase; border: 1px solid rgba(0,0,0,0.55); }
        .pdf-giorno-pranzo { background: #007aff; color: white; border-radius: 10px 0 0 0; }
        .pdf-giorno-cena { background: #d1b246; color: #1c1c1e; border-left: none !important; border-radius: 0 10px 0 0; }
        .pdf-corpo.pdf-giorno-corpo { gap: 12px; margin-top: 12px; min-height: 0; overflow: hidden; font-size: 17px; }
        .pdf-portata.pdf-giorno-tab { font-size: 1em; }
        .pdf-portata.pdf-giorno-tab th { text-align: center; font-size: 0.95em; }
        .pdf-portata.pdf-giorno-tab td { width: 50%; padding: 6px 10px; vertical-align: top; }
        .pdf-portata.pdf-giorno-tab td::before { content: none; }
        .pdf-voce { position: relative; padding-left: 15px; margin: 2px 0 3px; }
        .pdf-voce::before { content: ''; position: absolute; left: 2px; top: 0.6em; width: 6px; height: 6px; border-radius: 50%; background: #007aff; }
        .pdf-voce strong { font-weight: 800; }
        .pdf-testa.pdf-sett-testa { padding: 14px 20px; }
        .pdf-sett-testa .pdf-tipo { font-size: 28px; }
        .pdf-sett-testa .pdf-data { font-size: 17px; margin-top: 4px; }
        .pdf-sett-corpo { flex: 1; min-height: 0; overflow: hidden; margin-top: 14px; }
        .pdf-sett { width: 100%; height: 100%; border-collapse: collapse; table-layout: fixed; line-height: 1.28; }
        .pdf-sett th { padding: 6px 8px; font-size: 15px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; border: 1px solid rgba(0,0,0,0.55); }
        .pdf-sett th.pdf-sett-vuota { width: 12%; background: #e6f4ff; }
        .pdf-sett th.pdf-sett-pranzo { background: #007aff; color: white; }
        .pdf-sett th.pdf-sett-cena { background: #d1b246; color: #1c1c1e; }
        .pdf-sett td { border: 1px solid #b8b8be; padding: 4px 7px; vertical-align: middle; }
        .pdf-sett td.pdf-sett-giorno { text-align: center; font-weight: 700; background: #f2f8ff; color: #0056b3; line-height: 1.2; }
        .pdf-sett td.pdf-sett-giorno span { display: block; font-weight: 500; font-size: 0.85em; color: #3a3a3c; }
        .pdf-sett-riga { margin: 1px 0 2px; }
        .pdf-sett-port { font-size: 0.68em; font-weight: 700; letter-spacing: 0.05em; text-transform: uppercase; color: #0056b3; margin-right: 3px; }
        .pdf-sett-fissi { display: flex; gap: 16px; align-items: center; margin: 12px 0 10px; font-size: 12.5px; line-height: 1.4; color: #3a3a3c; }
        .pdf-sett-fissi b { color: #1c1c1e; }
        .pdf-sett-fissi svg { width: 2.2cm; height: 2.2cm; flex-shrink: 0; display: block; }
        @media print {
            @page { size: A4 portrait; margin: 0; }
            html, body { background: white !important; margin: 0 !important; padding: 0 !important; }
            body.stampa-pdf > *:not(#pdf-overlay) { display: none !important; }
            body.stampa-pdf #pdf-overlay { position: static; display: block; background: white; overflow: visible; padding: 0; }
            body.stampa-pdf .pdf-barra { display: none !important; }
            body.stampa-pdf .pdf-area { padding: 0; }
            body.stampa-pdf .pdf-cornice { width: auto !important; height: auto !important; box-shadow: none; margin: 0; overflow: visible; }
            body.stampa-pdf .pdf-foglio { transform: none !important; width: 210mm; height: 296mm; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
        }
        .share-overlay { position: fixed; inset: 0; background: rgba(0,0,0,0.35); z-index: 1000; display: flex; align-items: flex-end; justify-content: center; padding: 10px; box-sizing: border-box; }
        .share-panel { background: white; border-radius: 14px; width: 100%; max-width: 480px; padding: 16px; box-sizing: border-box; position: relative; max-height: 90vh; overflow: auto; font-size: 0.9rem; box-shadow: 0 6px 24px rgba(0,0,0,0.2); }
        .share-panel h3 { margin: 0 0 12px; font-size: 1rem; text-align: center; }
        .share-close { position: absolute; top: 4px; right: 8px; border: none; background: none; font-size: 26px; line-height: 1; padding: 6px; cursor: pointer; color: #6b6b70; }
        .share-action { display: block; width: 100%; padding: 12px; margin-bottom: 8px; border: none; border-radius: 10px; background: #007aff; color: white; font-size: 0.95rem; font-weight: 600; cursor: pointer; }
        .share-action.secondario { background: #e6f4ff; color: #007aff; }
        .share-msg { text-align: center; color: #1a7f37; min-height: 1.2em; margin: 2px 0 6px; }
        .share-msg:empty { min-height: 0; margin: 0; }
        .share-help { line-height: 1.45; background: #f2f2f7; border-radius: 10px; padding: 10px; }
        .share-help:empty { display: none; }
        .share-all { margin-top: 10px; color: #52525b; line-height: 1.45; }
        .share-all summary { cursor: pointer; }
        .share-all p { margin: 8px 0; }
        .strumenti-riga { display: flex; justify-content: center; gap: 8px; margin: -4px 0 10px; flex-wrap: wrap; }
        .strumento { height: 30px; box-sizing: border-box; padding: 0 12px; background: white; color: #007aff; border: 1px solid #b3d7ff; border-radius: 999px; font-size: 0.85rem; font-weight: 600; cursor: pointer; white-space: nowrap; }
        .strumento:hover, .strumento:active { background: #e6f4ff; }
        .coda-riga { margin: -4px 0 10px; text-align: center; }
        .coda-stato { display: inline-block; padding: 5px 14px; background: white; border: 1px solid #d1d1d6; border-radius: 999px; font-size: 0.85rem; color: #3a3a3c; cursor: pointer; }
        .coda-stato:hover { text-decoration: underline; }
        .coda-stato.l0 { background: #e9f8ee; border-color: #8fd19e; color: #14532d; }
        .coda-stato.l1 { background: #fff4e0; border-color: #f5b95a; color: #7a4a00; }
        .coda-stato.l2 { background: #ffe8e8; border-color: #f08a8a; color: #8a1010; }
        .coda-scelta { display: block; width: 100%; padding: 12px; margin-bottom: 8px; border-radius: 10px; font-size: 1rem; font-weight: 600; cursor: pointer; border: 1px solid transparent; }
        .coda-scelta.l0 { background: #e9f8ee; border-color: #8fd19e; color: #14532d; }
        .coda-scelta.l1 { background: #fff4e0; border-color: #f5b95a; color: #7a4a00; }
        .coda-scelta.l2 { background: #ffe8e8; border-color: #f08a8a; color: #8a1010; }
        .coda-scelta:disabled { opacity: 0.5; cursor: default; }
        .coda-annulla { display: block; width: 100%; padding: 10px; margin: 4px 0 8px; border-radius: 10px; font-size: 0.95rem; font-weight: 600; cursor: pointer; background: white; color: #3a3a3c; border: 1px solid #c7c7cc; }
        .coda-annulla:hover { background: #f2f2f7; }
        .coda-annulla:disabled { opacity: 0.5; cursor: default; }
        .coda-attuale { text-align: center; font-size: 1rem; margin: 2px 0 12px; }
        .avviso-pref { margin: -2px 0 10px; padding: 7px 12px; background: #fff8db; border: 1px solid #f0d77a; border-radius: 10px; font-size: 0.88rem; color: #5c4a00; text-align: center; cursor: pointer; }
        .avviso-pref:hover { text-decoration: underline; }
        li.preferito { background: #fff8db; border-radius: 4px; }
        li.preferito::after { content: " ⭐"; font-size: 0.8em; }
        .share-overlay.pannello-overlay { align-items: flex-start; }
        .share-panel.pannello { max-width: 720px; }
        .cerca-input { width: 100%; box-sizing: border-box; font-size: 1rem; padding: 10px 12px; border: 1px solid #c7c7cc; border-radius: 10px; margin-bottom: 10px; }
        .pannello-nota { color: #52525b; font-size: 0.85rem; line-height: 1.45; margin: 4px 0 10px; }
        .piatto-ris { display: flex; gap: 8px; align-items: flex-start; padding: 8px 0; border-bottom: 1px solid #f2f2f7; }
        .piatto-ris:last-child { border-bottom: none; }
        .stella { flex-shrink: 0; border: none; background: none; font-size: 22px; line-height: 1; padding: 2px 4px; cursor: pointer; color: #c7c7cc; }
        .stella.on { color: #f5b301; }
        .piatto-nome { font-weight: 600; }
        .piatto-nome.fisso { font-weight: 400; }
        .piatto-date { margin-top: 3px; font-size: 0.82rem; line-height: 1.6; color: #52525b; }
        .piatto-date a { color: #007aff; text-decoration: none; cursor: pointer; white-space: nowrap; }
        .piatto-date a:hover { text-decoration: underline; }
        .sett-nav { display: flex; align-items: center; justify-content: space-between; gap: 8px; margin-bottom: 8px; }
        .sett-nav button { border: none; background: #e6f4ff; color: #007aff; width: 36px; height: 32px; border-radius: 8px; font-size: 1rem; cursor: pointer; }
        .sett-nav button:disabled { opacity: 0.3; cursor: default; }
        .sett-nav span { font-weight: 600; text-align: center; flex: 1; }
        .sett-giorno { padding: 8px 0 10px; border-bottom: 2px solid #d1d1d6; }
        .sett-giorno:last-child { border-bottom: none; }
        .sett-giorno.oggi { background: #fff5f5; border-radius: 8px; padding-left: 6px; padding-right: 6px; }
        .sett-data { font-weight: 700; font-size: 0.95rem; margin-bottom: 4px; }
        .sett-pasto { padding: 4px 6px 2px; margin-bottom: 4px; border-radius: 8px; cursor: pointer; font-size: 0.85rem; line-height: 1.3; }
        .sett-pasto:hover { background: #f2f8ff; }
        .sett-pasto.attuale { box-shadow: inset 0 0 0 2px #007aff; }
        .sett-tipo { display: inline-block; font-size: 0.72rem; font-weight: 700; letter-spacing: 0.05em; text-transform: uppercase; padding: 1px 8px; border-radius: 999px; margin-bottom: 3px; }
        .sett-tipo.pranzo { background: #007aff; color: white; }
        .sett-tipo.cena { background: #d1b246; color: #1c1c1e; }
        .sett-vuoto { color: #8e8e93; }
        .sett-piatto { position: relative; padding-left: 10px; margin-bottom: 3px; }
        .sett-piatto::before { content: ""; position: absolute; left: 1px; top: 0.5em; width: 4px; height: 4px; border-radius: 50%; background: #007aff; }
        .sett-piatto.pref { background: #fff8db; border-radius: 3px; }
        .share-overlay.qr-overlay { background: #ffffff; padding: 0; align-items: center; justify-content: center; }
        .share-overlay.qr-overlay.hidden { display: none !important; }
        .qr-grande { display: flex; align-items: center; justify-content: center; }
        .qr-grande svg { width: min(82vw, 72vh, 620px); height: min(82vw, 72vh, 620px); display: block; }
        .qr-grande .qr-testo { font-size: 1rem; color: #1c1c1e; word-break: break-all; padding: 20px; text-align: center; }
        .qr-esci { position: absolute; top: calc(12px + env(safe-area-inset-top, 0px)); right: calc(12px + env(safe-area-inset-right, 0px)); border: none; border-radius: 999px; padding: 9px 22px; font-size: 1rem; font-weight: 600; background: #007aff; color: white; cursor: pointer; }
        .source-note { font-size:0.8rem; line-height:1.5; color:#52525b; padding:10px; }
        .source-note a { color:#0056b3; }
        .anim-next { animation: slideOverRight 1s cubic-bezier(0.25, 1, 0.5, 1) forwards; }
        .anim-prev { animation: slideOverLeft 1s cubic-bezier(0.25, 1, 0.5, 1) forwards; }
        .anim-lang { animation: dropDown 1s cubic-bezier(0.25, 1, 0.5, 1) forwards; }
        @keyframes slideOverRight { 0% { transform: translateX(100%); box-shadow: -15px 0 20px rgba(0,0,0,0.1); } 100% { transform: translateX(0); box-shadow: 0 0 0 rgba(0,0,0,0); } }
        @keyframes slideOverLeft { 0% { transform: translateX(-100%); box-shadow: 15px 0 20px rgba(0,0,0,0.1); } 100% { transform: translateX(0); box-shadow: 0 0 0 rgba(0,0,0,0); } }
        @keyframes dropDown { 0% { transform: translateY(-100%); box-shadow: 0 15px 20px rgba(0,0,0,0.1); opacity: 1; } 100% { transform: translateY(0); box-shadow: 0 0 0 rgba(0,0,0,0); opacity: 1; } }
    </style>
</head>
<body>
    <div class="app-container">
        <div class="header" id="main-header">
            <div class="header-side">
                <button id="btn-prev" aria-label="Pasto precedente / Previous meal" onclick="navigate(-1)">&#9664;</button>
            </div>
            <div class="header-center" onclick="titoloClic(event)" role="button" tabindex="0" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();titoloClic(event);}" aria-label="Vai a oggi / Go to today" title="Vai a oggi / Go to today">
                <div class="header-top" id="meal-type">IMT - Menu</div>
                <h1 id="meal-date">Caricamento...</h1>
            </div>
            <div class="header-side">
                <button id="btn-next" aria-label="Pasto successivo / Next meal" onclick="navigate(1)">&#9654;</button>
            </div>
        </div>
        <div class="contatore-riga">
            <button class="bandiera lingua-btn" id="bandiera-lingua" onclick="apriLingue()" aria-label="Lingua / Language" title="Lingua / Language"></button>
            <div class="contatore hidden" id="contatore-utenti" aria-live="polite" role="button" tabindex="0" onclick="apriUtenti()" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();apriUtenti();}" title="Mostra i dispositivi / Show devices"></div>
        </div>
        <div class="strumenti-riga">
            <button class="strumento" id="btn-cerca" onclick="apriCerca()">🔍 Cerca</button>
            <button class="strumento" id="btn-preferiti" onclick="apriPreferiti()">⭐ Preferiti</button>
            <button class="strumento" id="btn-settimana" onclick="apriSettimana()">📅 Settimana</button>
        </div>
        <div class="coda-riga hidden" id="coda-riga"><span class="coda-stato" id="coda-stato" role="button" tabindex="0" onclick="apriCoda()" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();apriCoda();}"></span></div>
        <div class="avviso-pref hidden" id="avviso-pref" role="button" tabindex="0"></div>
        <div class="content-wrapper" id="content-wrapper">
            <div class="content" id="menu-content">
                <div class="course-card" id="card-primi"><h2 class="course-title" id="title-primi">Primi</h2><ul id="list-primi"></ul></div>
                <div class="course-card" id="card-secondi"><h2 class="course-title" id="title-secondi">Secondi</h2><ul id="list-secondi"></ul></div>
                <div class="course-card" id="card-contorno"><h2 class="course-title" id="title-contorno">Contorni</h2><ul id="list-contorno"></ul></div>
                <div class="course-card" id="card-frutta"><h2 class="course-title" id="title-frutta">Frutta / Dessert</h2><ul id="list-frutta"></ul></div>
            </div>
        </div>
        <div class="footer-row">
        <details class="source-note" id="note-mazzarisi"><summary>by Mazzarisi</summary>
            <p>Piatti del giorno in grassetto; alternative fisse in carattere normale. I riferimenti agli allergeni sono disponibili nei PDF originali.</p>
            <p>Daily dishes in bold; fixed alternatives in regular type. Allergen references are available in the original PDFs.</p>
            <p id="note-link"><a href="Autunno/MENU_IMT_PRANZO_AUTUNNO_2026.pdf">PDF pranzo / Lunch</a> · <a href="Autunno/MENU_IMT_CENA_AUTUNNO_2026.pdf">PDF cena / Dinner</a> · <a href="menu-giornaliero-completo-autunno-2026.xlsx">Excel completo</a></p>
            <p>Alternative: pagina 5 dei PDF autunnali. La sezione Frutta / Dessert riporta le alternative indicate. I refusi 2025 nelle date sono ricondotti alla decorrenza 2026.</p>
            __CREDITI_VOCI__
        </details>
        <div class="footer-btns">
        <button class="pdf-btn" id="btn-pdf" onclick="menuPdf()" aria-label="Menu in PDF A4 da leggere o stampare / Menu as A4 PDF to read or print" title="PDF A4">PDF</button>
__BTN_MANUALE__        <button class="pdf-btn" id="btn-qr" onclick="apriQr(event)" aria-label="Mostra il QR code della pagina / Show the page QR code" title="QR code">QRCode</button>
        <button class="share-btn" id="btn-condividi" onclick="apriCondivisione()" aria-label="Condividi o salva sulla Home / Share or save to Home screen" title="Condividi / Salva sulla Home">
            <svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/><path d="M7 8l5-5 5 5"/><path d="M5 12v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-7"/></svg>
        </button>
        </div>
        </div>
    </div>

    <div class="share-overlay pdf-overlay hidden" id="pdf-overlay" role="dialog" aria-modal="true" aria-label="Menu PDF A4">
        <div class="pdf-barra">
            <button class="pdf-stampa" id="pdf-stampa" onclick="stampaPdf()">Stampa / Salva PDF</button>
            <button class="pdf-esci" id="pdf-esci" onclick="chiudiPdf()">Esci</button>
        </div>
        <template id="pdf-qr">__QR_SVG__</template>
        <div class="pdf-area"><div class="pdf-cornice" id="pdf-cornice"><div class="pdf-foglio" id="pdf-foglio"></div></div></div>
    </div>

    <div class="share-overlay qr-overlay hidden" id="qr-overlay" role="dialog" aria-modal="true" aria-label="QR code">
        <button class="qr-esci" id="qr-esci" onclick="chiudiQr()">Esci</button>
        <div class="qr-grande" id="qr-grande"></div>
    </div>

    <div class="share-overlay hidden" id="share-overlay" onclick="if (event.target === this) chiudiCondivisione()">
        <div class="share-panel" role="dialog" aria-modal="true" aria-labelledby="share-title">
            <button class="share-close" onclick="chiudiCondivisione()" aria-label="Chiudi / Close">&times;</button>
            <h3 id="share-title"></h3>
            <button class="share-action" id="share-link" onclick="condividiLink()"></button>
            <button class="share-action secondario" id="share-copy" onclick="copiaLink()"></button>
            <button class="share-action secondario" id="share-install" onclick="aggiungiHome()"></button>
            <div class="share-msg" id="share-msg" aria-live="polite"></div>
            <div class="share-help" id="share-help"></div>
            <details class="share-all"><summary id="share-all-title"></summary><div id="share-all"></div></details>
        </div>
    </div>

    <div class="share-overlay pannello-overlay hidden" id="pannello-overlay" onclick="if (event.target === this) chiudiPannello()">
        <div class="share-panel pannello" role="dialog" aria-modal="true" aria-labelledby="pannello-titolo">
            <button class="share-close" onclick="chiudiPannello()" aria-label="Chiudi / Close">&times;</button>
            <h3 id="pannello-titolo"></h3>
            <div id="pannello-corpo"></div>
        </div>
    </div>

    <div class="share-overlay hidden" id="utenti-overlay" onclick="if (event.target === this) chiudiUtenti()">
        <div class="share-panel" role="dialog" aria-modal="true" aria-labelledby="utenti-title">
            <button class="share-close" onclick="chiudiUtenti()" aria-label="Chiudi / Close">&times;</button>
            <h3 id="utenti-title"></h3>
            <div class="utenti-legenda" id="utenti-legenda"></div>
            <table class="utenti-tab" id="utenti-tabella"></table>
        </div>
    </div>

    <script>
        const menuData = __JSON_DATA__;
        let currentIndex = 0;
        let currentLang = 'it';

        // ---- Lingue: italiano, inglese, francese, spagnolo, tedesco, cinese ----
        const VOCI_ATTIVE = __VOCI_ATTIVE__;   // lettura vocale del menu (false = disattivata, nessun MP3)
        const LINGUE = ['it', 'en', 'fr', 'es', 'de', 'el', 'ar', 'zh'];
        const LOCALI = { it: 'it-IT', en: 'en-GB', fr: 'fr-FR', es: 'es-ES', de: 'de-DE', el: 'el-GR', ar: 'ar-u-nu-latn', zh: 'zh-CN' };
        const NOMI_LINGUE = { it: 'Italiano', en: 'English', fr: 'Français', es: 'Español', de: 'Deutsch', el: 'Ελληνικά', ar: 'العربية', zh: '中文' };
        const BANDIERE = {
            it: '<svg viewBox="0 0 3 2" aria-hidden="true"><rect width="1" height="2" fill="#009246"/><rect x="1" width="1" height="2" fill="#ffffff"/><rect x="2" width="1" height="2" fill="#ce2b37"/></svg>',
            en: '<svg viewBox="0 0 60 30" aria-hidden="true"><path d="M0,0 v30 h60 v-30 z" fill="#012169"/><path d="M0,0 L60,30 M60,0 L0,30" stroke="#ffffff" stroke-width="6"/><path d="M0,0 L60,30 M60,0 L0,30" stroke="#C8102E" stroke-width="2"/><path d="M30,0 v30 M0,15 h60" stroke="#ffffff" stroke-width="10"/><path d="M30,0 v30 M0,15 h60" stroke="#C8102E" stroke-width="6"/></svg>',
            fr: '<svg viewBox="0 0 3 2" aria-hidden="true"><rect width="1" height="2" fill="#002395"/><rect x="1" width="1" height="2" fill="#ffffff"/><rect x="2" width="1" height="2" fill="#ed2939"/></svg>',
            es: '<svg viewBox="0 0 3 2" aria-hidden="true"><rect width="3" height="2" fill="#c60b1e"/><rect y="0.5" width="3" height="1" fill="#ffc400"/></svg>',
            de: '<svg viewBox="0 0 5 3" aria-hidden="true"><rect width="5" height="1" fill="#000000"/><rect y="1" width="5" height="1" fill="#dd0000"/><rect y="2" width="5" height="1" fill="#ffce00"/></svg>',
            el: '<svg viewBox="0 0 27 18" aria-hidden="true"><rect width="27" height="18" fill="#0d5eaf"/><g fill="#ffffff"><rect y="2" width="27" height="2"/><rect y="6" width="27" height="2"/><rect y="10" width="27" height="2"/><rect y="14" width="27" height="2"/></g><rect width="10" height="10" fill="#0d5eaf"/><rect x="4" width="2" height="10" fill="#ffffff"/><rect y="4" width="10" height="2" fill="#ffffff"/></svg>',
            ar: '<svg viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#007a3d"/><text x="15" y="15" text-anchor="middle" font-size="13" font-weight="700" fill="#ffffff" font-family="Arial, sans-serif">ع</text></svg>',
            zh: '<svg viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#de2910"/><path d="M5,2.5 l0.95,2.9 h3.05 l-2.45,1.8 l0.95,2.9 l-2.5,-1.8 l-2.5,1.8 l0.95,-2.9 l-2.45,-1.8 h3.05 z" fill="#ffde00"/><g fill="#ffde00"><circle cx="10" cy="2" r="0.7"/><circle cx="12" cy="4" r="0.7"/><circle cx="12" cy="7" r="0.7"/><circle cx="10" cy="9" r="0.7"/></g></svg>'
        };
        function txl(l, ...v) { const i = LINGUE.indexOf(l); return (i >= 0 && v[i] != null) ? v[i] : v[1]; }
        function tx(...v) { return txl(currentLang, ...v); }
        function loc(l) { return LOCALI[l || currentLang] || 'en-GB'; }
        // Traduzioni dei piatti per francese, spagnolo, tedesco e cinese (dal file dizionario_lingue.json);
        // un piatto senza traduzione si mostra in inglese
        const DIZ_PIATTI = __DIZ_PIATTI__;
        function piatti(meal, p, l) {
            l = l || currentLang;
            const base = meal[p + '_it'] || [];
            if (l === 'it' || l === 'en') return meal[p + '_' + l] || base;
            const en = meal[p + '_en'] || [];
            return base.map((h, k) => {
                const grassetto = /<strong>/i.test(h);
                const voce = DIZ_PIATTI[h.replace(/<\\/?strong>/gi, '')];
                const t = voce && voce[l];
                if (!t) return en[k] || h;
                return grassetto ? '<strong>' + t.toLocaleUpperCase(loc(l)) + '</strong>' : t;
            });
        }
        function tipoPasto(meal, l) {
            const pr = meal.type.toLowerCase() === 'pranzo';
            return txl(l || currentLang, pr ? 'PRANZO' : 'CENA', pr ? 'LUNCH' : 'DINNER', pr ? 'DÉJEUNER' : 'DÎNER',
                       pr ? 'ALMUERZO' : 'CENA', pr ? 'MITTAGESSEN' : 'ABENDESSEN',pr ? 'ΜΕΣΗΜΕΡΙΑΝΟ' : 'ΔΕΙΠΝΟ', pr ? 'الغداء' : 'العشاء',  pr ? '午餐' : '晚餐');
        }
        function dataPasto(meal, l) {
            l = l || currentLang;
            if (l === 'it') return meal.date_it;
            if (l === 'en') return meal.date_en;
            const s = new Date(meal.date + 'T12:00:00').toLocaleDateString(loc(l), { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
            return s.charAt(0).toUpperCase() + s.slice(1);
        }
        // Scelta della lingua: la bandiera apre la finestra con le sei lingue
        const NOMI_ITALIANO = { it: 'Italiano', en: 'Inglese', fr: 'Francese', es: 'Spagnolo', de: 'Tedesco', el: 'Greco', ar: 'Arabo', zh: 'Cinese' };
        function apriLingue() {
            const corpo = apriPannello(tx('Scegli la lingua', 'Choose the language', 'Choisissez la langue', 'Elige el idioma', 'Sprache wählen',"Επιλογή γλώσσας", "اختر اللغة",  '选择语言'));
            LINGUE.forEach(l => {
                const b = document.createElement('button');
                b.className = 'lingua-scelta' + (l === currentLang ? ' attiva' : '');
                b.setAttribute('lang', l);
                // colonne: bandiera e nome nella lingua stessa | sigla | nome in italiano (a destra)
                b.innerHTML = '<span class="lingua-nome">' + BANDIERE[l] + '<span lang="' + l + '"></span></span>'
                    + '<span class="lingua-sigla" lang="en">' + l.toUpperCase() + '</span><span class="lingua-it" lang="it"></span>';
                b.querySelector('.lingua-nome span').textContent = NOMI_LINGUE[l];
                b.querySelector('.lingua-it').textContent = NOMI_ITALIANO[l];
                b.onclick = () => cambiaLingua(l);
                corpo.appendChild(b);
            });
        }
        function cambiaLingua(l) {
            chiudiPannello();
            if (isAnimating || !LINGUE.includes(l) || l === currentLang) return;
            currentLang = l;
            sessionStorage.setItem('savedLang', currentLang);
            salvaLingua(currentLang);
            if (menuData[currentIndex]) {
                sessionStorage.setItem('savedDate', menuData[currentIndex].date);
                sessionStorage.setItem('savedType', menuData[currentIndex].type);
            }
            sessionStorage.setItem('justToggled', 'true');
            window.location.href = window.location.pathname + '?v=' + new Date().getTime();
        }
        let isAnimating = false; 

        let speakTimeout;
        let isSpeakingTimeout = false;

        let availableVoices = [];
        function loadVoices() { availableVoices = window.speechSynthesis.getVoices(); }
        if ('speechSynthesis' in window) { loadVoices(); if (window.speechSynthesis.onvoiceschanged !== undefined) window.speechSynthesis.onvoiceschanged = loadVoices; }

        function getBestVoice(langCode) {
            if (availableVoices.length === 0) loadVoices();
            const langPrefix = langCode.split('-')[0].toLowerCase();
            const filteredVoices = availableVoices.filter(v => v.lang.toLowerCase().startsWith(langPrefix));
            if (filteredVoices.length === 0) return null;
            const premiumKeywords = ['siri', 'enhanced', 'premium', 'natural', 'network', 'online', 'alice', 'luca'];
            for (let keyword of premiumKeywords) {
                const best = filteredVoices.find(v => v.name.toLowerCase().includes(keyword));
                if (best) return best;
            }
            return filteredVoices.find(v => v.default) || filteredVoices[0];
        }

        // Lettura con i file MP3 registrati (voci Serena / Cori); se mancano, voce del dispositivo
        let audioLettura = null;
        function fermaAudio() {
            if (audioLettura) { audioLettura.pause(); audioLettura = null; return true; }
            return false;
        }

        // Manuale letto ad alta voce: un tocco avvia (o riprende), un altro mette in pausa
        const FILE_MANUALE = { it: '__MANUALE_IT__', en: '__MANUALE_EN__' };
        let audioManuale = null, linguaManuale = null;
        function pausaManuale() {
            if (audioManuale && !audioManuale.paused) audioManuale.pause();
            const btnManuale = document.getElementById('btn-manuale');
            if (btnManuale) btnManuale.classList.remove('attivo');
        }
        function manualeVoce(event) {
            event.stopPropagation();
            const btn = document.getElementById('btn-manuale');
            if (audioManuale && !audioManuale.paused) { pausaManuale(); return; }
            if (!audioManuale || linguaManuale !== currentLang) {
                if (audioManuale) audioManuale.pause();
                audioManuale = new Audio(FILE_MANUALE[currentLang]);
                linguaManuale = currentLang;
                const a = audioManuale;
                a.onended = () => { if (audioManuale === a) { audioManuale = null; btn.classList.remove('attivo'); } };
            }
            fermaAudio();
            if (window.speechSynthesis && (window.speechSynthesis.speaking || isSpeakingTimeout)) {
                window.speechSynthesis.cancel(); clearTimeout(speakTimeout); isSpeakingTimeout = false;
            }
            btn.classList.add('attivo');
            audioManuale.play().catch(() => { btn.classList.remove('attivo'); audioManuale = null; });
        }

        function speakMenu(event) {
            event.stopPropagation();
            if (!VOCI_ATTIVE) return;
            pausaManuale();
            if (fermaAudio()) return;
            const pasto = menuData[currentIndex];
            const file = pasto && pasto.audio && pasto.audio[currentLang];
            if (file && !(window.speechSynthesis && (window.speechSynthesis.speaking || isSpeakingTimeout))) {
                const a = new Audio(file);
                audioLettura = a;
                a.onended = () => { if (audioLettura === a) audioLettura = null; };
                a.play().catch(() => { if (audioLettura === a) { audioLettura = null; leggiConVoceDispositivo(); } });
                return;
            }
            leggiConVoceDispositivo();
        }

        function leggiConVoceDispositivo() {
            if (!('speechSynthesis' in window)) return;
            if (window.speechSynthesis.speaking || isSpeakingTimeout) {
                window.speechSynthesis.cancel(); clearTimeout(speakTimeout); isSpeakingTimeout = false; return;
            }

            const meal = menuData[currentIndex];
            const isIt = currentLang === 'it';

            let chunksToRead = [];

            const dateStr = isIt ? meal.date_it : meal.date_en;
            let mealNameIt = meal.type.toLowerCase() === 'pranzo' ? 'il pranzo' : 'la cena';
            let mealNameEn = meal.type.toLowerCase() === 'pranzo' ? 'lunch' : 'dinner';
            
            let introText = isIt ? `Ciao, ecco ${mealNameIt} della IMT per ${dateStr}.` : `Hello, here is the IMT ${mealNameEn} for ${dateStr}.`;
            chunksToRead.push({ text: introText, delay: 500 });
            
            function extractCardBoldTexts(cardId, translatedTitle) {
                const card = document.getElementById(cardId);
                if (card.classList.contains('hidden')) return;
                const boldElements = card.querySelectorAll('strong');
                if (boldElements.length === 0) return;
                chunksToRead.push({ text: translatedTitle + ".", delay: 500 });
                const piatti = [...boldElements];
                // alternative lette di seguito, senza pause: "minestrone oppure spaghetti."
                const frase = piatti.map(el => el.innerText.trim().toLowerCase()).join(isIt ? " oppure " : " or ");
                if (frase) chunksToRead.push({ text: frase + ".", delay: 500 });
            }
            
            extractCardBoldTexts('card-primi', tx("Primi", "First Courses", "Premiers plats", "Primeros platos", "Erste Gänge","Πρώτα πιάτα", "الأطباق الأولى",  "第一道菜"));
            extractCardBoldTexts('card-secondi', tx("Secondi", "Main Courses", "Plats principaux", "Segundos platos", "Hauptgerichte","Κυρίως πιάτα", "الأطباق الرئيسية",  "主菜"));
            extractCardBoldTexts('card-contorno', tx("Contorni", "Side Dishes", "Accompagnements", "Guarniciones", "Beilagen","Συνοδευτικά", "أطباق جانبية",  "配菜"));
            extractCardBoldTexts('card-frutta', tx("Frutta e Dessert", "Fruit and Dessert", "Fruits et desserts", "Fruta y postres", "Obst und Desserts","Φρούτα και επιδόρπια", "فواكه وحلويات",  "水果和甜点"));
            
            if (chunksToRead.length === 1) chunksToRead.push({ text: isIt ? "Nessun piatto in grassetto." : "No bold items.", delay: 500 });

            let closingTextIt = meal.type.toLowerCase() === 'pranzo' ? "Buon pranzo!" : "Buona cena!";
            let closingTextEn = meal.type.toLowerCase() === 'pranzo' ? "Enjoy your lunch!" : "Enjoy your dinner!";
            chunksToRead.push({ text: isIt ? closingTextIt : closingTextEn, delay: 0 });

            const langCode = isIt ? 'it-IT' : 'en-US';
            const bestVoice = getBestVoice(langCode);

            let chunkIndex = 0;
            function playNextChunk() {
                if (chunkIndex >= chunksToRead.length) { isSpeakingTimeout = false; return; }
                let currentChunk = chunksToRead[chunkIndex];
                const utterance = new SpeechSynthesisUtterance(currentChunk.text);
                if (bestVoice) utterance.voice = bestVoice; else utterance.lang = langCode;
                utterance.rate = 0.9; 
                utterance.onend = function() {
                    chunkIndex++;
                    if (chunkIndex < chunksToRead.length) {
                        isSpeakingTimeout = true;
                        speakTimeout = setTimeout(playNextChunk, currentChunk.delay); 
                    } else isSpeakingTimeout = false;
                };
                utterance.onerror = function() { isSpeakingTimeout = false; };
                window.speechSynthesis.speak(utterance);
            }
            playNextChunk();
        }

        function renderMeal(index, animType) {
            if (!menuData || menuData.length === 0) return;
            const contentWrapper = document.getElementById('content-wrapper');
            const contentDiv = document.getElementById('menu-content');
            
            if (!animType && isAnimating) {
                isAnimating = false;
                const existingClone = document.getElementById('anim-clone');
                if (existingClone) existingClone.remove();
            }
            if (isAnimating && animType) return;
            
            if (window.speechSynthesis && window.speechSynthesis.speaking) window.speechSynthesis.cancel();
            fermaAudio();
            if (typeof speakTimeout !== 'undefined') { clearTimeout(speakTimeout); isSpeakingTimeout = false; }
            
            if (animType) {
                isAnimating = true;
                const clone = contentDiv.cloneNode(true);
                clone.id = 'anim-clone';
                clone.querySelectorAll('[id]').forEach(element => element.removeAttribute('id'));
                clone.style.position = 'absolute'; clone.style.top = '0'; clone.style.left = '0'; clone.style.width = '100%';
                clone.style.zIndex = '1'; clone.style.animation = 'none'; clone.style.transform = 'none'; clone.style.pointerEvents = 'none'; 
                contentWrapper.appendChild(clone);
                setTimeout(() => { if (clone.parentNode) clone.parentNode.removeChild(clone); isAnimating = false; }, 1000); 
            }

            currentIndex = index;
            const meal = menuData[currentIndex];
            const isIt = currentLang === 'it';

            document.getElementById('meal-type').innerHTML = `IMT - ${tipoPasto(meal)}` + (VOCI_ATTIVE ? ' <span class="altoparlante" aria-hidden="true">🔊</span>' : '');
            document.getElementById('meal-date').innerText = dataPasto(meal);
            document.getElementById('title-primi').innerText = tx("Primi", "First Courses", "Premiers plats", "Primeros platos", "Erste Gänge","Πρώτα πιάτα", "الأطباق الأولى",  "第一道菜");
            document.getElementById('title-secondi').innerText = tx("Secondi", "Main Courses", "Plats principaux", "Segundos platos", "Hauptgerichte","Κυρίως πιάτα", "الأطباق الرئيسية",  "主菜");
            document.getElementById('title-contorno').innerText = tx("Contorni", "Side Dishes", "Accompagnements", "Guarniciones", "Beilagen","Συνοδευτικά", "أطباق جانبية",  "配菜");
            document.getElementById('title-frutta').innerText = tx("Frutta / Dessert", "Fruit & Dessert", "Fruits / Desserts", "Fruta / Postres", "Obst / Desserts","Φρούτα & Επιδόρπια", "فواكه وحلويات",  "水果 / 甜点");
            
            const header = document.getElementById('main-header');
            if (meal.type.toLowerCase() === 'pranzo') header.className = 'header header-pranzo';
            else header.className = 'header header-cena';

            const updateList = (id, items_it, p) => {
                const card = document.getElementById('card-' + id);
                const ul = document.getElementById('list-' + id);
                const items = piatti(meal, p);
                if (items && items.length > 0) {
                    const pref = leggiPreferiti();
                    ul.innerHTML = items.map((i, k) => `<li${pref.includes(chiavePiatto((items_it || [])[k] || i)) ? ' class="preferito"' : ''}>${i}</li>`).join('');
                    card.classList.remove('hidden');
                } else card.classList.add('hidden');
            };

            updateList('primi', meal.Primi_it, 'Primi');
            updateList('secondi', meal.Secondi_it, 'Secondi');
            updateList('contorno', meal.Contorno_it, 'Contorno');
            updateList('frutta', meal.Frutta_it, 'Frutta');

            document.getElementById('btn-prev').disabled = (currentIndex === 0);
            document.getElementById('btn-next').disabled = (currentIndex === menuData.length - 1);

            contentDiv.classList.remove('anim-next', 'anim-prev', 'anim-lang');
            void contentDiv.offsetWidth; 
            if (animType) contentDiv.classList.add('anim-' + animType);
            aggiornaStrumenti();
        }

        function navigate(direction) {
            const newIndex = currentIndex + direction;
            if (newIndex >= 0 && newIndex < menuData.length) {
                let animType = isAnimating ? null : (direction > 0 ? 'next' : 'prev');
                renderMeal(newIndex, animType);
            }
        }

        
        function goToToday() {
            if (isAnimating) return;
            const index = getInitialMealIndex();
            if (index === currentIndex) return;
            renderMeal(index, index > currentIndex ? 'next' : 'prev');
            window.scrollTo({ top: 0, behavior: 'smooth' });
        }

        // Tocco sul titolo (IMT - PRANZO / CENA): torna al pasto di oggi (pranzo fino alle 15,
        // poi cena). Con la lettura vocale attiva, il tocco sull'altoparlante legge il menu.
        function titoloClic(event) {
            event.stopPropagation();
            if (VOCI_ATTIVE && event.target && event.target.closest && event.target.closest('.altoparlante')) { speakMenu(event); return; }
            goToToday();
        }
        function aggiornaTitoloOggi() {
            const hc = document.querySelector('.header-center');
            const testo = tx('Vai a oggi', 'Go to today', "Aller à aujourd'hui", 'Ir a hoy', 'Zu heute', 'Μετάβαση στο σήμερα', 'الانتقال إلى اليوم', '回到今天');
            hc.title = testo; hc.setAttribute('aria-label', testo);
        }

        window.addEventListener('keydown', function(e) {
            if (['INPUT', 'SELECT', 'TEXTAREA'].includes(e.target.tagName)) return;
            if (document.querySelector('.share-overlay:not(.hidden)')) { if (e.key === 'Escape') { chiudiCondivisione(); chiudiUtenti(); chiudiPdf(); chiudiQr(); chiudiPannello(); } return; }
            if (e.key === 'ArrowLeft') document.getElementById('btn-prev').click();
            else if (e.key === 'ArrowRight') document.getElementById('btn-next').click();
        });

        let touchstartX = 0; let touchstartY = 0; let touchendX = 0; let touchendY = 0; let startScrollY = 0;
        const thresholdX = 50; const thresholdY = 60; 

        document.addEventListener('touchstart', e => {
            touchstartX = e.changedTouches[0].screenX; touchstartY = e.changedTouches[0].screenY; startScrollY = window.scrollY; 
        }, { passive: true });

        document.addEventListener('touchend', e => {
            if (isAnimating) return;
            if (document.querySelector('.share-overlay:not(.hidden)')) return;
            touchendX = e.changedTouches[0].screenX; touchendY = e.changedTouches[0].screenY;
            const diffX = touchendX - touchstartX; const diffY = Math.abs(touchendY - touchstartY); const rawDiffY = touchendY - touchstartY; 
            if (diffY < thresholdY) {
                if (diffX <= -thresholdX && !document.getElementById('btn-next').disabled) document.getElementById('btn-next').click();
                else if (diffX >= thresholdX && !document.getElementById('btn-prev').disabled) document.getElementById('btn-prev').click();
            } else if (rawDiffY > 100 && Math.abs(diffX) < thresholdX && startScrollY <= 0) {
                sessionStorage.setItem('savedLang', currentLang);
                if (menuData[currentIndex]) {
                    sessionStorage.setItem('savedDate', menuData[currentIndex].date);
                    sessionStorage.setItem('savedType', menuData[currentIndex].type);
                }
                window.location.href = window.location.pathname + '?v=' + new Date().getTime();
            }
        }, { passive: true });

        function getInitialMealIndex() {
            if (!menuData || menuData.length === 0) return 0;
            const now = new Date();
            const currentDateString = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-${String(now.getDate()).padStart(2, '0')}`;
            let targetType = (now.getHours() > 15 || (now.getHours() === 15 && now.getMinutes() > 0)) ? "Cena" : "Pranzo";
            let foundIndex = menuData.findIndex(m => m.date === currentDateString && m.type.toLowerCase() === targetType.toLowerCase());
            if (foundIndex === -1) foundIndex = menuData.findIndex(m => m.date === currentDateString);
            if (foundIndex === -1) foundIndex = menuData.findIndex(m => m.date > currentDateString);
            if (foundIndex === -1) foundIndex = menuData.length - 1;
            return Math.max(0, foundIndex);
        }

        // ---- Contatore utenti (Firebase Realtime Database via REST) ----
        // Ogni dispositivo riceve un codice univoco nascosto, salvato nel browser.
        // utenti/<codice> = primo accesso; totale = numero di dispositivi registrati;
        // online/<codice> = ultimo segnale (ogni 5 s, solo con la pagina visibile).
        const CONTATORE_URL = "__CONTATORE_URL__";
        const CONTATORE_INTERVALLO = 5000;     // controllo ogni 5 secondi
        const CONTATORE_ATTIVO_MS = 15000;     // "collegato adesso" = segnale negli ultimi 15 secondi
        const CONTATORE_PULIZIA_MS = 600000;   // segnali più vecchi di 10 minuti vengono cancellati
        let contatoreId = null, contatoreRegistrato = false, contatoreInCorso = false;
        let contatoreScarto = 0;   // differenza tra orologio del server e del dispositivo

        function contatoreCodice() {
            try {
                let id = localStorage.getItem('imt-id-dispositivo');
                if (!id) {
                    id = (window.crypto && crypto.randomUUID) ? crypto.randomUUID()
                        : Date.now().toString(36) + '-' + Math.random().toString(36).slice(2, 12) + Math.random().toString(36).slice(2, 12);
                    localStorage.setItem('imt-id-dispositivo', id);
                }
                contatoreRegistrato = localStorage.getItem('imt-id-registrato') === id;
                return id;
            } catch (e) { return null; }
        }

        async function contatoreFb(percorso, metodo, dati) {
            const opzioni = { method: metodo || 'GET', cache: 'no-store' };
            if (dati !== undefined) opzioni.body = JSON.stringify(dati);
            const r = await fetch(CONTATORE_URL + '/' + percorso + '.json', opzioni);
            if (!r.ok) throw new Error('HTTP ' + r.status);
            return r.json();
        }

        function contatoreMostra(n, t) {
            const el = document.getElementById('contatore-utenti');
            const f = x => x.toLocaleString(loc());
            el.innerHTML = tx(
                `<b>${f(n)}</b> ${n === 1 ? 'utente collegato' : 'utenti collegati'} adesso su <b>${f(t)}</b>`,
                `<b>${f(n)}</b> ${n === 1 ? 'user' : 'users'} online now out of <b>${f(t)}</b>`,
                `<b>${f(n)}</b> ${n === 1 ? 'utilisateur connecté' : 'utilisateurs connectés'} sur <b>${f(t)}</b>`,
                `<b>${f(n)}</b> ${n === 1 ? 'usuario conectado' : 'usuarios conectados'} de <b>${f(t)}</b>`,
                `<b>${f(n)}</b> ${n === 1 ? 'Nutzer' : 'Nutzer'} jetzt online von <b>${f(t)}</b>`,`<b>${f(n)}</b> ${n === 1 ? 'χρήστης συνδεδεμένος' : 'χρήστες συνδεδεμένοι'} τώρα από <b>${f(t)}</b>`, `<b>${f(n)}</b> متصل الآن من أصل <b>${f(t)}</b>`, 
                `当前在线 <b>${f(n)}</b> 人，共 <b>${f(t)}</b> 人`);
            el.classList.remove('hidden');
        }

        async function contatoreCiclo() {
            if (contatoreInCorso || document.visibilityState === 'hidden') return;
            contatoreInCorso = true;
            try {
                if (!contatoreRegistrato) {
                    const esiste = await contatoreFb('utenti/' + contatoreId);
                    if (esiste === null) {
                        // registrazione e incremento del totale in un'unica operazione atomica
                        await contatoreFb('', 'PATCH', {
                            ['utenti/' + contatoreId]: { '.sv': 'timestamp' },
                            'totale': { '.sv': { 'increment': 1 } }
                        });
                    }
                    contatoreRegistrato = true;
                    try { localStorage.setItem('imt-id-registrato', contatoreId); } catch (e) {}
                }
                const adesso = await contatoreFb('online/' + contatoreId, 'PUT', { '.sv': 'timestamp' });
                contatoreScarto = adesso - Date.now();
                // ogni 5 secondi comunica la lingua in uso su questo dispositivo
                contatoreFb('lingua/' + contatoreId, 'PUT', currentLang).catch(() => {});
                salvaLingua(currentLang);
                const [online, totale] = await Promise.all([contatoreFb('online'), contatoreFb('totale')]);
                let n = 0; const vecchi = {};
                for (const [codice, t] of Object.entries(online || {})) {
                    if (typeof t !== 'number') continue;
                    if (t >= adesso - CONTATORE_ATTIVO_MS) n++;
                    else if (t < adesso - CONTATORE_PULIZIA_MS) vecchi[codice] = null;
                }
                if (Object.keys(vecchi).length) contatoreFb('online', 'PATCH', vecchi).catch(() => {});
                n = Math.max(n, 1);
                contatoreMostra(n, Math.max(Number(totale) || 0, n));
                if (Date.now() - codaUltimoControllo >= CODA_OGNI_MS) codaAggiorna(adesso);
                if (!document.getElementById('utenti-overlay').classList.contains('hidden')) aggiornaUtenti();
            } catch (e) {
                document.getElementById('contatore-utenti').classList.add('hidden');
            } finally {
                contatoreInCorso = false;
            }
        }

        function contatoreAvvia() {
            if (!CONTATORE_URL || !window.fetch) return;
            contatoreId = contatoreCodice();
            if (!contatoreId) return;
            recuperaLinguaArchivio().then(contatoreCiclo);
            setInterval(contatoreCiclo, CONTATORE_INTERVALLO);
            document.addEventListener('visibilitychange', () => {
                if (document.visibilityState === 'visible') contatoreCiclo();
                else fetch(CONTATORE_URL + '/online/' + contatoreId + '.json', { method: 'DELETE', keepalive: true }).catch(() => {});
            });
        }

        // ---- C'è coda? Segnalazioni di chi è in mensa (Firebase, ramo coda) ----
        // coda/<codice dispositivo> = { l: 0 nessuna coda, 1 un po', 2 tanta; t: ora del server }.
        // Ogni dispositivo ha una sola segnalazione (la nuova sostituisce la vecchia); vale 20 minuti.
        // Lo stato mostrato è quello della segnalazione più recente.
        const CODA_VALIDITA_MS = 20 * 60000;
        const CODA_PULIZIA_MS = 3 * 3600000;    // segnalazioni più vecchie di 3 ore vengono cancellate
        const CODA_OGNI_MS = 15000;             // aggiornamento dello stato ogni 15 secondi
        let codaStato = null, codaUltimoControllo = 0, codaDisponibile = true;
        let codaMia = null;   // segnalazione ancora valida fatta da questo dispositivo (si può annullare)
        const CODA_TESTI = {
            it: ['🟢 Nessuna coda', "🟠 Un po' di coda", '🔴 Tanta coda'],
            en: ['🟢 No queue', '🟠 Some queue', '🔴 Long queue'],
            fr: ["🟢 Pas de file d'attente", "🟠 Un peu d'attente", '🔴 Longue file'],
            es: ['🟢 Sin cola', '🟠 Algo de cola', '🔴 Mucha cola'],
            de: ['🟢 Keine Schlange', '🟠 Etwas Schlange', '🔴 Lange Schlange'],
            el: ['🟢 Χωρίς ουρά', '🟠 Λίγη ουρά', '🔴 Μεγάλη ουρά'],
            ar: ['🟢 لا يوجد طابور', '🟠 طابور قصير', '🔴 طابور طويل'],
            zh: ['🟢 无需排队', '🟠 有点排队', '🔴 排长队']
        };
        function codaEta(ms) {
            const m = Math.max(0, Math.round(ms / 60000)), it = currentLang === 'it';
            if (m < 1) return tx('adesso', 'just now', "à l'instant", "ahora", "gerade eben","μόλις τώρα", "الآن",  "刚刚");
            return tx(`${m} min fa`, `${m} min ago`, `il y a ${m} min`, `hace ${m} min`, `vor ${m} Min.`,`πριν από ${m} λεπτά`, `قبل ${m} دقيقة`,  `${m}分钟前`);
        }
        function codaTesto() {
            const it = currentLang === 'it';
            if (!codaStato) return tx("🚶 C'è coda in mensa? Segnalalo tu", '🚶 Is there a queue? Let others know', "🚶 Y a-t-il la queue ? Signalez-le", '🚶 ¿Hay cola? Avisa a los demás', '🚶 Gibt es eine Schlange? Melde es',"🚶 Έχει ουρά; Ενημέρωσε τους άλλους", "🚶 هل يوجد طابور؟ أخبر الآخرين",  '🚶 有人排队吗？告诉大家');
            const s = codaStato;
            let t = CODA_TESTI[currentLang][s.livello] + ' · ' + codaEta(s.eta);
            if (s.quante > 1) t += tx(` (${s.quante} segnalazioni)`, ` (${s.quante} reports)`, ` (${s.quante} signalements)`, ` (${s.quante} avisos)`, ` (${s.quante} Meldungen)`,` (${s.quante} αναφορές)`, ` (${s.quante} بلاغات)`,  `（${s.quante}条报告）`);
            return t;
        }
        function codaMostra() {
            const riga = document.getElementById('coda-riga'), el = document.getElementById('coda-stato');
            if (!codaDisponibile) { riga.classList.add('hidden'); return; }
            el.textContent = codaTesto();
            el.className = 'coda-stato' + (codaStato ? ' l' + codaStato.livello : '');
            riga.classList.remove('hidden');
            const att = document.getElementById('coda-attuale');
            if (att) att.textContent = codaTesto();
            const ann = document.getElementById('coda-annulla');
            if (ann) {
                const it = currentLang === 'it';
                ann.classList.toggle('hidden', !codaMia);
                if (codaMia) ann.textContent = tx('↩️ Annulla la mia segnalazione', '↩️ Cancel my report', "↩️ Annuler mon signalement", "↩️ Anular mi aviso", "↩️ Meine Meldung zurücknehmen","↩️ Ακύρωση της αναφοράς μου", "↩️ إلغاء بلاغي",  "↩️ 撤销我的报告");
            }
        }
        async function codaAggiorna(adesso) {
            if (!adesso) adesso = Date.now() + contatoreScarto;
            try {
                const tutte = await contatoreFb('coda');
                let ultima = null, quante = 0, mia = null; const vecchie = {};
                for (const [codice, v] of Object.entries(tutte || {})) {
                    if (!v || typeof v.t !== 'number') continue;
                    if (v.t >= adesso - CODA_VALIDITA_MS) {
                        quante++;
                        if (!ultima || v.t > ultima.t) ultima = v;
                        if (codice === contatoreId) mia = v;
                    } else if (v.t < adesso - CODA_PULIZIA_MS) vecchie[codice] = null;
                }
                if (Object.keys(vecchie).length) contatoreFb('coda', 'PATCH', vecchie).catch(() => {});
                codaStato = ultima ? { livello: Math.min(2, Math.max(0, Number(ultima.l) || 0)), eta: adesso - ultima.t, quante } : null;
                codaMia = mia;
                codaDisponibile = true;
            } catch (e) {
                codaDisponibile = false;
            }
            codaUltimoControllo = Date.now();
            codaMostra();
        }
        function apriCoda() {
            const it = currentLang === 'it';
            const corpo = apriPannello(tx("C'è coda in mensa?", 'Is there a queue at the canteen?', "Y a-t-il la queue à la cantine ?", '¿Hay cola en el comedor?', 'Gibt es eine Schlange in der Mensa?',"Έχει ουρά στο εστιατόριο;", "هل يوجد طابور في المطعم؟",  '食堂有人排队吗？'));
            const att = document.createElement('div'); att.className = 'coda-attuale'; att.id = 'coda-attuale';
            att.textContent = codaTesto();
            corpo.appendChild(att);
            const nota = document.createElement('div'); nota.className = 'pannello-nota';
            nota.textContent = tx("Sei in mensa adesso? Tocca com'è la coda: lo vedranno subito tutti. La segnalazione vale 20 minuti.",
                'Are you at the canteen now? Tap how the queue is: everyone will see it right away. Your report lasts 20 minutes.',
                "Vous êtes à la cantine ? Indiquez l'attente : tout le monde le verra tout de suite. Le signalement vaut 20 minutes.",
                '¿Estás en el comedor? Indica cómo está la cola: todos lo verán enseguida. El aviso vale 20 minutos.',
                'Bist du gerade in der Mensa? Tippe, wie lang die Schlange ist: Alle sehen es sofort. Die Meldung gilt 20 Minuten.',"Είσαι τώρα στο εστιατόριο; Πάτησε πώς είναι η ουρά: θα το δουν όλοι αμέσως. Η αναφορά ισχύει 20 λεπτά.", "هل أنت في المطعم الآن؟ اختر حالة الطابور: سيراها الجميع فوراً. يبقى البلاغ صالحاً 20 دقيقة.", 
                '你现在在食堂吗？点选排队情况，大家会立刻看到。报告有效20分钟。');
            corpo.appendChild(nota);
            const msg = document.createElement('div'); msg.className = 'share-msg'; msg.setAttribute('aria-live', 'polite');
            [0, 1, 2].forEach(l => {
                const b = document.createElement('button'); b.className = 'coda-scelta l' + l;
                b.textContent = CODA_TESTI[currentLang][l];
                b.onclick = async () => {
                    corpo.querySelectorAll('.coda-scelta').forEach(x => x.disabled = true);
                    try {
                        if (!contatoreId) throw new Error('nessun codice');
                        await contatoreFb('coda/' + contatoreId, 'PUT', { l, t: { '.sv': 'timestamp' } });
                        msg.style.color = '';
                        msg.textContent = tx('Grazie! Segnalazione inviata.', 'Thanks! Report sent.', "Merci ! Signalement envoyé.", "¡Gracias! Aviso enviado.", "Danke! Meldung gesendet.","Ευχαριστούμε! Η αναφορά στάλθηκε.", "شكراً! تم إرسال البلاغ.",  "谢谢！报告已发送。");
                        await codaAggiorna();
                        setTimeout(chiudiPannello, 1200);
                    } catch (e) {
                        msg.style.color = '#d70015';
                        msg.textContent = tx('Segnalazione non riuscita: controlla la connessione e riprova.', 'Report failed: check your connection and try again.', "Échec du signalement : vérifiez la connexion et réessayez.", "No se pudo enviar: revisa la conexión e inténtalo de nuevo.", "Meldung fehlgeschlagen: Verbindung prüfen und erneut versuchen.","Η αναφορά απέτυχε: έλεγξε τη σύνδεση και δοκίμασε ξανά.", "تعذر الإرسال: تحقق من الاتصال وحاول مرة أخرى.",  "报告失败：请检查网络后重试。");
                    }
                    corpo.querySelectorAll('.coda-scelta').forEach(x => x.disabled = false);
                };
                corpo.appendChild(b);
            });
            // annulla la segnalazione fatta da questo dispositivo (visibile solo se ce n'è una valida)
            const ann = document.createElement('button'); ann.className = 'coda-annulla hidden'; ann.id = 'coda-annulla';
            ann.onclick = async () => {
                ann.disabled = true;
                try {
                    if (!contatoreId) throw new Error('nessun codice');
                    await contatoreFb('coda/' + contatoreId, 'DELETE');
                    codaMia = null;
                    msg.style.color = '';
                    msg.textContent = tx('Segnalazione annullata.', 'Report cancelled.', "Signalement annulé.", "Aviso anulado.", "Meldung zurückgenommen.","Η αναφορά ακυρώθηκε.", "تم إلغاء البلاغ.",  "报告已撤销。");
                    await codaAggiorna();
                    setTimeout(chiudiPannello, 1200);
                } catch (e) {
                    msg.style.color = '#d70015';
                    msg.textContent = tx('Annullamento non riuscito: controlla la connessione e riprova.', 'Cancelling failed: check your connection and try again.', "Échec de l'annulation : vérifiez la connexion et réessayez.", "No se pudo anular: revisa la conexión e inténtalo de nuevo.", "Zurücknehmen fehlgeschlagen: Verbindung prüfen und erneut versuchen.","Η ακύρωση απέτυχε: έλεγξε τη σύνδεση και δοκίμασε ξανά.", "تعذر الإلغاء: تحقق من الاتصال وحاول مرة أخرى.",  "撤销失败：请检查网络后重试。");
                }
                ann.disabled = false;
            };
            corpo.appendChild(ann);
            corpo.appendChild(msg);
            codaMostra();
            codaAggiorna();
        }

        // ---- Condivisione e salvataggio sulla Home ----
        const PAGINA_URL = "__PAGINA_URL__";
        let promptInstallazione = null;
        window.addEventListener('beforeinstallprompt', e => { e.preventDefault(); promptInstallazione = e; });
        window.addEventListener('appinstalled', () => { promptInstallazione = null; mostraMsgCondivisione(testiCondivisione().installata); });

        const ISTRUZIONI_HOME = {
            fr: {
                ios: '<b>iPhone / iPad</b> : ouvrez la page dans <b>Safari</b>, touchez <b>Partager</b> (le carré avec la flèche vers le haut), puis <b>Sur l’écran d’accueil</b> et <b>Ajouter</b>.',
                android: '<b>Android</b> : dans <b>Chrome</b>, menu <b>⋮</b> en haut à droite → <b>Ajouter à l’écran d’accueil</b> (ou <b>Installer l’application</b>), puis confirmez.',
                mac: '<b>Mac</b> : dans <b>Safari</b>, menu <b>Fichier</b> → <b>Ajouter au Dock</b>. Dans <b>Chrome</b>, menu <b>⋮</b> → <b>Caster, enregistrer et partager</b> → <b>Installer la page en tant qu’application</b>.',
                pc: '<b>PC Windows</b> : dans <b>Edge</b>, menu <b>…</b> → <b>Applications</b> → <b>Installer ce site en tant qu’application</b>. Dans <b>Chrome</b>, menu <b>⋮</b> → <b>Caster, enregistrer et partager</b> → <b>Installer la page en tant qu’application</b>.'
            },
            es: {
                ios: '<b>iPhone / iPad</b>: abre la página en <b>Safari</b>, toca <b>Compartir</b> (el cuadrado con la flecha hacia arriba), luego <b>Añadir a pantalla de inicio</b> y <b>Añadir</b>.',
                android: '<b>Android</b>: en <b>Chrome</b>, menú <b>⋮</b> arriba a la derecha → <b>Añadir a pantalla de inicio</b> (o <b>Instalar app</b>) y confirma.',
                mac: '<b>Mac</b>: en <b>Safari</b>, menú <b>Archivo</b> → <b>Añadir al Dock</b>. En <b>Chrome</b>, menú <b>⋮</b> → <b>Enviar, guardar y compartir</b> → <b>Instalar página como aplicación</b>.',
                pc: '<b>PC Windows</b>: en <b>Edge</b>, menú <b>…</b> → <b>Aplicaciones</b> → <b>Instalar este sitio como una aplicación</b>. En <b>Chrome</b>, menú <b>⋮</b> → <b>Enviar, guardar y compartir</b> → <b>Instalar página como aplicación</b>.'
            },
            de: {
                ios: '<b>iPhone / iPad</b>: Seite in <b>Safari</b> öffnen, <b>Teilen</b> tippen (Quadrat mit Pfeil nach oben), dann <b>Zum Home-Bildschirm</b> und <b>Hinzufügen</b>.',
                android: '<b>Android</b>: in <b>Chrome</b> Menü <b>⋮</b> oben rechts → <b>Zum Startbildschirm hinzufügen</b> (oder <b>App installieren</b>) und bestätigen.',
                mac: '<b>Mac</b>: in <b>Safari</b> Menü <b>Ablage</b> → <b>Zum Dock hinzufügen</b>. In <b>Chrome</b> Menü <b>⋮</b> → <b>Streamen, speichern und teilen</b> → <b>Seite als App installieren</b>.',
                pc: '<b>Windows-PC</b>: in <b>Edge</b> Menü <b>…</b> → <b>Apps</b> → <b>Diese Website als App installieren</b>. In <b>Chrome</b> Menü <b>⋮</b> → <b>Streamen, speichern und teilen</b> → <b>Seite als App installieren</b>.'
            },
            el: {
                ios: '<b>iPhone / iPad</b>: άνοιξε τη σελίδα στο <b>Safari</b>, πάτησε <b>Κοινοποίηση</b> (το τετράγωνο με το βέλος προς τα πάνω), μετά <b>Προσθήκη στην οθόνη Αφετηρίας</b> και <b>Προσθήκη</b>.',
                android: '<b>Android</b>: στο <b>Chrome</b> μενού <b>⋮</b> πάνω δεξιά → <b>Προσθήκη στην αρχική οθόνη</b> (ή <b>Εγκατάσταση εφαρμογής</b>) και επιβεβαίωσε.',
                mac: '<b>Mac</b>: στο <b>Safari</b> μενού <b>Αρχείο</b> → <b>Προσθήκη στο Dock</b>. Στο <b>Chrome</b> μενού <b>⋮</b> → <b>Μετάδοση, αποθήκευση και κοινοποίηση</b> → <b>Εγκατάσταση σελίδας ως εφαρμογής</b>.',
                pc: '<b>Υπολογιστής Windows</b>: στο <b>Edge</b> μενού <b>…</b> → <b>Εφαρμογές</b> → <b>Εγκατάσταση αυτής της τοποθεσίας ως εφαρμογής</b>. Στο <b>Chrome</b> μενού <b>⋮</b> → <b>Μετάδοση, αποθήκευση και κοινοποίηση</b> → <b>Εγκατάσταση σελίδας ως εφαρμογής</b>.'
            },
            ar: {
                ios: '<b>iPhone / iPad</b>: افتح الصفحة في <b>Safari</b>، واضغط <b>مشاركة</b> (المربع مع السهم للأعلى)، ثم <b>إضافة إلى الشاشة الرئيسية</b> و<b>إضافة</b>.',
                android: '<b>Android</b>: في <b>Chrome</b> افتح القائمة <b>⋮</b> أعلى اليمين ← <b>إضافة إلى الشاشة الرئيسية</b> (أو <b>تثبيت التطبيق</b>) ثم أكّد.',
                mac: '<b>Mac</b>: في <b>Safari</b> القائمة <b>ملف</b> ← <b>إضافة إلى Dock</b>. في <b>Chrome</b> القائمة <b>⋮</b> ← <b>البث والحفظ والمشاركة</b> ← <b>تثبيت الصفحة كتطبيق</b>.',
                pc: '<b>كمبيوتر Windows</b>: في <b>Edge</b> القائمة <b>…</b> ← <b>التطبيقات</b> ← <b>تثبيت هذا الموقع كتطبيق</b>. في <b>Chrome</b> القائمة <b>⋮</b> ← <b>البث والحفظ والمشاركة</b> ← <b>تثبيت الصفحة كتطبيق</b>.'
            },
            zh: {
                ios: '<b>iPhone / iPad</b>：用 <b>Safari</b> 打开页面，点 <b>分享</b>（带向上箭头的方框），选 <b>添加到主屏幕</b>，再点 <b>添加</b>。',
                android: '<b>Android</b>：在 <b>Chrome</b> 中点右上角菜单 <b>⋮</b> → <b>添加到主屏幕</b>（或 <b>安装应用</b>），然后确认。',
                mac: '<b>Mac</b>：在 <b>Safari</b> 中选菜单 <b>文件</b> → <b>添加到程序坞</b>。在 <b>Chrome</b> 中点菜单 <b>⋮</b> → <b>投放、保存和分享</b> → <b>将网页安装为应用</b>。',
                pc: '<b>Windows 电脑</b>：在 <b>Edge</b> 中点菜单 <b>…</b> → <b>应用</b> → <b>将此站点作为应用安装</b>。在 <b>Chrome</b> 中点菜单 <b>⋮</b> → <b>投放、保存和分享</b> → <b>将网页安装为应用</b>。'
            },
            it: {
                ios: '<b>iPhone / iPad</b>: apri la pagina in <b>Safari</b>, tocca il pulsante <b>Condividi</b> (il quadrato con la freccia in su) e scegli <b>Aggiungi alla schermata Home</b>, poi <b>Aggiungi</b>. Se non vedi la voce, scorri l’elenco verso il basso.',
                android: '<b>Android</b>: in <b>Chrome</b> tocca il menu <b>⋮</b> in alto a destra e scegli <b>Aggiungi a schermata Home</b> (o <b>Installa app</b>), poi conferma. In <b>Samsung Internet</b>: menu <b>≡</b> → <b>Aggiungi pagina a</b> → <b>Schermata Home</b>.',
                mac: '<b>Mac</b>: in <b>Safari</b> menu <b>File</b> → <b>Aggiungi al Dock</b>. In <b>Chrome</b> menu <b>⋮</b> → <b>Trasmetti, salva e condividi</b> → <b>Installa pagina come app</b>.',
                pc: '<b>PC Windows</b>: in <b>Edge</b> menu <b>…</b> → <b>App</b> → <b>Installa questo sito come app</b>. In <b>Chrome</b> menu <b>⋮</b> → <b>Trasmetti, salva e condividi</b> → <b>Installa pagina come app</b> (oppure <b>Crea scorciatoia</b>). L’app si può poi aggiungere alla barra delle applicazioni o al menu Start.'
            },
            en: {
                ios: '<b>iPhone / iPad</b>: open the page in <b>Safari</b>, tap the <b>Share</b> button (the square with the up arrow) and choose <b>Add to Home Screen</b>, then <b>Add</b>. If you don’t see it, scroll down the list.',
                android: '<b>Android</b>: in <b>Chrome</b> tap the <b>⋮</b> menu at the top right and choose <b>Add to Home screen</b> (or <b>Install app</b>), then confirm. In <b>Samsung Internet</b>: menu <b>≡</b> → <b>Add page to</b> → <b>Home screen</b>.',
                mac: '<b>Mac</b>: in <b>Safari</b> choose <b>File</b> → <b>Add to Dock</b>. In <b>Chrome</b> menu <b>⋮</b> → <b>Cast, save and share</b> → <b>Install page as app</b>.',
                pc: '<b>Windows PC</b>: in <b>Edge</b> menu <b>…</b> → <b>Apps</b> → <b>Install this site as an app</b>. In <b>Chrome</b> menu <b>⋮</b> → <b>Cast, save and share</b> → <b>Install page as app</b> (or <b>Create shortcut</b>). You can then pin it to the taskbar or Start menu.'
            }
        };

        function testiCondivisione() {
            const t = {
                it: { titolo: 'Condividi o salva sulla Home', condividi: 'Condividi il link', copia: 'Copia il link',
                      home: 'Aggiungi alla schermata Home', copiato: 'Link copiato', nonCopiato: 'Copia non riuscita: ',
                      tutti: 'Istruzioni per tutti i dispositivi', giaApp: 'Il menu è già aperto come app.',
                      installata: 'Menu installato', testo: 'Menu della mensa IMT - Pranzo e Cena' },
                en: { titolo: 'Share or save to Home screen', condividi: 'Share the link', copia: 'Copy the link',
                      home: 'Add to Home screen', copiato: 'Link copied', nonCopiato: 'Copy failed: ',
                      tutti: 'Instructions for all devices', giaApp: 'The menu is already open as an app.',
                      installata: 'Menu installed', testo: 'IMT canteen menu - Lunch and Dinner' },
                fr: { titolo: "Partager ou ajouter à l'écran d'accueil", condividi: 'Partager le lien', copia: 'Copier le lien',
                      home: "Ajouter à l'écran d'accueil", copiato: 'Lien copié', nonCopiato: 'Copie impossible : ',
                      tutti: 'Instructions pour tous les appareils', giaApp: 'Le menu est déjà ouvert comme application.',
                      installata: 'Menu installé', testo: 'Menu de la cantine IMT - Déjeuner et dîner' },
                es: { titolo: 'Compartir o añadir a la pantalla de inicio', condividi: 'Compartir el enlace', copia: 'Copiar el enlace',
                      home: 'Añadir a la pantalla de inicio', copiato: 'Enlace copiado', nonCopiato: 'No se pudo copiar: ',
                      tutti: 'Instrucciones para todos los dispositivos', giaApp: 'El menú ya está abierto como app.',
                      installata: 'Menú instalado', testo: 'Menú del comedor IMT - Almuerzo y cena' },
                de: { titolo: 'Teilen oder zum Home-Bildschirm', condividi: 'Link teilen', copia: 'Link kopieren',
                      home: 'Zum Home-Bildschirm hinzufügen', copiato: 'Link kopiert', nonCopiato: 'Kopieren fehlgeschlagen: ',
                      tutti: 'Anleitung für alle Geräte', giaApp: 'Das Menü ist bereits als App geöffnet.',
                      installata: 'Menü installiert', testo: 'Speiseplan der IMT-Mensa - Mittag- und Abendessen' },
                el: { titolo: 'Κοινοποίηση ή προσθήκη στην αρχική οθόνη', condividi: 'Κοινοποίηση συνδέσμου', copia: 'Αντιγραφή συνδέσμου',
                      home: 'Προσθήκη στην αρχική οθόνη', copiato: 'Ο σύνδεσμος αντιγράφηκε', nonCopiato: 'Η αντιγραφή απέτυχε: ',
                      tutti: 'Οδηγίες για όλες τις συσκευές', giaApp: 'Το μενού είναι ήδη ανοιχτό ως εφαρμογή.',
                      installata: 'Το μενού εγκαταστάθηκε', testo: 'Μενού εστιατορίου IMT - Μεσημεριανό και δείπνο' },
                ar: { titolo: 'مشاركة أو إضافة إلى الشاشة الرئيسية', condividi: 'مشاركة الرابط', copia: 'نسخ الرابط',
                      home: 'إضافة إلى الشاشة الرئيسية', copiato: 'تم نسخ الرابط', nonCopiato: 'تعذر النسخ: ',
                      tutti: 'تعليمات لجميع الأجهزة', giaApp: 'القائمة مفتوحة بالفعل كتطبيق.',
                      installata: 'تم تثبيت القائمة', testo: 'قائمة مطعم IMT - الغداء والعشاء' },
                zh: { titolo: '分享或添加到主屏幕', condividi: '分享链接', copia: '复制链接',
                      home: '添加到主屏幕', copiato: '链接已复制', nonCopiato: '复制失败：',
                      tutti: '所有设备的说明', giaApp: '菜单已作为应用打开。',
                      installata: '菜单已安装', testo: 'IMT食堂菜单 - 午餐和晚餐' }
            };
            return t[currentLang] || t.en;
        }

        function piattaforma() {
            const ua = navigator.userAgent;
            if (/iPhone|iPad|iPod/.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1)) return 'ios';
            if (/Android/.test(ua)) return 'android';
            if (/Macintosh|Mac OS X/.test(ua)) return 'mac';
            return 'pc';
        }

        function isApp() {
            return window.matchMedia('(display-mode: standalone)').matches || window.navigator.standalone === true;
        }

        function mostraMsgCondivisione(testo) {
            const el = document.getElementById('share-msg');
            el.textContent = testo;
            clearTimeout(mostraMsgCondivisione.t);
            mostraMsgCondivisione.t = setTimeout(() => { el.textContent = ''; }, 4000);
        }

        function apriCondivisione() {
            const t = testiCondivisione();
            document.getElementById('share-title').textContent = t.titolo;
            const btnLink = document.getElementById('share-link');
            btnLink.textContent = t.condividi;
            btnLink.classList.toggle('hidden', !navigator.share);
            document.getElementById('share-copy').textContent = t.copia;
            document.getElementById('share-install').textContent = t.home;
            document.getElementById('share-msg').textContent = '';
            document.getElementById('share-help').innerHTML = '';
            document.getElementById('share-all-title').textContent = t.tutti;
            const ist = ISTRUZIONI_HOME[currentLang] || ISTRUZIONI_HOME.en;
            document.getElementById('share-all').innerHTML = ['ios', 'android', 'mac', 'pc'].map(p => '<p>' + ist[p] + '</p>').join('');
            if (window.speechSynthesis && window.speechSynthesis.speaking) window.speechSynthesis.cancel();
            fermaAudio();
            document.getElementById('share-overlay').classList.remove('hidden');
        }

        // ---- Lingua ricordata tra un avvio e l'altro ----
        function leggiLingua() {
            try { return localStorage.getItem('imt-lingua'); } catch (e) { return null; }
        }

        function salvaLingua(lingua) {
            try { localStorage.setItem('imt-lingua', lingua); } catch (e) {}
        }

        // Se il dispositivo non ha la lingua salvata (es. prima di questo aggiornamento),
        // la recupera dall'archivio online e passa subito a quella lingua.
        async function recuperaLinguaArchivio() {
            if (leggiLingua() || sessionStorage.getItem('savedLang')) return;
            try {
                const l = await contatoreFb('lingua/' + contatoreId);
                if (LINGUE.includes(l) && !leggiLingua()) {
                    salvaLingua(l);
                    if (l !== currentLang) { currentLang = l; renderMeal(currentIndex); aggiornaBandiere(); }
                }
            } catch (e) {}
        }

        // ---- Bandierine della lingua ----
        function aggiornaBandiere() {
            const b = document.getElementById('bandiera-lingua');
            b.innerHTML = BANDIERE[currentLang] + '<span>' + currentLang.toUpperCase() + '</span>';
            b.title = NOMI_LINGUE[currentLang] + ' · ' + tx('cambia lingua', 'change language', 'changer de langue', 'cambiar idioma', 'Sprache ändern',"αλλαγή γλώσσας", "تغيير اللغة",  '切换语言');
            document.documentElement.lang = currentLang;
        }

        // ---- Tabella dei dispositivi registrati ----
        function apriUtenti() {
            if (!contatoreId) return;
            document.getElementById('utenti-title').textContent = tx('Dispositivi registrati', 'Registered devices', 'Appareils enregistrés', 'Dispositivos registrados', 'Registrierte Geräte',"Καταχωρημένες συσκευές", "الأجهزة المسجلة",  '已登记的设备');
            document.getElementById('utenti-overlay').classList.remove('hidden');
            aggiornaUtenti();
        }

        function chiudiUtenti() {
            utentiInModifica = false;
            document.getElementById('utenti-overlay').classList.add('hidden');
        }

        let utentiInModifica = false;   // true mentre si scrive il nome: la tabella non si ridisegna
        const escHtml = x => String(x).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

        async function aggiornaUtenti() {
            if (utentiInModifica) return;
            const it = currentLang === 'it';
            const legenda = document.getElementById('utenti-legenda');
            const tabella = document.getElementById('utenti-tabella');
            try {
                const [utenti, online, nomi, lingue] = await Promise.all([contatoreFb('utenti'), contatoreFb('online'), contatoreFb('nomi'), contatoreFb('lingua')]);
                if (utentiInModifica) return;
                const adesso = Date.now() + contatoreScarto;
                const collegato = codice => {
                    const t = (online || {})[codice];
                    return typeof t === 'number' && t >= adesso - CONTATORE_ATTIVO_MS;
                };
                // prima i collegati, poi gli altri; in ogni gruppo dal più recente
                const righe = Object.entries(utenti || {})
                    .filter(([codice, t]) => typeof t === 'number')
                    .map(([codice, t]) => ({ codice, t, on: collegato(codice) || codice === contatoreId }))
                    .sort((a, b) => (b.on - a.on) || (b.t - a.t));
                document.getElementById('utenti-title').textContent = (tx('Dispositivi registrati: ', 'Registered devices: ', "Appareils enregistrés : ", "Dispositivos registrados: ", "Registrierte Geräte: ","Καταχωρημένες συσκευές: ", "الأجهزة المسجلة: ",  "已登记的设备：")) + righe.length.toLocaleString(loc());
                const GS = [...Array(7)].map((_, k) => new Date(2026, 10, 29 + k).toLocaleDateString(loc(), { weekday: 'short' }).replace('.', '').slice(0, (currentLang === 'zh' || currentLang === 'ar') ? 9 : 2));
                const due = x => String(x).padStart(2, '0');
                const quando = t => {   // GS GG/MM/AAAA HH:MM
                    const d = new Date(t);
                    return GS[d.getDay()] + ' ' + due(d.getDate()) + '/' + due(d.getMonth() + 1) + '/' + d.getFullYear() + ' ' + due(d.getHours()) + ':' + due(d.getMinutes());
                };
                // lingua di ogni dispositivo (in uso o l'ultima usata); senza indicazioni vale IT.
                // IT sempre in blu, EN sempre in verde (FR viola, ES arancio, DE grigio, ZH rosso), collegato o no.
                const cellaLingua = r => {
                    const x = r.codice === contatoreId ? currentLang : (lingue || {})[r.codice];
                    const l = LINGUE.includes(x) ? x : 'it';
                    return '<td class="lingua"><span class="l-' + l + '">' + l.toUpperCase() + '</span></td>';
                };
                let n = 0;
                const corpo = righe.map(r => {
                    if (r.on) n++;
                    const nome = (nomi || {})[r.codice];
                    const classe = r.on ? 'online' : 'offline';
                    if (r.codice === contatoreId) {
                        const testo = nome ? escHtml(nome) : '<i>' + (tx('tocca per dare un nome', 'tap to set a name', "touchez pour donner un nom", "toca para poner un nombre", "tippen, um einen Namen zu geben","πάτησε για να δώσεις όνομα", "اضغط لتعيين اسم",  "点击设置名称")) + '</i>';
                        return '<tr class="' + classe + ' mio" onclick="modificaNome()" title="' + (tx('Questo dispositivo: tocca per cambiare il nome', 'This device: tap to change the name', "Cet appareil : touchez pour changer le nom", "Este dispositivo: toca para cambiar el nombre", "Dieses Gerät: tippen, um den Namen zu ändern","Αυτή η συσκευή: πάτησε για αλλαγή ονόματος", "هذا الجهاز: اضغط لتغيير الاسم",  "本设备：点击更改名称")) + '">'
                            + '<td>' + quando(r.t) + '</td><td class="nome" id="nome-mio" data-nome="' + escHtml(nome || '') + '">' + testo + ' ✎</td>' + cellaLingua(r) + '</tr>';
                    }
                    return '<tr class="' + classe + '"><td>' + quando(r.t) + '</td><td class="nome">' + (nome ? escHtml(nome) : '') + '</td>' + cellaLingua(r) + '</tr>';
                }).join('');
                tabella.innerHTML = '<thead><tr><th>' + (tx('Data e ora', 'Date and time', "Date et heure", "Fecha y hora", "Datum und Uhrzeit","Ημερομηνία και ώρα", "التاريخ والوقت",  "日期和时间")) + '</th><th>' + (tx('Nome', 'Name', "Nom", "Nombre", "Name","Όνομα", "الاسم",  "名称")) + '</th><th class="lingua"></th></tr></thead><tbody>' + corpo + '</tbody>';
                legenda.innerHTML = '<span class="online">● ' + tx('collegati adesso', 'online now', 'connectés', 'conectados', 'jetzt online',"συνδεδεμένοι τώρα", "متصل الآن",  '当前在线') + ': ' + n
                    + '</span> &nbsp; <span class="offline">● ' + tx('non collegati', 'offline', 'déconnectés', 'desconectados', 'offline',"εκτός σύνδεσης", "غير متصل",  '离线') + ': ' + (righe.length - n) + '</span>';
            } catch (e) {
                legenda.textContent = tx('Elenco non disponibile in questo momento.', 'List not available right now.', "Liste indisponible pour le moment.", "Lista no disponible en este momento.", "Liste derzeit nicht verfügbar.","Η λίστα δεν είναι διαθέσιμη αυτή τη στιγμή.", "القائمة غير متاحة حالياً.",  "列表暂时无法显示。");
            }
        }

        function modificaNome() {
            if (utentiInModifica) return;
            const cella = document.getElementById('nome-mio');
            if (!cella) return;
            utentiInModifica = true;
            const it = currentLang === 'it';
            cella.innerHTML = '<div class="nome-modifica"><input id="nome-input" class="nome-input" maxlength="30" placeholder="' + (tx('Il tuo nome', 'Your name', "Votre nom", "Tu nombre", "Dein Name","Το όνομά σου", "اسمك",  "你的名字")) + '">'
                + '<button class="nome-ok" onclick="event.stopPropagation(); salvaNome()">OK</button></div>';
            const campo = document.getElementById('nome-input');
            campo.value = cella.dataset.nome || '';
            campo.addEventListener('click', e => e.stopPropagation());
            campo.addEventListener('keydown', e => {
                e.stopPropagation();
                if (e.key === 'Enter') { e.preventDefault(); salvaNome(); }
                else if (e.key === 'Escape') { utentiInModifica = false; aggiornaUtenti(); }
            });
            campo.focus();
        }

        async function salvaNome() {
            const campo = document.getElementById('nome-input');
            if (!campo) return;
            const nome = campo.value.trim().slice(0, 30);
            try {
                if (nome) await contatoreFb('nomi/' + contatoreId, 'PUT', nome);
                else await contatoreFb('nomi/' + contatoreId, 'DELETE');
            } catch (e) {
                document.getElementById('utenti-legenda').textContent = tx('Salvataggio del nome non riuscito.', 'Could not save the name.', "Impossible d'enregistrer le nom.", 'No se pudo guardar el nombre.', 'Name konnte nicht gespeichert werden.',"Δεν ήταν δυνατή η αποθήκευση του ονόματος.", "تعذر حفظ الاسم.",  '名称保存失败。');
            }
            utentiInModifica = false;
            aggiornaUtenti();
        }

        // --- Menu in PDF: foglio A4 verticale da leggere, stampare o salvare in PDF ---
        // Con la connessione il tasto PDF apre il vero file PDF del pasto (cartella pdf):
        // funziona anche su iPhone/iPad, pure con l'app sulla Home, dove la stampa
        // dalla pagina non va. Senza connessione (o senza PDF) mostra il foglio nella pagina.
        const PDF_DISPONIBILI = __PDF_DISPONIBILI__;
        // iPhone/iPad con il menu salvato sulla Home: lì un PDF aperto riempie lo schermo
        // senza alcun tasto per tornare indietro, e la stampa dalla pagina non funziona.
        // Quindi il foglio si mostra dentro la pagina (con "Esci") e il tasto di stampa
        // passa il vero file PDF al pannello Condividi dell'iPhone (Stampa, Salva su File...).
        function appIos() {
            const ios = /iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
            const app = navigator.standalone === true || (window.matchMedia && window.matchMedia('(display-mode: standalone)').matches);
            return ios && app;
        }
        // PDF veri in più creati dallo script: avviso con il QR code e menu di ogni settimana (it/en)
        const PDF_EXTRA = __PDF_EXTRA__;
        let filePdf = null, filePdfTurno = 0;
        function preparaFilePdf(url, nome) {
            filePdf = null;
            const turno = ++filePdfTurno;
            if (!(PDF_DISPONIBILI && url && navigator.onLine !== false)) return;
            fetch(url).then(r => r.ok ? r.blob() : null).then(b => {
                if (b && turno === filePdfTurno) filePdf = new File([b], nome, { type: 'application/pdf' });
            }).catch(() => {});
        }
        // apre il vero file PDF se c'è (o lo prepara per Condividi sull'iPhone), altrimenti il foglio nella pagina
        function pdfFileOFoglio(url, nome, apriFoglio) {
            chiudiPannello();
            if (appIos()) { apriFoglio(); preparaFilePdf(url, nome); return; }
            if (PDF_DISPONIBILI && url && navigator.onLine !== false && location.protocol.startsWith('http')) {
                const a = document.createElement('a');
                a.href = url; a.target = '_blank'; a.rel = 'noopener';
                document.body.appendChild(a); a.click(); a.remove();
                return;
            }
            apriFoglio();
        }

        // Tocco su PDF: si sceglie tra QRCode, Giorno e Settimana
        function menuPdf() {
            const it = currentLang === 'it';
            const corpo = apriPannello(tx('Quale PDF vuoi?', 'Which PDF do you want?', "Quel PDF voulez-vous ?", "¿Qué PDF quieres?", "Welches PDF möchtest du?","Ποιο PDF θέλεις;", "أي ملف PDF تريد؟",  "需要哪个PDF？"));
            const lun = isoDi(lunediDi(menuData[currentIndex].date));
            const scelte = [
                ['<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/><path d="M14 14h3v3h-3zM20 14v.01M14 20h.01M17 20h4v-3"/></svg>',
                 tx('QRCode', 'QR code', "QR code", "Código QR", "QR-Code","Κωδικός QR", "رمز QR",  "二维码"),
                 tx('Avviso da affiggere, con il QR code della pagina in otto lingue', 'Notice to put up, with the page QR code in eight languages', "Affiche à poser, avec le QR code de la page en huit langues", "Aviso para colgar, con el código QR de la página en ocho idiomas", "Aushang mit dem QR-Code der Seite in acht Sprachen","Ανακοίνωση για ανάρτηση, με τον κωδικό QR σε οκτώ γλώσσες", "إعلان للتعليق، مع رمز QR للصفحة بثماني لغات",  "可张贴的通知，含页面二维码，八种语言"),
                 () => pdfFileOFoglio(PDF_EXTRA.qr, 'Menu-IMT-QRCode.pdf', apriFoglioQr)],
                ['<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/></svg>',
                 tx('Giorno', 'Day', "Jour", "Día", "Tag","Ημέρα", "اليوم",  "当天"),
                 tx('Pranzo e cena del giorno: ', 'Lunch and dinner of the day: ', 'Déjeuner et dîner du jour : ', 'Almuerzo y cena del día: ', 'Mittag- und Abendessen des Tages: ',"Μεσημεριανό και δείπνο της ημέρας: ", "غداء وعشاء اليوم: ",  '当天午餐和晚餐：') + dataPasto(menuData[currentIndex]),
                 () => { const d = menuData[currentIndex].date; pdfFileOFoglio((PDF_EXTRA.giorni || {})[d + '|' + currentLang], `Menu-IMT-${d}-${currentLang}.pdf`, () => apriFoglioGiorno(d, currentLang)); }],
                ['<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="4" width="18" height="17" rx="2"/><path d="M3 9h18M8 2v4M16 2v4"/></svg>',
                 tx('Settimana', 'Week', "Semaine", "Semana", "Woche","Εβδομάδα", "الأسبوع",  "本周"),
                 tx('Tutto il menu della settimana, in italiano: ', 'The whole week, in English: ', 'Toute la semaine, en français : ', 'Toda la semana, en español: ', 'Die ganze Woche, auf Deutsch: ',"Όλη η εβδομάδα, στα ελληνικά: ", "الأسبوع كاملاً، بالعربية: ",  '整周菜单（中文）：') + intervalloSettimana(lun, currentLang),
                 () => pdfFileOFoglio((PDF_EXTRA.settimane || {})[lun + '|' + currentLang], `Menu-IMT-settimana-${lun}-${currentLang}.pdf`, () => apriFoglioSettimana(lun, currentLang))]
            ];
            scelte.forEach(([icona, titolo, desc, azione]) => {
                const b = document.createElement('button'); b.className = 'pdf-scelta';
                b.innerHTML = `<span class="pdf-scelta-icona">${icona}</span><span><b></b><span class="pdf-scelta-desc"></span></span>`;
                b.querySelector('b').textContent = titolo;
                b.querySelector('.pdf-scelta-desc').textContent = desc;
                b.onclick = azione;
                corpo.appendChild(b);
            });
        }

        // mostra un foglio A4 nella pagina (contenuto, classe del foglio) con i tasti Stampa ed Esci
        function mostraFoglioPdf(html, classe) {
            const isIt = currentLang === 'it';
            const foglio = document.getElementById('pdf-foglio');
            foglio.className = 'pdf-foglio' + (classe ? ' ' + classe : '');
            foglio.style.removeProperty('--pdf-fs');
            foglio.innerHTML = html;
            document.getElementById('pdf-stampa').textContent = appIos()
                ? (tx('Condividi / Stampa', 'Share / Print', "Partager / Imprimer", "Compartir / Imprimir", "Teilen / Drucken","Κοινοποίηση / Εκτύπωση", "مشاركة / طباعة",  "分享 / 打印"))
                : (tx('Stampa / Salva PDF', 'Print / Save PDF', "Imprimer / Enregistrer PDF", "Imprimir / Guardar PDF", "Drucken / PDF speichern","Εκτύπωση / Αποθήκευση PDF", "طباعة / حفظ PDF",  "打印 / 保存PDF"));
            document.getElementById('pdf-esci').textContent = tx('Esci', 'Exit', "Quitter", "Salir", "Schließen","Έξοδος", "خروج",  "退出");
            document.getElementById('pdf-overlay').classList.remove('hidden');
            document.body.classList.add('stampa-pdf');
            document.body.style.overflow = 'hidden';
            scalaPdf();
        }

        // Foglio QRCode: avviso per l'ingresso della mensa, QR code di 5 cm al centro del foglio
        function apriFoglioQr() {
            const qr = document.getElementById('pdf-qr').innerHTML.trim();
            const riga = (lingua, frase, cinese) => `<div><div class="pdf-qr-lingua">${lingua}</div><div class="pdf-qr-frase"${cinese ? ' lang="zh"' : ''}>${frase}</div></div>`;
            const freccia = d => `<svg width="32" height="24" viewBox="0 0 32 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${d}"/></svg>`;
            mostraFoglioPdf(
                '<div class="pdf-qr-banda" style="top: 0"></div><div class="pdf-qr-banda" style="bottom: 0"></div>' +
                '<div class="pdf-qr-titolo"><b>IMT · MENU</b><span>Mensa · Canteen</span></div>' +
                '<div class="pdf-qr-righe" style="top: 146px">' +
                    riga('Italiano', 'Menu della mensa: inquadra il QR code') +
                    riga('English', 'Canteen menu: scan the QR code') +
                    riga('Français', 'Menu de la cantine : scannez le QR code') +
                    riga('Español', 'Menú del comedor: escanea el código QR') + '</div>' +
                `<div class="pdf-qr-freccia" style="top: 404px">${freccia('M4 6l12 12L28 6')}</div>` +
                `<div class="pdf-qr-box">${qr}</div>` +
                `<div class="pdf-qr-freccia" style="top: 695px">${freccia('M4 18L16 6l12 12')}</div>` +
                '<div class="pdf-qr-righe" style="top: 735px">' +
                    riga('Deutsch', 'Speiseplan der Mensa: QR-Code scannen') +
                    riga('Ελληνικά', 'Μενού εστιατορίου: σκάναρε τον κωδικό QR') +
                    riga('العربية', '<span dir="rtl">قائمة المطعم: امسح رمز QR</span>') +
                    riga('中文', '食堂菜单：请扫描二维码', true) + '</div>' +
                `<div class="pdf-qr-piede"><span>${PAGINA_URL.replace('https://', '')}</span><span>by Mazzarisi</span></div>`,
                'pdf-qrfoglio');
        }

        // Foglio Settimana: da lunedì a domenica, pranzo e cena, nella lingua scelta; il testo si
        // rimpicciolisce da solo quanto basta perché tutto stia su un solo foglio A4
        function intervalloSettimana(lunIso, lingua) {
            const lc = loc(lingua);
            const a = new Date(lunIso + 'T12:00:00'), b = new Date(a); b.setDate(b.getDate() + 6);
            return a.toLocaleDateString(lc, { day: 'numeric', month: 'long' }) + ' – ' + b.toLocaleDateString(lc, { day: 'numeric', month: 'long', year: 'numeric' });
        }
        function apriFoglioSettimana(lunIso, lingua) {
            lingua = lingua || currentLang;
            const lc = loc(lingua), T = (...v) => txl(lingua, ...v);
            const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
            const etichette = { Primi: T('Primi', 'First', 'Entrées', 'Primeros', 'Erste',"Πρώτα", "أولى",  '第一道'), Secondi: T('Secondi', 'Main', 'Plats', 'Segundos', 'Haupt',"Κυρίως", "رئيسية",  '主菜'),
                                Contorno: T('Contorni', 'Sides', 'Accomp.', 'Guarn.', 'Beilagen',"Συνοδ.", "جانبية",  '配菜'), Frutta: T('Dessert', 'Dessert', 'Dessert', 'Postre', 'Dessert',"Επιδόρπιο", "حلوى",  '甜点') };
            const giorni = [...Array(7)].map((_, k) => { const d = new Date(lunIso + 'T12:00:00'); d.setDate(d.getDate() + k); return d; });
            const pastiSett = [];
            let righe = '';
            giorni.forEach(d => {
                const iso = isoDi(d);
                const nomeG = d.toLocaleDateString(lc, { weekday: 'short' });
                righe += `<tr><td class="pdf-sett-giorno">${esc(nomeG.charAt(0).toUpperCase() + nomeG.slice(1))}<span>${esc(d.toLocaleDateString(lc, { day: 'numeric', month: 'short' }))}</span></td>`;
                ['pranzo', 'cena'].forEach(tipo => {
                    const meal = menuData.find(m => m.date === iso && m.type.toLowerCase() === tipo);
                    if (!meal) { righe += '<td style="text-align: center">—</td>'; return; }
                    pastiSett.push(meal);
                    let cella = '';
                    PORTATE_DATI.forEach(p => {
                        const base = meal[p + '_it'] || [], trad = piatti(meal, p, lingua);
                        const delGiorno = base.map((h, k) => /<(strong|b)>/i.test(h) ? bellaMaiuscola(testoPiatto(trad[k] || h)) : null).filter(Boolean);
                        if (delGiorno.length) cella += `<div class="pdf-sett-riga"><span class="pdf-sett-port">${etichette[p]}</span>${delGiorno.map(esc).join(lingua === 'zh' ? '、' : ' · ')}</div>`;
                    });
                    righe += `<td>${cella || T('solo alternative fisse', 'fixed alternatives only', 'seulement les plats fixes', 'solo platos fijos', 'nur feste Alternativen',"μόνο σταθερά πιάτα", "أطباق ثابتة فقط",  '仅固定菜品')}</td>`;
                });
                righe += '</tr>';
            });
            // alternative fisse: i piatti normali (non in grassetto) presenti in tutti i pasti della settimana
            let fissi = [];
            if (pastiSett.length) {
                const conta = new Map();
                pastiSett.forEach(meal => {
                    const visti = new Set();
                    PORTATE_DATI.forEach(p => {
                        const base = meal[p + '_it'] || [], trad = piatti(meal, p, lingua);
                        base.forEach((h, k) => {
                            if (/<(strong|b)>/i.test(h)) return;
                            const c = chiavePiatto(h);
                            if (visti.has(c)) return;
                            visti.add(c);
                            const v = conta.get(c) || { n: 0, nome: bellaMaiuscola(testoPiatto(trad[k] || h)) };
                            v.n++; conta.set(c, v);
                        });
                    });
                });
                fissi = [...conta.values()].filter(v => v.n === pastiSett.length).map(v => v.nome);
            }
            const qr = document.getElementById('pdf-qr').innerHTML.trim();
            mostraFoglioPdf(
                `<div class="pdf-testa pdf-sett-testa"><div class="pdf-tipo">IMT - ${T('MENU DELLA SETTIMANA', 'WEEKLY MENU', 'MENU DE LA SEMAINE', 'MENÚ SEMANAL', 'WOCHENMENÜ',"ΜΕΝΟΥ ΕΒΔΟΜΑΔΑΣ", "قائمة الأسبوع",  '本周菜单')}</div>` +
                `<div class="pdf-data">${esc(intervalloSettimana(lunIso, lingua))}</div></div>` +
                `<div class="pdf-sett-corpo"><table class="pdf-sett"><thead><tr><th class="pdf-sett-vuota"></th>` +
                `<th class="pdf-sett-pranzo">${T('Pranzo', 'Lunch', 'Déjeuner', 'Almuerzo', 'Mittagessen',"Μεσημεριανό", "الغداء",  '午餐')}</th><th class="pdf-sett-cena">${T('Cena', 'Dinner', 'Dîner', 'Cena', 'Abendessen',"Δείπνο", "العشاء",  '晚餐')}</th></tr></thead>` +
                `<tbody>${righe}</tbody></table></div>` +
                `<div class="pdf-sett-fissi"><div>` +
                (fissi.length ? `<b>${T('Tutti i giorni anche:', 'Also available every day:', 'Tous les jours aussi :', 'Todos los días también:', 'Jeden Tag außerdem:',"Κάθε μέρα επίσης:", "متوفر أيضاً كل يوم:",  '每天还供应：')}</b> ${fissi.map(esc).join(lingua === 'zh' ? '、' : ' · ')}. ` : '') +
                T('In tabella i piatti del giorno. Menu sempre aggiornato e in otto lingue: inquadra il QR code.',
                  'The table shows the daily dishes. Always up-to-date menu in eight languages: scan the QR code.',
                  'Le tableau montre les plats du jour. Menu toujours à jour, en huit langues : scannez le QR code.',
                  'En la tabla, los platos del día. Menú siempre actualizado y en ocho idiomas: escanea el código QR.',
                  'Die Tabelle zeigt die Tagesgerichte. Immer aktueller Speiseplan in acht Sprachen: QR-Code scannen.',"Στον πίνακα τα πιάτα της ημέρας. Πάντα ενημερωμένο μενού σε οκτώ γλώσσες: σκάναρε τον κωδικό QR.", "يعرض الجدول أطباق اليوم. قائمة محدثة دائماً بثماني لغات: امسح رمز QR.", 
                  '表中为每日菜品。最新菜单（八种语言）：请扫描二维码。') +
                `</div>${qr}</div>` +
                `<div class="pdf-piede"><span>${PAGINA_URL.replace('https://', '')}</span><span>by Mazzarisi</span></div>`,
                'pdf-settfoglio' + (lingua === 'ar' ? ' pdf-rtl' : ''));
            adattaFoglioPdf();
        }
        // riduce il testo della tabella finché tutto sta nel foglio (anche nei PDF creati dallo script)
        function adattaFoglioPdf() {
            const foglio = document.getElementById('pdf-foglio');
            const corpo = foglio.querySelector('.pdf-sett-corpo');
            const tab = foglio.querySelector('.pdf-sett');
            if (!corpo || !tab) return;
            let fs = 15;
            tab.style.fontSize = fs + 'px';
            while (tab.offsetHeight > corpo.clientHeight + 1 && fs > 8) {
                fs -= 0.5;
                tab.style.fontSize = fs + 'px';
            }
        }


        // Foglio Giorno: pranzo a sinistra e cena a destra, nella lingua scelta; il testo si
        // rimpicciolisce da solo quanto basta perché tutto stia su un solo foglio A4
        function apriFoglioGiorno(dataIso, lingua) {
            lingua = lingua || currentLang;
            const T = (...v) => txl(lingua, ...v);
            const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
            const pr = menuData.find(m => m.date === dataIso && m.type.toLowerCase() === 'pranzo');
            const ce = menuData.find(m => m.date === dataIso && m.type.toLowerCase() === 'cena');
            const rif = pr || ce;
            if (!rif) return;
            const titoli = {
                Primi: T('Primi', 'First courses', 'Premiers plats', 'Primeros platos', 'Erste Gänge',"Πρώτα πιάτα", "الأطباق الأولى",  '第一道菜'),
                Secondi: T('Secondi', 'Main courses', 'Plats principaux', 'Segundos platos', 'Hauptgerichte',"Κυρίως πιάτα", "الأطباق الرئيسية",  '主菜'),
                Contorno: T('Contorni', 'Side dishes', 'Accompagnements', 'Guarniciones', 'Beilagen',"Συνοδευτικά", "أطباق جانبية",  '配菜'),
                Frutta: T('Frutta / Dessert', 'Fruit & dessert', 'Fruits / Desserts', 'Fruta / Postres', 'Obst / Desserts',"Φρούτα & επιδόρπια", "فواكه وحلويات",  '水果 / 甜点')
            };
            const cella = (meal, p) => {
                if (!meal) return '—';
                const voci = piatti(meal, p, lingua);
                return voci.length ? voci.map(h => `<div class="pdf-voce">${h}</div>`).join('') : '—';
            };
            let corpo = '';
            PORTATE_DATI.forEach(p => {
                const c = m => m && (m[p + '_it'] || []).length;
                if (!c(pr) && !c(ce)) return;
                corpo += `<table class="pdf-portata pdf-giorno-tab"><thead><tr><th colspan="2">${titoli[p]}</th></tr></thead>` +
                         `<tbody><tr><td>${cella(pr, p)}</td><td>${cella(ce, p)}</td></tr></tbody></table>`;
            });
            const qr = document.getElementById('pdf-qr').innerHTML.trim();
            mostraFoglioPdf(
                `<div class="pdf-testa"><div class="pdf-tipo">IMT - ${T('MENU DEL GIORNO', 'DAILY MENU', 'MENU DU JOUR', 'MENÚ DEL DÍA', 'TAGESMENÜ',"ΜΕΝΟΥ ΤΗΣ ΗΜΕΡΑΣ", "قائمة اليوم",  '今日菜单')}</div>` +
                `<div class="pdf-data">${esc(dataPasto(rif, lingua))}</div></div>` +
                `<div class="pdf-giorno-pasti"><div class="pdf-giorno-pranzo">${T('Pranzo', 'Lunch', 'Déjeuner', 'Almuerzo', 'Mittagessen',"Μεσημεριανό", "الغداء",  '午餐')}</div>` +
                `<div class="pdf-giorno-cena">${T('Cena', 'Dinner', 'Dîner', 'Cena', 'Abendessen',"Δείπνο", "العشاء",  '晚餐')}</div></div>` +
                `<div class="pdf-corpo pdf-giorno-corpo">${corpo}</div>` +
                (qr ? `<div class="pdf-qr">${qr}</div>` : '') +
                `<div class="pdf-piede"><span>${PAGINA_URL.replace('https://', '')}</span><span>by Mazzarisi</span></div>`,
                'pdf-giornofoglio' + (lingua === 'ar' ? ' pdf-rtl' : ''));
            const box = document.querySelector('#pdf-foglio .pdf-giorno-corpo');
            let fs = 17;
            box.style.fontSize = fs + 'px';
            while (box.scrollHeight > box.clientHeight + 1 && fs > 9) {
                fs -= 0.5;
                box.style.fontSize = fs + 'px';
            }
        }
        // compatibilità: il foglio del pasto mostrato
        function apriPdf() { const m = menuData[currentIndex]; if (m) apriFoglioGiorno(m.date, currentLang); }

        function scalaPdf() {
            const ov = document.getElementById('pdf-overlay');
            if (ov.classList.contains('hidden')) return;
            const scala = Math.min(1, (ov.clientWidth - 24) / 794);
            document.getElementById('pdf-foglio').style.transform = `scale(${scala})`;
            const cornice = document.getElementById('pdf-cornice');
            cornice.style.width = Math.round(794 * scala) + 'px';
            cornice.style.height = Math.round(1123 * scala) + 'px';
        }
        window.addEventListener('resize', scalaPdf);

        function stampaPdf() {
            if (appIos()) {
                if (filePdf && navigator.canShare && navigator.canShare({ files: [filePdf] })) {
                    navigator.share({ files: [filePdf], title: 'Menu IMT' }).catch(() => {});
                    return;
                }
                const isIt = currentLang === 'it';
                alert(tx('Il file PDF non è ancora pronto: riprova tra un attimo (serve la connessione).', 'The PDF file is not ready yet: try again in a moment (a connection is needed).', "Le fichier PDF n'est pas encore prêt : réessayez dans un instant (connexion nécessaire).", "El archivo PDF aún no está listo: inténtalo en un momento (hace falta conexión).", "Die PDF-Datei ist noch nicht bereit: gleich noch einmal versuchen (Verbindung nötig).","Το αρχείο PDF δεν είναι ακόμη έτοιμο: δοκίμασε σε λίγο (χρειάζεται σύνδεση).", "ملف PDF غير جاهز بعد: حاول بعد لحظة (يلزم اتصال).",  "PDF文件尚未准备好：请稍后重试（需要网络）。"));
                return;
            }
            window.print();
        }

        function chiudiPdf() {
            document.getElementById('pdf-overlay').classList.add('hidden');
            document.body.classList.remove('stampa-pdf');
            document.body.style.overflow = '';
        }

        // QR code a tutto schermo su fondo bianco: schermo intero e schermo sempre acceso
        // (i browser non permettono alle pagine web di alzare la luminosità dello schermo)
        let qrWakeLock = null, qrVideo = null;
        const QR_VIDEO = 'data:video/mp4;base64,AAAAIGZ0eXBpc29tAAACAGlzb21pc28yYXZjMW1wNDEAAAYWbW9vdgAAAGxtdmhkAAAAAAAAAAAAAAAAAAAD6AAAD6AAAQAAAQAAAAAAAAAAAAAAAAEAAAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAwAAAmd0cmFrAAAAXHRraGQAAAADAAAAAAAAAAAAAAABAAAAAAAAD6AAAAAAAAAAAAAAAAAAAAAAAAEAAAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAABAAAAAABAAAAAQAAAAAAAkZWR0cwAAABxlbHN0AAAAAAAAAAEAAA+gAAAAAAABAAAAAAHfbWRpYQAAACBtZGhkAAAAAAAAAAAAAAAAAABAAAABAABVxAAAAAAALWhkbHIAAAAAAAAAAHZpZGUAAAAAAAAAAAAAAABWaWRlb0hhbmRsZXIAAAABim1pbmYAAAAUdm1oZAAAAAEAAAAAAAAAAAAAACRkaW5mAAAAHGRyZWYAAAAAAAAAAQAAAAx1cmwgAAAAAQAAAUpzdGJsAAAAtnN0c2QAAAAAAAAAAQAAAKZhdmMxAAAAAAAAAAEAAAAAAAAAAAAAAAAAAAAAABAAEABIAAAASAAAAAAAAAABFUxhdmM2MC4zMS4xMDIgbGlieDI2NAAAAAAAAAAAAAAAGP//AAAALGF2Y0MBQsAK/+EAFWdCwAraewEQAAADABAAAAMAIPEiagEABGjOPIAAAAAQcGFzcAAAAAEAAAABAAAAFGJ0cnQAAAAAAAAFYgAABWIAAAAYc3R0cwAAAAAAAAABAAAABAAAQAAAAAAUc3RzcwAAAAAAAAABAAAAAQAAABxzdHNjAAAAAAAAAAEAAAABAAAAAQAAAAEAAAAkc3RzegAAAAAAAAAAAAAABAAAApMAAAAKAAAACgAAAAoAAAAgc3RjbwAAAAAAAAAEAAAGWwAACQ4AAAk4AAAJYgAAAtl0cmFrAAAAXHRraGQAAAADAAAAAAAAAAAAAAACAAAAAAAAD6AAAAAAAAAAAAAAAAEBAAAAAAEAAAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAAAAkZWR0cwAAABxlbHN0AAAAAAAAAAEAAA+gAAAEAAABAAAAAAJRbWRpYQAAACBtZGhkAAAAAAAAAAAAAAAAAAAfQAAAgQBVxAAAAAAALWhkbHIAAAAAAAAAAHNvdW4AAAAAAAAAAAAAAABTb3VuZEhhbmRsZXIAAAAB/G1pbmYAAAAQc21oZAAAAAAAAAAAAAAAJGRpbmYAAAAcZHJlZgAAAAAAAAABAAAADHVybCAAAAABAAABwHN0YmwAAAB+c3RzZAAAAAAAAAABAAAAbm1wNGEAAAAAAAAAAQAAAAAAAAAAAAEAEAAAAAAfQAAAAAAANmVzZHMAAAAAA4CAgCUAAgAEgICAF0AVAAAAAAAfQAAAASAFgICABRWIVuUABoCAgAECAAAAFGJ0cnQAAAAAAAAfQAAAASAAAAAgc3R0cwAAAAAAAAACAAAAIAAABAAAAAABAAABAAAAAChzdHNjAAAAAAAAAAIAAAABAAAAAQAAAAEAAAACAAAACAAAAAEAAACYc3RzegAAAAAAAAAAAAAAIQAAABUAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAAAQAAAAEAAAABAAAACRzdGNvAAAAAAAAAAUAAAZGAAAI7gAACRgAAAlCAAAJbAAAABpzZ3BkAQAAAHJvbGwAAAACAAAAAf//AAAAHHNiZ3AAAAAAcm9sbAAAAAEAAAAhAAAAAQAAAGJ1ZHRhAAAAWm1ldGEAAAAAAAAAIWhkbHIAAAAAAAAAAG1kaXJhcHBsAAAAAAAAAAAAAAAALWlsc3QAAAAlqXRvbwAAAB1kYXRhAAAAAQAAAABMYXZmNjAuMTYuMTAwAAAACGZyZWUAAANObWRhdN4CAExhdmM2MC4zMS4xMDIAAjBADgAAAnwGBf//eNxF6b3m2Ui3lizYINkj7u94MjY0IC0gY29yZSAxNjQgcjMxMDggMzFlMTlmOSAtIEguMjY0L01QRUctNCBBVkMgY29kZWMgLSBDb3B5bGVmdCAyMDAzLTIwMjMgLSBodHRwOi8vd3d3LnZpZGVvbGFuLm9yZy94MjY0Lmh0bWwgLSBvcHRpb25zOiBjYWJhYz0wIHJlZj0xIGRlYmxvY2s9MTotMzotMyBhbmFseXNlPTB4MToweDEgbWU9aGV4IHN1Ym1lPTIgcHN5PTEgcHN5X3JkPTIuMDA6MC43MCBtaXhlZF9yZWY9MCBtZV9yYW5nZT0xNiBjaHJvbWFfbWU9MSB0cmVsbGlzPTAgOHg4ZGN0PTAgY3FtPTAgZGVhZHpvbmU9MjEsMTEgZmFzdF9wc2tpcD0xIGNocm9tYV9xcF9vZmZzZXQ9MCB0aHJlYWRzPTEgbG9va2FoZWFkX3RocmVhZHM9MSBzbGljZWRfdGhyZWFkcz0wIG5yPTAgZGVjaW1hdGU9MSBpbnRlcmxhY2VkPTAgYmx1cmF5X2NvbXBhdD0wIHN0aXRjaGFibGU9MSBjb25zdHJhaW5lZF9pbnRyYT0wIGJmcmFtZXM9MCB3ZWlnaHRwPTAga2V5aW50PTI1MCBrZXlpbnRfbWluPTEgc2NlbmVjdXQ9NDAgaW50cmFfcmVmcmVzaD0wIHJjX2xvb2thaGVhZD0xMCByYz1jcmYgbWJ0cmVlPTEgY3JmPTIzLjAgcWNvbXA9MC42MCBxcG1pbj0wIHFwbWF4PTY5IHFwc3RlcD00IGlwX3JhdGlvPTEuNDAgYXE9MToxLjIwAIAAAAAPZYiEBrOf//8PRQABU4+AARggBwEYIAcBGCAHARggBwEYIAcBGCAHARggBwEYIAcAAAAGQZogGs51ARggBwEYIAcBGCAHARggBwEYIAcBGCAHARggBwEYIAcAAAAGQZpAGs51ARggBwEYIAcBGCAHARggBwEYIAcBGCAHARggBwEYIAcAAAAGQZpgGs51ARggBwEYIAcBGCAHARggBwEYIAcBGCAHARggBwEYIAc=';
        function qrIos() { return /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1); }
        // tiene acceso lo schermo finché il QR code è visibile (anche se è impostato lo spegnimento automatico)
        async function qrTieniAcceso() {
            const ov = document.getElementById('qr-overlay');
            if (ov.classList.contains('hidden') || document.visibilityState !== 'visible') return;
            let ok = false;
            try {
                if (navigator.wakeLock && !qrWakeLock) {
                    qrWakeLock = await navigator.wakeLock.request('screen');
                    qrWakeLock.addEventListener('release', () => { qrWakeLock = null; });
                }
                ok = !!qrWakeLock;
            } catch (e) {}
            // riserva: un video muto e invisibile in ripetizione impedisce lo spegnimento
            // (serve sui browser senza Wake Lock e sulle app salvate sulla Home dell'iPhone)
            if (!ok || qrIos()) qrAvviaVideo();
        }
        function qrAvviaVideo() {
            try {
                if (!qrVideo) {
                    qrVideo = document.createElement('video');
                    qrVideo.setAttribute('playsinline', ''); qrVideo.setAttribute('muted', ''); qrVideo.setAttribute('aria-hidden', 'true');
                    qrVideo.muted = true; qrVideo.loop = true; qrVideo.src = QR_VIDEO;
                    qrVideo.style.cssText = 'position:fixed;left:0;bottom:0;width:2px;height:2px;opacity:0.01;pointer-events:none;';
                    document.body.appendChild(qrVideo);
                }
                const p = qrVideo.play(); if (p) p.catch(() => {});
            } catch (e) {}
        }
        function qrLasciaSpegnere() {
            if (qrWakeLock) { qrWakeLock.release().catch(() => {}); qrWakeLock = null; }
            if (qrVideo) qrVideo.pause();
        }
        // tornando alla pagina (il blocco si perde quando la pagina è nascosta) lo si riprende
        document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible') qrTieniAcceso(); });
        async function apriQr(event) {
            if (event) event.stopPropagation();
            const box = document.getElementById('qr-grande');
            if (!box.innerHTML.trim()) {
                const svg = document.getElementById('pdf-qr').innerHTML.trim();
                if (svg) box.innerHTML = svg;
                else { const t = document.createElement('div'); t.className = 'qr-testo'; t.textContent = PAGINA_URL; box.appendChild(t); }
            }
            document.getElementById('qr-esci').textContent = tx('Esci', 'Exit', 'Quitter', 'Salir', 'Schließen',"Έξοδος", "خروج",  '退出');
            const ov = document.getElementById('qr-overlay');
            ov.classList.remove('hidden');
            document.body.style.overflow = 'hidden';
            if (qrIos() || !navigator.wakeLock) qrAvviaVideo();   // subito, dentro il tocco
            try {
                if (ov.requestFullscreen) await ov.requestFullscreen({ navigationUI: 'hide' });
                else if (ov.webkitRequestFullscreen) ov.webkitRequestFullscreen();
            } catch (e) {}
            qrTieniAcceso();
        }
        function chiudiQr() {
            const ov = document.getElementById('qr-overlay');
            if (ov.classList.contains('hidden')) return;
            ov.classList.add('hidden');
            document.body.style.overflow = '';
            try {
                if (document.fullscreenElement) document.exitFullscreen();
                else if (document.webkitFullscreenElement) document.webkitExitFullscreen();
            } catch (e) {}
            qrLasciaSpegnere();
        }
        // uscendo dallo schermo intero (tasto Esc o gesto indietro) si chiude anche il QR code
        document.addEventListener('fullscreenchange', () => { if (!document.fullscreenElement) chiudiQr(); });
        document.addEventListener('webkitfullscreenchange', () => { if (!document.webkitFullscreenElement) chiudiQr(); });

        // Aprendo "by Mazzarisi" la pagina scorre da sola: mostra le note fino in fondo più due righe
        // vuote; se non ci stanno sullo schermo, almeno fino alla riga dei link (compresa).
        document.getElementById('note-mazzarisi').addEventListener('toggle', function () {
            if (!this.open) return;
            const det = this;
            requestAnimationFrame(() => {
                const riga = parseFloat(getComputedStyle(det).lineHeight) || 18;
                const testa = document.getElementById('main-header').getBoundingClientRect().bottom;
                const r = det.getBoundingClientRect();
                const fineTutto = r.bottom + 2 * riga;
                const fineLink = document.getElementById('note-link').getBoundingClientRect().bottom + 2 * riga;
                const spazio = window.innerHeight - Math.max(0, testa);
                const bersaglio = (fineTutto - r.top <= spazio) ? fineTutto : fineLink;
                const sposta = bersaglio - window.innerHeight;
                if (sposta > 0) window.scrollBy({ top: sposta, behavior: 'smooth' });
            });
        });

        // ---- Cerca, Preferiti, Settimana ----
        // Un piatto è identificato dal nome italiano (minuscolo, senza accenti); i preferiti
        // restano salvati solo su questo dispositivo.
        const PORTATE_DATI = ['Primi', 'Secondi', 'Contorno', 'Frutta'];
        let indicePiatti = null;
        function testoPiatto(h) { const d = document.createElement('div'); d.innerHTML = h || ''; return d.textContent.replace(/\\s+/g, ' ').trim(); }
        function chiavePiatto(s) { return testoPiatto(s).toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').replace(/[’‘`]/g, "'").trim(); }
        function bellaMaiuscola(s) { return (s === s.toUpperCase() && /[A-ZÀ-Ý]/.test(s)) ? s.charAt(0) + s.slice(1).toLowerCase() : s; }
        function oggiIso() { const n = new Date(); return `${n.getFullYear()}-${String(n.getMonth() + 1).padStart(2, '0')}-${String(n.getDate()).padStart(2, '0')}`; }
        function indice() {
            if (indicePiatti) return indicePiatti;
            const m = new Map();
            menuData.forEach((meal, i) => PORTATE_DATI.forEach(p => {
                const it = meal[p + '_it'] || [], en = meal[p + '_en'] || [];
                it.forEach((h, k) => {
                    const chiave = chiavePiatto(h);
                    if (!chiave) return;
                    if (!m.has(chiave)) m.set(chiave, { chiave, chiaveDiz: h.replace(/<\\/?strong>/gi, ''), it: bellaMaiuscola(testoPiatto(h)), en: bellaMaiuscola(testoPiatto(en[k] || h)), delGiorno: /<(strong|b)>/i.test(h), pasti: [] });
                    const voce = m.get(chiave);
                    if (voce.pasti[voce.pasti.length - 1] !== i) voce.pasti.push(i);
                });
            }));
            indicePiatti = m;
            return m;
        }
        function leggiPreferiti() { try { return JSON.parse(localStorage.getItem('imtPreferiti') || '[]'); } catch (e) { return []; } }
        function salvaPreferiti(l) { try { localStorage.setItem('imtPreferiti', JSON.stringify(l)); } catch (e) {} }
        function ePreferito(chiave) { return leggiPreferiti().includes(chiave); }
        function cambiaPreferito(chiave) {
            const l = leggiPreferiti();
            const i = l.indexOf(chiave);
            if (i === -1) l.push(chiave); else l.splice(i, 1);
            salvaPreferiti(l);
            renderMeal(currentIndex, null);
        }
        function nomePiatto(v, l) {
            l = l || currentLang;
            if (l === 'it') return v.it;
            if (l === 'en') return v.en;
            const voce = DIZ_PIATTI[v.chiaveDiz];
            return voce && voce[l] ? testoPiatto(voce[l]) : v.en;
        }
        function dataBreve(i) {
            const meal = menuData[i], it = currentLang === 'it';
            const oggi = oggiIso();
            const dom = new Date(); dom.setDate(dom.getDate() + 1);
            const domani = `${dom.getFullYear()}-${String(dom.getMonth() + 1).padStart(2, '0')}-${String(dom.getDate()).padStart(2, '0')}`;
            let giorno;
            if (meal.date === oggi) giorno = tx('oggi', 'today', "aujourd'hui", "hoy", "heute","σήμερα", "اليوم",  "今天");
            else if (meal.date === domani) giorno = tx('domani', 'tomorrow', "demain", "mañana", "morgen","αύριο", "غداً",  "明天");
            else giorno = new Date(meal.date + 'T12:00:00').toLocaleDateString(loc(), { weekday: 'short', day: 'numeric', month: 'short' });
            const pranzo = meal.type.toLowerCase() === 'pranzo';
            return giorno + tx(pranzo ? ' a pranzo' : ' a cena', pranzo ? ', lunch' : ', dinner', pranzo ? ', déjeuner' : ', dîner', pranzo ? ', almuerzo' : ', cena', pranzo ? ', Mittagessen' : ', Abendessen',pranzo ? ', μεσημεριανό' : ', δείπνο', pranzo ? '، الغداء' : '، العشاء',  pranzo ? ' 午餐' : ' 晚餐');
        }
        function vaiAPasto(i) {
            chiudiPannello();
            renderMeal(i, null);
            window.scrollTo({ top: 0, behavior: 'smooth' });
        }
        function primoPastoDaOggi() {
            const i = menuData.findIndex(m => m.date >= oggiIso());
            return i === -1 ? menuData.length : i;
        }
        function apriPannello(titolo) {
            document.getElementById('pannello-titolo').textContent = titolo;
            const corpo = document.getElementById('pannello-corpo');
            corpo.innerHTML = '';
            document.getElementById('pannello-overlay').classList.remove('hidden');
            return corpo;
        }
        function chiudiPannello() { document.getElementById('pannello-overlay').classList.add('hidden'); }

        // Un piatto con stellina e prossime date (tocca una data per aprire quel pasto)
        function rigaPiatto(v, inizio) {
            const it = currentLang === 'it';
            const riga = document.createElement('div'); riga.className = 'piatto-ris';
            const stella = document.createElement('button');
            const pref = ePreferito(v.chiave);
            stella.className = 'stella' + (pref ? ' on' : '');
            stella.textContent = pref ? '★' : '☆';
            stella.title = pref ? (tx('Togli dai preferiti', 'Remove from favourites', "Retirer des favoris", "Quitar de favoritos", "Aus Favoriten entfernen","Αφαίρεση από τα αγαπημένα", "إزالة من المفضلة",  "从收藏中移除")) : (tx('Aggiungi ai preferiti', 'Add to favourites', "Ajouter aux favoris", "Añadir a favoritos", "Zu Favoriten hinzufügen","Προσθήκη στα αγαπημένα", "أضف إلى المفضلة",  "加入收藏"));
            stella.onclick = () => {
                cambiaPreferito(v.chiave);
                const ora = ePreferito(v.chiave);
                stella.className = 'stella' + (ora ? ' on' : ''); stella.textContent = ora ? '★' : '☆';
            };
            const testo = document.createElement('div');
            const nome = document.createElement('div');
            nome.className = 'piatto-nome' + (v.delGiorno ? '' : ' fisso');
            nome.textContent = nomePiatto(v);
            const date = document.createElement('div'); date.className = 'piatto-date';
            const prossimi = v.pasti.filter(i => i >= inizio);
            if (!v.delGiorno && prossimi.length > 6) {
                date.textContent = tx("Alternativa fissa: c'è a ogni pasto.", 'Fixed alternative: available at every meal.', 'Plat fixe : disponible à chaque repas.', 'Plato fijo: disponible en cada comida.', 'Feste Alternative: bei jeder Mahlzeit.',"Σταθερό πιάτο: υπάρχει σε κάθε γεύμα.", "طبق ثابت: متوفر في كل وجبة.",  '固定菜品：每餐都有。');
            } else if (!prossimi.length) {
                date.textContent = tx('Non più in programma in questa stagione.', 'No longer scheduled this season.', "Plus au programme cette saison.", "Ya no está previsto esta temporada.", "In dieser Saison nicht mehr geplant.","Δεν προβλέπεται πια αυτή τη σεζόν.", "لم يعد مقرراً هذا الموسم.",  "本季不再供应。");
            } else {
                prossimi.slice(0, 8).forEach((i, k) => {
                    if (k) date.appendChild(document.createTextNode(' · '));
                    const a = document.createElement('a'); a.textContent = dataBreve(i); a.onclick = () => vaiAPasto(i);
                    date.appendChild(a);
                });
                if (prossimi.length > 8) date.appendChild(document.createTextNode(tx(` · e altre ${prossimi.length - 8} volte`, ` · and ${prossimi.length - 8} more`, ` · et ${prossimi.length - 8} autres fois`, ` · y ${prossimi.length - 8} veces más`, ` · und ${prossimi.length - 8} weitere Male`,` · και άλλες ${prossimi.length - 8} φορές`, ` · و${prossimi.length - 8} مرات أخرى`,  ` · 另有${prossimi.length - 8}次`)));
            }
            testo.appendChild(nome); testo.appendChild(date);
            riga.appendChild(stella); riga.appendChild(testo);
            return riga;
        }

        function apriCerca() {
            const it = currentLang === 'it';
            const corpo = apriPannello(tx('Cerca un piatto', 'Find a dish', "Rechercher un plat", "Buscar un plato", "Gericht suchen","Αναζήτηση πιάτου", "ابحث عن طبق",  "搜索菜品"));
            const input = document.createElement('input');
            input.type = 'search'; input.className = 'cerca-input'; input.autocomplete = 'off';
            input.placeholder = tx('Scrivi un piatto, per esempio pizza', 'Type a dish, e.g. pizza', "Tapez un plat, par exemple pizza", "Escribe un plato, por ejemplo pizza", "Gericht eingeben, z. B. Pizza","Γράψε ένα πιάτο, π.χ. πίτσα", "اكتب اسم طبق، مثلاً بيتزا",  "输入菜名，例如 披萨");
            const nota = document.createElement('div'); nota.className = 'pannello-nota';
            nota.textContent = tx('Tocca una data per aprire quel pasto, la stellina per aggiungere il piatto ai preferiti.', 'Tap a date to open that meal, the star to add the dish to your favourites.', "Touchez une date pour ouvrir ce repas, l'étoile pour ajouter le plat aux favoris.", "Toca una fecha para abrir esa comida y la estrella para añadir el plato a favoritos.", "Tippe auf ein Datum, um die Mahlzeit zu öffnen, auf den Stern für die Favoriten.","Πάτησε μια ημερομηνία για να ανοίξεις το γεύμα, το αστέρι για να προσθέσεις το πιάτο στα αγαπημένα.", "اضغط تاريخاً لفتح تلك الوجبة، واضغط النجمة لإضافة الطبق إلى المفضلة.",  "点日期打开该餐，点星号把菜品加入收藏。");
            const ris = document.createElement('div');
            corpo.appendChild(input); corpo.appendChild(nota); corpo.appendChild(ris);
            const inizio = primoPastoDaOggi();
            input.oninput = () => {
                ris.innerHTML = '';
                const q = chiavePiatto(input.value);
                if (q.length < 2) return;
                const trovati = [...indice().values()].filter(v => v.chiave.includes(q) || chiavePiatto(v.en).includes(q) || chiavePiatto(nomePiatto(v)).includes(q));
                trovati.sort((a, b) => {
                    const pa = a.pasti.find(i => i >= inizio), pb = b.pasti.find(i => i >= inizio);
                    return (pa === undefined ? 1e9 : pa) - (pb === undefined ? 1e9 : pb) || nomePiatto(a).localeCompare(nomePiatto(b));
                });
                if (!trovati.length) { ris.textContent = tx('Nessun piatto trovato.', 'No dishes found.', "Aucun plat trouvé.", "Ningún plato encontrado.", "Kein Gericht gefunden.","Δεν βρέθηκαν πιάτα.", "لم يتم العثور على أطباق.",  "未找到菜品。"); return; }
                trovati.slice(0, 40).forEach(v => ris.appendChild(rigaPiatto(v, inizio)));
            };
            input.onkeydown = e => { if (e.key === 'Escape') chiudiPannello(); };
            input.focus();
        }

        function apriPreferiti() {
            const it = currentLang === 'it';
            const corpo = apriPannello(tx('I tuoi piatti preferiti', 'Your favourite dishes', "Vos plats favoris", "Tus platos favoritos", "Deine Lieblingsgerichte","Τα αγαπημένα σου πιάτα", "أطباقك المفضلة",  "我收藏的菜品"));
            const idx = indice(), inizio = primoPastoDaOggi();
            const voci = leggiPreferiti().map(k => idx.get(k)).filter(Boolean);
            const nota = document.createElement('div'); nota.className = 'pannello-nota';
            nota.textContent = voci.length
                ? (tx('Nel menu i preferiti sono evidenziati con ⭐. Tocca la stellina per toglierne uno, una data per aprire quel pasto.', 'Favourites are highlighted with ⭐ in the menu. Tap the star to remove one, a date to open that meal.', "Dans le menu, les favoris sont marqués d'une ⭐. Touchez l'étoile pour en retirer un, une date pour ouvrir ce repas.", "En el menú los favoritos llevan ⭐. Toca la estrella para quitar uno y una fecha para abrir esa comida.", "Im Menü sind Favoriten mit ⭐ markiert. Tippe auf den Stern zum Entfernen, auf ein Datum zum Öffnen.","Στο μενού τα αγαπημένα έχουν ⭐. Πάτησε το αστέρι για αφαίρεση, μια ημερομηνία για να ανοίξεις το γεύμα.", "في القائمة تظهر المفضلة مع ⭐. اضغط النجمة لإزالة طبق، واضغط تاريخاً لفتح تلك الوجبة.",  "菜单中收藏的菜品带⭐。点星号可取消，点日期打开该餐。"))
                : (tx('Non hai ancora preferiti. Usa 🔍 Cerca, trova un piatto e tocca la stellina ☆ accanto al nome.', 'No favourites yet. Use 🔍 Find, look up a dish and tap the star ☆ next to its name.', "Pas encore de favoris. Utilisez 🔍 Rechercher, trouvez un plat et touchez l'étoile ☆ à côté du nom.", "Aún no tienes favoritos. Usa 🔍 Buscar, encuentra un plato y toca la estrella ☆ junto al nombre.", "Noch keine Favoriten. Nutze 🔍 Suchen, finde ein Gericht und tippe auf den Stern ☆ neben dem Namen.","Δεν έχεις ακόμη αγαπημένα. Πάτησε 🔍 Αναζήτηση, βρες ένα πιάτο και πάτησε το αστέρι ☆ δίπλα στο όνομα.", "لا توجد مفضلة بعد. استخدم 🔍 بحث، ابحث عن طبق واضغط النجمة ☆ بجانب اسمه.",  "还没有收藏。用 🔍 搜索 找到菜品，点名称旁的星号 ☆。"));
            corpo.appendChild(nota);
            voci.forEach(v => corpo.appendChild(rigaPiatto(v, inizio)));
            if (!voci.length) {
                const b = document.createElement('button'); b.className = 'share-action'; b.textContent = tx('🔍 Cerca un piatto', '🔍 Find a dish', "🔍 Rechercher un plat", "🔍 Buscar un plato", "🔍 Gericht suchen","🔍 Αναζήτηση πιάτου", "🔍 ابحث عن طبق",  "🔍 搜索菜品");
                b.onclick = apriCerca; corpo.appendChild(b);
            }
        }

        // Riga gialla sotto i pulsanti: il prossimo pasto (da oggi) con un piatto preferito
        function aggiornaAvvisoPref() {
            const box = document.getElementById('avviso-pref');
            const pref = leggiPreferiti();
            box.classList.add('hidden');
            if (!pref.length) return;
            const idx = indice(), inizio = primoPastoDaOggi();
            let meglio = -1;
            pref.forEach(k => { const v = idx.get(k); if (!v) return; const p = v.pasti.find(i => i >= inizio); if (p !== undefined && (meglio === -1 || p < meglio)) meglio = p; });
            if (meglio === -1) return;
            const nomi = pref.map(k => idx.get(k)).filter(v => v && v.pasti.includes(meglio)).map(nomePiatto);
            box.textContent = '⭐ ' + nomi.join(', ') + ': ' + dataBreve(meglio);
            box.onclick = () => vaiAPasto(meglio);
            box.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); vaiAPasto(meglio); } };
            box.classList.remove('hidden');
        }

        function aggiornaStrumenti() {
            const it = currentLang === 'it';
            document.getElementById('btn-cerca').textContent = tx('🔍 Cerca', '🔍 Find', "🔍 Rechercher", "🔍 Buscar", "🔍 Suchen","🔍 Αναζήτηση", "🔍 بحث",  "🔍 搜索");
            document.getElementById('btn-preferiti').textContent = tx('⭐ Preferiti', '⭐ Favourites', "⭐ Favoris", "⭐ Favoritos", "⭐ Favoriten","⭐ Αγαπημένα", "⭐ المفضلة",  "⭐ 收藏");
            document.getElementById('btn-settimana').textContent = tx('📅 Settimana', '📅 Week', "📅 Semaine", "📅 Semana", "📅 Woche","📅 Εβδομάδα", "📅 الأسبوع",  "📅 本周");
            aggiornaAvvisoPref();
            if (typeof codaMostra === 'function' && codaUltimoControllo) codaMostra();
        }

        // Vista settimana: da lunedì a domenica, piatti del giorno di pranzo e cena
        let lunediSettimana = null;
        function lunediDi(iso) { const d = new Date(iso + 'T12:00:00'); d.setDate(d.getDate() - ((d.getDay() + 6) % 7)); return d; }
        function isoDi(d) { return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; }
        function apriSettimana() {
            lunediSettimana = lunediDi(menuData[currentIndex].date);
            disegnaSettimana();
        }
        function cambiaSettimana(passo) { lunediSettimana.setDate(lunediSettimana.getDate() + 7 * passo); disegnaSettimana(); }
        function disegnaSettimana() {
            const it = currentLang === 'it', lc = loc();
            const corpo = apriPannello(tx('Menu della settimana', 'Weekly menu', "Menu de la semaine", "Menú de la semana", "Wochenmenü","Μενού εβδομάδας", "قائمة الأسبوع",  "本周菜单"));
            const giorni = [...Array(7)].map((_, k) => { const d = new Date(lunediSettimana); d.setDate(d.getDate() + k); return d; });
            const primo = isoDi(giorni[0]), ultimo = isoDi(giorni[6]);
            const nav = document.createElement('div'); nav.className = 'sett-nav';
            const prima = document.createElement('button'); prima.innerHTML = '&#9664;'; prima.onclick = () => cambiaSettimana(-1);
            prima.disabled = !menuData.some(m => m.date < primo);
            const dopo = document.createElement('button'); dopo.innerHTML = '&#9654;'; dopo.onclick = () => cambiaSettimana(1);
            dopo.disabled = !menuData.some(m => m.date > ultimo);
            const etichetta = document.createElement('span');
            const fmt = { day: 'numeric', month: 'long' };
            etichetta.textContent = giorni[0].toLocaleDateString(lc, fmt) + ' – ' + giorni[6].toLocaleDateString(lc, fmt);
            nav.appendChild(prima); nav.appendChild(etichetta); nav.appendChild(dopo);
            corpo.appendChild(nav);
            const pref = leggiPreferiti(), oggi = oggiIso();
            const lista = document.createElement('div'); lista.className = 'sett-lista';
            giorni.forEach(d => {
                const iso = isoDi(d);
                const g = document.createElement('div'); g.className = 'sett-giorno' + (iso === oggi ? ' oggi' : '');
                const data = document.createElement('div'); data.className = 'sett-data';
                const testoData = d.toLocaleDateString(lc, { weekday: 'short', day: 'numeric' });
                data.textContent = testoData.charAt(0).toUpperCase() + testoData.slice(1);
                g.appendChild(data);
                ['pranzo', 'cena'].forEach(tipo => {
                    const box = document.createElement('div'); box.className = 'sett-pasto';
                    const etichetta = tipo === 'pranzo' ? tx('Pranzo', 'Lunch', 'Déjeuner', 'Almuerzo', 'Mittagessen',"Μεσημεριανό", "الغداء",  '午餐') : tx('Cena', 'Dinner', 'Dîner', 'Cena', 'Abendessen',"Δείπνο", "العشاء",  '晚餐');
                    let html = `<div class="sett-tipo ${tipo}">${etichetta}</div>`;
                    const i = menuData.findIndex(m => m.date === iso && m.type.toLowerCase() === tipo);
                    if (i === -1) { box.innerHTML = html + '<div class="sett-vuoto">—</div>'; box.style.cursor = 'default'; g.appendChild(box); return; }
                    const meal = menuData[i];
                    const righe = [];
                    PORTATE_DATI.forEach(p => {
                        const voci = meal[p + '_it'] || [], trad = piatti(meal, p);
                        voci.forEach((h, k) => {
                            if (!/<(strong|b)>/i.test(h)) return;
                            const nome = bellaMaiuscola(testoPiatto(trad[k] || h)).replace(/</g, '&lt;');
                            const pr = pref.includes(chiavePiatto(h));
                            righe.push(`<div class="sett-piatto${pr ? ' pref' : ''}">${nome}${pr ? ' ⭐' : ''}</div>`);
                        });
                    });
                    box.innerHTML = html + (righe.length ? righe.join('') : `<div class="sett-vuoto">${tx('solo alternative fisse', 'fixed alternatives only', "seulement les plats fixes", "solo platos fijos", "nur feste Alternativen","μόνο σταθερά πιάτα", "أطباق ثابتة فقط",  "仅固定菜品")}</div>`);
                    if (i === currentIndex) box.classList.add('attuale');
                    box.title = tx('Apri questo pasto', 'Open this meal', "Ouvrir ce repas", "Abrir esta comida", "Diese Mahlzeit öffnen","Άνοιγμα γεύματος", "افتح هذه الوجبة",  "打开这一餐");
                    box.onclick = () => vaiAPasto(i);
                    g.appendChild(box);
                });
                lista.appendChild(g);
            });
            corpo.appendChild(lista);
            const nota = document.createElement('div'); nota.className = 'pannello-nota';
            nota.textContent = tx('Solo i piatti del giorno; le alternative fisse ci sono sempre. Tocca un pasto per aprirlo.', 'Daily dishes only; the fixed alternatives are always available. Tap a meal to open it.', "Seulement les plats du jour ; les plats fixes sont toujours disponibles. Touchez un repas pour l’ouvrir.", "Solo los platos del día; los platos fijos están siempre. Toca una comida para abrirla.", "Nur die Tagesgerichte; die festen Alternativen gibt es immer. Tippe auf eine Mahlzeit, um sie zu öffnen.","Μόνο τα πιάτα της ημέρας· τα σταθερά πιάτα υπάρχουν πάντα. Πάτησε ένα γεύμα για να το ανοίξεις.", "أطباق اليوم فقط؛ الأطباق الثابتة متوفرة دائماً. اضغط على وجبة لفتحها.",  "仅显示每日菜品；固定菜品每天都有。点一餐即可打开。");
            corpo.appendChild(nota);
        }

        function chiudiCondivisione() {
            document.getElementById('share-overlay').classList.add('hidden');
        }

        async function condividiLink() {
            try {
                await navigator.share({ title: 'IMT - Menu', text: testiCondivisione().testo, url: PAGINA_URL });
            } catch (e) {
                if (e && e.name !== 'AbortError') copiaLink();
            }
        }

        async function copiaLink() {
            const t = testiCondivisione();
            try {
                await navigator.clipboard.writeText(PAGINA_URL);
                mostraMsgCondivisione(t.copiato);
            } catch (e) {
                const campo = document.createElement('textarea');
                campo.value = PAGINA_URL; campo.setAttribute('readonly', ''); campo.style.position = 'fixed'; campo.style.opacity = '0';
                document.body.appendChild(campo); campo.select();
                let ok = false;
                try { ok = document.execCommand('copy'); } catch (e2) {}
                campo.remove();
                mostraMsgCondivisione(ok ? t.copiato : t.nonCopiato + PAGINA_URL);
            }
        }

        async function aggiungiHome() {
            const t = testiCondivisione();
            if (isApp()) { document.getElementById('share-help').textContent = t.giaApp; return; }
            if (promptInstallazione) {
                const p = promptInstallazione;
                promptInstallazione = null;
                p.prompt();
                try { const scelta = await p.userChoice; if (scelta.outcome === 'accepted') mostraMsgCondivisione(t.installata); } catch (e) {}
                return;
            }
            document.getElementById('share-help').innerHTML = (ISTRUZIONI_HOME[currentLang] || ISTRUZIONI_HOME.en)[piattaforma()];
        }

        window.onload = () => {
            // lingua: quella della sessione, altrimenti quella usata l'ultima volta su questo dispositivo
            const linguaIniziale = sessionStorage.getItem('savedLang') || leggiLingua();
            if (LINGUE.includes(linguaIniziale)) currentLang = linguaIniziale;
            aggiornaTitoloOggi();
            let animToPlay = null;
            if (sessionStorage.getItem('justToggled')) { animToPlay = 'lang'; sessionStorage.removeItem('justToggled'); }
            let startIdx = getInitialMealIndex();
            const savedDate = sessionStorage.getItem('savedDate'); const savedType = sessionStorage.getItem('savedType');
            if (savedDate && savedType) {
                let foundIndex = menuData.findIndex(m => m.date === savedDate && m.type === savedType);
                if (foundIndex !== -1) startIdx = foundIndex;
                sessionStorage.removeItem('savedDate'); sessionStorage.removeItem('savedType');
            }
            currentIndex = startIdx; renderMeal(currentIndex, animToPlay);
            aggiornaBandiere();
            contatoreAvvia();
            if ('serviceWorker' in navigator && location.protocol === 'https:') {
                navigator.serviceWorker.register('sw.js').catch(() => {});
            }
        };
    </script>
</body>
</html>
"""

    if prova_audio:
        oggi = datetime.now().strftime('%Y-%m-%d')
        primo = next((b for b in blocks if b['date'] >= oggi), blocks[0])
        genera_audio(base, [primo], prova=True)
        print('Prova finita: pagina e altri audio non toccati. Se va bene, doppio clic su Genera-Audio.bat.')
        return

    impronte_manuale = {}
    if audio and VOCI_ATTIVE:
        genera_audio(base, blocks)
        if MANUALE_VOCE:
            impronte_manuale = genera_audio_manuale(base)

    # PDF veri (avviso QR, giorni, settimane): l'impronta tiene conto solo delle parti della pagina
    # che disegnano i fogli (righe con "pdf" o "qr", funzioni dei fogli e delle lingue), così
    # le modifiche al resto della pagina non costringono a rifare e ricaricare tutti i PDF
    righe_foglio = [r for r in html_template.splitlines() if 'pdf' in r.lower() or 'qr' in r.lower()]
    def tratto(inizio, fine):
        a = html_template.find(inizio); b = html_template.find(fine, a + 1)
        return html_template[a:b] if a >= 0 and b > a else html_template
    parti_fogli = ('\n'.join(righe_foglio)
                   + tratto('// ---- Lingue:', '// Scelta della lingua')
                   + tratto('// mostra un foglio A4 nella pagina', 'function scalaPdf()')
                   + tratto('// ---- Cerca, Preferiti, Settimana ----', 'function leggiPreferiti()'))
    pdf_extra = assegna_pdf_extra(blocks, hashlib.sha1((parti_fogli + PAGINA_URL).encode('utf-8')).hexdigest(), diz_piatti)

    contatore_url = CONTATORE_URL.strip().rstrip('/')
    html_code = (html_template.replace('__CONTATORE_URL__', contatore_url)
                 .replace('__QR_SVG__', qr_svg(PAGINA_URL))
                 .replace('__BTN_MANUALE__', BTN_MANUALE if MANUALE_VOCE else '')
                 .replace('__MANUALE_IT__', 'Manuale-IT.mp3?v=' + impronte_manuale.get('it', '0'))
                 .replace('__MANUALE_EN__', 'Manuale-EN.mp3?v=' + impronte_manuale.get('en', '0'))
                 .replace('__PAGINA_URL__', PAGINA_URL)
                 .replace('__CARTELLA_URL__', CARTELLA_URL)
                 .replace('__PDF_EXTRA__', json.dumps(pdf_extra))
                 .replace('__VOCI_ATTIVE__', 'true' if VOCI_ATTIVE else 'false')
                 .replace('__CREDITI_VOCI__', CREDITI_VOCI if VOCI_ATTIVE else '')
                 .replace('__DIZ_PIATTI__', json.dumps(diz_piatti, ensure_ascii=False))
                 .replace('__JSON_DATA__', json.dumps(blocks)))

    # prima scrittura (serve a Playwright per stampare i fogli), poi la versione
    # definitiva che dice alla pagina se i PDF sono pronti
    with open(file_output, 'w', encoding='utf-8') as f:
        f.write(html_code.replace('__PDF_DISPONIBILI__', 'false'))
    pdf_pronti = genera_pdf(base, file_output, lavori_pdf(blocks, pdf_extra))
    with open(file_output, 'w', encoding='utf-8') as f:
        f.write(html_code.replace('__PDF_DISPONIBILI__', 'true' if pdf_pronti else 'false'))

    prepara_icone(base)
    scrivi_file_app(base, datetime.now().strftime('%Y%m%d%H%M%S'))

    print(f"Generati {len(blocks)} menu per {len(pasti_per_data)} giorni: {file_output.name}, {file_siri.name}, manifest.webmanifest, sw.js.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Genera HTML e JSON Siri dai menu Excel')
    parser.add_argument('--input', help='File Excel da utilizzare')
    parser.add_argument('--traduci', action='store_true', help='Traduci online i nuovi piatti mancanti dal dizionario')
    parser.add_argument('--senza-audio', action='store_true', help='Non genera né aggiorna i file audio della lettura')
    parser.add_argument('--prova-audio', action='store_true',
                        help='Genera solo l’audio italiano e inglese del primo pasto da oggi, per controllo')
    args = parser.parse_args()
    genera_html(args.input, args.traduci, audio=not args.senza_audio, prova_audio=args.prova_audio)
