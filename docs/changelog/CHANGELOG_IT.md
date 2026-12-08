# Registro delle modifiche

## 0.10.1

* **Rimuovere il rumore di fondo da una ripresa registrata:** una ripresa salvata ha un selettore **Originale | Senza
  rumore** accanto ad **Ascolta**. **Senza rumore** usa una copia senza il rumore di fondo per l'addestramento, la clip
  di riferimento e Parla; **Originale** riporta la registrazione com'era. Il rumore viene rimosso mentre registri
  (DPDFNet2 di Ceva, basato su DeepFilterNet, un modello da 10 MB che gira sul processore), così la copia è pronta
  appena ti fermi, anche su un computer senza scheda grafica. Se cambi mentre la ripresa è in riproduzione, l'ascolto
  prosegue dallo stesso punto, così è facile confrontare le due. Il componente facoltativo **Rimozione del rumore
  migliore** in Impostazioni > Moduli dà copie più pulite (Inworld Voice Isolator), create la prima volta che premi
  **Senza rumore**. Questa versione richiede un aggiornamento dell'installazione.
  Su macOS 13 funziona solo **Rimozione del rumore migliore**, perché DPDFNet2 richiede macOS 14.
* **Il parlato generato è contrassegnato come creato dall'IA:** tutto il parlato che generano Parla, Libro, Modifica e
  Design (anche tramite l'API e MCP) porta una filigrana non udibile (Perth di Resemble AI), e i suoi file un tag
  «AI-generated with Mimvox», che resta nelle esportazioni e nei video.
* **L'addestramento non viene più fermato per mancanza di memoria quando ce n'è in abbondanza:** su Linux un breve
  blocco, per esempio mentre un addestramento salva i progressi, contava come memoria insufficiente anche con gran parte
  della RAM libera. Ora Mimvox ferma un modello solo quando il computer deve anche rileggere memoria dal disco.
* **OmniVoice può usare una nuova voce su schede come la GTX 1650:** lì il controllo di una nuova clip di riferimento
  falliva, perché i pesi a mezza precisione di Whisper danno risultati non validi su queste schede. Ora Whisper viene
  rieseguito a precisione piena e la mantiene per il resto della sessione.
* **MCP elenca i modelli:** il nuovo strumento `list_models` restituisce ogni modello di clonazione vocale installato
  con le sue lingue e i segni vocali che usa. Gli strumenti per i libri e per Ripronuncia indicano che i segni
  funzionano anche lì, e ora gli strumenti chiamano Redub come l'app: Edit (Modifica).
* **Cambiare la lingua dell'app cambia tutti i testi in una volta:** le schede di registrazione si ricaricano nella
  nuova lingua, le vecchie righe di errore spariscono e i passaggi del setup mostrano i loro nomi nella nuova lingua.
* **Auto torna nell'elenco dei modelli di Parla per l'ucraino:** con HolosTTS installato, l'elenco mostrava HolosTTS ma
  non Auto.
* **I testi restano lontani dai bordi:** una parte di registrazione con un titolo su due righe ha spazio sopra e sotto,
  e il pulsante di esportazione della scheda Risultati di Parla resta dentro la scheda in ogni lingua.

## 0.10.0

* **L'app in 15 lingue:** un pulsante con la bandiera nella barra superiore sceglie la lingua: inglese, ucraino, russo,
  tedesco, francese, spagnolo, italiano, giapponese, cinese semplificato, portoghese brasiliano, coreano, hindi, turco,
  polacco e indonesiano. Al primo avvio viene scelta la lingua del sistema. Ogni schermata la segue: il setup, Voce,
  Parla, Libro, Modifica, Design, Impostazioni, il lettore, gli aggiornamenti, le finestre dei file, i messaggi di
  errore e i messaggi del motore vocale stesso (errori, passaggi del setup, note di registrazione, livelli di lettura e
  preset). Le descrizioni di Design per VoxCPM2 restano in inglese, perché le legge il modello. I client dell'API e di
  MCP restano in inglese, a meno che non chiedano un'altra lingua con `engine.language`.
* **Note di rilascio nella tua lingua:** la finestra Aggiornamenti e la proposta di aggiornamento mostrano le note di
  ogni versione nella lingua dell'app.
* **Voce del menu e richiesta del microfono tradotte:** la voce dell'app nel menu di Linux e la domanda di macOS per
  l'accesso al microfono seguono la lingua del sistema nelle stesse 15 lingue.
* **Il README in 15 lingue,** ognuno con i propri pulsanti di download; una barra delle lingue sotto il titolo passa
  dall'una all'altra.
* **Ogni testo entra nella finestra più piccola:** in tutte le 15 lingue a 1040×620, i titoli delle modalità di
  Modifica vanno a capo su due righe invece di invadere la scheda successiva, Libro tiene in vista i pulsanti Leggi il
  libro e Pausa (la parte delle voci scorre), il menu delle lingue scorre invece di uscire dalla finestra, il menu di
  esportazione mostra tutti i controlli delle foto e i testi che venivano tagliati con «…» ora vanno a capo. Un test
  controlla ogni schermata in ogni lingua a quella dimensione.
* **Segni vocali per ogni modello:** scrivi `[laugh]`, `[sigh]`, `[oh]`, `[ah]` o `[hmm]` per un suono, `[whisper]`,
  `[shout]`, `[sad]`, `[happy]` o `[angry]` per leggere il resto della frase in quello stile, e `[slow]` o `[fast]` per
  la sua velocità. Il pulsante **Segni** in Parla li inserisce e dice quali gruppi il modello scelto non usa e quale
  modello invece li usa; sono evidenziati nel testo, e una riga sotto elenca i segni che il modello ignora. Gli stessi
  segni funzionano in Libro, Modifica, nell'API e in MCP ([#213](https://github.com/tarpetos/mimvox/issues/213)).
* **Una guida in Parla:** **Come funzionano i segni**, nell'elenco dei Segni, spiega i segni, l'accento delle parole
  (`+` prima della vocale accentata) e i fonemi di OmniVoice, con un esempio per ciascuno; la sua freccia riporta
  all'elenco. Il conteggio delle parole e la durata del parlato sono passati alla riga sotto la casella di testo e
  **Apri file di testo** è diventato un'icona, così la riga sopra il testo entra in ogni lingua.
* **Parla si accorge del testo in un'altra lingua:** quando il testo sembra in una lingua diversa da quella scelta, una
  riga sotto **Lingua** lo segnala, e **Cambia** sceglie la lingua del testo.
* **Quattro schede:** Voce (Registra e Addestra dietro un selettore «1 Registra | 2 Addestra», con l'avanzamento
  dell'addestramento sulla scheda), Parla, Modifica (prima Redub), Design; le schede sono larghe quanto i loro nomi in
  ogni lingua.
* **Un video si riproduce nella barra del lettore:** la sua immagine è una miniatura accanto al titolo in ogni
  schermata. Un clic la mostra in grande, dove un clic mette in pausa o riprende; Esc, un clic accanto o un'altra
  scheda la rimettono al suo posto. Un doppio clic (o il pulsante dello schermo intero) mostra solo l'immagine su tutto
  lo schermo; Esc ne esce.
* **Volume nella barra del lettore:** un cursore e un pulsante per disattivare l'audio; il livello viene conservato
  per il prossimo avvio.
* **I messaggi non coprono più i pulsanti:** ora un messaggio compare sotto la barra superiore; prima copriva per
  qualche secondo Genera e gli altri pulsanti in fondo a una schermata.
* **Modifica senza voce:** la riga che ti chiede di aggiungere una voce va a capo invece di finire sotto il pulsante
  principale.
* **La modalità Libro resta rapida con i libri lunghi:** vengono costruiti solo i capitoli vicini alla parte visibile
  dell'elenco, e l'hash dei capitoli di un libro letto non viene più ricalcolato a ogni ridisegno. Con un libro di 46
  capitoli, ridisegnare Parla richiede 0,85 ms invece di 1,3-2,1 ms, e il puntatore che ci si muove sopra 0,35 ms per
  fotogramma invece di 0,5. Le build di sviluppo compilano le dipendenze ottimizzate, il che le rende circa tre volte
  più veloci.
* **Un Mac carico fa girare i modelli invece di fermarli:** con molti programmi aperti, macOS sposta la loro memoria
  inattiva nello swap mentre un modello si carica, e per questo Mimvox fermava OmniVoice con il 30% della RAM
  disponibile, così niente poteva parlare. Ora un modello viene fermato solo quando il Mac rilegge la memoria dallo
  swap, che è il momento in cui rallenta. Su un Mac da 24 GB con Chrome, Telegram e Cursor aperti, OmniVoice torna a
  parlare; accanto a un programma che tiene occupati 13 GB viene comunque fermato entro un secondo.
