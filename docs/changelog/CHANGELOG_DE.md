# Änderungsprotokoll

## 0.10.0

* **Die App in 15 Sprachen:** Eine Flaggen-Schaltfläche in der oberen Leiste wählt die Sprache: Englisch, Ukrainisch,
  Russisch, Deutsch, Französisch, Spanisch, Italienisch, Japanisch, vereinfachtes Chinesisch, brasilianisches
  Portugiesisch, Koreanisch, Hindi, Türkisch, Polnisch und Indonesisch. Beim ersten Start wird die Sprache des Systems
  gewählt. Jeder Bildschirm folgt ihr: Einrichtung, „Stimme“, „Sprechen“, „Buch“, „Bearbeitung“, „Gestaltung“,
  „Einstellungen“, der Player, Updates, Dateidialoge, Fehlermeldungen und die eigenen Meldungen der Sprach-Engine
  (Fehler, Einrichtungsschritte, Aufnahmehinweise, Lesestufen und Vorlagen). Die Beschreibungen in „Gestaltung“ für
  VoxCPM2 bleiben auf Englisch, da das Modell sie liest. API- und MCP-Clients erhalten Englisch, sofern sie nicht mit
  `engine.language` eine andere Sprache anfordern.
* **Versionshinweise in Ihrer Sprache:** Das Fenster „Updates“ und das Update-Angebot zeigen die Hinweise jeder
  Version in der Sprache der App.
* **Menüeintrag und Mikrofonabfrage übersetzt:** Der Eintrag der App im Linux-Menü und die Frage von macOS nach dem
  Mikrofonzugriff folgen der Systemsprache in denselben 15 Sprachen.
* **Die README in 15 Sprachen,** jede mit eigenen Download-Schaltflächen; eine Sprachleiste unter dem Titel wechselt
  zwischen ihnen.
* **Jeder Text passt ins kleinste Fenster:** In allen 15 Sprachen bei 1040×620 brechen die Modustitel in
  „Bearbeitung“ auf zwei Zeilen um, statt in die nächste Karte zu laufen, „Buch“ behält die Schaltflächen „Buch
  vorlesen“ und „Pausieren“ im Blick (der Bereich mit den Stimmen scrollt), das Sprachmenü scrollt, statt über das
  Fenster hinauszuragen, das Exportmenü zeigt alle Fotoeinstellungen, und Texte, die mit „…“ abgeschnitten wurden,
  brechen jetzt um. Ein Test prüft jeden Bildschirm in jeder Sprache in dieser Größe.
* **Sprechmarken für jedes Modell:** Schreiben Sie `[laugh]`, `[sigh]`, `[oh]`, `[ah]` oder `[hmm]` für einen Laut,
  `[whisper]`, `[shout]`, `[sad]`, `[happy]` oder `[angry]`, damit der Rest des Satzes in diesem Stil gelesen wird,
  und `[slow]` oder `[fast]` für sein Tempo. Die Schaltfläche **Marken** in „Sprechen“ fügt sie ein und sagt, welche
  Gruppen das gewählte Modell nicht nutzt und welches Modell sie nutzt; im Text sind sie hervorgehoben, und eine Zeile
  darunter nennt die Marken, die das Modell auslässt. Dieselben Marken funktionieren in „Buch“, „Bearbeitung“, der API
  und MCP ([#213](https://github.com/tarpetos/mimvox/issues/213)).
* **Eine Anleitung in „Sprechen“:** **So funktionieren Marken** in der Markenliste erklärt Sprechmarken, die Betonung
  (`+` vor dem betonten Vokal) und OmniVoice-Phoneme, mit je einem Beispiel; ihr Pfeil führt zurück zur Liste.
  Wortanzahl und Sprechdauer stehen jetzt in der Zeile unter dem Textfeld, und **Textdatei öffnen** ist zu einem
  Symbol geworden, sodass die Zeile über dem Text in jeder Sprache passt.
* **„Sprechen“ bemerkt Text in einer anderen Sprache:** Wenn der Text nach einer anderen als der gewählten Sprache
  aussieht, sagt das eine Zeile unter **Sprache**, und **Wechseln** wählt die Sprache des Textes.
* **Vier Reiter:** „Stimme“ („Aufnahme“ und „Training“ hinter einem Umschalter „1 Aufnahme | 2 Training“, der
  Trainingsfortschritt auf dem Reiter), „Sprechen“, „Bearbeitung“ (früher Redub), „Gestaltung“; die Reiter sind in
  jeder Sprache so breit wie ihre Namen.
* **Ein Video läuft in der Player-Leiste:** Sein Bild ist auf jedem Bildschirm ein Vorschaubild neben dem Titel. Ein
  Klick zeigt es groß, wo ein Klick pausiert oder fortsetzt; Esc, ein Klick daneben oder ein anderer Reiter bringt es
  zurück. Ein Doppelklick (oder die Schaltfläche „Vollbild“) zeigt nur das Bild über den ganzen Bildschirm; Esc
  verlässt es.
* **Lautstärke in der Player-Leiste:** ein Regler und eine Stummschalttaste; die Lautstärke bleibt für den nächsten
  Start erhalten.
* **Meldungen verdecken keine Schaltflächen mehr:** Eine Meldung erscheint jetzt unter der oberen Leiste; früher
  verdeckte sie für einige Sekunden „Erzeugen“ und die anderen Schaltflächen unten auf einem Bildschirm.
* **„Bearbeitung“ ohne Stimme:** Die Zeile, die Sie bittet, eine Stimme hinzuzufügen, bricht um, statt unter die
  Hauptschaltfläche zu laufen.
* **Der Modus „Buch“ bleibt bei langen Büchern schnell:** Nur die Kapitel nahe dem sichtbaren Teil der Liste werden
  aufgebaut, und die Kapitel eines gelesenen Buchs werden nicht mehr bei jedem Neuzeichnen neu gehasht. Mit einem Buch
  aus 46 Kapiteln dauert ein Neuzeichnen von „Sprechen“ 0.85 ms statt 1.3 bis 2.1 ms und die Mausbewegung darüber
  0.35 ms pro Frame statt 0.5. Entwicklungs-Builds kompilieren ihre Abhängigkeiten optimiert, wodurch sie etwa dreimal
  so schnell sind.
* **Ein ausgelasteter Mac führt Modelle aus, statt sie zu stoppen:** Mit vielen geöffneten Programmen lagert macOS
  deren ungenutzten Speicher aus, während ein Modell lädt, und Mimvox stoppte deshalb OmniVoice, obwohl 30% des RAM
  verfügbar waren, sodass nichts sprechen konnte. Ein Modell wird jetzt nur gestoppt, wenn der Mac ausgelagerten
  Speicher zurückliest, also wenn er langsamer wird. Auf einem Mac mit 24 GB, auf dem Chrome, Telegram und Cursor
  geöffnet sind, spricht OmniVoice wieder; neben einem Programm, das 13 GB belegt hält, wird es weiterhin innerhalb
  einer Sekunde gestoppt.
