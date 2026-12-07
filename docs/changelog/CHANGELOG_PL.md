# Lista zmian

## 0.10.0

* **Aplikacja w 15 językach:** przycisk z flagą na górnym pasku wybiera język: angielski, ukraiński, rosyjski,
  niemiecki, francuski, hiszpański, włoski, japoński, chiński uproszczony, portugalski brazylijski, koreański, hindi,
  turecki, polski i indonezyjski. Przy pierwszym uruchomieniu wybierany jest język systemu. Stosuje się do niego każdy
  ekran: instalacja, Głos, Mowa, Książka, Montaż, Tworzenie, Ustawienia, odtwarzacz, aktualizacje, okna wyboru plików,
  komunikaty o błędach i własne komunikaty silnika mowy (błędy, kroki instalacji, uwagi do nagrań, poziomy czytania i
  zestawy). Opisy dla VoxCPM2 na ekranie „Tworzenie” zostają po angielsku, bo czyta je model. Klienci API i MCP
  dostają angielski, chyba że poproszą o inny język przez `engine.language`.
* **Informacje o wydaniu w twoim języku:** okno Aktualizacje i propozycja aktualizacji pokazują informacje o każdej
  wersji w języku aplikacji.
* **Przetłumaczony wpis w menu i pytanie o mikrofon:** wpis aplikacji w menu Linuksa i pytanie macOS o dostęp do
  mikrofonu są w języku systemu, w tych samych 15 językach.
* **README w 15 językach,** każde z własnymi przyciskami pobierania; pasek języków pod tytułem przełącza między nimi.
* **Każdy tekst mieści się w najmniejszym oknie:** we wszystkich 15 językach przy 1040×620 tytuły trybów w „Montażu”
  zawijają się do dwóch wierszy zamiast wchodzić na następną kartę, „Książka” trzyma przyciski „Czytaj książkę”
  i „Wstrzymaj” w widoku (część z głosami się przewija), menu języków przewija się zamiast wychodzić poza okno, menu
  eksportu pokazuje wszystkie ustawienia zdjęć, a teksty, które były ucinane „…”, teraz się zawijają. Test sprawdza
  każdy ekran w każdym języku w tym rozmiarze.
* **Znaczniki mowy dla każdego modelu:** wpisz `[laugh]`, `[sigh]`, `[oh]`, `[ah]` lub `[hmm]`, aby dodać dźwięk,
  `[whisper]`, `[shout]`, `[sad]`, `[happy]` lub `[angry]`, aby przeczytać resztę zdania w tym stylu, oraz `[slow]`
  lub `[fast]`, aby ustawić jej tempo. Przycisk **Znaczniki** w „Mowie” wstawia je i mówi, których grup wybrany model
  nie używa i który model ich używa; są podświetlane w tekście, a wiersz pod nim wymienia znaczniki, które model
  pomija. Te same znaczniki działają w „Książce”, „Montażu”, API i MCP
  ([#213](https://github.com/tarpetos/mimvox/issues/213)).
* **Przewodnik w „Mowie”:** **Jak działają znaczniki** na liście znaczników wyjaśnia znaczniki, akcent wyrazowy (`+`
  przed akcentowaną samogłoską) i fonemy OmniVoice, z przykładem każdego z nich; jego strzałka wraca do listy. Liczba
  słów i długość nagrania przeszły do wiersza pod polem tekstowym, a **Otwórz plik tekstowy** stało się ikoną, więc
  wiersz nad tekstem mieści się w każdym języku.
* **„Mowa” zauważa tekst w innym języku:** gdy tekst wygląda na napisany w innym języku niż wybrany, wiersz pod
  **Język** o tym mówi, a **Przełącz** wybiera język tekstu.
* **Cztery zakładki:** Głos (Nagrywanie i Trening za przełącznikiem „1 Nagrywanie | 2 Trening”, postęp treningu na
  zakładce), Mowa, Montaż (wcześniej Redub), Tworzenie; zakładki są tak szerokie jak ich nazwy w każdym języku.
* **Wideo odtwarza się na pasku odtwarzacza:** jego obraz jest miniaturą obok tytułu na każdym ekranie. Kliknięcie
  pokazuje go w powiększeniu, gdzie kliknięcie wstrzymuje lub wznawia odtwarzanie; Esc, kliknięcie obok lub inna
  zakładka odkłada go z powrotem. Dwuklik (lub przycisk pełnego ekranu) pokazuje sam obraz na całym ekranie; Esc
  zamyka pełny ekran.
* **Głośność na pasku odtwarzacza:** suwak i przycisk wyciszenia; poziom zostaje zapamiętany do następnego
  uruchomienia.
* **Komunikaty nie zasłaniają już przycisków:** komunikat pojawia się teraz pod górnym paskiem; wcześniej przez kilka
  sekund zasłaniał „Generuj” i inne przyciski na dole ekranu.
* **Montaż bez głosu:** wiersz z prośbą o dodanie głosu zawija się, zamiast wchodzić pod główny przycisk.
* **Tryb Książka działa szybko także przy długich książkach:** budowane są tylko rozdziały blisko widocznej części
  listy, a hasze rozdziałów przeczytanej książki nie są już liczone od nowa przy każdym odrysowaniu. Przy książce
  z 46 rozdziałami odrysowanie „Mowy” trwa 0,85 ms zamiast od 1,3 do 2,1 ms, a ruch wskaźnika nad nią 0,35 ms na
  klatkę zamiast 0,5. Wersje deweloperskie kompilują zależności z optymalizacją, dzięki czemu są około trzy razy
  szybsze.
* **Zajęty Mac uruchamia modele, zamiast je zatrzymywać:** przy wielu otwartych programach macOS podczas ładowania
  modelu przenosi ich nieużywaną pamięć do swapu, a Mimvox z tego powodu zatrzymywał OmniVoice przy 30% dostępnej
  pamięci RAM, więc nic nie mogło mówić. Teraz model jest zatrzymywany dopiero wtedy, gdy Mac wczytuje pamięć z
  powrotem ze swapu, czyli gdy zaczyna zwalniać. Na Macu z 24 GB z otwartymi programami Chrome, Telegram i Cursor
  OmniVoice znów mówi; obok programu, który trzyma zajęte 13 GB, nadal zostaje zatrzymany w ciągu sekundy.
