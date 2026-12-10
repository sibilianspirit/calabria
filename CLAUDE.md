# CLAUDE.md — projekt bestofcalabria.com
# Pełna wiedza operacyjna. Aktualizuj po każdej sesji.

---

## Uprawnienia operacyjne

- Wszystkie komendy bash (curl, python, node) — **wykonuj bez pytania o potwierdzenie**
- Wyjątki wymagające akceptu użytkownika:
  - Usuwanie plików lub treści (rm, DELETE do API)
  - Generowanie dodatkowych obrazów (generate-image.js) — kosztuje kredyty

---

## Hosting i publikacja
- Od 2026-03-17 strona to **Hugo + Cloudflare Pages** (repo github.com/sibilianspirit/calabria, auto-deploy z `main`); WordPress wyłączony – nie używać wp-json, ID stron ani bloków Gutenberg
- Treść: `content/pl/` i `content/en/` (pliki .md/.html z frontmatterem); publikacja = build Hugo → commit → push
- Środowisko: Windows 11, Claude Code z narzędziem PowerShell (główne) i Bash (Git for Windows); Hugo Extended natywnie na Windows (wcześniej w WSL)

---

## Struktura URL — mapowanie PL ↔ EN

| Polski URL                        | Angielski URL                    |
|-----------------------------------|----------------------------------|
| `/pl/kierunki/[miasto]/`          | `/destinations/[city]/`          |
| `/pl/kierunki/[miasto]/[atr]/`    | `/destinations/[city]/[attr]/`   |
| `/pl/natura/`                     | `/nature/`                       |
| `/pl/kuchnia/`                    | `/cuisine/`                      |
| `/pl/kultura/`                    | `/culture/`                      |
| `/pl/praktyczne/`                 | `/practical/`                    |

Przykład: `/pl/kierunki/scilla/chianalea/` → `/destinations/scilla/chianalea/`

---

## Workflow publikacji (dla każdej strony)

1. Użytkownik podaje: treść PL + docelowy URL PL
2. Edytuj plik w `content/pl/` (ścieżka wg URL)
3. Przetłumacz treść na EN (zachowaj strukturę `boc-` CSS) i zapisz w odpowiedniku w `content/en/` (mapowanie URL PL→EN jak powyżej)
4. Build Hugo → commit → push na `main`

---

## Szablon strony (format `boc-`)

Wzorcowa strona: https://bestofcalabria.com/pl/kierunki/reggio-calabria/

Sekcje obowiązkowe (w kolejności):
```
[intro akapit — bez H1, tytuł jest we frontmatterze]
[sekcje merytoryczne z H2 + akapity]
[boc-faq-box — HTML block z <details>]
[boc-attractions-box — karty atrakcji]
[boc-transport-box — siatka transportu]
[boc-nearby-box — pigułki pobliskich miejsc]
```

### CSS klasy `boc-` — JEDYNY dopuszczalny format

**boc-attractions-box** — karty z numerami (NIE `boc-card-icon`, NIE `<strong>` zamiast `<h3>`):
```html
<div class="boc-attractions-box">
<h2 class="boc-section-title">Główne atrakcje</h2>
<div class="boc-cards-grid">
  <a href="/pl/kierunki/MIASTO/" class="boc-attraction-card">
    <div class="boc-attraction-num">1</div>
    <div><h3>Tytuł atrakcji</h3><p>Opis atrakcji.</p></div>
  </a>
  <!-- kolejne karty z num 2, 3... -->
</div>
</div>
```

**boc-transport-box** — prosty tekst w `<strong>`, BEZ emoji w HTML (CSS dodaje ikony):
```html
<div class="boc-transport-box">
<h2 class="boc-section-title">Jak dojechać</h2>
<div class="boc-transport-grid">
  <div class="boc-transport-item">
    <strong>Samolotem</strong>
    <p>Opis dojazdu samolotem.</p>
  </div>
  <!-- kolejne: Samochodem, Autobusem, Pociągiem -->
</div>
</div>
```
- EN odpowiedniki: "How to get there", "By plane", "By car", "By bus", "By train"
- **Nigdy nie używaj**: `boc-card-icon`, `boc-transport-icon`, `boc-transport-name`, `boc-transport-label`, `&#9992;`, `&#128652;` ani innych encji emoji w HTML

**boc-faq-box**, **boc-nearby-box** — bez zmian:
- `.boc-faq-box` + `.boc-section-title` — sekcja FAQ z `<details>`
- `.boc-nearby-box` + `.boc-nearby-grid` + `.boc-nearby-pill` + `.boc-dist` — w pobliżu

---

## Generowanie obrazów (generate-image.js)

### Tryb generowania (domyślny)
`node generate-image.js --prompt "..." --slug "slug" --alt "alt" [--caption "..."]`
- Model: `nano-banana-2`, rozdzielczość **1K (1024×576, 16:9)**

### Tryb edycji (na bazie istniejącego zdjęcia)
`node generate-image.js --prompt "..." --slug "slug" --alt "alt" --edit-from "URL_zdjecia" [--caption "..."]`
- Model: `google/nano-banana-edit`, format 16:9
- Użyj gdy masz realne zdjęcie miejsca i chcesz je zmodyfikować (oświetlenie, pora dnia, usunięcie elementów)

Skrypt pochodzi z ery WordPressa (upload do WP media) – przed użyciem dostosować do Hugo (zapis do `static/images/`). Obraz inline w treści (NIE featured image).

### Styl promptu dla Kalabrii
```
Photorealistic travel photography, [OPIS MIEJSCA/OBIEKTU], Calabria, southern Italy.
Golden hour lighting, vivid Mediterranean colors, high detail.
No text, no watermarks, no people in foreground.
```

### Obraz w treści
Format jak we wpisach blogowych: `<figure class="boc-photo">` z `<figcaption>` i atrybucją `.boc-photo-credit`.

### Kiedy wstawiać obraz w treści
- Wstaw po 2. lub 3. sekcji H2 (środek artykułu)
- NIE na początku, NIE bezpośrednio przed boc-boxes

---

## Monetyzacja (planowana)
- Booking.com affiliate — do wdrożenia po dopracowaniu treści
- Google AdSense — do wdrożenia
- Loty (Skyscanner/Kiwi) — opcjonalnie

---

## Styl typograficzny
- Używaj **półpauzy** (–) nie pauzy (—) — w tytułach, nagłówkach i treści
- **Od 2026-09-16: w `content/` piszemy czyste znaki UTF-8, nie encje HTML** – półpauza to `–`, nie `&ndash;`; tak samo `ó`, `„ ”`, `à/ò/é`, `€`, `°`. Powód: encje wyciekały jako goły tekst do RSS (`&amp;ndash;`) i do JSON-LD (`&ndash;`) – w kanałach i danych strukturalnych czytelnik/robot widział dosłowne „&ndash;”. Cały katalog przekonwertowany jednym przebiegiem (169 plików, 6174 encje)
- Nadal zostawiamy encje składniowe i niewidoczne: `&amp;` `&lt;` `&gt;` `&quot;` `&nbsp;` `&#39;` `&#x27;` (te ostatnie w atrybutach)

## Notatki techniczne
- Wersje językowe: osobne pliki w `content/pl/` i `content/en/` powiązane przez `translationKey`
- `google/nano-banana-edit`: output_format musi być `jpeg` (nie `jpg`) — `jpg` zwraca błąd
- Zdjęcie podane jako URL lokalny → najpierw udostępnij publicznie (np. `static/images/` po deployu), żeby dostać URL dla kie.ai
- Przy edycji zdjęcia ze stocków (Dreamstime itp.) — lepiej użyć czystego źródła (np. calabriastraordinaria.it)
- Badolato (prowincja Catanzaro) — dobre zdjęcie reprezentatywne dla regionu Catanzaro

## Stan 2026-09-12
- Każda strona contentowa (PL+EN, 160 plików) kończy się ramką `boc-sources-box` (Źródła) – generator `fact-checker/gen_sources.py` (katalog fact-checker/ poza repo)
- 15 stron miast/parków ma planer dojazdu `boc-transport-box boc-planner` (select „Skąd jedziesz?”: lotniska SUF/REG, Polska, Rzym/Neapol, sąsiedzi) zamiast statycznej siatki – dane `fact-checker/planner/*.json`, skrypty `planner_gen.py` i `planner_apply.py`; JS w baseof.html
- Ikony transportu wg klas `boc-t-plane|car|train|bus|ferry|walk|taxi`, nie wg pozycji
- Hero strony głównej = własne zdjęcie Scilli; karty na homepage = realne zdjęcia (own/commons)

## Stan 2026-09-12 (2) – widget pogodowy
- Sidebar zaczyna się od ramki `boc-weather` (partial `layouts/partials/weather.html`): teraz + odczuwalna + wiatr + temperatura morza (strony z `sea: true`) + prognoza 6 dni; dane Open-Meteo bez klucza, wołane z przeglądarki, cache 30 min w sessionStorage; JS w baseof.html, CSS v=39
- Współrzędne w frontmatterze: `geo: [lat, lon]`, `sea: true|false`, opcjonalnie `weatherLabel:` (parki górskie – miejscowość i wysokość). 15 stron PL+EN (10 miast, 5 natura); podstrony atrakcji dziedziczą z `.Parent`
- `geo` trafia też do schema TouristDestination jako GeoCoordinates
- Licencja Open-Meteo: darmowa do użytku niekomercyjnego – przy wdrożeniu AdSense/affiliate rozważyć plan płatny albo Cloudflare Worker z cache

## Stan 2026-09-12 (3) – publikator FB + plan bloga
- Strona FB: https://www.facebook.com/poznajkalabrie/ – parametr `facebook` w hugo.toml; użyty w stopce (`.footer-social`), ramce `boc-fb-cta` (partial fb-cta.html: „Skomentuj na Facebooku” + „Udostępnij”, pod treścią nad author-boxem, nie na o-nas/kontakt/wspolpraca) i w schema Organization `sameAs`
- Auto-publikator Facebook: `.github/workflows/fb-daily-post.yml` (cron 18:00 UTC + ręczne `dry_run` / `pick`), skrypt `scripts/fb_publish.py`, testy `scripts/test_fb_publish.py`, stan `.fb-published.json` (commit bota po każdym poście), instrukcja tokenów `docs/FB_SETUP.md`
- Pula: 80 stron z content/pl (bez homepage, listingów sekcji, kontakt/o-nas/wspolpraca); tekst posta z OpenRouter (chat completions, reasoning low), publikacja przez webhook Make.com; FB post = message + link (podgląd z Open Graph)
- Format posta: zdjęcie hero (og:image) + podpis, link w pierwszym komentarzu. Scenariusz Make: Webhook → HTTP Get a file (image) → Facebook Pages Upload a Photo (File name stałe `zdjecie.webp`, Data z HTTP, caption=message) → Create a Comment (Post ID z modułu zdjęcia, text=comment). Po edycji scenariusza sprawdzić przełącznik „Immediately as data arrives” – Make wyłącza go przy zapisie. Odpowiedź webhooka to „Accepted” (bez id posta) – TODO: moduł Webhook response
- Sekrety GitHub: `OPENROUTER_API_KEY` (model openai/gpt-5.6-luna) i `FB_WEBHOOK_URL` (Make.com → Facebook Pages, bez konta dewelopera Meta) ustawione; publikator działa od 2026-09-12, pierwszy post: Tropea
- Open Graph: og:image = obraz hero (partial `hero-image.html`), fallback hero-calabria.webp
- Plan bloga: `docs/blog-content-plan-2026-2027.md` – 24 wpisy PL+EN, kalendarz 2/mies. paź 2026–wrz 2027, luki w Kierunkach (Scalea, Parghelia, Soverato, Lamezia)

## Stan 2026-09-13 – pływające skróty
- `.boc-float` w baseof.html (poza homepage): przycisk `.boc-float-top` („Do góry”, po 700 px scrolla) + `.boc-float-weather` (tylko ≤960 px i tylko gdy jest `.boc-weather`) – pigułka z ikoną i temperaturą z renderu widgetu, przewija do widgetu, chowa się gdy widget widoczny (IntersectionObserver); CSS v=42

## Stan 2026-09-13 (2) – blog: pierwsze wpisy z planu
- OPUBLIKOWANE 2026-09-14 (commit 988c363): #1 „Kalabria – co zobaczyć? 25 miejsc” (`content/pl/blog/kalabria-co-zobaczyc.md` / `content/en/blog/things-to-do-in-calabria.md`) i #2 „Pogoda w Kalabrii miesiąc po miesiącu” (`pogoda-w-kalabrii.md` / `calabria-weather-by-month.md`), date 2026-09-14 zamiast kalendarzowych 1 i 15 października; oba po redakcji użytkownika
- Format wpisu .md: frontmatter (title, slug, date, translationKey, image, description) + Markdown z surowym HTML (boc-toc, boc-faq-box, boc-sources-box, figure boc-photo); nagłówki `## Tytuł {#id}` pod kotwice spisu treści
- Przyszła data = wpis niewidoczny do tego dnia (Hugo bez buildFuture)
- TODO: linki zwrotne z 2–3 stron encyklopedycznych (Tropea, Jak dojechać, Plan na 7 dni); kolejne wpisy z planu: #3 Mapa Kalabrii, #9 Czy Kalabria jest bezpieczna + E1 Where is Calabria

## Stan 2026-09-14 – powiązane wpisy na blogu
- Partial `layouts/partials/related-posts.html` w `layouts/blog/single.html` pod author-boxem: sekcja „Przeczytaj też” / „Read next” – do 3 najnowszych innych wpisów z bloga w tym samym języku (bez tagów, sortowanie po dacie), karty `.blog-card` z `image:` z frontmattera
- CSS `.boc-related` (v=43): 3 kolumny na desktopie, poziome karty z miniaturą 110×80 na ≤600 px; nadpisuje `.page-content h3` (kreska, niebieski)
- Hugo Extended 0.147.4 działa natywnie na Windows (winget, od 2026-09-15) – nie budować przez WSL (tam `hugo server` na /mnt/c nie wykrywał zmian)

## Stan 2026-09-14 (2) – Jak dojechać + Wynajem samochodu (PL+EN)
- „Jak dojechać”: nowa sekcja „Loty z Polski” (tabela lato 2026 / zima 2026/27: KTW–REG Ryanair do 22.10.2026, skasowane na zimę; KTW–SUF Wizz+Ryanair, WAW Wizz, WMI Ryanair – sezonowe; KRK i WRO–SUF Ryanair także zimą; LOT NIE lata do SUF), przesiadki zimą, transfery z REG i SUF (ATAM 1,50 €, Airlink 1,80 €, taxi), koszt paliwa wg MIMIT ~2,10 €/l
- „Wynajem samochodu”: wypożyczalnie wg SACAL (SUF 11 firm, REG tylko Noleggiare/Sicily by Car/Sixt ~250 m, CRV Avis/Violauto), sekcja porównywarek, kaucje/udział własny, kara AGCM za opłaty za mandaty, tabele czasów przejazdu z SUF/REG, parkingi Scilla/Tropea/Pizzo, ZTL Reggio/Cosenza, 3 nowe FAQ
- Ramka linków = `boc-info-box` + `boc-info-table` (linki-przyciski, rel="nofollow noopener"); przy wdrożeniu afiliacji DiscoverCars/Rentalcars dodać `sponsored`. CSS v=44 (margin 0 tabeli w boc-info-box)
- KTW–REG lata w poniedziałki i czwartki (potwierdzone przez użytkownika) – poprawione w 6 planerach PL+EN i na Jak dojechać. TODO: po 22.10.2026 zmienić wpisy Katowice→REG w planerach i na stronie (trasa skasowana na zimę)
- Tytuły plan-7-dni / itinerary-7-days: `&ndash;` w YAML → „–” (encja wyświetlała się dosłownie w sidebarze)
- Rozkłady Ryanaira: publiczny endpoint `https://services-api.ryanair.com/timtbl/3/schedules/{FROM}/{TO}/years/{Y}/months/{M}` (bez klucza, curl działa). Stan 14.09.2026: KTW–REG pn/czw do 22.10; KTW–SUF wt/czw/sob do 24.10; WMI–SUF pn/pt do 23.10; KRK–SUF lato pn/śr/sob/nd, zima zwykle śr/sob/nd; WRO–SUF jesień pn/pt, zima pn/sob; lato 2027 nieopublikowane. Wizz Air – patrz niżej

## Stan 2026-09-14 (3) – rozkład Wizz Air z API
- Wizz timetable działa przez curl: wersja API z HTML strony głównej (`apiUrl:"https://be.wizzair.com/29.16.1/Api"` – zmienia się), `POST {apiUrl}/search/timetable` z `{"flightList":[{"departureStation","arrivalStation","from","to"}],"priceType":"regular","adultCount":1,...}`, okno ≤30 dni; `GET {apiUrl}/asset/map?languageCode=pl-pl` = siatka połączeń. `search/search` blokuje Kasada (429), po ~50 zapytaniach 503 – odczekać
- Stan 14.09.2026: KTW–SUF wt/czw/sob, od 24.09 tylko wt/sob, ostatni lot 17.10 (lotniska w maju podawały 24.10; potwierdzone przez użytkownika w kalendarzu wizzair.com – 20–24.10 wyszarzone, nie „wyprzedane”), powrót 30.03.2027, od czerwca 2027 także nd; WAW–SUF pn/śr/pt do 23.10, powrót 29.03.2027. Zimą 2026/27 brak lotów Wizz z Polski
- Tabela na Jak dojechać PL+EN poprawiona; planery (lato 2026: KTW wt/czw/sob, WAW pn/śr/pt) bez zmian

## Stan 2026-09-15 – fact-check redaktorski + poprawki systemowe
- Użytkownik robi własny fact-check stron PL (zrzut w Downloads/calabria-pl, manifest nazw) i odsyła pliki etapami; katalog błędów w pamięci `feedback_fact_check_errors.md`. Poprawki redaktora weryfikować u źródła – zdarzają się błędne (Parapezza, godziny zamku Ruffo)
- Wgrane: Locri, Scilla, Stilo, Costa Viola (PL; do EN tylko merytoryka). Stilo: odległości wg OSRM, droga SS110 (nie SP9), Duomo = Santa Maria d’Ognissanti (nie św. Wawrzyniec) także na podstronach PL+EN
- Planery „Z Rzymu lub Neapolu” w 16 stronach PL+EN przepisane wg rozkładu e656.net: FR/Italo oddzielnie od Intercity (Rzym–Reggio FR 5,5–6 h, IC 7,5–8,5 h; Rzym–Lamezia FR 4–4,5 h, IC 5,5–6,5 h; Rzym–Villa S.G. FR 5–5,5 h). Z Rzymu brak bezpośrednich pociągów do Scilli, Bagnary, Palmi; Cosenza przez Paolę (Lamezia–Cosenza bez bezpośrednich)
- Spis treści: H2 nie dostają automatycznych id – dodano 107 brakujących id w 17 plikach PL+EN; każdy nowy boc-toc wymaga jawnych id
- Włoskie nazwy muzeów w polskich zdaniach przetłumaczone i odmienione (Narodowe Muzeum Archeologiczne w Reggio Calabria); zostają w tytułach źródeł i filmów
- Do końca dnia wgrane także: Capo Vaticano, Tropea, Pizzo, Jak dojechać, Gerace, Bova, Cosenza, Pollino (ostatni commit 7a9cf18). Redaktor pracuje na starym zrzucie – planery i id nagłówków brać z bieżącego pliku. Konkatedra tylko na stronach głównych Gerace i Bovy (podstrony „katedra” zostają – decyzja użytkownika)
- TODO: planer Pollino „Z Rzymu lub Neapolu” prowadzi przez Lamezię – sprawdzić wariant przez Sibari/Paolę

## Stan 2026-09-16 – fact-check redaktorski: Pollino (2), Catanzaro, Sila
- Wgrane PL+EN: Pollino (druga tura, d83c7e9), Catanzaro (691d04c, e6e116b), Sila (7bc0a27)
- Zjazd A2 oficjalnie **Frascineto – Castrovillari** (nie Castrovillari-Frascineto) – poprawione w planerach i `fact-checker/planner/natura__pollino.json`
- Catanzaro: centrum na trzech wzgórzach (Tre Colli, doliny Fiumarella i Corace), NIE na cyplu; dodany Il Cavatore (Giuseppe Rito 1951–1954, odsłonięta II 1956); usunięta bergamotka i dwa niezwiązane źródła; Reggio → Catanzaro 1 godz. 50 min – 2 godz. (OSRM 157 km/111 min)
- Sila: odmiana „Sili” w całym tekście; wiewiórka kalabryjska *Sciurus meridionalis* = odrębny gatunek (2017); Monte Paleparto 1481 m; odległości od Camigliatello wg OSRM – Catanzaro 130 km (nie 50; 50 dotyczyło Sili Piccola), Pizzo 120, Tropea 145, Pollino 100, Aspromonte 210 (było błędne 95)
- Wnioski: propozycje redaktora przyjmować wybiórczo, każdą liczbę sprawdzać w OSRM/u źródła – bywają zaniżone albo niepewne
- Reggio Calabria (5f1b524): PL+EN – usunięte frazesy (perły/palimpsest/z popiołów), Sztaufowie, fikusy wielkolistne (Ficus magnolioides ≠ magnolia), fata morgana małą literą, „ponad 13,5 mld euro”, 120 000 miejsc pracy zamiast ULA, port bez „TEU”, PRG/PSC zastąpione ogólną formułą; Greko = górskie wioski Bovesii. Zweryfikowane: Bova→Reggio 53 km/64 min (Bova Marina 43 km/48 min), pociąg SUF→Reggio 1 godz. 35 min–1 godz. 45 min (FR i szybkie R), wolne regionalne do 2 godz. 45 min (Trenitalia lefrecce API, nie 2 godz. 40 min ani 1 godz. 20 min z redakcji). Nazwa muzeum zostaje po polsku wbrew redakcji (decyzja z 15.09)
- Dziedzictwo bizantyjskie (5d6bdaa): PL+EN – normański podbój zamiast „normandzkiej konkwisty”, nazwy jednostek administracyjnych małą literą (egzarchat Rawenny, katepanat Italii), Matka Boża Hodegetria, „nieuczyniony ludzką ręką”, baptysterium, Bovie/Bovy (odmiana), Centrum Informacyjne zamiast „Centrum Wizytowe”. Dodane: akapit o Gerace (kolumny z reużycia z Lokroi Epizephyrioi), SS106 Jonica, szlak 4–5 dni zamiast 2–3. Zweryfikowane: Bivongi San Giovanni Theristis – od 2008 mnisi Rumuńskiego Kościoła Prawosławnego (99-letnia koncesja gminy), od 1994 wcześniej mnisi z Athosu (it.wikipedia)
- W pliku PL dziedzictwa bizantyjskiego były encje `&oacute;` i kotwice z polskimi znakami (jedna zepsuta: `wsp-oacute-lnoty`) – encje rozkodowane do znaków, id nagłówków przepisane na ASCII. Encje w całym `content/` rozkodowane osobnym commitem – patrz sekcja „Styl typograficzny”
- TODO nadal otwarte: planer Pollino „Z Rzymu lub Neapolu” przez Lamezię – sprawdzić wariant przez Sibari/Paolę

## Stan 2026-09-16 (2) – fact-check redaktorski: Magna Graecia
- Magna Graecia PL+EN (68858ca): fleksja (Kroton rodz. męski – słynął/zniszczył/pokonał, dzisiejsze Rosarno, po Tropeę, Bruttowie, wojna z Pyrrusem), „Calabria” → Kalabria, „Język greko kalabryjskie” → „Język greko (greka kalabryjska)”, Cattolica di Stilo = zabytek bizantyjski „a nie starożytny” (nie „nie grecki” – Bizancjum było greckojęzyczne)
- Kotwice: id nagłówków przepisane na ASCII (były polskie znaki + zepsute `wsp-oacute-łczesnej`, `grek-oacute-w` po konwersji encji) – ten sam problem co w dziedzictwie bizantyjskim
- Odległości wg OSRM: Reggio → Locri **110 km / ~1,5 godz.** (w tekście było 75, redaktor proponował 95 – oba za mało), Locri → Monasterace 45 km (było 35), Monasterace → Crotone 115 km, Capo Colonna 11 km od Crotone
- Brązy z Riace: dodany odkrywca – płetwonurek-amator Stefano Mariottini, 16.08.1972, ok. 220 m od brzegu (redaktor podawał 300 m i „rzymski chemik” – it.wikipedia potwierdza tylko nurkowanie amatorskie)
- Przelot po kotwicach w całym `content/` (eac3643): 64 id z wtopionymi encjami (`-ndash-`, `-oacute-`, `-eacute-`, `-deg-`, `rsquo`, `8217`) w 17 plikach przepisane na czyste slugi generowane z treści nagłówka; id i href zmieniane razem
- **Decyzja: id z polskimi znakami zostają** (207 sztuk w 71 plikach, np. `id="wpływ-wodospadów-marmarico"`). Działają poprawnie, w URL-u kodują się na `%C5%82`; przepisanie unieważniłoby zaindeksowane fragmenty „przejdź do sekcji”, a zysk byłby czysto kosmetyczny. Nie wracać do tematu
- Weryfikacja kotwic: budować i skanować `public/`, nie `content/` – w plikach .md (blog) id nagłówków generuje Hugo, więc skan źródeł pokazuje fałszywe „wiszące href”. Stan po przelocie: 164 strony z TOC, 0 martwych kotwic

## Stan 2026-09-16 (3) – fact-check redaktorski: Najlepsze plaże
- Plaże PL+EN (b33ed11): usunięte banały (raj dla miłośników plaż, ukryte piękno, dzikie piękno, Perła Morza Tyrreńskiego/Jońskiego, Mała Wenecja południa, odskocznia od plaż); „lidos” → `lidi`; dodane włoskie nazwy pomocne w terenie: `torri costiere`, `Bandiera Verde`, `Paradiso del Sub`, `cipolla rossa di Tropea Calabria IGP`, Cirò DOC
- **Błędy merytoryczne**: Tropea i Capo Vaticano leżą na tym samym (zachodnim) wybrzeżu – porównanie zmienione na Tropea ↔ Soverato; Scilla jest na Costa Viola, nie na Costa degli Dei – w akapicie o bazie wypadowej z Tropei zastąpiona Pizzem
- **Liczby**: wybrzeże Kalabrii **blisko 790 km** (it.wikipedia 788,92 km; w treści było 740, w description „ponad 800” – ujednolicone); Area Marina Protetta Capo Rizzuto **blisko 15 tys. ha** (14 721, największy rezerwat morski Włoch; było 8 tys.); Fossa del Tirreno 3785 m; Głębia Kalipso nazwana z ostrożnym „przekracza 5000 m”
- **Ordinanza n.12 z 30.04.2026 (Arcomagno) jest prawdziwa** – potwierdzona na stronie comune.sannicolaarcella.cs.it (HTTP 200). Redaktor uznał ją za halucynację AI; szczegół usunięty ze stylistycznego powodu (dla czytelnika bezużyteczny), ale źródło zostaje i potwierdza, że wstęp bywa biletowany
- „Czubek włoskiego buta” zostaje – decyzja użytkownika wbrew propozycji redaktora („nos”)
- **Znalezione przy okazji: dwie martwe kotwice w intro** (`#tropea-klejnot-kalabrii`, `#ukryte-uroki-wybrzeza-jonskiego` i ich odpowiedniki EN) – linki w treści, poza `boc-toc`. Naprawione. Wniosek: skan kotwic musi obejmować **każdy** `href="#"` na stronie, nie tylko te wewnątrz ramki TOC. Po naprawie: 189 stron, 0 martwych kotwic w całym serwisie

## Stan 2026-09-16 (4) – fact-check redaktorski: Plaże Costa degli Dei
- Costa degli Dei PL+EN (27a5598), `content/pl/kierunki/pizzo/plaze-costa-degli-dei/` i `content/en/destinations/pizzo/costa-degli-dei-beaches/`
- **Błąd merytoryczny**: kitesurfing i windsurfing nie są domeną Tropei ani Capo Vaticano – ośrodkiem jest **Gizzeria Lido** (Hang Loose Beach, termiczny NW 12–25 węzłów); osłonięte zatoki Costa degli Dei służą do snorkelingu i nurkowania
- **Pociągi**: Intercity i Frecce omijają nadmorski odcinek – zatrzymują się na stacji Vibo Valentia-Pizzo w głębi lądu i jadą do Rosarno; na wybrzeżu (Pizzo, Zambrone, Parghelia, Tropea, Ricadi, Nicotera) tylko Regionale. Vibo Valentia-Pizzo usunięta z listy stacji nadmorskich
- Nazewnictwo: Santa Maria dell'Isola to **sanktuarium**, nie bazylika; „wieże saraceńskie” → wieże strażnicze (`torri costiere` – budowano je przeciw Saracenom, nie Saraceni); kalki usunięte: *pisciny*, *nielegalna pesca*, *fondale*, *nursery*, *trasa tirreńska*
- Liczby: Michelino – główne schody **210 stopni**, z rampami dojścia **ok. 240** (redaktor podawał „dokładnie 210”); SUF → Tropea **55 km / 61 min** wg OSRM (w tekście było 1 h 10–1 h 30, redaktor proponował 1 h–1 h 15; przyjęte 1 h–1 h 20 + uwaga o Ferragosto)
- **Nie przyjęte z redakcji** (oryginał był ostrożniejszy lub precyzyjniejszy): numer ustawy regionalnej 13/2008 parku morskiego i kod Natura 2000 IT9340093 zostają; widoczność 30 m zostaje z atrybucją do centrów nurkowych (redaktor zrobił z tego twierdzenie); historia IGP Tartufo di Pizzo (projekt 2007, ochrona krajowa 2008) zostaje zamiast ogólnego „status PAT”; Bandiera Blu z konkretną edycją 2026 zostaje
- Konfitura z cebuli: w handlu funkcjonują obie nazwy – `marmellata` (potocznie, częściej na etykietach) i `confettura` (technicznie poprawna); oryginalne `confettura` nie było błędem, spolszczone na „słodka konfitura” z nazwą z etykiety

## Stan 2026-09-16 (5) – fact-check redaktorski: Muzeum Diecezjalne w Gerace
- PL+EN (234eedd): arazzo → gobelin, corali → księgi chórowe, pala d'altare → obraz ołtarzowy (nie „nastawa” – to obraz), spolia jako kolumny z odzysku, ikoniczny → rozpoznawalny; nagłówek „Tkaniny i flamandzki gobelin” (nowe id), description przepisany (był ucięty „…”)
- Imiona: Roger de Hauteville (wł. Ruggero d’Altavilla), Atanazy Chalkeopulos (gr. Χαλκεόπουλος; redaktor pisał „Chalkiopoulos” i odmieniał włoskie „Ruggera”), Hagia Kyriake (św. Cyriaki)
- Gobelin: sygnowany przez Jana Leyniersa, ok. 1673–1680, projekt Le Bruna; temat – epizod z mitu o Meleagrze, identyfikacja sceny niepewna (źródła: spotkanie z Ojneusem / pożegnanie z Kastorem). Informacji o zamówieniu przez Fouqueta NIE dodawać – Fouquet upadł w 1661
- Nie przyjęte: „Jerozolima Południa” (niezweryfikowany przydomek; zostało „miasto stu kościołów”), „1059–1062” zamiast 1062, frazesy „prawdziwa gratka” / „miejsce, którego nie można pominąć”, encje `&ndash;` z tekstu redaktora

## Stan 2026-09-17 – fact-check redaktorski: Muzeum MARCA (Catanzaro)
- PL+EN: nagłówek „dialog modernizmu z tradycją” → „nowe życie zabytkowego pałacu”; FAQ bez włoskich wtrąceń (scivoli/rampe, ascensore, parcheggio riservato); Mimmo Rotella/Paladino odmienione (Mimma Rotelli), w Tavernie, w Polistenie
- **Błąd redaktora**: Palazzo Marincola di San Floro to pałac **XVI-wieczny**, nie XIX-wieczny; związek z przemysłem jedwabniczym niepotwierdzony – nie dodany. Instytut dla głuchoniemych i drukarnia – potwierdzone w karcie usług
- Diamante ← Catanzaro wg OSRM **136 km / ok. 2 godz. 15 min** (w tekście było 175–190, redaktor 130)
- Bilety wg FAI: całe muzeum 8 € / ulgowy 6 €, dwie sale 6/4 €, wystawa czasowa 4/3 €; Mendini (wejście, księgarnia, czytelnia, od 2009) i Fabre „L'uomo che misura le nuvole” (1998) w parku – potwierdzone

## Stan 2026-09-17 (2) – fact-check redaktorski: San Giovannello (Gerace)
- PL+EN: „perła” → „bizantyjski zabytek”, nagłówek „Morfologia… intencjonalnej niedoskonałości” → „Architektura i forma budowli” (nowe id), sanacja → konserwacja, dach dwuspadowy (wł. *a capanna*), usunięty powtórzony katolikon, Kasa Południa, Soprintendenza z objaśnieniem, miasto metropolitalne małą literą
- **Nie przyjęte z redakcji**: „griko” (to dialekt Salento – zostaje greko / greka kalabryjska); wysokość „470 m” – it.wikipedia podaje 500 m, wpisane „blisko 500 m”; daty skanu 2023 i fotogrametrii 2024 zostają
- Droga Locri → Gerace to **SP1 (dawna SS111)** – redaktor miał rację; najpierw błędnie wpisane SS111, poprawione przy planie 7 dni (OSM/OSRM, strona Gerace _index)
- Barlaam nauczycielem Petrarki **i Boccaccia** – zostaje (it.wikipedia, epigraf w Gerace); OSRM Locri → Gerace 9,3 km / 14 min

## Stan 2026-09-17 (3) – fact-check redaktorski: Kalabria w 7 dni
- PL+EN: kalki „Tirrenian”, „miradory”, „klejnot”, „czubek buta”; ’nduja z apostrofem; opis tartufo di Pizzo; Mesyna (nie Messyna); fata morgana małą literą; Santa Maria dell'Isola = sanktuarium
- Trasy wg OSRM: **SUF → Tropea 55 km / 62 min przez SS18 i dawną SS522 (SP95), bez A2**; Scilla → Reggio 23 km / 22 min; Bova → Gerace 74 km / 85 min; **Gerace → Stilo 58 km / 61 min** (było 70); **Stilo → SUF 100 km / 1 godz. 45 min** (było 130 km, 1,5–2 h). Reggio → Bova zostaje „około godziny” (53 km / 64 min) – redaktor proponował 1 h 15
- **„Najpiękniejszy kilometr Włoch” to fałszywy cytat D'Annunzia** (it.wikipedia wg historyka Agazio Trombetty: poeta nie był w Reggio; frazę rozpowszechnił Nando Martellini w radiu 27.03.1955) – opisane jako legenda
- Rada „tankuj diesel” zastąpiona self/fai da te vs servito; FAQ: bez auta centra Bovy, Gerace i Stilo praktycznie niedostępne; SS110 Stilo–Serra kręta

## Stan 2026-09-21 – fact-check redaktorski: Zamek Gerace, Kaulon, Locri park, Kuchnia (blog), Marina Grande
- PL+EN wgrane: zamek w Gerace (35d0aa2), Kaulon (4c5934b), park archeologiczny Locri (4971744), blog Kuchnia kalabryjska (198af52), plaża Marina Grande w Scilli (5a903c9)
- **Błędy redaktora**: „cysterna” w zamku Gerace – źródła gminne i exploregerace mówią *pozzo* (studnia); cena biletu Kaulon 5 € – wg Itinerari Archeo Calabria 4 € / 2 €; powierzchnia parku Locri 300 ha – italia.it podaje „oltre 230 ettari”; „odlewano pinakes” (terakotę się formuje, nie odlewa); „restauracje na palach” w Chianalei
- **Błąd w tekście, redaktor miał rację**: IGP Peperoncino di Calabria wpisane do rejestru UE **11.06.2026** (rozporządzenie wykonawcze 2026/1273), nie „GU n. 142 z 22.06”. Chianalea faktycznie jest w I Borghi più belli d'Italia (borghipiubelliditalia.it/en/borgo/chianalea)
- Zamek Gerace: SP1 (dawna SS111), Locri→Gerace ok. 15 min; wieża narożna zniszczona 1943; CIS poz. A2_120, 2,5 mln €, priorytet średni. Kaulon: park–Stilo ok. 15 km (OSRM ~14,6 km); mozaik ze smokiem są co najmniej dwie („Casa del Drago” III w. p.n.e. i term Casamatta) – nie pisać, że „smok to symbol Monasterace”
- Zasada: pliki z Downloads bywają starsze lub nowsze od repo w różnych akapitach – zawsze diff i wybór zdanie po zdaniu; encje HTML z pliku redaktora konwertować na UTF-8 (zostawić tylko `&nbsp;` itp.)
- Skrypty jednorazowe pisać do pliku (Write), nie w heredocach Bash z zagnieżdżonym `EOF`; po edycji: hugo → skan `href="#"` w `public/` → commit tylko `content/` → pull --rebase z tokiem sibilianspirit → push
- Niepewne: święto San Rocco w Scilli (piątek–niedziela po 16.08 wg tekstu vs „pierwszy weekend po 16.08” wg redaktora; źródło potwierdza tylko 16.08); cena panino ze Scilli 10–20 € niezweryfikowana; ceny biletu Locri 5 € niezweryfikowane

## Stan 2026-09-21 (2) – fact-check redaktorski: Sentiero dell'Inglese, zamek Cosenza, blog Plaże, Noclegi, dziedzictwo grekanickie, muzeum i plaże Locri
- PL+EN wgrane: Sentiero dell'Inglese (8023cea, 377a125), zamek w Cosenzie (6cc932b), blog Najlepsze plaże (611e1d8), Noclegi (dfa237d), dziedzictwo grekanickie w Bovie (92bb6b2), Muzeum Narodowe w Locri (c19f309), Plaże Marina di Locri (3739d7c)
- **Systemowo**: miejscownik „w Cosenzie” (było „w Cosenzy” w 25 miejscach, 6 plików PL) — **⚠ błędna poprawka, cofnięta 2026-09-22, zob. „Stan 2026-09-22”**; „Dziedzictwo grekanické” → „grekańskie” w ramkach „W pobliżu” Bovy; „griko di Calabria” → „greco di Calabria” (griko = Salento; id nagłówka zostaje)
- **Błędy w tekście, redaktor miał rację**: Ferragosto to 15.08 (nie „pierwsze dwa tygodnie sierpnia”); Scilla i Pizzo to nie „wybrzeże Scilla–Pizzo” (Costa Viola / Costa degli Dei); lestopitta jest smażona, nie pieczona
- **Błędy redaktora**: Lamezia (lotnisko) → Tropea nie trwa 40–60 min – wg Trenitalia lefrecce API pociąg z Lamezia Terme Centrale 50–57 min, z lotniska + autobus do dworca łącznie ok. 1 h 10 min–1 h 20 min (tekst miał 1,5–2 h); Catanzaro Lido → muzeum w Locri wg OSRM 93 km / 98 min (redaktor: 75 km, 1 h 15); „Amendolea żeglowna w starożytności” niezweryfikowane, nie dodane; stacja Locri „200–300 m od plaży” niepotwierdzona
- Liczby wg OSRM: zamek Cosenza → katedra ok. 11 min, Teatro Rendano ok. 11 min, Museo Brettii ok. 17 min pieszo (MAB Bilotti ok. 25 min pieszo, 1,9 km – OSM foot, zweryfikowane); muzeum Locri ok. 4 km od centrum (było 5). Wybrzeże Kalabrii „blisko 790 km” także w blogu Najlepsze plaże (było 780)
- Skan kotwic po każdej edycji: 0 martwych `href="#"` na zmienionych stronach. Zasada bez zmian: id z polskimi znakami zostają, nowe id tylko przy zmianie nagłówka
- Pliki od redaktora bywają starszą wersją niż repo (blog Plaże miał jeszcze 780 km) – zawsze diff zdanie po zdaniu
- TODO: „W pobliżu” na innych stronach Cosenzy – czasy pieszo z zamku sprawdzić; EN plaże Locri bez miecznika/sardeli i pinakes z Reggio (do decyzji)

## Stan 2026-09-21 (3) – fact-check redaktorski: 'nduja + weryfikacja MAB
- PL+EN wgrane: 'nduja (b9165c3); zamek Cosenza – MAB Bilotti ok. 25 min pieszo (f89cb7d, 1,9 km wg OSM `routed-foot`; publiczny OSRM `router.project-osrm.org` z profilem foot zwraca czasy samochodowe – nie używać do pieszych)
- Współrzędne it.wikipedia: zamek 39,2866 N / 16,2576 E, MAB 39,2969 N / 16,2543 E (Nominatim błędnie geokoduje „Castello Normanno-Svevo, Cosenza” i „Corso Mazzini” – brać z it.wikipedia API `prop=coordinates`)
- 'nduja: odmiana Spilinga → Spilindze, biernik „'nduję”, dopełniacz „'ndui”; guanciale = policzek (nie podgardle – błąd redaktora); pizza z caciocavallo/provolą silaną zamiast gorgonzoli; fileja z linkiem do /pl/kuchnia/makaron-fileja/. Daty Sagra della 'Nduja (49. ed. 8.08.2025, 50. ed. 8.08.2026) wg komunikatu gminy – zostają
- TODO nadal: „W pobliżu” innych stron Cosenzy (czasy pieszo), EN plaże Locri bez miecznika/sardeli i pinakes z Reggio

## Stan 2026-09-22 – fact-check redaktorski: katedry Tropea, Stilo, Cosenza; korekta odmiany „Cosenzy”
- PL+EN wgrane: katedra normańska w Tropei (d5db95c), Duomo w Stilo (5cbb3a8), katedra Santa Maria Assunta w Cosenzy (fc8d473)
- **Halucynacja AI usunięta**: katedra w Tropei nie ma relikwii św. Błażeja (są w Maratei) – sekcja przepisana na św. Dominikę (relikwie pod głównym ołtarzem, współpatronka, ur. w dzisiejszej Santa Domenica di Ricadi) i bł. Francesca Mottolę; Pizzo od Tropei to 30 km (nie 25, wg SS522); bomby z 1943 spadły do ogrodu pełnego bawiących się dzieci, rozbroił je biskup Cribellati (ilvibonese.it)
- **Odrzucona sugestia redaktora** (Stilo): portal Duomo jako „gotyk andegaweński, XIV w.” – zweryfikowane w turismo.reggiocal.it i themaprogetto.it, które potwierdzają styl romańsko-gotycki i budowę XII–XIV w., zgodnie z dotychczasową treścią. Odległość Stilo–Monasterace Marina poprawiona z 11 na 13 km (OSRM), dodany numer drogi SP9. Naprawione zdezaktualizowane kotwice z błędną nazwą „katedra św. Wawrzyńca” (widoczny tekst był już poprawiony wcześniej, id nie)
- **⚠ Korekta odmiany „Cosenza”**: Wikisłownik potwierdza miejscownik/dopełniacz = „Cosenzy”, nie „Cosenzie” – sesja z 21.09 (zob. wyżej) wprowadziła błędną poprawkę w 25 miejscach/6 plikach. Cofnięte sitewide (11 plików PL: katedra, zamek, teatro-rendano, mab-bilotti, museo-brettii, galleria-nazionale, cosenza/_index, nduja, street-food, noclegi, blog kuchnia-kalabryjska) + poprawione kotwice TOC/nagłówków. **Zasada na przyszłość: sprawdzać trudne odmiany w Wikisłowniku (pl.wiktionary.org), nie polegać na wyczuciu**
- Katedra w Cosenzy: barok z ok. 1750 usunięty purystyczną renowacją XIX/XX w. (progettostoriadellarte.it) – nie „współistnieje” ze średniowiecznym stylem; dodane zweryfikowane fakty: Madonna del Pilerio uratowała miasto od dżumy w 1576 (it.wikipedia), mos teutonicus przy pochówku Izabeli Aragońskiej (ciało w Cosenzy, kości w Saint-Denis); sekcja o „wymogach UNESCO” (generyczny wypełniacz) skondensowana do faktów o Cosenzy
- Wniosek ogólny: pliki od redaktora bywają starszą wersją repo (np. Stilo – nazwa „katedra św. Wawrzyńca” już poprawiona w repo, redaktor pracował na starym szkicu) – zawsze diff z bieżącym stanem, nie nadpisywać w ciemno; ale redaktor bywa też słuszny w kwestiach, które warto zweryfikować niezależnie (Cosenzy, bomby 1943, mos teutonicus) – żadnej strony nie traktować z góry jako autorytatywnej

## Stan 2026-09-22 (2) – fact-check redaktorski: katedra w Bovie, Most Bisantis, Bergamotka, Street food
- PL+EN wgrane i wypchnięte: katedra Santa Maria dell'Isodia w Bovie (4808244), Most Bisantis w Catanzaro (882d77e), Bergamotka (3ccdefa), Street food w Kalabrii (eb20512)
- **Zasada robocza tej sesji**: każdą propozycję redaktora (nawet „pewne fakty” z jego własnej sekcji weryfikacji) sprawdzać niezależnie przez WebSearch/WebFetch przed wklejeniem – w tej turze trafiły się dwa jawne błędy redaktora, które przeszłyby bez weryfikacji
- **Błąd redaktora (Bova)**: literówka cyrylicka „над” w oryginalnym pliku (niezależna od redakcji) poprawiona na „nad”; atrybucja rzeźby Madonny z 1584 dłuta Bonanno jest dziś pewna (inskrypcja na cokole, catalogo.beniculturali.it) – usunięte zbędne „przypisywana”; dodane zweryfikowane: droga SP24 Bova Marina–Bova (~14 km), tradycja rozdawania gałązek Pupazze jako błogosławieństwa, figura św. Leona w kościele San Leo także dłuta Bonanno (1582)
- **Błąd redaktora (Most Bisantis)**: twierdził, że dedykacja mostu Bisantisowi nastąpiła w 2001 r. – to błąd, 2001 to data inauguracji iluminacji łuku, sam most poświęcono pamięci Fausta Bisantisa w 2002 r. (it.wikipedia), tekst już wcześniej poprawnie rozróżniał te dwa wydarzenia i nie został zmieniony. Poprawiona wysokość pomostu 110→112 m; dodane: stacja Catanzaro Città (Ferrovie della Calabria, dzielnica San Leonardo) + funicolare jako dojazd do centrum, Viadotto Italia (259 m, A2) jako najwyższy wiadukt Włoch, ANAS jako zarządca prowadzący monitoring
- **Bergamotka**: poprawki merytoryczne w większości trafne – MASEF→MASAF, Melito Porto Salvo→Melito di Porto Salvo, Bruzzano→Bruzzano Zeffirio (pełne nazwy gmin), 198 000 q→19 800 ton. Nazwa wody kolońskiej poprawiona z błędnego „Calabrisella” (jak podał redaktor) na prawidłowe „Calabresella” (Reggio Calabria, od 1910 r.) – zweryfikowane w źródle
- **Street food**: poprawka geograficzna potwierdzona – Soverato i Corigliano-Rossano leżą nad Morzem Jońskim, nie Tyrreńskim (cuoppo rozdzielone wg wybrzeży). Sagra del pescespada w Bagnara Calabra: błędna „druga niedziela lipca” zastąpiona ostrożniejszym „tradycyjnie pierwsza niedziela sierpnia, data zmienna” (edycja 2026 wypadła 24–26 lipca). Dodane: dosłowne znaczenie „a ruota di carro”, opis feluki (passerella, maszt antenna), status IGP Tartufo di Pizzo od 2024 (pierwszy lód w Europie) — **⚠ błąd, poprawione 2026-09-23: Tartufo di Pizzo NIE jest w eAmbrosia, zob. „Stan 2026-09-23 (12)”**, sycylijskie pochodzenie Don Pippo jako źródło techniki formowania lodów jak arancini
- **Nie przyjęto z redakcji (street food)**: sugestia zmiany „w Cosenzy” na „w Cosenzie” – to ta sama błędna poprawka co w sesji 21.09, cofnięta 22.09 (zob. wyżej); poprawna forma to „Cosenzy” (Wikisłownik). Redaktor najwyraźniej pracował na starszej/innej wersji tekstu
- Workflow bez zmian: diff zdanie po zdaniu, WebSearch/WebFetch do weryfikacji każdego twierdzenia redaktora (także tych z sekcji „pewne fakty”), hugo build → skan `href="#"` w `public/` po każdej edycji → commit tylko zmienionych plików `content/` → push tokenem sibilianspirit (patrz `reference_github_push_auth.md`)

## Stan 2026-09-23 – fact-check redaktorski: Piazza San Rocco (Scilla)
- PL+EN (10bcf51): banały usunięte, Messyna → Mesyna, „św. Roch” w polskim tekście (Piazza San Rocco zostaje), feluki (wł. *feluche*, nie *felucche*) z masztem i kładką *passerella*; nagłówki kościoła i sekcji Wyspy Liparyjskie i Costa Viola z nowymi id
- **Etna z placu niewidoczna** – redaktor miał rację co do wniosku, ale nie co do przyczyny: profil SRTM pokazuje, że Peloritani NIE zasłaniają (kąt ok. 0,017 rad wobec 0,033 rad do szczytu Etny), zasłania zbocze nad Scillą (~500 m n.p.m., 1,7 km na SW). Tripadvisor twierdzi odwrotnie – niewiarygodne
- Winda (*ascensore*) Piazza San Rocco ↔ Marina Grande: otwarta 14.07.2021, wejście przez tunel od promenady (przy barze Zanzibar), sezonowa, we wrześniu 2025 zamknięta – ceny nie podajemy (1 € z 2021 niezweryfikowane na 2026)
- Rzeźba Scylli: Francesco Triglia, odsłonięta 26.07.2013, po budowie windy przeniesiona na zwieńczenie szybu
- **Nie przyjęte**: „szkoła wenecka” zamiast Mazzola (discoverscilla przypisuje figurę Giovanniemu Battiście Mazzolowi); „bilet kilka euro” – zostaje konkretna cena 3 € i godziny zamku, przeredagowane bez stylu raportu

## Stan 2026-09-23 (2) – fact-check redaktorski: katedra w Catanzaro
- PL+EN (ff7d635): tytuł bez „w sercu Kalabrii”; kalki „Catanzaro Cathedral”, centro storico, rione → dzielnica; archidiecezja/diecezja małą literą; description przepisany (był ucięty „…”)
- Sekcja o katedrach w Sienie i Pizie (zapychacz) usunięta wraz ze źródłami Siena i UNESCO (link „Just a moment...”); w jej miejsce konkatedra w Squillace: XI w., fundacja Rogera I, zniszczona 1783, ponowna konsekracja 6.05.1798, bazylika mniejsza 2015 (it.wikipedia); Catanzaro → Squillace 25 km / ok. 30 min (OSRM)
- **Przesada redaktora**: obraz Wniebowzięcia (ok. 5 × 2,5 m, szkoła neapolitańska, 1750) przeniesiony do MARCA 11.06.2025 – potwierdzone (SABAP), ale wg catanzaroinforma.it z 13.09.2026 konserwacja czeka jeszcze na przetarg, więc nie „ogląda się jej na żywo”; w FAQ opisane ostrożnie. Dzień otwarty pracowni 26.09.2026

## Stan 2026-09-23 (3) – fact-check redaktorski: Brązy z Riace
- PL+EN (6cea095): przyjęta stylistyka redaktora (monumentalne rzeźby, gruntowna konserwacja, w kontrapoście, Mesyna, karabinierzy, „Posąg A/B” zamiast „Bronzo”, „przetrwało kilkanaście”, osoby ustawowo zwolnione z opłat, pinakes z objaśnieniem, autobusy ATAM m.in. 27 i 28)
- **Błąd w tekście i u redaktora**: oczy NIE z kości słoniowej – białka z kalcytu, tęczówki z pasty szklanej; zachowane oko Posągu B z pięciu kamiennych elementów; z miedzi także rzęsy (it.wikipedia). Tabela materiałów poprawiona
- **Liczby „w 100% poprawne” wg redaktora – nie są**: ok. 220 m od brzegu (nie 200), głębokość w relacjach 6–10 m (Mariottini 2009: ~6 m, zgłoszenie z 17.08.1972: ~10 m), nie „8 m”; nurkowanie na wstrzymanym oddechu (*in apnea*). Poprawione też w blogu Najlepsze plaże PL+EN (było 200–300 m / 8 m)
- Hełmy: redaktor przypisał pewny hełm koryncki tylko B – wg it.wikipedia na hełm u A wskazują włosy wymodelowane pod nakryciem i ślady mocowania; potylica B pasuje do podniesionego hełmu albo obszernego nakrycia głowy. Opisane ostrożnie dla obu
- Cokoły antysejsmiczne z marmuru kararyjskiego zaprojektowane przez ENEA (2013, pierwsze takie zastosowanie) – potwierdzone, zastąpiły „antysejsmiczną podłogę”
- Nie przyjęte: nazwa muzeum w alt (zostaje polska, decyzja z 15.09), frazesy „absolutny fundament”, „absolutnie najwyższy poziom”, „na sam koniec włoskiego buta”; usunięcie Centro di Restauro we Florencji i ostrożnych sformułowań o atrybucjach; pewnik o komorze mikroklimatycznej (it.wikipedia potwierdza ją tylko dla 2013). Strona muzeum `come-arrivare` odrzucała połączenia (ECONNREFUSED)

## Stan 2026-09-23 (4) – fact-check redaktorski: Cattolica di Stilo
- PL+EN (dfe7249): odmiana Cattoliki/Cattolicę/Cattolice (id nagłówków bez zmian), „w Kalabrii” zamiast „w regionie Kalabria”, oczka na kostce, katholikon w intro zamiast powtórzonego akapitu o nazwie, św. Jan Theristis (Żniwiarz), apsydy bema/prothesis/diakonikon, arabskie inskrypcje (odkryte 1997) także w tekście głównym, description przepisany (był ucięty „…”)
- **Błędy redaktora**: wzór cegieł to fryz ząbkowy *a dente di sega*, NIE jodełka *spina di pesce* (błąd był też w oryginale); zamknięcie przed otwarciem 29.07.2026 trwało niemal 10 miesięcy, nie „niemal rok”; Orsi przeprowadził pierwszą nowoczesną restaurację 1912–1927 (it.wikipedia), nie „ponowne odkrycie”; autobus lokalny ze stacji niepotwierdzony – zostało „samochód lub taksówka”
- Potwierdzone: prace z PNRR (burze, bariery architektoniczne, park Clarisse – finestresullarte.info); „jedna kolumna do góry nogami” → w podstawach kolumn odwrócone kapitele
- Droga Monasterace Marina → Stilo: w OSM nazwa „Strada Provinciale 9”, ref SS110 – na stronie „SS110 (oznaczana też jako SP9)”, ok. 13 km
- Heredoki w Bash z długim tekstem nadal się sypią – skrypty i pliki pisać narzędziem Write

## Stan 2026-09-23 (5) – fact-check redaktorski: Makaron fileja
- PL+EN (a98b3d5): „tego dania spróbować” (dopełniacz), wymowa bez odniesienia do angielskiego „yes” w PL (w EN zostaje), tyrreńskim, semolina zamiast „mąki semolowej”, świderek zamiast „śruby”, ragù z koziny, „Wersje smakowe”, „doskonale łączy się z gęstymi sosami”, lody tartufo di Pizzo; description przepisany (był ucięty „…”)
- **Sagra doprecyzowana**: redaktor pisał o „słynnej Sagra della Fileja” – nie ma jednej; wpisana Sagra di Fileja e Ceci w Pannaconi (gmina Cessaniti, 36. edycja 6.08.2026, źródło sagreautentiche.it) oraz sagry w Filandari i Briatico
- Potwierdzone: Pecorino del Monte Poro DOP – rozporządzenie wykonawcze 2020/974 z 6.07.2020 (Dz.U. UE L 215 z 7.07.2020)
- Nie przyjęte: wino Cirò Rosso do filei (Cirò to prowincja Crotone, nie Vibo – bez lokalnego związku)

## Stan 2026-09-23 (6) – fact-check redaktorski: Galleria Nazionale di Cosenza (Palazzo Arnone)
- PL+EN (77b5708): lesene → lizeny, łuk pełny → półkolisty, „figury zwycięstw” → postacie Wiktorii w narożach (wg luoghidelcontemporaneo.cultura.gov.it), altura di Triglio → wzgórze Triglio, Quattrocento/Novecento → XV–XX w., Fisco Regio / Regia Udienza / Calabria Citeriore po polsku z oryginałem w nawiasie, pałac rodzaju męskiego, osoby z niepełnosprawnościami; nagłówek „Majestat renesansu” → „Renesansowy pałac – architektura Palazzo Arnone” (nowe id; „perła” od redaktora odrzucona); description przepisany (był ucięty „…”); linki do Castello Svevo prowadzą teraz do strony zamku
- **Błędy redaktora**: XVIII-wieczne *corpi di fabbrica a monte* to części położone wyżej na zboczu, nie „nadbudowa wyższych kondygnacji”; kolekcja Boccioniego to „disegni e incisioni” – ryciny, nie „szkice”; AMACO nie jest „przejmowane przez Consorzio Autolinee” – umowa z marca 2026 upadła, spółka w upadłości kursuje tymczasowo do 30.09.2026, zainteresowanie zgłosiło konsorcjum Cometra (Gazzetta del Sud 31.08.2026) – na stronie ogólna uwaga o reorganizacji i taksówka ze stacji; znacznik „[DO WERYFIKACJI] wstęp bezpłatny” odrzucony – bilet nadal 5 € / 2 €, bezpłatnie tylko w pierwszą niedzielę miesiąca (Domenica al Museo, artsupp/cosenzaok)
- Dodane: trzęsienie ziemi 1854 zawaliło trzecie piętro, nieodbudowane (it.wikipedia); grafiki Boccioniego ze zbioru Lydii Winston Malbin, w galerii od 1996; Preti (Il Cavalier Calabrese, ur. w Tavernie), Boccioni ur. w Reggio Calabria
- SUF → Palazzo Arnone wg OSRM 67 km / 58 min – „około godziny” zamiast 50 min. Strony cultura.gov.it i musei.calabria.beniculturali.it odrzucały połączenia (ECONNREFUSED)
- TODO: po 1.10.2026 sprawdzić, kto obsługuje autobusy miejskie w Cosenzy (Cometra?) i zaktualizować strony Cosenzy

## Stan 2026-09-23 (7) – Galleria Nazionale di Cosenza, druga tura
- PL+EN (adb85a8): redaktor przysłał tę samą redakcję co w (6) – większość była już wgrana; nowe poprawki po diffie
- **Błąd w tekście, redaktor miał rację**: bastiony to nie XVII w. – pierwszy wzniesiono w 1747 r., cztery narożne w 1758 r. z woli gubernatora, po pożarach z 1734 i 1747 (it.wikipedia). Budynek przekazano ministerstwu kultury w latach 80. XX w.
- Potwierdzone i dodane: rysunki przygotowawcze do „Śmiechu” (*La risata*, 1911, MoMA); egzemplarz „Unikalnych form ciągłości w przestrzeni”; wystawy czasowe (Rembrandt 2019, Hokusai/Hiroshige 2022, Manet 2023) zamiast wypełniacza w sekcji „Wydarzenia”
- Nazwa w polskich zdaniach: „Galeria Narodowa w Cosenzy” (odmieniana; tytuł strony zostaje włoski); 3 nagłówki H2 z nowymi id ASCII; usunięte „skarbnica kultury”, „kulturowy pomost”
- Nie przyjęte: „w Cosenzie” (poprawnie: Cosenzy), Paola → Cosenza 25 min (zostaje 22 min), autobusy AMACO jako zalecany dojazd (spółka jest w upadłości)

## Stan 2026-09-23 (8) – fact-check redaktorski: Tradycja połowu miecznika (Scilla)
- PL+EN (b96c2dd): wypływają w morze, maszt/wieża kratownicowa zamiast kalki *traliccio*, pomost dziobowy, Mesyna, w Chianalei, w Bagnarze Calabrze, lokalnych sagr, palangari objaśnione (sznury haczykowe), „filar nadmorskiej kuchni”, „Powrót do Scilli”; description przepisany (był ucięty „…”)
- Dodane i potwierdzone (culturalimentare/ICCD, cibotoday, clicksicilia): harpunuje się najpierw samicę, bo samiec zostaje przy partnerce; *cardata da cruci* = wielokrotny krzyż wydrapywany paznokciami na prawym policzku/skrzelach; św. Marek = patron harpunników
- **Przesada redaktora**: „potwierdzona reguła biologiczna” – źródła opisują to jako tradycję rybacką, nie wynik badań; na stronie „reguła z wielopokoleniowej obserwacji”. Inwokacja: zostaje zapis z karty ICCD „San Marcu è binirittu”, wariant redaktora „San Marcu binirittu!” podany obok. „Scylli i Mesyny” odrzucone (Scylla = potwór) – jest „dzisiejszej Scilli i Mesyny”; „szlachetny przeciwnik” przeniesiony do opisu cardaty (tak podają źródła)

## Stan 2026-09-23 (9) – fact-check redaktorski: Lungomare Falcomatà (Reggio)
- PL+EN: bulwar „w Reggio”, „sformułowanie przypisywane D’Annunziowi”, **fatamorgana** (łącznie, małą literą – norma PWN; na tej stronie; 6 innych plików PL ma jeszcze „Fata Morgana”/„fata morgana” – do decyzji), nagłówek „Architektura liberty” → „Zabytkowe pałace” (Villa Zerbi = neogotyk wenecki), tessery, Wiktor Emanuel III, „władze Reggio” zamiast Comune, passeggiata + lody/granita z bergamotką, Wiosna Reggio (*Primavera di Reggio*); description przepisany (był ucięty „…”)
- Potwierdzone: Valentino asesor ds. robót publicznych od 1911, potem burmistrz (lata kadencji w źródłach rozbieżne 1914/1916 – bez daty); Corso Vittorio Emanuele III = via Marina alta, poziom wyżej, z kamienicami liberty (it.wikipedia); Cippo Marmoreo: projekt **Camillo Autore**, brązowa Atena **Antonio Bonfiglio**, odsłonięty V 1932 (classicult.it)
- **Nie przyjęte**: Paolo Orsi jako odkrywca term i murów – niepotwierdzone (turismo.reggiocal.it: termy odsłonięte przy odbudowie po 1908, bez nazwiska); „perła weneckiego neogotyku”; „współczesny pomnik” Ateny (to 1932); włoska nazwa muzeum w PL (zostaje polska, także w „W pobliżu” zamiast starego „Museo Nazionale della Magna Grecia”)

## Stan 2026-09-23 (10) – fact-check redaktorski: Plaże Tropei
- PL+EN: banały usunięte (Karaiby, „dramatyczne klify”, „mniej znany skarb”), klify z piaskowca i tufu, Morze Tyrreńskie w intro, „był wyspą”, kamieniołomem, lokalsów → miejscowych, belvedere → punkt widokowy, spiaggia libera objaśniona, Cipolla Rossa di Tropea Calabria IGP (pełna nazwa z „Calabria” – redaktor ją pominął); styl urzędowy o okresie kąpielowym i Scoglio del Palombaro przepisany; description przepisany (był ucięty „…”)
- **Redaktor miał rację**: ze Spiaggia del Cannone (przy molo, osłonięta Scoglio di San Leonardo) nie ma widoku na Santa Maria dell'Isola – jest widok na San Leonardo i port (tropea-tourism.com)
- **Błędy redaktora**: „gruboziarnisty piasek” – tropea-tourism o Rotondzie: „sabbia molto sottile”, zostało „jasny piasek” (zamiast „biały”); „pociąg z lotniska Lamezia” – lotnisko nie ma stacji: pociąg z Lamezia Terme Centrale niecała godzina, z lotniska z autobusem ok. 1 godz. 10–20 min
- Okres kąpielowy 1.05–31.10 potwierdzony dla 2025; dla 2026 dekrety regionu (4816, 5441) dotyczą klasyfikacji wód – na stronie „ostatnio od 1 maja do 31 października”

## Stan 2026-09-23 (11) – fact-check redaktorski: Muzeum Archeologiczne w Reggio (MArRC)
- PL+EN (0502e1a): „relikt Porticello” → wrak w Porticello (wł. *relitto*), Głowa z Bazylei / Głowa Filozofa z włoskim w nawiasie, Lokroi Epizephyrioi i Locri już nie jako dwie kolonie, powtórzenia w intro, historii i na poziomie E usunięte, chronologia gmachu uporządkowana (1932–1941, zbiory wywiezione w czasie wojny, 1954 częściowe otwarcie, 1959 inauguracja, 2009 zamknięcie, XII 2013 Brązy), najbogatsza zamiast najistotniejszej, Wielka Grecja zamiast Magna Graecia, audioprzewodnik; description przepisany (był ucięty „…”)
- Dodane wg it.wikipedia: Palazzo Piacentini to pierwszy we Włoszech gmach zaprojektowany od podstaw jako muzeum; Orsi zaproponował muzeum po trzęsieniu 1908
- Źródło „Palazzo di Giustizia | Turismo Roma” usunięte (Calderini, nie Piacentini) i zastąpione it.wikipedia Palazzo Piacentini
- Dojazd: listy kilkunastu linii ATAM zastąpione liniami 27/28 z lotniska + pociąg ze stacji Reggio di Calabria Aeroporto do Lido
- **Nie przyjęte**: włoska nazwa muzeum w polskich zdaniach (zostaje „Narodowe Muzeum Archeologiczne”, decyzja z 15.09); encje `&ndash;`/`&euro;` z pliku redaktora; uogólnienie godzin wolontariuszy TCI („wybrane dni”) – zostały konkretne dni wg strony muzeum z prośbą o sprawdzenie; ocena „bez sensu jeździć autobusami” złagodzona. Strona muzeum nadal nie odpowiada na curl

## Stan 2026-09-23 (12) – fact-check redaktorski: Tartufo di Pizzo
- PL+EN (7351252): czas przeszły w anegdocie o Don Pippo, arystokratyczne wesele (nie „patrzyjuszowskie”), truflę/trufli, lokal z ponad stuletnią tradycją (nie *secolare*), w Gelaterii Enrico w dzielnicy Marinella (Via Prangi), Wybrzeże Bogów w intro, Murat i Piedigrotta (w tufie) opisane przy linkach; description przepisany (był ucięty „…”)
- **IGP rozstrzygnięte w eAmbrosia** (filtr `protectedName` przez `eambrosia-public-api/api/gi-applications/filter`, ciało zapytania jak w UI rejestru; curl dostaje 301, działa z przeglądarki Playwright): „Tartufo di Pizzo” nie figuruje ani jako zarejestrowane, ani jako wniosek (kontrola: Cipolla Rossa di Tropea Calabria 2008, Peperoncino di Calabria 11.06.2026 – są). Zdanie „w 2024 r. pierwszy lód z IGP w Europie” na Street food PL+EN (sesja 22.09) było błędne – poprawione; „wniosek odrzucony” na stronie Pizzo zastąpiony „nie trafiła do rejestru” (odrzucenia nie da się potwierdzić)
- **Błędy redaktora**: „wiśnia nie jest dopuszczona” – disciplinare z GU 12.12.2007 wprost dopuszcza *ciliegia sciroppata* i posypkę kakao + cukier pół na pół (zostaje); „procedura utknęła na etapie krajowym” – nazwa została przekazana Komisji; „odczekać w temperaturze pokojowej” – nie ma tego w specyfikacji (zdanie o „lekko przymarzniętym” zastąpione neutralnym „zjada się od razu w lodziarni”); ceny 6–8 € niezweryfikowane – nie dodane

## Stan 2026-09-23 (13) – fact-check redaktorski: Zamek Normański w Bovie
- PL+EN (75cc10c): tytuł „Zamek Normandzki” → „Zamek Normański”, sklepienie kolebkowe (nie beczkowe), machikuły (wł. *caditoie*), wieża Torre Parcopia cylindryczna z szerszą podstawą (nie „unicyrkularna”), greka kalabryjska / *grecanico*, Wielka Grecja, „dostępne bezpłatnie”; usunięte zdanie z karty katalogowej (współrzędne WGS84, własność podmiotu publicznego) i asekuracyjne zdanie o przyczynach ruiny; description przepisany (był ucięty „…”); pigułka „Zamek Normański” także na Sentiero dell'Inglese; w „W pobliżu” „Dziedzictwo grekanickie” (tak jak tytuł strony docelowej, nie „grekańskie”)
- **Legenda uzupełniona szerzej, niż proponował redaktor**: odcisk stopy tradycja przypisuje legendarnej królowej-założycielce Bovy (it.wikipedia: ormiańska; reggiotoday: grecka, Oichista), skarb strzeżony przez węża; wariant z Matyldą z Canossy istnieje (calabriagreca.it), ale mówi, że dziewczyna o pasującej stopie pochodzi z jej rodu – nie jest to główna wersja, jak podał redaktor
- Dojazd Reggio → Bova: „około godziny (ok. 55 km), SS106 + SP24” (OSRM 53 km / 64 min); było 1 h 15–1 h 30 i 55–65 km – redaktor uznał te wartości za poprawne
- **normański vs normandzki** (decyzja użytkownika): *normański* = Normanowie (podboje, zamki, katedry, styl – cała Kalabria), *normandzki* = region Normandia (Wyspy Normandzkie, cydr normandzki). Zamienione sitewide w `content/pl` (38 wystąpień w 5 plikach: zamek w Gerace – tytuł i 4 id nagłówków ASCII `normanski`, Catanzaro, Scilla, Stilo, lista Kierunki); w polskim tekście nie ma już „normandzki”, 0 martwych kotwic
- Do decyzji: „greko kalabryjski” w Magna Graecia (FAQ) i Dziedzictwie grekanickim

## Stan 2026-09-23 (14) – fact-check redaktorski: Festiwal czerwonej cebuli (Tropea/Ricadi)
- PL+EN (bd8d6e8): tytuł „Festiwal czerwonej cebuli z Tropei” (nie „w Tropei” – festiwal jest w Ricadi), description przepisany (był ucięty „…”), „Powrót do Tropei”; typologie → formy sprzedaży z objaśnieniem (cipollotto, consumo fresco, da serbo = warkocze *trecce*); dżem → konfitura; słoność sera zamiast „wytrawności”; pełne nazwy gmin IGP Fiumefreddo Bruzio, Belmonte Calabro; objaśnione wyścigi w workach, *giganti* i *camejiuzzu di fuoco* (trzcinowy „ognisty wielbłąd” z fajerwerkami)
- **Słodycz**: usunięta „wysoka zawartość cukru” – słodycz wynika głównie z niskiej zawartości kwasu pirogronowego (brak ostrości). Tezy redaktora, że wyższy cukier to „mit”, nie przyjęto wprost – źródła włoskie są niezgodne (cookist: „nie tylko więcej cukru, ale i mniej kwasu”)
- **Błąd redaktora**: „w Ricadi jest tylko jedna stacja” – w gminie są dwie: Ricadi i Santa Domenica; Tropea → Ricadi pociągiem ok. 10 min, kursy rzadkie
- Nie przyjęte: anegdota o starszych Kalabryjczykach gryzących cebulę jak jabłko (niezweryfikowalna), Caciocavallo Silano DOP na stoiskach sagry (niepotwierdzone)

## Stan 2026-09-23 (15) – fact-check redaktorski: Kościół Piedigrotta (Pizzo)
- PL+EN: banały usunięte („najbardziej niezwykłe w całych Włoszech”, „kamienna opowieść/katecheza”), medagliony → medalony, grupy dewocyjne → figury lokalnego kultu, polskie imiona świętych (Franciszek z Paoli – patron Kalabrii, Antoni z Padwy, Matka Boża Pompejańska…), tufo/arenaria/calcarenite objaśnione; ostrzeżenie o stromym podejściu z plaży do centrum; zdanie o fotografowaniu i chłodzie przeniesione do informacji praktycznych; description przepisany (był ucięty „…”)
- **Wyciekła notatka robocza** „To dane do ponownej weryfikacji przed publikacją” w akapicie o biletach – usunięta; bilety „stan na czerwiec 2026”, zimą do 17:00; bilet łączony z Castello Murat (zamkiem aragońskim) – ten sam obiekt co „Castello Aragonese”
- **Błąd redaktora**: „koniec XVII w. + dzwon 1632 to nielogiczne” – it.wikipedia podaje katastrofę „verso la fine del 1600”, dzwon jest po prostu starszy od katastrofy; zostaje „pod koniec XVII wieku” z dopiskiem
- Dodane wg it.wikipedia (Chiesetta di Piedigrotta, dodana do źródeł): marynarze z Torre del Greco, obraz Maria SS. di Piedigrotta (kult neapolitański – stąd nazwa; potwierdza sugestię redaktora [DO WERYFIKACJI]) w kajucie kapitana; dokument z 1725 – fundatorzy Giovanni Benedetto i syn Antonio (1675); Angelo Barone zmarł 1915, zostawiał bloki tufu na posągi; Giorgio = syn Alfonsa, 1969 (nie „koniec lat 60.”), dwa medalony
- Nie przyjęte: „Santa Rita koronowana przez Anioła Śmierci” skrócone do „św. Rita” (za redaktorem – szczegół niezweryfikowany)

## Stan 2026-09-23 (16) – fact-check redaktorski: Castello Murat (Pizzo)
- PL+EN: tytuł „Castello Murat w Pizzo”, nagłówek „od twierdzy do miejsca egzekucji” (nowe id ASCII, bez „sceny królewskiego dramatu”), „góruje w samym sercu” → „stoi na klifie w historycznym centrum”, Trentacapilliego, „kameralne muzeum o wyraźnie tematycznym charakterze” → „niewielkie muzeum historyczne”; description przepisany (był ucięty „…”)
- **Redaktor miał rację**: „Ferdynand I Aragoński” to król Aragonii – zamek rozbudował **Ferdynand I Neapolitański (Ferrante)**, dekret z 12.11.1480 (it.wikipedia Castello di Pizzo); hełm Canovy to fragment ok. 5-metrowego posągu **Ferdynanda IV Burbona** w stroju rzymskiego wodza, stał w Pizzo do 1860, zniszczony przez garibaldczyków – nie rzeźby „przypisywanej” bez tematu; manekiny w strojach z epoki potwierdzone (progettostoriadellarte: cele w półpodziemiach, sala procesu i cela na 1. piętrze, spowiedź u kanonika Masdei)
- **Błąd redaktora**: stacja Pizzo NIE leży „u stóp klifu w Marina di Pizzo” – it.wikipedia: ok. 2 km na południe od centrum, w località Stazione; pieszo do zamku 1,6 km / 21 min (OSM routed-foot), tylko regionalne przez Tropeę; Vibo Valentia-Pizzo (IC/FR/Italo) 3,6 km / ~48 min pieszo – taksówka. Nie przyjęte też: „popiersie Murata dłuta Castexa” (niezweryfikowane), „konny” posąg (źródła opisują stojącą postać w stroju rzymskim), cytat po włosku „Salvate il viso, mirate al petto” z tłumaczeniem „serce” (niespójne) – jest wersja francuska *Épargnez le visage, visez au cœur. Feu !*
- Dodane: wyprawa z Korsyki miała lądować pod Salerno, burza zepchnęła ją do Kalabrii; grób = wspólna mogiła w podziemiach San Giorgio Martire, płyta pośrodku nawy (nie „krypty” jak u redaktora); źródła it.wikipedia Castello di Pizzo i progettostoriadellarte

## Stan 2026-09-23 (17) – fact-check redaktorski: Santa Maria dell'Isola (Tropea)
- PL+EN: banały usunięte („niekwestionowany symbol”, „wizytówka”, „najczęściej fotografowany w całych Włoszech”), szyk „ascetyczni mnisi”, „napływali licznie”, opuncje (nie „kaktusy opuncji”), „przy dobrej widoczności”, punkt widokowy zamiast „belwederu”/„łapie się kadr”, „Powrót do Tropei”; description przepisany (był ucięty „…”)
- **Redaktor miał rację**: Grotta del Palombaro to grota morska z małą plażą pod sanktuarium, dostępna głównie od wody (kajak, rower wodny, łódź) – nie przejście między plażami Rotonda i Linguata; Tropea leży na odnodze *via Tropea* (Lamezia – Rosarno). Rozkład e656: z dalekobieżnych stają tylko nocne Intercity Notte (794/795/894 Turyn, 1589 Mediolan); Frecciarossa i dzienne IC przez Vibo Valentia-Pizzo. Zdanie na Costa degli Dei („szybkie Intercity i Frecce omijają”) pozostaje poprawne
- Dodane: Roger Borsa = syn Sichelgaity (donacja potwierdzona 1090); Stromboli ok. 60 km (wyliczone z współrzędnych, ok. 61 km)
- Nie przyjęte: uogólnienie programu Ferragosto („tradycyjnie… np. orkiestry”) – zostaje konkretny program 2026 wg strony sanktuarium; wzmianka o warkoczach cebuli z sekcji uzupełnień (poza tematem strony)

## Stan 2026-09-23 (18) – fact-check redaktorski: Arena dello Stretto (Reggio)
- PL+EN (c0cd6ee): „Jego półkolista forma” (amfiteatr), „rozbłyśnie światłami”, „funkcjonowało molo”, posąg (nie „posążka”), obelisk zamiast *cippo*, linia kolejowa schowana pod ziemię zamiast *intubamento*, podwyższenie zamiast „pontonu”, Wiktor Emanuel III, Wielka Grecja, Edoarda Tresoldiego, „najpiękniejszy kilometr” jako sformułowanie przypisywane D’Annunziowi, muzeum w linkach po polsku; description przepisany (był ucięty „…”)
- **Redaktor miał rację**: Atena Promachos Bonfiglia trzyma włócznię i tarczę, w kroku z lewą nogą do przodu (viviamolacalabria, sunmoon.eu); posąg obrócił w 2001 r. burmistrz Italo Falcomatà, bo „prawdziwi wrogowie są w mieście” (it.wikipedia – podane jako przekaz, bez dopowiadania o mafii); zejście na ląd króla 31.07.1900 po zabójstwie Umberta I w Monzy (it.wikipedia); arena ok. 270 m od Piazza Italia, Piazza Indipendenza ok. 600 m dalej (przy muzeum)
- Dojście wg OSM routed-foot: Reggio Calabria Centrale 1,2 km / ok. 15 min, stacja Reggio Lido ok. 650 m / ok. 10 min, muzeum ok. 650 m w linii prostej – na stronie „10–15 min”
- Nie przyjęte: teza o znaczeniu miejsca dla propagandy faszystowskiej (niezweryfikowane); encje `&ndash;`/`&bdquo;` z pliku redaktora; włoska nazwa muzeum

## Stan 2026-09-23 (19) – fact-check redaktorski: Chianalea (Scilla)
- PL+EN: banały usunięte („miniaturowa Wenecja” we wstępie, „nie skansen”, „widok, który zostaje w pamięci”), zaułki zamiast „punktów”, makaron (maccheroni/paccheri) zamiast „pasta, maccheroni lub paccheri”, renowacje zamiast „restauracji” zamku, Fontana dei Tre Canali w nawiasie, „figuruje na liście I Borghi più Belli d'Italia” (nie „należy do stowarzyszenia” – członkami są gminy), „Powrót do Scilli”; description przepisany (był ucięty „…”)
- Dodane i potwierdzone: etymologia *Piano della Galea* / *Canalea*, też *Acquagrande* (incostaviola.it); Scaro Alaggio = pochylnia do wyciągania łodzi; cała Chianalea to ZTL tylko dla mieszkańców z przepustką, wjazd kontrolowany kamerą (comune.scilla.rc.it/it/page/ztl); stacja Scilla → Chianalea 1,1 km / ok. 15 min (OSM routed-foot, współrzędne stacji z it.wikipedia); salmoriglio „często z czosnkiem i natką”
- Pomosty restauracji na palach (*pedane sul mare*) istnieją – sezonowe, np. Il Casato, Lo Scoglio d'Ulisse – zostały z dopiskiem „latem”
- **Nie przyjęte**: Castello Ruffo codziennie 9:30–13:30/15:00–19:00, 2 €, dzieci do 10 lat i 70+ gratis – to dane ze starszych stron (FB, ilturista); zostaje komunikat gminy z 29.06.2026 jak na stronie zamku (pn. zamknięte, 3 €); *spadare* jako nazwa łodzi (spadara = łódź z sieciami dryfującymi, zakazanymi w UE – nie harpunowa); „Fontana Ruffo XVI w.” (niezweryfikowane)

## Stan 2026-09-23 (20) – fact-check redaktorski: Castello Ruffo (Scilla)
- PL+EN (bd466a9): najważniejszy zabytek (nie „obowiązkowy punkt”), sień ze sklepieniem odcinkowym (wł. *androne a volta ribassata*, nie „andron”), lenno (nie *feudo*), standardowy bilet (nie *bilet unico*), kasa biletowa, eksponaty przyrodnicze, luntre + *pesce spada*, XII księga *Odysei* (nie „Pieśń”), Dionizjusz I Starszy z Syrakuz, „Powrót do Scilli”, przejrzystość powietrza zamiast pogody; feluki (wł. *feluche*) z pomostem *passerella* (było błędne „feluca lub passarella” jako dwa typy łodzi); description przepisany (był ucięty „…”)
- **Błąd w tekście, którego redaktor nie zauważył**: De Navowie nie od 1412 – w 1469 r. Ferdynand I Neapolitański nadał zamek Gutierre De Navie (it.wikipedia, turismo.reggiocal); sprzedaż Paolowi Ruffo, hrabiemu Sinopoli, 26.12.1533 za 30 000 dukatów (strettoweb). Latarnia 1913 potwierdzona (it.wikipedia: zamknięto najwyższą część zamku)
- Redaktor miał rację: źródło Forte di Altafiumara (inna twierdza, Santa Trada) zastąpione it.wikipedia Castello Ruffo di Scilla + strettoweb
- Etna usunięta z panoramy i FAQ – zasłania ją zbocze nad Scillą (ta sama geometria co z Piazza San Rocco, sesja (1))
- **Nie przyjęte**: godziny 9:30–13:30/15:00–19:00, bilet 2 €, darmowe wejście dla dzieci do 10 lat i osób 70+, telefon 0965 704422 – dane ze starszych stron (ilturista, FB). Zostały dane z komunikatu gminy z 29.06.2026 (tak jak na stronie Chianalei); telefon 0965 616629 opisany jako „podany w komunikacie gminy”. Strona gminy nie odpowiadała (DNS EAI_AGAIN)

## Stan 2026-09-23 (21) – fact-check redaktorski: blog Pogoda w Kalabrii
- PL+EN (5d39e17): „zapada w sen” → pustoszeje, „pękają w szwach” → są zatłoczone, „zupełnie inny świat” → „klimat jest zupełnie inny”, „uderzenie frontów” → fronty nadciągające znad Morza Tyrreńskiego, W poszczególnych dniach, równina Sant'Eufemia (*Piana di Sant'Eufemia*) przy lotnisku Lamezia, Lungomare Falcomatà, Gizzeria Lido, płatne kąpieliska (*lidi*), scirocco z pyłem znad Sahary, przerwa popołudniowa w sklepach; „na płaskowyżu Sila” / „w masywie Pollino/Aspromonte” w części miejsc (odmiana „Sili” nadal poprawna)
- **Redaktor miał rację**: „góry sięgające prawie 2000 m” – Pollino przekracza 2200 m (Serra Dolcedorme 2267 m); Sila i Aspromonte „prawie 2000 m” zostają obok
- Potwierdzone: Cosenza → Camigliatello 33 km / 38 min (OSRM) – „około 40 minut” zostaje
- **Nie przyjęte**: „efekt Venturiego/zjawisko dyszowe” na Punta Pellaro (źródło turismo.reggiocal mówi tylko o stałym wietrze – jest „niemal stały wiatr z Cieśniny”); „Museo Archeologico Nazionale” w PL (zostaje polska nazwa); „wydaje się być na wyciągnięcie ręki”, „zatłoczone do granic możliwości”, „oferują warunki” (kalki/banały); wyjazd Włochów „wraz z rozpoczęciem roku szkolnego” (szkoła rusza w połowie września – jest „przed początkiem roku szkolnego”)

## Stan 2026-09-24 – spis treści w złym miejscu (Scilla, Locri)
- PL+EN (5481865): w Scilli i Locri `boc-toc` stał w środku tekstu (po 2–3 sekcjach H2) i wymieniał tylko sekcje za sobą – przeniesiony pod intro, przed pierwszy H2, z pełną listą sekcji (Scilla 5, Locri 7)
- Skan całego `public/` (TOC przed pierwszym H2 treści, wszystkie H2 z id w TOC, H2 bez id): poza tymi 4 stronami 0 błędów

## Stan 2026-09-24 (2) – zaślepki w ramkach „W pobliżu”
- 30 pigułek `boc-nearby-pill` z `href="#"` (Scilla, Locri, Gerace, Pizzo PL+EN) przewijało stronę do góry/w przypadkowe miejsce. Miejsca mające stronę w serwisie podlinkowane (plaża Locri, termy Acconia, Capo Vaticano), pozostałe (Villa San Giovanni, Bagnara, Palmi, Pentedattilo, Punta Pezzo, Siderno, Roccella, Caulonia, Vibo, Lamezia) → `<span class="boc-nearby-pill boc-nearby-static">` bez efektu hover; CSS v=45
- Hover kafelka (v=46): `.page-content a:hover` (terakota) nadpisywał biały tekst na granacie – dodany selektor `.page-content a.boc-nearby-pill:hover`; plakietka odległości po najechaniu terakotowa z białym tekstem, `max-width: 60%` zamiast łamania „20 km”
- Zasada: w „W pobliżu” nigdy `href="#"` – link do istniejącej strony albo `span.boc-nearby-static`. W `public/` 0 wystąpień `href="#"`

## Stan 2026-10-09 – blog: trzy wpisy z planu na listopad (napisane, czekają na redakcję)
- Wypchnięte z **przyszłą datą** (05ce08e, 55653c5) – niewidoczne w buildzie, sitemapie i RSS do dnia z `date:`: **#3 Mapa Kalabrii** (`content/pl/blog/mapa-kalabrii.md` / `content/en/blog/map-of-calabria.md`, date 2026-11-01), **#9 Czy Kalabria jest bezpieczna** (`czy-kalabria-jest-bezpieczna.md` / `is-calabria-safe.md`, date 2026-11-15), **E1 Where is Calabria** (tylko EN, `where-is-calabria.md`, date 2026-11-15). Po redakcji użytkownika zmienić `date:` na dzień publikacji. Podgląd lokalny: `hugo server --buildFuture`
- **Własna mapa**: `static/images/maps/mapa-kalabrii.webp` i `map-of-calabria.webp` (1600×900) rysowane PIL-em z granic regionów (Nominatim) i przebiegu A2/SS106 (OSRM) – skrypt `fact-checker/map/make_map.py` (poza repo, cache w `fact-checker/map/cache`); punkty, etykiety PL/EN i legenda w stałych na górze skryptu. Atrybucja „© autorzy OpenStreetMap” w podpisie. `.gitignore` ma wyjątek `!static/images/maps/*.webp`
- Tabele odległości we wpisie o mapie: OSRM table z 9.10.2026 (`fact-checker/map/distances.py`); wartości zgodne z wcześniejszymi ustaleniami (SUF–Tropea 55 km/1 h, Reggio–Locri 110 km, Reggio–Catanzaro 157 km, Stilo–SUF 100 km). Nowe: Scalea–Tropea 172 km/3 h, A2 przez całą Kalabrię (Laino Borgo–Reggio) 292 km/3,5 h, Rzym–Reggio 693 km, Neapol–Scalea 223 km
- **Statystyki przestępczości**: „Indice della criminalità 2025” Il Sole 24 Ore (zgłoszenia z 2024 r., 106 prowincji) ma publiczne API: `https://lab24.ilsole24ore.com/indice-della-criminalita/classifica/prc/uti.php?a=cambia-classifica&IDindicatore={ID}&anno=2025` (ID 123 = ranking ogólny, 111 kieszonkowe, 109 kradzieże; lista ID w HTML strony prowincji). Ranking ogólny: Catanzaro 47., Vibo Valentia 55., Crotone 78., Reggio 80., Cosenza 99.; kieszonkowe – Vibo Valentia ostatnia (106.); ciemna strona: usiłowania zabójstw Crotone 1., kradzieże aut Catanzaro 15. i Reggio 17., podpalenia Crotone 2., Cosenza 3. Skrypt `fact-checker/crim_parse.py`
- Zweryfikowane do wpisu o bezpieczeństwie: Rinascita-Scott – 207 skazanych 20.11.2023, apelacja XII 2025 (ponad 150); wszystkie gminy Kalabrii w strefach sejsmicznych 1–2 (261 + 148, DGR 47/2004); ISPRA: 143 km² pożarów do połowy IX 2025; ISTAT 2024: 5,2 ofiary wypadków na 100 tys. (Włochy 5,1); SS106 – 228 ofiar 2013–2023; ponad 200 lekarzy z Kuby (Euronews VII 2026); porwania dla okupu wygasły w latach 90. (nie „na początku lat 90.” – Sgarella 1997)
- Nie udało się pobrać treści MSZ: `gov.pl/web/wlochy/idp` przekierowuje do aplikacji JS `odyseusz.gov.pl/IT` (bez publicznego API) – we wpisie tylko ogólne zalecenia i link; status wdrożenia NUE 112 w Kalabrii niepotwierdzony, w tabeli „112 – europejski numer alarmowy (karabinierzy)”
- Typografia w .md: `'Ndrangheta` po spacji Goldmark zamienia na otwierający ‘ (błędny znak) – we wpisach użyty apostrof typograficzny `’Ndrangheta`, `’ndrina` (w `*'nduja*` po gwiazdce problemu nie ma); w prozie EN cudzysłowy “ ”. Linki w komórkach tabel HTML muszą być znacznikami `<a>` – Markdown w surowym HTML się nie renderuje
- Hero i og:image wpisu = pierwszy `<img>` w treści (partial hero-image), nie `image:` z frontmattera (ten idzie do kart) – pierwsze zdjęcie w treści dobierać pod podgląd FB
- **Publikator FB skanuje tylko `*.html`** (`scripts/fb_publish.py`, `rglob("*.html")`) – wpisy blogowe w `.md` (#1, #2 i nowe) nie są w puli auto-publikacji; plan bloga zakłada inaczej. Do decyzji: rozszerzyć skan o `.md` z filtrem `date <= dziś`
- Stan serwisu 9.10.2026: Senuto Base 2.0 – TOP10 3, TOP50 20, widoczność 12 (plan z 12.09 podawał 0/3 z bazy standardowej – nieporównywalne); publikator FB codziennie od 23.09 bez błędów; bestofcalabria.com nie ma projektu w Ahrefs (GSC stamtąd niedostępne)
- Ryanair, lista tras z API `views/locate/searchWidget/routes/en/airport/{SUF|REG|CRV}` (9.10.2026): SUF 29 kierunków (m.in. KTW, KRK, WMI, WRO, STN), REG 13 (KTW, STN), CRV 5
- TODO: w dniu publikacji dodać linki zwrotne z Jak dojechać / Wynajem samochodu / Plan 7 dni do nowych wpisów (wcześniej dawałyby 404); zaległe linki zwrotne do #1 i #2; kolejne z planu: #14 'Nduja przepisy, #22 Co przywieźć (grudzień)

## Stan 2026-10-09 (2) – publikacja wpisów #3, #9, E1
- OPUBLIKOWANE na polecenie użytkownika („publikuj, 7, 8, 9”) bez osobnej redakcji: Mapa Kalabrii / Map of Calabria – date 2026-10-07; Czy Kalabria jest bezpieczna / Is Calabria safe – 2026-10-08; Where is Calabria (EN) – 2026-10-09
- Linki zwrotne dodane akapitem przed FAQ: Jak dojechać i Plan 7 dni → mapa; Wynajem samochodu → bezpieczeństwo + mapa (PL+EN; Getting there także → Where is Calabria)
- Nadal otwarte: publikator FB nie widzi wpisów .md; zaległe linki zwrotne do #1 i #2; uwagi „do sprawdzenia” z sesji (MSZ/Odyseusz)

## Stan 2026-10-11 – redakcja wpisów Mapa Kalabrii i Czy Kalabria jest bezpieczna przez agy staffer (Gemini 3.1 Pro)
- Prompt redaktora: `fact-checker/agy/prompt-redaktor.txt`, uruchomienie `fact-checker/agy/launch.sh <slug>` (model `gemini-3.1-pro-high`, wyniki w `.agy-staff/jobs/*.result.md`); poprawki naniesione wybiórczo po weryfikacji, PL+EN. Gotowego tekstu agenta nie wklejać – dopisuje banały i własne błędy („trzy arterie” i cztery pozycje, prom „ze stacji”, „sprawdzone hotele”)
- **Polsi**: droga San Luca → sanktuarium nieprzejezdna – wg Avvenire 27.06.2026 autem tylko do località Cano, ostatnie ok. 8 km pieszo (szlaki Sanmaria i Vocale), koniec prac najwcześniej XII 2027, most na Buonamico 3–4 lata. Zdanie „prowadzi przez nie droga do Polsi” było błędne (Platì nie leży na tej drodze). Agent pisał o „szutrze i 4x4” – bez źródła, nie przyjęte
- **NUE 112 działa w Kalabrii**: start 5.12.2023 (Catanzaro, Lamezia, Soverato), potem cały region, centrala CUR w Cittadella w Catanzaro; stare numery zostają (interno.gov.it, ANSA). W tabeli już nie „(karabinierzy)”
- **Drogi**: SS18 nie biegnie przez Tropeę; do Tropei prowadzi „SP ex SS 522” (bivio Angitola – Pizzo – Briatico – Tropea, 34,2 km, od 2002 prowincja Vibo) – piszemy „dawna SS522”, nie „SP522”; SS682 Jonio-Tirreno: Rosarno (A2) → Grotteria Mare (SS106), 38,9 km, tunel Limina 3,2 km (agent podał błędny koniec w Marina di Gioiosa). A2 na północy biegnie środkiem lądu – nie „po stronie tyrreńskiej”. Dopisane: szybkie pociągi omijają Tropeę (przesiadka w Lamezii lub Rosarno)
- Raganello: 20.08.2018, 10 ofiar, wyrok V 2026 – dopisane przy ulewach. Costa dei Gelsomini: Gerace ok. 10 km w głąb lądu (nie „pod murami”)
- **Nie przyjęte**: „brązy z Riace” małą literą, zakaz skrótów Lamezia/Reggio, „parlament regionalny”, „sjesta”, „Bagnary Calabra”, prądy w Cieśninie z różnicy zasolenia, telefon dyżurny konsula (niezweryfikowany), „wszyscy piją wodę butelkowaną” (brak źródła – zdanie o wodzie bez zmian), baza Ryanaira w REG
- **Bagnara Calabra – decyzja użytkownika 11.10.2026**: nazwa dwuczłonowa w ogóle się nie odmienia (z Bagnara Calabra, w Bagnara Calabra – tak jak Villa San Giovanni, Serra San Bruno); ujednolicone w `content/pl` (połów miecznika, street food, Costa Viola, wpis o bezpieczeństwie). Samo „Bagnara” bez drugiego członu odmieniamy (przez Bagnarę). Uchyla zapis „w Bagnarze Calabrze” z 23.09 (8)
- TODO: notatka z 23.09 „dawna SS522 (SP95)” do uzgodnienia z it.wikipedia; kolumna „Którędy” dla tras z Tropei na południe ma teraz ogólne „drogi lokalne, A2” – numerów nie sprawdzano

## Stan 2026-11-12 – blog: #14 ’Nduja przepisy i #22 Co przywieźć z Kalabrii (PL+EN, opublikowane)
- OPUBLIKOWANE na polecenie użytkownika („napisz jakieś 2 wpisy i opublikuj”): `content/pl/blog/nduja-przepisy.md` / `content/en/blog/nduja-recipes.md` (date 2026-11-11) oraz `co-przywiezc-z-kalabrii.md` / `what-to-buy-in-calabria.md` (date 2026-11-12). Linki zwrotne akapitem przed FAQ: strony ’Nduja, Bergamotka, Festiwal czerwonej cebuli (PL+EN)
- Redakcja agy: model `gemini-3.1-pro-high` zniknął z agy („unsupported-model”) – `fact-checker/agy/launch.sh` przestawiony na `gemini-4-argon-high`. Herdr: sesja Claude Code nie działała w panelu Herdr (`HERDR_ENV` puste, „no herdr server”), więc agy poszedł przez launch.sh, nie przez okno obok
- **’Nduja w bagażu podręcznym**: od 9.03.2024 ENAC (na wniosek SACAL) dopuszcza ją przy wylocie z SUF, REG i CRV; bez limitu ilości w źródłach; nie działa na lotniskach przesiadkowych (MeteoWeb 9.03.2024, SiViaggia 11.03.2024). Trafna uwaga agy – w pierwszej wersji było „słoik nie przejdzie”
- eAmbrosia 12.11.2026 (fetch z kontekstu strony rejestru, body jak w UI, filtr `protectedName`): ’nduja/Spilinga – brak wpisu i wniosku; Bergamotto di Reggio Calabria IGP (owoc) – status „Applied” 12.02.2026; Pecorino Crotonese DOP 2014; Torrone di Bagnara IGP 2014; Liquirizia di Calabria DOP 2011; Cedro di Santa Maria del Cedro DOP 2023; Fichi di Cosenza DOP 2011; Olio di Calabria IGP 2016; Cirò Classico (DOCG) 25.07.2025
- Spilinga wg OSRM: 12 km od Tropei, ok. 10 km od Capo Vaticano. Vecchio Amaro del Capo: Caffo, Limbadi, 29 składników, 35% – roku powstania likieru nie podawać (1915 to rok założenia firmy)
- Przyjęte z agy: kalorie (20–25 g ’ndui = 110–140 kcal, nie „mniej niż łyżka masła”), ’nduja do makaronu dopiero po zdjęciu z ognia, „za pomocą talerza”, „masa” zamiast „miąższ”, figi „nadziewane”, soppressata „z grubo siekanej wieprzowiny”, torrone z polewą z gorzkiego kakao, likier pity „zmrożony”
- **Nie przyjęte z agy**: guanciale = „podgardle” (jest policzek), „w Lamezii Terme” i „z Bagnary Calabry” (nazwy dwuczłonowe nieodmienne), Calabresella z San Giorgio Morgeto i babbaluti jako satyra na żandarmów (brak źródeł), Consorzio di Tutela della ’Nduja (niepotwierdzone), nazwa *scaldanduja* (w sklepach: *scalda ’nduja*)
- Niezweryfikowane, pominięte: ceny na miejscu, dostępność ’ndui w polskich sieciach, skanery C3 na SUF/REG (na liście lotnisk bez limitu 100 ml ich nie ma). W EN dodana uwaga dla podróżnych spoza UE (Wielka Brytania – zakaz wwozu mięsa i nabiału z UE od IV 2025)
- TODO bez zmian: publikator FB nie widzi wpisów .md; kolejne z planu – styczeń: #6 TUI Magic Life, #7 Kalabria z biurem podróży

## Stan 2026-11-26 – blog: #6 TUI Magic Life Calabria (okolica) i #7 Kalabria z biurem podróży
- OPUBLIKOWANE: `content/pl/blog/tui-magic-life-calabria-okolica.md` / `content/en/blog/tui-magic-life-calabria-area.md` (date 2026-11-25) oraz `content/pl/blog/kalabria-z-biurem-podrozy.md` (date 2026-11-26, tylko PL – tak w planie). Linki zwrotne akapitem przed FAQ: Pizzo PL+EN → #6; Noclegi i Jak dojechać (PL) → #7
- **Herdr działa**: sesja ma `HC_TERMINAL_ID`, sterowanie przez `hc` (nie przez skill `herdr` – ten sprawdza `HERDR_ENV`, które jest puste). Okno agy użytkownika w tej samej zakładce znajdować przez `hc ls` (agent `antigravity`, to samo `where`). Korekta: plik `fact-checker/agy/prompt-<slug>.txt` (prompt redaktora + treść + prośba o zapis wyniku do `fact-checker/agy/wynik-<slug>.md`), potem `hc send <t> "Przeczytaj plik <ścieżka absolutna>…"` → `hc wait <t> --timeout 540` → odczyt pliku wyniku. Po jednym wpisie naraz; okna agy nie zamykać (należy do użytkownika). Model w oknie: Gemini 4 Neon (medium)
- Resort TUI Magic Life Calabria: gmina Pizzo, località Difesa, przy SS18; 38.7993 N, 16.2175 E; klub Magic Life od 2019 (pierwszy we Włoszech), ponad 600 pokoi (źródła: 608/621/641), sezon 2027: 1.05–24.10 (tui.com, cluburlaub.de); plaża piaszczysto-żwirowa ok. 450 m przez pinetę. OSRM z resortu: SUF 16 km/21 min, Pizzo centrum 11 km/14 min, Piedigrotta 10 km, Tropea 39 km/43 min, Capo Vaticano 50 km/56 min, Zungri 37 km, jezioro Angitola 9 km, platan w Curindze 16 km, termy Acconia 9 km, Terme di Caronte 24 km, Gizzeria Lido 23 km, Scilla 90 km/61 min, Reggio 108 km/75 min, Serra San Bruno 47 km/50 min, Cosenza 84 km/63 min. W tabeli czasy zaokrąglone w górę (uwaga agy: OSRM jest optymistyczny na krętych drogach)
- Stacja Curinga zlikwidowana; najbliższa czynna to Pizzo (12 km od resortu, linia przez Tropeę, kilkanaście Regionale dziennie w każdą stronę wg e656)
- Biura podróży, lato 2027 (stan 26.11.2026): Itaka – czartery WAW/KTW/WRO → SUF, hotele m.in. Calabrisella i La Conchiglia (Ricadi), Santa Caterina Village i Parco dei Principi (Scalea), TH Simeri/VOI Floriana (Simeri Mare), TH Marina di Sibari, Futura Club La Praya (Pizzo); objazd „Smaki Kalabrii”. Rainbow – m.in. Hotel Grotticelle, Agave Blu (Ricadi); „Rodzinna przygoda – Kalabria”. TUI – 24 oferty: kilkanaście w Ricadi/Capo Vaticano (TUI BLUE Tropea), 5 w Pizzo (Magic Life), Amantea, Montepaone Lido, Rossano, Scilla (Altafiumara). Miejscowości części hoteli Itaki/Rainbow niepotwierdzone – w tekście tylko potwierdzone
- OSRM z SUF: Scalea 118 km/143 min, Praia a Mare 130 km/158 min, Diamante 102 km, Simeri Mare 49 km/49 min, Soverato 58 km/55 min, Le Castella 82 km/81 min, Marina di Sibari 144 km/113 min; Scalea → Arcomagno 7 km, Praia 13 km, Diamante 16 km, Maratea 29 km, Grotta del Romito 36 km/54 min, Civita 69 km/84 min; Sibari → Civita 32 km/44 min, Rossano 30 km; Soverato → Stilo 43 km/53 min, Serra San Bruno 35 km
- **Ryanair lato 2027 opublikowany** (API timtbl, 26.11.2026): KTW–SUF pn/śr/pt/sob, KRK–SUF wt/śr/pt/nd, WMI–SUF śr/pt/nd, WRO–SUF czw/nd (IV–V także pn), KTW–REG czw/nd. Wizz Air lato 2027 – nie udało się pobrać. TODO: tabela lotów na „Jak dojechać” ma jeszcze sezon 2026
- Przyjęte z agy: Bazylikata (nie Basilicata), Spilinga leży przed Zungri jadąc z Capo Vaticano, Acconia w nizinnej (nie nadmorskiej) części gminy Curinga, zamek w Le Castella na wysepce połączonej groblą, Rossano = gmina Corigliano-Rossano (od 2018), „łagodne zejście do wody”, mniej „stoi”, czasy w tabeli w górę
- **Nie przyjęte z agy**: „tartufo ma IGP” (nie ma go w eAmbrosia – ustalenie z 23.09), „w Lamezii Terme”, „do Mariny di Sibari”, „w Vibo Marinie” (nazwy dwuczłonowe nieodmienne), „Zatoka Sant’Eufemia” wielką literą (drugi człon w mianowniku → mała, jak „półwysep Hel”), dzielnica Sambiase i plaże dostępne tylko z wody (niezweryfikowane)
- Niezweryfikowane, podane ostrożnie: lista wycieczek TUI na miejscu, dostępność oazy WWF Angitola dla zwiedzających, przewoźnik lotów TUI (godziny pasują do rejsów Ryanaira)
- TODO bez zmian: publikator FB nie widzi wpisów .md; następne z planu – luty: #5 Lotnisko Lamezia, #13 Gdzie spać

## Stan 2026-12-02 – publikator FB: wyczerpana pula, wpisy .md w puli
- Od 28.11.2026 workflow `FB Daily Post` kończył się błędem: opublikował wszystkie 80 stron, a skrypt przy pustej puli zwracał exit 1 i co dzień zakładał nowe Issue (#1–#4, zamknięte)
- Decyzja użytkownika (2.12.2026): **„tylko blog, potem stop”** – do puli wchodzą wpisy blogowe `.md`, drugiej rundy po starych stronach NIE uruchamiać bez polecenia
- `scripts/fb_publish.py` (719a39b): skan `*.html` + `*.md`, pomija `draft: true` i przyszłą `date:` (`is_live`), z treści .md zdejmuje składnię Markdown (`strip_markdown`), `url_for` ucina rozszerzenie pliku (wcześniej wpisy .html dostawały adres `…/slug.html/` – działał dzięki przekierowaniu Cloudflare). Pusta pula = exit 0, jedno Issue (sprawdza, czy otwarte z etykietą `fb-publisher` już istnieje), w dry runie bez Issue. Testy: 17
- Stan po poprawce: 88 kandydatów, 80 opublikowanych, 8 wpisów blogowych w kolejce (ok. 8 dni); każdy nowy wpis .md trafia do puli sam w dniu z `date:`
- Dry run z dispatchem: `gh workflow run fb-daily-post.yml -f dry_run=true` (token sibilianspirit w `GH_TOKEN`)

## Stan 2026-12-02 (2) – kontrast tekstu (WCAG AA), CSS v=47
- Detektor impeccable zgłaszał niski kontrast na każdej stronie; uwagi trafne – przyczyną były kolory tekstu w `static/css/style.css`, nie treść. Po poprawce 0 uwag o kontraście na ok. 60 sprawdzonych stronach PL+EN
- Kolory **tekstu** na jasnym tle (wszystkie ≥ 4,6:1 na #fff, #FAF8F5 i #F5F1EB): szary pomocniczy `#6F665C` (zastąpił #8C7B6B, #8A8278, #9A8E82, #A89A8C – podpisy zdjęć, tytuły ramek, okruszki, widget pogody, odległości w pigułkach), piaskowy do nadtytułów, dat i numerów spisu treści `#7A6A4F` (zamiast #C8B99A), czerwony `#C93D25` (zamiast #D4432A – przycisk „Zaplanuj wyjazd”, menu mobilne), terakota hover `#B9502F` (zamiast #C75B39), przycisk FB `#166FE5`
- `#C8B99A` zostaje **tylko jako dekoracja** (linie, ramki, tło kółek z numerami, tytuł ciemnej ramki w sidebarze) – nie używać go jako koloru tekstu na jasnym tle (1,8:1)
- Numer atrakcji: granat `#1B4D6E` na piaskowym kółku (było: biały, 1,9:1). Nadtytuł w hero ze zdjęciem: `#EDE5D3`. Plakietka na kartach strony głównej: `#EFE6D2` na `rgba(0,0,0,0.6)`. Atrybucja zdjęcia bez `opacity: 0.8`
- Menu mobilne: po dotknięciu tytuł pozycji i link „Wszystkie…” robiły się białe na jasnym tle (reguły hover z ciemnego menu desktopowego) – dodane nadpisania w `@media (max-width: 960px)`
- **CSS v=48 – minimalny rozmiar tekstu 11 px**: siedem reguł podniesionych do `0.7rem` (11,2 px): `.mega-col-heading`, `.editorial-tag`, `.blog-card-date`, `.author-label`, `.nav-cta a` w przedziale 961–1120 px, `.boc-weather-day`, `.boc-weather-credit`. Nowych rozmiarów poniżej 0.7rem nie dodawać. Zostaje tylko ozdobna strzałka `▾` w menu (0.55rem)
- Detektor zgłasza też rzeczy, których NIE ruszano (decyzja o wyglądzie, nie błąd): `side-tab` (lewa kreska przy h3, spisie treści, cytacie), `kicker-above-heading`, `overused-font`, `dark-glow`, `skipped-heading` (2)

## Stan 2026-12-02 (3) – kalendarz bloga: 1 wpis tygodniowo przez 12 miesięcy
- Na polecenie użytkownika („1 wpis tygodniowo na 12 miesięcy… mafia, historia, zamierzchłe czasy, ludzie”) powstał `docs/blog-kalendarz-2026-2027.md`: 52 czwartki od 10.12.2026 do 2.12.2027. **Zastępuje sekcję 4 starego planu** (tam dopisek „ZASTĄPIONY”); tytuły, frazy i slugi wpisów praktycznych nadal bierzemy z sekcji 3 starego planu
- Skład: 16 praktycznych z dotychczasowego planu (#4, 5, 8, 10, 11, 12, 13, 15, 16, 17, 18, 19, 20, 21, 23, 24) + 36 nowych w seriach: Mafia M1–M7, Starożytność S1–S8, Historia H1–H12, Ludzie L1–L9. Briefy (teza → co zobaczyć dziś → linki → [do weryfikacji]) w sekcji 3 kalendarza
- Terminy przypięte do dat: 1908 (31.12), Ferramonti (28.01), dzień pamięci ofiar mafii 21.03 (18.03), św. Franciszek z Paoli (1.04), Guardia Piemontese 5.06.1561 (3.06), Getty 10.07.1973 (8.07), Versace – 30. rocznica 15.07.1997 (15.07), bunt Reggio 14.07.1970 (22.07), Duisburg – 20. rocznica 15.08.2007 (12.08), Garibaldi 29.08.1862 (26.08), Polsi 2.09 (2.09), Lea Garofalo 24.11.2009 (25.11)
- Zasady serii Mafia: tylko historia i prawomocne wyroki, bez żyjących osób bez wyroku, jeden wpis o ruchu antymafijnym; każdy wpis historyczny kończy się tym, co można dziś zobaczyć
- Wolumeny w kalendarzu: Ahrefs PL z 2.12.2026 (keywords-explorer-overview, 94 frazy, 1034 jednostki API) – nieporównywalne z Senuto ze starego planu. Najmocniejsze haczyki: sybaryta 2400, gianni versace 2700, gattuso 2000, scylla i charybda 600, kartuzi 350, waldensi 250, pentedattilo 150
- Ustalenia z weryfikacji (2.12.2026), przydatne przy pisaniu: Getty III – miejsce przetrzymywania sporne (it.wiki: Kampania, en.wiki: Kalabria), prawomocność wyroków niepotwierdzona; Gattuso przestał być selekcjonerem w IV 2026 (w połowie 2026 trener Lazio); Milon – 6 zwycięstw wg tradycji, 7 wg Diodora; Kasjodor zm. ok. 580; Joachim z Fiore ur. ok. 1130 w Celico; etymologia ’Ndranghety z *andragathía* sporna (Crusca); Gioia Tauro – „pierwszy port Włoch pod względem ruchu towarów”, nie „największy kontenerowy”; w Le Castella stoi popiersie Uluça Alego, nie pomnik; Musolino: przydomek „U ’re i l’Asprumunti”
- Do decyzji użytkownika: czy każdy z 52 wpisów ma mieć wersję EN (tempo 4× wyższe niż dotąd)
- ⚠ Nieaktualne od 10.12.2026 – działa automat, zob. „Stan 2026-12-10 (2)”. **Wpis wypychać w dniu publikacji** (data ≤ dziś). Cloudflare buduje tylko po pushu: wpis wgrany wcześniej z przyszłą datą nie pojawi się sam, a publikator FB od dnia z `date:` uznałby go za dostępny i mógłby dać link do nieistniejącej strony. TODO: zaplanowany codzienny build (deploy hook Cloudflare z GitHub Actions) + w `fb_publish.py` pomijanie kandydatów, których adres nie zwraca 200
- Dokumenty dla ludzi przepuszczać przez skill `miodkuj:miodkuj` (reguła globalna z 27.11.2026) – tryb minimalny, fakty i daty bez zmian

## Stan 2026-12-02 (4) – blog: cztery wpisy na grudzień (PL+EN) jako wersje robocze
- Na polecenie użytkownika („pisz wpisy na grudzień, pl i eng wersje… w agencie agy w herdr po napisaniu wpisu wrzucasz treść z promptem”) napisane i wypchnięte z `draft: true` oraz datą z kalendarza – **niewidoczne w buildzie i poza pulą publikatora FB**:
  - M1 `skad-sie-wziela-ndrangheta.md` / `origins-of-the-ndrangheta.md` – 10.12.2026
  - #24 `festiwale-kalabrii-kalendarz.md` / `calabria-festivals-calendar.md` – 17.12.2026
  - H1 `kartuzja-serra-san-bruno.md` / `charterhouse-serra-san-bruno.md` – 24.12.2026
  - H2 `trzesienie-ziemi-1908-reggio-mesyna.md` / `1908-messina-reggio-earthquake.md` – 31.12.2026
- ⚠ Nieaktualne od 10.12.2026 – M1 opublikowany, trzy pozostałe odblokowane i publikowane automatem, zob. „Stan 2026-12-10 (2)”. **Publikacja = usunąć linię `draft: true` w obu plikach językowych i wypchnąć w dniu z kalendarza** (data ≤ dziś). Użytkownik napisał „pisz”, nie „publikuj” – nie publikować bez polecenia. Decyzja „PL+EN” dotyczy grudnia; dla kolejnych miesięcy nadal otwarta
- W dniu publikacji dodać linki zwrotne (wcześniej dawałyby 404): Aspromonte i wpis o bezpieczeństwie → M1; Tradycje i festiwale → #24; Stilo / Wodospady Marmarico / Pizzo → H1; Reggio Calabria, Lungomare, Arena dello Stretto → H2; z #24 do H1 przy Serra San Bruno
- Podgląd roboczy: `hugo -D -F --destination fact-checker/tmp_public`, kontrola `python fact-checker/agy/check_build.py fact-checker/tmp_public <ścieżka>` (kotwice, linki wewnętrzne, obrazy)
- Tok pracy, który zadziałał: 4 karty faktów równolegle (agent `lookup`, zapis w `fact-checker/agy/karta-*.md`) → szkic PL → agy w oknie Herdr (`mk_prompt.py <slug>`, `hc send t1n`, `hc wait t1n --timeout 540` w tle) → poprawki wybiórczo skryptem `fix_*.py` → na końcu przebieg skillem `miodkuj:miodkuj` po wszystkich czterech plikach PL (6 drobnych poprawek powtórzeń; lepiej robić to przed agy, zgodnie z regułą globalną) → EN z ostatecznego PL → build → commit → push. Zdjęcia: `get_commons.py "File:…=nazwa"` (webp 1600 px, wypisuje autora, licencję i curid), `commons_cat.py` (lista kategorii z wymiarami)
- **Ustalenia M1**: legenda Osso/Mastrosso/Carcagnosso – 29 lat, 11 mies. i 29 dni na Favignanie (it.wiki; Il Post podaje 9 lat); Garduña = fikcja z powieści V. de Féréala (wyd. wł. 1867); najstarszy zapis: zeznanie Pasquale Trimbolego 24.02.1897; nazwa jako nazwa stowarzyszenia dopiero 1920/1921 (John Dickie, „Modern Italy” 2023), Alvaro „La fibbia” 17.09.1955; Crusca = tekst Alberta Nocentiniego z 2014 (nie uchwała); art. 416-bis: art. 6 ust. 2 d.l. 4.02.2010 nr 4, ustawa 31.03.2010 nr 50 – wcześniej z nazwy tylko kamorra; Kasacja 17.06.2016 nr 55359/2016. „Sekta kamorystów” z 1887 r. w więzieniach okręgu to ustalenie sędziów z procesu z 1890 r. (92 oskarżonych), nie osobny wyrok z 1887 r. Wymowa: „ndrángeta”, bez „e” na początku (wpis o bezpieczeństwie PL+EN ujednolicony tego samego dnia: „ndrángeta” / “n-DRAN-geh-ta”, „Antymafijna Dyrekcja Śledcza”). Museo della ’ndrangheta w Reggio – stan niepotwierdzony, nie polecać. Liczb obrotów (53 mld, 150 mld) nie podawać jako faktów
- **Ustalenia H1**: akt nadania Rogera I 1090 (Mileto), erem Santa Maria 1091, kościół konsekrowany 15.08.1094; dzisiejsza kartuzja stoi na miejscu Santo Stefano; cystersi 1192–1514; 7.02.1783; powrót na stałe 4.10.1857; odbudowa Pichata 1894–1900 (konsekracja 13.11.1900), 14 cel. Muzeum: wg museocertosa.org codziennie 10–13 i 15–18 (2.12.2026), ceny w źródłach rozbieżne – nie podawać; tel. +39 0963 70608. Staw w Santa Maria del Bosco – tablica: legenda o pokucie, 1645. Majorana miał 31 lat (it.wiki błędnie 32). Procesja relikwiarza: poniedziałek po Zesłaniu Ducha Św. (2027: 17.05), powrót we wtorek. OSRM do kartuzji: SUF 62 km/68 min, Pizzo 42/51, Tropea 67/74, Soverato 36/32, Stilo 36/41 (SS110 przez Pazzano – w tekście 55 min), Vibo 39/44, Reggio 110/86; drogi: A2 + SS713 Trasversale delle Serre + odcinki SS182
- **Ustalenia H2**: 5:20:27, 37 s, Mw 7,1 (INGV CPTI15), XI MCS (infobox it.wiki „IX” = błąd); tsunami 5–10 min po wstrząsie, ok. 13 m koło Pellaro, 6–11 m Gallico Marina–Lazzaro; ofiary ok. 80 tys. wg INGV (starsze 100–120 tys.), Reggio 12–15 tys. z ok. 45 tys., 80% budynków; Rosjanie i Brytyjczycy w Mesynie 29.12, Reggio – włoskie okręty 30.12; R.D. 18.04.1909 nr 193; Duomo: Angiolini 1917, konsekracja 2.09.1928; Palazzo San Giorgio: Basile 1918–1921, otwarcie 27.04.1922. „Najtragiczniejsza katastrofa Europy XX w.” – niepotwierdzone, nie pisać. W tekście „cieśnina” małą literą, gdy bez przymiotnika; królowa Helena
- **Ustalenia #24** (daty 2027): Wielkanoc 28.03, Niedziela Palmowa 21.03, Zesłanie Ducha Św. 16.05, Boże Ciało we Włoszech niedziela 30.05; dni wolne – także 4.10 (pn., św. Franciszek z Asyżu, nowe święto); Madonna della Consolazione 11–14.09; Vallje w Civicie i Frascineto we **wtorek** po Wielkanocy (strona Tradycje PL+EN poprawiona tego samego dnia); San Rocco w Scilli – weekend po 16.08; Varia di Palmi nie co roku (2014, 2016, 2019, 2023, 2024; edycje 2025 i 2026 odwołane; 11.07.2026 burmistrz zapowiedział następną na niedzielę 29.08.2027 – Gazzetta del Sud; wyłapał to agy, agent lookup uznał datę za niepotwierdzoną); Infiorata w Potenzoni to gmina Briatico; Magna Graecia Film Festival – Soverato; Paleariza i Festa del Cioccolato w Cosenzy niepotwierdzone – nie podawać
- Uwagi agy przyjęte systemowo: „Accademii della Crusca” (instytucje odmieniamy; nazwy geograficzne dwuczłonowe nadal nie), cytat po dwukropku wielką literą, porządek chronologiczny w wyliczeniach, bez żargonu „OSRM” w tekście dla czytelnika. Odrzucone/niezweryfikowane: Serro Juncari, 9/10 zamku rozebrane, autobusy do Serra San Bruno, „o. Anthony Lehmann” i RAI 1962, wysięg balkonów 60/40 cm
- **Produkcja nie zwraca 404**: nieistniejący adres (także wersja robocza) dostaje kod 200 i treść angielskiej strony głównej – w serwisie nie ma `404.html`. Skutki: (1) kontrola „czy wpis jest opublikowany” musi patrzeć na treść albo `<title>`, nie na kod HTTP (`fact-checker/agy/prod_check2.py`); (2) zapisane wcześniej TODO „w `fb_publish.py` pomijać kandydatów, których adres nie zwraca 200” w tej postaci nie zadziała – trzeba porównywać tytuł strony; (3) do decyzji użytkownika: dodać `layouts/404.html` (PL+EN), żeby Cloudflare zwracał prawdziwe 404
- Wdrożenie commitu 70790c2 skończyło się na Cloudflare błędem po 15 min (lokalny build czysty, logi tylko w panelu Cloudflare); pusty commit f8a2b11 przeszedł w kilkanaście sekund. Stan wdrożenia: `gh api repos/sibilianspirit/calabria/commits/main/check-runs` (token sibilianspirit w `GH_TOKEN`)
- Niewykorzystane pliki w `static/images/commons/` (nie w repo, do usunięcia za zgodą): `blog-skad-sie-wziela-ndrangheta-3`, `blog-kartuzja-serra-san-bruno-3/-4/-6`, `blog-trzesienie-ziemi-1908-2/-4`, `blog-festiwale-kalabrii-4`; katalog `fact-checker/tmp_public` (testowy build)

## Stan 2026-12-08 – brief „ruch i monetyzacja” (docs/brief.md)
- Użytkownik przekazał brief innego asystenta; kopia z dopiskami o stanie faktycznym i postępie: `docs/brief.md` (sekcje „Stan zweryfikowany w repo” i „Postęp” – tam szczegóły każdej fazy). Identyfikatory partnerów, kod AdSense i CMP to decyzje użytkownika – w repo zostają placeholdery `TODO_…`
- **Wdrożone (fazy 0 i 1, commity 086023f, 751e0ea)**: 301 z `calabria.pages.dev` (`functions/_middleware.js`), hreflang w `<head>` i w sitemapie, schema wg sekcji, wymiary obrazów dopisywane przy renderze (partial `content.html` zastępuje `{{ .Content }}`), shortcode `aff` (partnerzy w `[params.affiliates]`; przy `TODO_PARTNER_ID` zwykły link nofollow, po wpisaniu id – `sponsored` + notka na stronie), strony `/affiliate-disclosure/` i `/pl/linki-afiliacyjne/`, sloty AdSense wyłączone (`params.ads.enabled = false`), `ads.txt`, miejsce na CMP (`head-consent.html`). Lighthouse SEO 100 (strona główna, Tropea), validator.schema.org 0 błędów
- **Przygotowane, niepublikowane (fazy 2–4)** – build produkcyjny ich nie zawiera, podgląd `hugo server -D`:
  - sekcja `/living/` + `/pl/zycie-w-kalabrii/`: hub o podatku 7% (PL+EN, `draft: true`, pełny tekst ze źródłami pierwotnymi), 3 szkielety, strony 11 gmin generowane adapterem z `data/towns.yaml` (bramka `publish: false`)
  - `/practical/`: prom Kalabria–Sycylia i dojazd Lamezia–Tropea (pełne teksty, `draft: true`), Wyspy Liparyjskie z Tropei (szkielet); ramka „Noclegi: {miejscowość}” wyłączona (`[params.stayBox] enabled = false`)
  - `/when-to-visit/` + `/pl/kiedy-jechac/`: 12 stron miesięcy z `data/climate.yaml` i `data/months.yaml` (bramka `publish: false` + wymagany tekst redakcyjny)
- **Publikacja czegokolwiek z faz 2–4 tylko na polecenie.** Drafty: najpierw uzupełnić albo usunąć każde `TODO(` w pliku (komentarze robocze trafiłyby do źródła strony), potem usunąć `draft: true` w obu językach; strony gmin i miesięcy: `publish: true` w pliku danych – strony gmin dopiero po opublikowaniu huba i `_index` sekcji; ramka noclegów: `enabled = true`. Po publikacji dopisać nowe strony do ręcznych list w `practical/_index.html` i `praktyczne/_index.html` i dodać linki kierunek ↔ gmina ↔ hub (kroki w `docs/brief.md`)
- **Podatek 7% – ustalenia u źródła** (normattiva.it, Agenzia delle Entrate, Circolare 21/E): art. 24-ter TUIR; próg 30 000 od 7.04.2026 (art. 26 L. 11.03.2026 n. 34, GU nr 68 z 23.03.2026); rok przeniesienia + 9 lat; ludność wg ISTAT na 1 stycznia roku poprzedzającego pierwszy rok ulgi, potem stała przez cały okres, o ile nie zmienia się gminy; „74 nowe gminy” z briefu bez źródła (Il Sole 24 Ore: 81). Reguły rezydencji podatkowej zmieniły się w 2024 r. – nie opisywać ich za okólnikiem z 2020 r.
- **ISTAT API** (bez klucza): `https://esploradati.istat.it/SDMXWS/rest/data/IT1,22_289,1.0/A.{kod gminy}.JAN.9.TOTAL.99?startPeriod=2024` z nagłówkiem `Accept: application/vnd.sdmx.data+csv;version=1.0.0`; wartości na 1.01.2026 mają flagę `e` (szacunek). Kody gmin sprawdzać w Wikidata (P635)
- **Przeprawa** (strony przewoźników, 8.12.2026): Caronte & Tourist Villa San Giovanni – Mesyna Rada San Francesco, ok. 20 min, odjazd gwarantowany co 40 min całą dobę; auto z maks. 5 pasażerami 43,70 € w jedną stronę (taryfa X 2026, z dopłatą paliwową zmienianą co miesiąc), pieszy 2,50 €; BluJet 2,50 €; 10 Intercity dziennie przeprawianych promem. Lamezia Airlink: 1,80 € doliczane do biletu kolejowego, przystanek 50 m od wyjścia z przylotów
- **Hugo – content adapters** (`_content.gotmpl`): `translationKey` i `description` muszą być na najwyższym poziomie mapy strony (w `params` nie działają); klucz YAML `n` parsuje się jako wartość logiczna – używać `num`; shortcode bez `.Inner`, inaczej wymaga zamknięcia; błędy builda diagnozować bez `--quiet`
- **Bash nie działał w tej sesji** (każda komenda odrzucana: przygotowanie powłoki zajmowało cały limit) – wszystko szło przez PowerShell i skrypty Pythona w `fact-checker/brief/`; push: `pwsh -NoProfile -File fact-checker\brief\push.ps1` (stash → pull --rebase → push tokenem sibilianspirit → stash pop)
- CSS v=50: `.boc-note` (ramka z zastrzeżeniem, ten sam wygląd co `.boc-aff-note`), `.boc-table-note` (przypis pod tabelą)
- Do decyzji użytkownika: wybór CMP i polityka prywatności (przed AdSense), identyfikatory i nazwy parametrów partnerów, `srcset` (odstępstwo), kolizje nowych stron z blogiem (pogoda miesiąc po miesiącu; wpisy #5 i #13 z kalendarza), czy strony gmin publikować osobno, wejście nowych stron PL do puli publikatora FB
- Katalogi testowe do usunięcia za zgodą: `fact-checker/tmp_brief`, `fact-checker/tmp_brief_on`, `fact-checker/tmp_brief_on2`
- Po wdrożeniu Cloudflare nowe adresy przez ok. minutę mogą jeszcze oddawać starą wersję (stronę główną) – kontrolę produkcji powtórzyć, zanim uzna się publikację za nieudaną

## Stan 2026-12-08 (2) – trzy strony z briefu OPUBLIKOWANE (krok 1 z 4)
- Użytkownik: „idziemy po kolei” – prowadzić krokami, jedna decyzja naraz. Kolejność uzgadniana: (1) publikacja huba 7%, promu i dojazdu Lamezia–Tropea, (2) konto DiscoverCars i wpisanie id, (3) reszta afiliacji, (4) AdSense na końcu
- Hub 7% (PL+EN), prom (PL+EN) i dojazd z lotniska (PL+EN): po korekcie agy (okno t1n, `fact-checker/brief/mk_prompt_path.py <ścieżka> <slug>`), bez żadnego `TODO(`; **opublikowane 8.12.2026 na polecenie użytkownika (c7dbf6c)** razem ze stronami sekcji `/living/` i `/pl/zycie-w-kalabrii/` – sitemap 210 adresów. Dopisane do list w `practical/_index.html` i `praktyczne/_index.html`; linki zwrotne akapitem przed FAQ: Jak dojechać → obie strony praktyczne, Wynajem samochodu → prom, Tropea → dojazd z lotniska (PL+EN). Szkielety (Wyspy Liparyjskie, 3 strony living), strony gmin i miesięcy zostają niepublikowane. Sekcji `/living/` nie ma w menu – do decyzji.
- **Krok 2 zrobiony 8.12.2026 (2b09df0): DiscoverCars działa.** Użytkownik podał link ogólny `https://www.discovercars.com/?a_aid=sibilian` → `[params.affiliates.discovercars] id = "sibilian"`, parametr `a_aid` potwierdzony. 8 linków (Wynajem samochodu PL+EN po 3, dojazd Lamezia–Tropea PL+EN po 1) ma `a_aid`, `rel="sponsored nofollow noopener"` i notkę `.boc-aff-note`; strona „Linki afiliacyjne” wymienia DiscoverCars (shortcode `aff-status`: przy czynnym partnerze „Reklam nie wyświetlamy.”). Link do podstrony z `a_aid` ustawia u DiscoverCars cookie `trafficSource=postaffiliatepro-affiliate` (Playwright) – atrybucja z deep linków działa; kliknięcia widać w panelu `discover-car-hire.postaffiliatepro.com/affiliates/panel.php` (za logowaniem użytkownika, są tam też banery – nieużywane). Nowe linki do DiscoverCars wstawiać shortcodem `aff` (na stronach PL adres z `/pl/`). Następny krok: noclegi i wycieczki (krok 3), przedtem decyzja o licencji Open-Meteo (serwis zarabia = użytek komercyjny)
- **Nagłówek FAQ**: w plikach `.md` NIE pisać `## Najczęstsze pytania {#faq}` nad ramką – ramka `boc-faq-box` ma własny `<h2>`; kotwica to `<h2 id="faq" class="boc-section-title">` (błąd wyłapał agy, poprawione w 6 plikach)
- **Publikator FB**: `fb: false` we frontmatterze wyłącza stronę z puli (`is_live` w `scripts/fb_publish.py`, test dopisany). Trzy nowe strony PL mają tę flagę – zgodnie z decyzją „tylko blog, potem stop”; usunąć flagę tylko na polecenie
- **Wyszukiwarka Trenitalii (lefrecce API, bez klucza)**: `GET …/website/locations/search?name=…&limit=5` (id: Lamezia Terme Centrale 830011749, Tropea 830011760, Lamezia Terme Aeroporto 830017014, Villa S. Giovanni 830011774, Messina Centrale 830012301), `POST …/website/ticket/solutions` – skrypt `fact-checker/brief/verify_p3_todo.py`. Stan 8.12.2026 dla rozkładu od połowy grudnia: Regionale Lamezia Terme Centrale – Tropea 4,70 €, 49–56 min; z lotniska z autobusem Airlink 6,50 €, 1 h 08 – 1 h 27; bezpośrednich Regionale 7 w środę (5:09–19:43), 4 w sobotę, 3 w niedzielę; Intercity Villa San Giovanni – Messina Centrale 1 godz. 15 min w rozkładzie (Trenitalia: sama przeprawa ok. 30 min)
- Caronte & Tourist: strona taryf 8.12.2026 nadal pokazywała taryfę na październik 2026; taryfa nocna 15.09–15.07, rejsy 22:00–4:00; ponad 5 osób w aucie +2,50 € za rejs; dojazd: zjazd Villa San Giovanni z A2. Trenitalia pisze „Blu Jet” (dwa słowa) i wymienia przy nim Frecciargento, Frecciabianca i Intercity – nie Frecciarossę (sugestia agy odrzucona). libertylines.it zwracało 502
- Ustawa o uldze 7% odsyła do załączników 1, 2 i 2-bis DL 189/2016 – trzęsienia ziemi „z 2009 r. oraz z lat 2016–2017”
- **Programy partnerskie (stan 8.12.2026, część z wyników wyszukiwarki)**: DiscoverCars – program bezpośredni, rejestracja `discovercars.com/affiliate`, 70% zysku z wynajmu i 30% z Full Coverage, cookie 365 dni, wypłata PayPal/przelew w USD 10. dnia miesiąca, minimalnego ruchu nie podano, nazwa użytkownika = id partnera (parametr `a_aid` – niepotwierdzony w dokumentacji). Booking.com – brak własnego formularza, odsyła do CJ/Awin (ok. 4%). GetYourGuide – `partner.getyourguide.com`, od 8%, warunki wejścia niepotwierdzone. Travelpayouts – jedna sieć dla wszystkich trzech (DiscoverCars 60% zamiast 70%), próg PayPal 50 USD
- **Krok 3 – ustalenia z 8.12.2026 (strony programów Travelpayouts; pomoc Travelpayouts i warunki GetYourGuide zwracały 401/403, więc część wtórna):** rekomendacja = jedno konto Travelpayouts. Booking.com tam: do 4% od zrealizowanego pobytu, cookie tylko na jedną sesję, wniosek do 3 dni roboczych, lista dozwolonych krajów niepotwierdzona; GetYourGuide: 8%, cookie 31 dni; zapas na noclegi: Trip.com 5,5%, cookie 30 dni. Travelpayouts wymaga weryfikacji strony kodem w `<head>` (użytkownik ma podać kod) – link partnerski ma postać `tp.media/r?marker=…&trs=…&p=…&u=<zakodowany adres>`; nazw i wartości parametrów nie zgadywać, wziąć z jednego linku wygenerowanego w panelu i wpisać jako `deeplink` w `[params.affiliates]`. W treści nie ma jeszcze żadnego linku `aff` do Booking ani GetYourGuide (Booking tylko jako wzmianka na stronie Noclegi; ramka noclegów wyłączona)
- **Skrypt Travelpayouts (c4d361f, 8.12.2026):** użytkownik wkleił kod „weryfikacyjny” (`emrldtp.com/NjE0MDM0.js?t=614034`, projekt 614034). To pełny skrypt monetyzacyjny (Travelpayouts „Drive”): podpina się pod kliknięcia i API DOM, wysyła treść strony na `emrldtp.com` (`/content/push`, `/collect`), ustawia cookie `am_user_session` (krótka sesja) i – zależnie od ustawień w panelu – podmienia linki do marek partnerskich (także DiscoverCars) na `tp.media/r?…` oraz wstawia widżety. Wstawiony osobnym partialem `layouts/partials/head-travelpayouts.html` z przełącznikiem `[params.travelpayouts] script / scope` w `hugo.toml`; **scope = "home" – tylko strony główne PL i EN**. Kontrola Playwrightem na produkcji: 0 zmienionych linków, 0 nowych elementów. Nie przełączać na `"all"` bez sprawdzenia, że 8 linków z `a_aid=sibilian` zostaje nietkniętych (link switcher zamieniłby prowizję bezpośrednią 70% na sieciową 60% i ominął notkę o afiliacji). Rekomendacja przekazana użytkownikowi: po potwierdzeniu strony w panelu wyłączyć (`script = false`) – linki przez shortcode `aff` go nie potrzebują; czekam na decyzję i na linki partnerskie z panelu
- impeccable: `ignore-value overused-font montserrat` zapisane w `.impeccable/config.json` (krój to decyzja o wyglądzie); `dark-glow` nadal zgłaszany, nie wyciszać bez zgody

## Stan 2026-12-09 – polityka prywatności (wersja robocza), YouTube bez plików cookie, poczta contact@
- **Filmy YouTube przez `youtube-nocookie.com`** (e598f6f): podmiana adresu w partialu `layouts/partials/content.html` (krok 5), w `content/` adresy zostają `www.youtube.com/embed/` – nie zmieniać ich ręcznie. Pomiar Playwrightem na produkcji 9.12.2026: przedtem 5 plików cookie `.youtube.com` (m.in. `VISITOR_INFO1_LIVE`, 180 dni) i połączenia z `doubleclick.net` już po przewinięciu strony do filmu; po zmianie 0 plików cookie przed uruchomieniem filmu i po nim, bez `doubleclick.net`; odtwarzacz zapisuje ustawienia w pamięci przeglądarki swojej domeny (`yt-player-volume` itp.). 162 strony
- ⚠ Stan sprzed publikacji – aktualny w sekcji „Stan 2026-12-09 (2)”. **Polityka prywatności PL+EN napisana jako `draft: true`**: `content/pl/polityka-prywatnosci/index.html` i `content/en/privacy-policy/index.html` (`translationKey: privacy-policy`, `ads: false`, PL z `fb: false`; oba slugi dopisane do `$noAds` w `content.html`). Po korekcie agy (okno t1n) naniesionej wybiórczo. Opisuje stan zmierzony na produkcji: bez analityki, formularzy i własnych cookie; Google Fonts, Open-Meteo, YouTube nocookie, Travelpayouts tylko na stronie głównej; `localStorage` planera (`bocOrigin`) i `sessionStorage` pogody
- ⚠ Spełnione 9.12.2026, polityka opublikowana – zob. „Stan 2026-12-09 (2)”. **Warunki publikacji polityki** (wszystkie naraz, publikacja tylko na polecenie): (1) skrzynka `contact@bestofcalabria.com` działa; (2) użytkownik podał imię i nazwisko administratora oraz kraj zamieszkania (od kraju zależy nazwa organu nadzorczego) – nie zgadywać, nie wyprowadzać z adresu e-mail; (3) w obu plikach nie ma żadnego `TODO(` – znaczniki: `administrator`, `poczta`, `organ`, `travelpayouts` ×4 (zdanie „W skrócie”, wiersz tabeli, link pod tabelą, zdanie o Hongkongu w akapicie o transferze: zostają tylko, gdy skrypt Travelpayouts zostaje na stronie głównej); (4) akceptacja tekstu przez użytkownika; (5) usunąć `draft: true` w obu plikach, PL zostaje z `fb: false`; (6) dopiero wtedy link w stopce (`baseof.html`, kolumna Info, PL+EN) i na stronach o linkach afiliacyjnych – wcześniej prowadziłby na stronę główną (produkcja nie zwraca 404)
- ⚠ Poczta działa od 9.12.2026 – zob. „Stan 2026-12-09 (2)”; niżej zapis drogi dojścia. **Poczta**: domena nie miała rekordów MX – adres `contact@bestofcalabria.com` podany na stronach Kontakt i Linki afiliacyjne (PL+EN) nie przyjmuje poczty. W DNS został rekord SPF po starym hostingu (`include:spf.hostido.pl`). Użytkownik chce przekierowania na swoją prywatną skrzynkę (adresu nie zapisywać w repo). **Wrangler na tym komputerze jest zalogowany do innego konta Cloudflare** (bez strefy bestofcalabria.com i bez projektu Pages `calabria`) – domyślnym logowaniem nie da się stąd włączyć Email Routing; nie uruchamiać `wrangler login` (nadpisałby logowanie do tamtego konta, używanego przez inne projekty). **Działa osobny profil: `wrangler <polecenie> --profile calabria`** (flaga na końcu polecenia; utworzony 9.12.2026 przez `wrangler auth create calabria --browser false` – link OAuth trzeba otworzyć w Chrome w profilu prywatnym użytkownika: `chrome.exe --profile-directory="Default" "<link>"`, bo domyślną przeglądarką systemu jest Edge, a profil „Profile 1” to konto służbowe; Wrangler czeka na zgodę ok. 2 min). Konto ze strefą: `833b49ac23d322781f3a3929d87b5088`. **Stan 9.12.2026: Email Routing włączony tym profilem** – rekordy MX `route1/2/3.mx.cloudflare.net` i DKIM `cf2024-1._domainkey` dodane, adres docelowy utworzony (czeka na kliknięcie linku weryfikacyjnego w skrzynce użytkownika), reguła `contact@bestofcalabria.com` → adres docelowy utworzona. Status „misconfigured”: w DNS nadal stary SPF hostido zamiast `v=spf1 include:_spf.mx.cloudflare.net ~all` – Wrangler nie ma poleceń do rekordów DNS, podmienia użytkownik w panelu (Email Routing → naprawa rekordów albo DNS → edycja rekordu TXT). Kontrola: `wrangler email routing settings bestofcalabria.com --profile calabria`, `wrangler email routing addresses list --profile calabria`. Pierwotna droga (gdyby profil przestał działać): robi to użytkownik w panelu Cloudflare: Email → Email Routing → adres docelowy → potwierdzenie w skrzynce → reguła dla `contact@`; kreator sam zaproponuje rekordy MX i nowy SPF (zastąpienie starego rekordu SPF = decyzja użytkownika). Kontrola: `Resolve-DnsName bestofcalabria.com -Type MX`
- **Skrypt Travelpayouts – zmiana zachowania na stronie głównej** (pomiar 9.12.2026): linki nadal nietknięte (63 linki, 0 zmienionych, 0 `tp.media`), ale skrypt wysyła `POST emrldtp.com/link-switch/v1/convert` (pola `marker`, `origin_urls` – adresy linków ze strony) i `tooltip/v1/process-links`, dokłada arkusz `emrldtp.com/assets/tooltip-*.css` i element `<tp-tooltip-container>`; cookie `am_user_session` ważne 30 min, jeden wpis w `localStorage`. 8.12 nie było żadnych nowych elementów – w panelu włączono funkcje albo skrypt się zmienił. Rekomendacja bez zmian: po potwierdzeniu strony wyłączyć (`script = false`); `scope` nadal „home”
- Podstawa transferu w polityce – tylko to, co potwierdzone u źródła 9.12.2026: polityka Cloudflare i strona Google `policies.google.com/privacy/frameworks` deklarują udział w EU–U.S. Data Privacy Framework; Open-Meteo = OpenMeteo GmbH, Bürglen (UR), Szwajcaria (open-meteo.com/en/terms); Travelpayouts = Go Travel Un Limited, Hongkong (ich polityka prywatności). Zastrzeżenia „nie porada prawna” na samej stronie polityki nie umieszczać (administrator nie dystansuje się od własnej deklaracji) – to uwaga dla użytkownika. Skrypt Travelpayouts jest w buildzie tylko w `/index.html` i `/pl/index.html` (sprawdzone grepem `emrldtp` w `public/`). Polityka prywatności Travelpayouts: `support.travelpayouts.com/hc/en-us/articles/360004121052/` (link ze stopki travelpayouts.com; curl dostaje 403)
- Korekta agy – odrzucone/zmienione: „treść strony” wysyłana do Travelpayouts (w pomiarze poszły adresy linków i dane o odsłonie – tak opisane); uwaga o cookie YouTube przed zgodą rozwiązana zmianą techniczną (nocookie), nie opisem

## Stan 2026-12-09 (2) – polityka prywatności OPUBLIKOWANA, poczta contact@ działa, skrypt Travelpayouts wyłączony
- **Polityka prywatności opublikowana PL+EN (b357482)** po decyzjach użytkownika: `/pl/polityka-prywatnosci/` i `/privacy-policy/`, link w stopce (kolumna Info, `baseof.html`) i zdanie z linkiem na stronach o linkach afiliacyjnych. Sitemap 212 adresów. PL ma `fb: false` (poza pulą publikatora – sprawdzać po polu `path`, nie po treści kandydatów), oba slugi w `$noAds`
- **Administrator danych wg decyzji użytkownika z 9.12.2026: Karina Wiśniewska** (rodzaj żeński: „prowadząca serwis”), kraj: Polska – stąd organ nadzorczy Prezes UODO. Kraju nie drukujemy przy nazwisku; nazwiska nie przenosić do ramki autora ani do schema bez polecenia
- **Polityka opisuje stan zmierzony** – każda zmiana w skryptach i usługach zewnętrznych (AdSense, CMP, analityka, ponowne włączenie Travelpayouts, formularz, newsletter) wymaga aktualizacji obu plików i `lastmod`. Pomiar Playwrightem po wdrożeniu (strony główne PL/EN, polityka, Scilla, wynajem samochodu): 0 plików cookie, pusty `localStorage` po czystym wejściu, żądania tylko do Google Fonts, Open-Meteo i `youtube-nocookie.com` z domenami pomocniczymi Google
- **Skrypt Travelpayouts wyłączony**: `[params.travelpayouts] script = false` w `hugo.toml` (partial `head-travelpayouts.html` zostaje). Użytkownik odpisał „a można go wyłączyć” na pytanie „zostaje czy wyłączamy” – potraktowane jako zgoda; nie było wiadomo, czy panel Travelpayouts potwierdził już stronę. Gdyby trzeba było włączyć z powrotem: `script = true` + przywrócić w obu plikach polityki cztery fragmenty z commita `821d86e` (zdanie „W skrócie”, wiersz tabeli, link pod tabelą, zdanie o Hongkongu). Linki partnerskie Travelpayouts (Booking, GetYourGuide) skryptu nie potrzebują – pójdą przez shortcode `aff` z `deeplink`
- **Poczta `contact@bestofcalabria.com` działa**: Cloudflare Email Routing, status „ready”, rekordy MX `route1/2/3.mx.cloudflare.net`, SPF `v=spf1 include:_spf.mx.cloudflare.net ~all` (stary rekord hostido użytkownik zastąpił w panelu), reguła `contact@` → prywatna skrzynka Gmail użytkownika (adresu nie zapisywać w repo). Test z 9.12.2026 wg dziennika: `delivered`, `forward`, SPF/DKIM/DMARC pass. **Gmail nie pokazuje w odebranych wiadomości wysłanej z tej samej skrzynki, na którą idzie przekierowanie** – testować z innego adresu. Dziennik odebranych wiadomości: `python fact-checker/brief/cf_email_log.py [od-kiedy-ISO]` (GraphQL `emailRoutingAdaptive`, token z `wrangler auth token --profile calabria`)
- Kontrola wdrożenia: `python fact-checker/brief/wait_deploy.py <url> "<fragment tytułu>"` (czeka na check-run Cloudflare dla HEAD i na `<title>` strony)
- Krok 4 (AdSense) – co zostało: wybór CMP, decyzja o licencji Open-Meteo, kod AdSense; wtedy polityka dostaje sekcję o reklamach i zgodzie

## Stan 2026-12-09 (3) – Travelpayouts: programy dodatkowe odrzucone z powodu ruchu
- Użytkownik wkleił odpowiedź Travelpayouts: „Your website doesn’t currently have enough traffic. Submit for review once it has stable monthly traffic for at least three consecutive months.” i doprecyzował, że dotyczy **wszystkich programów dodatkowych, w tym Booking.com i GetYourGuide** (przegląd projektu po „Unlock more programs”), nie jednego programu
- Skutek: **krok 3 przez Travelpayouts wstrzymany**; ponowny wniosek najwcześniej w marcu 2027 (panel pokazuje w zakładce „Others”, od kiedy można zgłosić projekt ponownie). W serwisie nic do zmiany: Booking i GetYourGuide zostają z `TODO_PARTNER_ID`, ramka noclegów wyłączona, skrypt Travelpayouts wyłączony, polityka prywatności bez zmian; DiscoverCars działa bezpośrednio i od tej decyzji nie zależy
- Niezweryfikowane: które programy Travelpayouts są dostępne bez przeglądu (widać to tylko w panelu użytkownika, „My Programs”); próg ruchu nie jest nigdzie podany liczbą; bezpośredni program GetYourGuide (`partner.getyourguide.com`) wg źródeł wtórnych nie ma sztywnego minimum, ale wnioski przegląda ręcznie i bywa, że odrzuca nowe strony
- Wniosek dla planu: wąskim gardłem jest ruch, nie lista partnerów – ten sam powód odmowy grozi przy AdSense. Nie mam dostępu do Search Console (bestofcalabria.com nie ma projektu w Ahrefs), więc liczby ruchu podaje użytkownik

## Stan 2026-12-10 – wpis M1 o ’Ndranghecie OPUBLIKOWANY (PL+EN)
- Na pytanie „czy jutro publikuję wpis o ’Ndranghecie (PL+EN), a kolejne trzy w ich czwartki (17.12, 24.12, 31.12)?” użytkownik odpisał 10.12.2026: „publikuj”. **M1 opublikowany 10.12.2026 (989318b)**: `/pl/blog/skad-sie-wziela-ndrangheta/` i `/blog/origins-of-the-ndrangheta/`; sitemap 214 adresów, 0 `href="#"`, kontrola na produkcji po `<title>` – obie wersje, listy bloga i zdjęcie odpowiadają
- Linki zwrotne: wpis o bezpieczeństwie PL+EN (zdanie przed akapitem „Jeśli dopiero planujesz wyjazd…”) i Aspromonte PL+EN (akapit przed FAQ) → M1
- Wpis PL jest w puli publikatora FB (bez `fb: false`, zgodnie z decyzją „tylko blog”)
- ⚠ Nieaktualne – tego samego dnia odblokowane, zob. „Stan 2026-12-10 (2)”. **Zostają jako `draft: true`**: #24 festiwale (17.12), H1 kartuzja (24.12), H2 trzęsienie 1908 (31.12). Zgoda na publikację w te czwartki jest (odpowiedź „publikuj” na pytanie wyżej), ale każdy wymaga pushu w swoim dniu: usunąć `draft: true` w obu językach + linki zwrotne z listy w „Stan 2026-12-02 (4)” → build → push → kontrola po `<title>`. Samo się to nie stanie – w repo nie ma zaplanowanego buildu (propozycja dla użytkownika: codzienny build przez deploy hook Cloudflare z GitHub Actions; wtedy wpisy można odblokować wcześniej z przyszłą datą)
- Skrypt jednorazowy: `fact-checker/brief/publish_m1.py` (wzór dla kolejnych publikacji)

## Stan 2026-12-10 (2) – zaplanowana publikacja wpisów bloga (automat), trzy wpisy grudniowe odblokowane
- Użytkownik wybrał wariant „automat” (odpowiedź „1”). **Uchyla to zasadę „wpis wypychać w dniu publikacji”** z „Stan 2026-12-02 (3)” i punkt o trzech draftach z sekcji wyżej
- **Nowa zasada: wpis bloga bez `draft: true` z przyszłą datą opublikuje się sam w dniu z `date:`.** Wszystko, czego użytkownik nie zatwierdził do publikacji, musi mieć `draft: true` – sama przyszła data już niczego nie wstrzymuje
- Mechanizm (63c530d): `.github/workflows/scheduled-publish.yml` – cron 03:17, 07:17 i 12:17 UTC + ręcznie (`force=true` robi pusty commit testowy); `scripts/scheduled_build.py` szuka wpisów `content/{pl,en}/blog/*.md|html` bez draftu, z datą z ostatnich 3 dni (UTC), których strona nie podaje jeszcze samej siebie w `rel="canonical"`; gdy takie są, workflow robi pusty commit „Zaplanowana publikacja: <slugi>”, a ten uruchamia build Cloudflare. Decyduje wynik, nie próba – nieudany build ponawia następny przebieg; po 6 pustych commitach „Zaplanowana publikacja: …” w 3 dni workflow kończy się błędem (widać to w zakładce Actions; czy GitHub wyśle e-mail, zależy od ustawień powiadomień konta – niesprawdzone). Bez sekretów. Testy w `scripts/test_scheduled_build.py` (razem 26)
- Sprawdzone 10.12.2026: przebieg zwykły – nic nie robi (M1 już na produkcji); przebieg wymuszony – pusty commit bota 9d67215 dostał check-run „Cloudflare Pages completed/success”. Commity bota (także `fb: …`) zawsze uruchamiają build
- Automat obejmuje **tylko blog**. Inna strona z przyszłą datą pojawi się przy pierwszym dowolnym buildzie po tej dacie
- **Publikator FB (zmiana zachowania)**: `page_is_live()` w `scripts/fb_publish.py` – kandydat, którego strona nie jest jeszcze na produkcji (kontrola `rel="canonical"`, bo serwis nie zwraca 404), jest pomijany w danym przebiegu i losowany jest następny; gdy żaden nie jest gotowy, przebieg kończy się bez posta i bez Issue. Zamyka TODO z 2.12 o linkach do nieistniejących stron
- **Odblokowane 10.12.2026 (9248861), nadal niewidoczne do swojej daty**: #24 festiwale 17.12, H1 kartuzja 24.12, H2 trzęsienie 1908 31.12 (PL+EN). Kontrola po pushu: sitemap 214, żadnego z 6 slugów w `public/`, na produkcji, w sitemapie i na listach bloga; poza pulą FB do dnia z datą; w `content/` dokładnie te 6 plików ma przyszłą datę bez draftu (skrypt kontrolny `fact-checker/brief/undraft_december.py` bez `--apply`)
- **Zaległe linki zwrotne – dodać dopiero po dacie wpisu** (wcześniej prowadziłyby na stronę główną): po 17.12 Tradycje i festiwale → #24; po 24.12 Stilo, Wodospady Marmarico, Pizzo → H1 oraz z #24 do H1 przy Serra San Bruno; po 31.12 Reggio Calabria, Lungomare, Arena dello Stretto → H2 (PL+EN, akapit przed FAQ; zdania dać użytkownikowi do przeczytania)
- Po każdej z trzech dat sprawdzić: `python scripts/scheduled_build.py` (0 czekających) albo `<title>` strony
- Partial `layouts/partials/lastmod.html`: data modyfikacji nie wcześniejsza niż data publikacji (schema Article/WebPage, sitemap, „Ostatnia aktualizacja”)
- **NAPRAWIONE 10.12.2026 za zgodą użytkownika („dobrze, napraw”)**: polecenie builda projektu Pages `calabria` zmienione z `hugo` na `git fetch --unshallow || echo "unshallow pominiete"; hugo` (przez API Cloudflare, skrypt `fact-checker/brief/cf_pages_build.py`: bez argumentów pokazuje konfigurację, `set "<polecenie>"` zmienia, `deploy` uruchamia wdrożenie bez commita, `status log` pokazuje ostatnie wdrożenia i dziennik). Wersja z `||` celowo nie przerywa builda, gdy pobranie historii się nie uda – wtedy daty wracają do daty ostatniego commita, ale publikacja przechodzi. Po naprawie na produkcji: Scilla `dateModified` 2026-09-24, sitemap 16 różnych dat `lastmod`. Cofnięcie: `set "hugo"`. Hugo bierze datę autora commita, nie datę zatwierdzenia. Niżej opis stanu sprzed naprawy.
- ⚠ Stan sprzed naprawy: **Cloudflare klonuje repo płytko.** Na produkcji każda strona ma `dateModified`, `<lastmod>` w sitemapie i widoczne „Ostatnia aktualizacja” równe dacie ostatniego commita (10.12.2026 na Scilli, której plik zmieniono ostatnio 24.09). Odpowiedź na pytanie otwarte od 7.09. Naprawa: w panelu Cloudflare Pages dopisać na początku polecenia builda `git fetch --unshallow &&` (zmiana konfiguracji produkcji – tylko za zgodą)

## Stan 2026-12-10 (3) – loty 2027, strona 404, menu; punkt 4 (strony niepublikowane) ROZPOCZĘTY, PRZERWANY limitem
- Użytkownik 10.12.2026: „3. robimy, 4. robimy, 5. działaj” (3 = loty, 4 = strony gotowe/niepublikowane: gminy, miesiące, 3 szkielety living, Wyspy Liparyjskie, 5 = menu, 404, usunięcie katalogów testowych). Odczytane jako zgoda na publikację stron z punktu 4, **o ile przejdą bramki** (bez `TODO(`, każda liczba ze źródłem pierwotnym, korekta). Korekta: agy `t1n` (kończy mu się limit), zapas: Codex `t4b` w zakładce calabria – nie zamykać żadnego okna
- **ZROBIONE i wdrożone (commit 3c56a87 – ma błędny opis „Notatki: build Cloudflare…”, bo plik komunikatu się nie nadpisał; zawiera loty + 404 + menu)**:
  - Loty wg API przewoźników z 10.12.2026 (`fact-checker/brief/flights_2027.py ryanair|wizz|routes`, nanoszenie `flights_update.py`): Ryanair KTW–REG wraca 28.03–28.10.2027 czw/nd; KTW–SUF 29.03–30.10 pn/śr/pt (+sob w IV i VI–X); KRK–SUF cały rok (zima śr + sob lub nd; lato śr/pt/nd + pn lub wt); WRO–SUF cały rok (zima pn/sob; lato wt/czw/nd, IV–V także pn); WMI–SUF 28.03–29.10 śr/pt/nd (maj bez pt). Wizz KTW–SUF tylko 8.06–25.09.2027 wt/czw/sob; WAW–SUF od 30.01.2027 (II–III pt/nd, IV–V pn/pt, VI–X pn/śr/pt, do 29.10). Tabela na Jak dojechać PL+EN ma kolumny „Zima 2026/27 | Lato 2027”; planery na 16 stronach PL+EN bez dat końcowych i bez dni dla SUF (źródłem prawdy jest HTML, nie `fact-checker/planner/*.json`); poprawione też Wynajem samochodu PL+EN i wpis o biurach podróży
  - **Strona 404** (`layouts/404.html`, PL+EN, noindex, bez canonical/hreflang/schema): produkcja zwraca teraz prawdziwe 404 – **uchyla wszystkie notatki „produkcja nie zwraca 404”**. Sprawdzone: śmieciowy adres 404 w obu językach, przyszłe wpisy 404, `page_is_live` False dla przyszłych i True dla istniejących, `scheduled_build.py` „nic do zrobienia”
  - Menu: kolumna „Życie w Kalabrii” / „Living in Calabria” w Przewodnikach (hub 7% + lista sekcji); po publikacji kolejnych stron living dopisać je tam
  - Usunięte katalogi testowe `fact-checker/tmp_brief*` i `tmp_public`; podglądy budować poza drzewem projektu (hook impeccable skanuje wszystko w projekcie)
- **Punkt 4 – NIEZROBIONE (nic nie opublikowano, wszystko nadal draft / `publish: false`)**. Karty faktów z 10.12.2026 (agent lookup; treść tylko w rozmowie, kluczowe ustalenia niżej):
  - **Wyspy Liparyjskie – NIE przechodzi bramki**: stron armatorów (Comerci, Tripodi) nie da się otworzyć, wszystko od pośrednika CheckYeti (65 €/45 €, opłata za zejście 5 € – niepotwierdzona w gminie Lipari). Zarządzenie Stromboli nr 16 z 5.05.2025 (INGV-CME) to skan – do odczytania narzędziem Read; Liberty Lines nie potwierdza połączeń z Vibo Marina. Zostaje draft; do zrobienia: mail do armatorów / odczyt skanów
  - **Domy za 1 euro – NIE przechodzi bramki**: żadna z 8 gmin (Cinquefrondi, Maida, Belcastro, Albidona, Bisignano, Rose, Platania, Calanna) nie ma na stronie urzędu czytelnego regulaminu/naboru; Albidona ma tylko avviso dla właścicieli (11.03.2025), Platania kafelek bez dokumentów. Jest program regionu **Ripopola Calabria** (dom w bezpłatnym użyczeniu na 10 lat, nabór do 18.12.2026, czy dla cudzoziemców – niepotwierdzone). Nie przeszukano albo pretorio – nie pisać „żadna gmina nie prowadzi”
  - **Zakup nieruchomości – da się napisać** ze źródeł AdE/MAE/MEF: wzajemność (esteri.it, art. 16 preleggi; UE/EOG jak Włosi); codice fiscale AA4/8 lub przez ambasadę w Warszawie; preliminare – rejestracja w 30 dni, 200 € + 16 € opłaty, 0,5% od zadatku (od 1.01.2025), trascrizione 200 € + 35 €; od osoby prywatnej registro 9% (prima casa 2%), min. 1000 €, ipotecaria i catastale po 50 €; od firmy z IVA: IVA 10% (4% prima casa, 22% A/1, A/8, A/9) + 3 × 200 €; prezzo-valore: rendita × 1,05 × 120 (110 prima casa), honorarium notariusza −30%; prima casa: rezydencja w gminie w 18 mies., sprzedaż poprzedniego w 2 lata; IMU: główne mieszkanie zwolnione (poza A/1, A/8, A/9), pozostałe 0,86% do 1,06%. Niepotwierdzone (pominąć albo opisać bez liczb): prowizje, honoraria, TARI, art. 54–55 legge notarile (notariato.it nie otwiera się)
  - **Przeprowadzka – da się napisać** z zastrzeżeniami: D.Lgs. 30/2007 art. 7, 9, 14, 16 (wpis do anagrafe po 3 mies., stały pobyt po 5 latach – attestazione wydaje gmina w 30 dni); assegno sociale 2026 = 546,24 €/mies. (INPS; próg „wystarczających środków” w euro niepotwierdzony); S1 wydaje oddział NFZ; Kalabria = okręg konsularny Ambasady RP w Rzymie, konsulowie honorowi najbliżej w Neapolu, Palermo, Brindisi; prawo jazdy bezterminowe – konwersja po 2 latach rezydencji (mit.gov.it, 26.10.2026); auto: **art. 93-bis CdS**, rejestracja w 3 miesiące od rezydencji; rezydencja podatkowa 183 dni (AdE 13.01.2026), **od 1.01.2027 TUIR zastępuje nowy testo unico (D.Lgs. 117/2026) – nie cytować „art. 2 TUIR” bez tej uwagi (dotyczy też huba 7% – sprawdzić)**; permesso di soggiorno w 8 dni roboczych. Niepotwierdzone: składka dobrowolna SSN dla obywateli UE, EKUZ, procedura S1 w ASP, media
  - **Gminy (11) i miesiące (12)** – nie ruszone: wyrenderować jedną stronę gminy i ocenić, czy nie jest cienka (w `towns.yaml` szpitale mają `TODO(źródło)`); miesiące wymagają intro PL+EN z liczb `climate.yaml`, wydarzeń z karty #24 (link do #24 dopiero po 17.12), `closed` puste bez źródła
  - Przy publikacji stron PL z punktu 4: dodać `fb: false`, usunąć `## Najczęstsze pytania {#faq}` ze szkieletów, z Wysp Liparyjskich wyrzucić sekcję o rezerwacji przez partnera
