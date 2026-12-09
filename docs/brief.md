# bestofcalabria.com – brief dla Claude Code

Cel: zwiększyć ruch i zacząć zarabiać (AdSense + afiliacja) bez utraty wiarygodności serwisu.
Pracuj fazami w podanej kolejności. Po każdej fazie: `hugo --gc --minify` bez błędów i ostrzeżeń, krótkie podsumowanie zmian, commit z opisem fazy.

## Zasady (obowiązują we wszystkich fazach)

- **Nie wymyślaj faktów.** Ceny, temperatury, godziny, przepisy, liczby mieszkańców: tylko ze źródła podanego w tym briefie albo pliku danych. Brak danych → pole puste i komentarz `TODO(źródło): …`, nie zgaduj.
- Treści YMYL (podatki, nieruchomości, wizy, zdrowie) zawsze z datą aktualizacji, listą źródeł na dole strony i zastrzeżeniem „informacja ogólna, nie porada prawna/podatkowa”.
- Nie zmieniaj istniejących URL-i. Jeśli zmiana jest konieczna, dodaj `aliases` w front matter (Hugo zrobi przekierowanie).
- Język domyślny EN (en_GB), wersja PL pod `/pl/`. Każda nowa strona EN ma mieć odpowiednik PL albo jawny brak (bez pustych tłumaczeń).

## Stan obecny (sprawdzony 06.12.2026, do potwierdzenia w repo)

- Hugo 0.147.4, hosting Cloudflare Pages (`calabria.pages.dev`), domena `bestofcalabria.com`.
- Sekcje: `/destinations/`, `/nature/`, `/cuisine/`, `/culture/`, `/practical/`, `/blog/`, plus `/about/`, `/contact/`, `/partnership/`.
- Wersja PL pod `/pl/` (np. `/pl/o-nas/`), w `og:locale:alternate` jest `pl_PL`.
- Nie widać tagów hreflang ani danych strukturalnych JSON-LD.
- Na `calabria.pages.dev` canonical wskazuje bestofcalabria.com, ale linki w nawigacji prowadzą do `calabria.pages.dev`.
- Brak reklam i afiliacji. Strona About deklaruje: treści niesponsorowane, niepisane na zlecenie hoteli i touroperatorów.

### Stan zweryfikowany w repo 8.12.2026 (ma pierwszeństwo przed listą powyżej)

- `baseURL = "https://bestofcalabria.com/"` i `enableGitInfo = true` były już ustawione – nic do zrobienia.
- **JSON-LD istniał**: partiale `schema-website`, `schema-organization`, `schema-breadcrumb`, `schema-faq`, `schema-webpage`, `schema-article`, `schema-place`. Narzędzie, którym sprawdzano stronę, najpewniej pomija znaczniki `<script>`.
- Linki w nawigacji są względne (`/destinations/`), więc na `calabria.pages.dev` z natury prowadzą do `calabria.pages.dev` – to nie błąd szablonu. Problemem był brak przekierowania (było tylko `X-Robots-Tag: noindex`).
- Faktycznie brakowało: hreflang, alternatyw językowych w sitemapie, przekierowania 301 z `calabria.pages.dev`, wymiarów obrazów.
- Sitemap jest płaska (własne szablony `sitemap.xml` / `sitemapindex.xml`), nie indeks z podziałem na języki.
- Obrazy leżą w `static/images/` i są wpisane w treści surowym `<img>` (ok. 170 plików) – Hugo image processing ich nie obejmuje.
- Produkcja nie zwraca 404 (brak `404.html`; nieistniejący adres = 200 + strona główna EN).
- Zasady z `CLAUDE.md` mają pierwszeństwo przed briefem: Mesyna (nie Messyna), Bazylikata (nie Basilicata), nazwy dwuczłonowe nieodmienne, półpauza, czyste UTF-8 zamiast encji.

### Postęp

- **Faza 0 – zrobiona 8.12.2026.** `functions/_middleware.js`: 301 z `calabria.pages.dev` (z zachowaniem ścieżki i parametrów), wdrożenia podglądowe `*.calabria.pages.dev` zostają z `noindex`. Partial `hreflang.html` (tylko strony z tłumaczeniem; `x-default` → EN) + `xhtml:link` w sitemapie. Schema: kierunki → `TouristDestination`, natura i kultura → `TouristAttraction`, praktyczne → `Article`, strony główne sekcji bez znacznika miejsca. Obrazy: partial `content.html` dopisuje przy renderze `width`/`height` (z pliku) i `loading="lazy"` poza pierwszym obrazem – bez zmian w `content/`.
- **Faza 1 – zrobiona 8.12.2026.**
  - Shortcode `{{</* aff partner="…" url="…" text="…" */>}}` (`layouts/shortcodes/aff.html`), partnerzy w `[params.affiliates]` w `hugo.toml` (discovercars, booking, getyourguide – wszystkie z `TODO_PARTNER_ID`). **Przy placeholderze link jest zwykłym linkiem zewnętrznym** (`rel="nofollow noopener"`, bez notki) – po wpisaniu prawdziwego identyfikatora sam dostaje parametr partnera, `rel="sponsored nofollow noopener"`, a strona notkę `.boc-aff-note` nad treścią. Nazwy parametrów (`a_aid`, `aid`, `partner_id`) do potwierdzenia w panelach partnerów; dla sieci afiliacyjnych jest pole `deeplink`.
  - Pierwsze użycie: trzy linki DiscoverCars na stronach wynajmu samochodu (PL+EN).
  - Strona `/affiliate-disclosure/` i `/pl/linki-afiliacyjne/` + link w stopce; stan faktyczny (lista czynnych partnerów, reklamy tak/nie) generuje shortcode `aff-status` z `hugo.toml`, więc strona jest prawdziwa i dziś, i po włączeniu. Na „O nas” i „Współpraca” po jednym zdaniu z odesłaniem – deklaracja niezależności zostaje.
  - AdSense wyłączony (`params.ads.enabled = false`): `static/ads.txt` (sam komentarz z `TODO_PUB_ID`), partial `ad-slot.html`, wstawianie slotów w `content.html` (po 2. akapicie wstępu albo przed pierwszą sekcją, przed środkową sekcją przy ≥ 4 sekcjach, przed ramką źródeł), rezerwacja wysokości w CSS `.boc-ad` (v=49), wyłączenie na stronie: `ads: false`. Miejsce na CMP: `layouts/partials/head-consent.html` (`TODO(CMP)`).
  - Test lokalny stanu „włączone”: `$env:HUGO_PARAMS_ADS_ENABLED='true'; $env:HUGO_PARAMS_AFFILIATES_DISCOVERCARS_ID='test123'; hugo --destination fact-checker/tmp_brief_on` – 152 strony z 3 slotami, 0 slotów wewnątrz ramek.
  - Publikator FB i ramka „Skomentuj na Facebooku” pomijają stronę o linkach afiliacyjnych.
- **Do zrobienia przed włączeniem reklam (poza briefem):** polityka prywatności / cookies (wymóg AdSense), wybór CMP.
- **Opublikowane 8.12.2026 (c7dbf6c), PL+EN:** hub o podatku 7% (ze stronami sekcji `/living/` i `/pl/zycie-w-kalabrii/`), prom Kalabria–Sycylia, dojazd z lotniska Lamezia do Tropei – po korekcie redakcyjnej i uzupełnieniu braków u źródła (ceny i liczba pociągów z wyszukiwarki Trenitalii, taryfa Caronte & Tourist). Strony PL mają `fb: false` (poza pulą publikatora FB). Reszta poniżej pozostaje niepublikowana.
- **DiscoverCars czynny od 8.12.2026 (2b09df0):** identyfikator partnera wpisany w `hugo.toml` (`a_aid`), 8 linków na 4 stronach z `rel="sponsored"` i notką; strona o linkach afiliacyjnych wymienia partnera. Booking i GetYourGuide nadal `TODO_PARTNER_ID`.
- **Fazy 2–4 – przygotowane 8.12.2026 jako wersje niepublikowane.** Build produkcyjny (`hugo --gc --minify`) ich nie zawiera: 202 adresy w sitemapie jak przed zmianami. Podgląd: `hugo server -D`.
  - **Faza 2.1 – hub 7%**: `content/en/living/7-percent-flat-tax-calabria.md` i `content/pl/zycie-w-kalabrii/podatek-7-procent-kalabria.md` (`draft: true`). Fakty sprawdzone dosłownie w źródłach pierwotnych (tekst pobrany skryptem, bez pośrednictwa modelu): art. 24-ter TUIR ust. 1–8 i art. 26 L. 34/2026 na normattiva.it (wejście w życie 7.04.2026, GU nr 68 z 23.03.2026), strona Agenzia delle Entrate (aktualizacja 8.05.2026; zasada liczenia ludności), Circolare 21/E z 2020 r. z oficjalnego adresu AdE (faktyczna przeprowadzka, zwolnienie z monitoraggio fiscale, IVIE i IVAFE, lista wyłączonych państw), art. 18–19 umowy Polska–Włochy (infor.pl). Niesprawdzone u źródła: liczba 81 gmin (tylko Il Sole 24 Ore) i treść numeru GU (otwarta strona z metadanymi). **Korekty briefu:** liczba „74 nowe gminy” nie ma źródła – Il Sole 24 Ore podaje 81; ludność liczy się wg stanu ISTAT na 1 stycznia roku poprzedzającego pierwszy rok ulgi i obowiązuje przez cały okres ulgi (AdE). Wersja PL ma dodatkową sekcję o emeryturze z Polski.
  - **Faza 2.2 – strony gmin**: `data/towns.yaml` (11 gmin opisanych w serwisie; ludność z API ISTAT, kody sprawdzone w Wikidata, odległości do lotnisk wg OSRM) → adaptery `_content.gotmpl` w obu sekcjach, szablony `layouts/town/`, partial `town-body.html`, shortcode `flat-tax-towns` (tabela w hubie). Próg liczy szablon (`population <= limit`). Bramka: `publish: false` w `data/towns.yaml` – odpowiednik `build.render = never`; gmina bez `population` i `population_source` nie dostaje strony w ogóle. Szpital z izbą przyjęć wpisany tylko dla Gerace i Locri (strona ASP Reggio Calabria); dla pozostałych `TODO(źródło)` – oficjalne strony szpitali odrzucały połączenia.
  - **Faza 2.3 – szkielety** (`draft: true`, same H2 + `TODO(źródło)`): zakup nieruchomości, domy za 1 euro, lista kontrolna przeprowadzki (PL+EN). Strona sekcji `/living/` z shortcode'em `children`, który listuje tylko strony faktycznie zbudowane.
  - **Faza 3**: `ferry-calabria-sicily` / `prom-kalabria-sycylia` i `lamezia-airport-to-tropea` / `lotnisko-lamezia-tropea-dojazd` – pełne teksty (`draft: true`), ceny i częstotliwość sprawdzone na stronach Caronte & Tourist i Trenitalii, braki oznaczone `TODO(źródło)` (taryfa na miesiąc publikacji, cena i ostatni pociąg do Tropei, taksówka). `aeolian-islands-from-tropea` / `wyspy-liparyjskie-z-tropei` – tylko szkielet: dane o rejsach są wyłącznie od pośredników i dotyczą sezonu 2027. Na stronie wynajmu samochodu **nic nie dopisano**: lotniska SUF i REG są tam opisane w sekcji „Where to Rent a Car” i w tabeli porównywarek z shortcode'em `aff` (faza 1) – osobnych sekcji H2 na lotnisko nie ma, ocena po nagłówkach, bez redakcji treści. Ramka „Where to stay in {town}”: partial `stay-box.html` wstawiany przez `content.html` przed „W pobliżu” na 20 stronach miejscowości, link przez `aff-link.html` (partner `booking`); **wyłączona** – `[params.stayBox] enabled = false` (test: `$env:HUGO_PARAMS_STAYBOX_ENABLED='true'`).
  - **Faza 4**: `data/climate.yaml` (Open-Meteo: ERA5 2016–2025 i temperatura morza 2022–2025 dla Tropei, Reggio Calabria, Soverato, Camigliatello Silano), `data/months.yaml`, adaptery w `when-to-visit/` i `kiedy-jechac/`, szablony `layouts/month/`. Bramka: `publish: false` + wymagany tekst redakcyjny miesiąca (`intro_en` / `intro_pl`). Bez dni słonecznych i dni z opadem – ERA5 je zawyża, zostaje `TODO(źródło)`. Wydarzenia i „co jest zamknięte” – puste pola do uzupełnienia.
  - **Kroki publikacji (kolejność):** (a) w pliku nie może zostać żadne `TODO(` – komentarze robocze trafiłyby do źródła strony, a braki do tekstu; (b) hub 7% i `_index` sekcji przed stronami gmin (`publish: true` w `data/towns.yaml` nie zależy od wersji roboczej huba); (c) dopisać nowe strony do ręcznych list w `content/en/practical/_index.html` i `content/pl/praktyczne/_index.html` oraz do menu, jeśli sekcja `/living/` ma być w nawigacji; (d) linkowanie z briefu: kierunek ↔ strona gminy ↔ hub, kierunek → dojazd → miesiąc – dziś tych linków nie ma, bo prowadziłyby do stron, które się nie budują; (e) taryfa promu i rozkład pociągów na miesiąc publikacji; (f) teksty PL przez agy i akceptację.
  - **Do decyzji przed publikacją:** (1) 12 stron miesięcy powtarza dane z opublikowanego wpisu „Pogoda w Kalabrii miesiąc po miesiącu” – ryzyko kanibalizacji; (2) strona transferu Lamezia–Tropea pokrywa się z wpisem #5 z kalendarza bloga (21.01.2027), a ramka noclegów z #13 (7.01.2027); (3) strony gmin mają mało treści własnej (liczba ludności, lotnisko) – publikować dopiero z uzupełnionymi szpitalami albo zostać przy tabeli w hubie; (4) nowe strony PL po publikacji trafią do puli publikatora FB.
- **Odstępstwo od briefu (do decyzji):** bez `srcset` i bez Hugo image processing. Wymagałoby to przeniesienia ok. 300 plików do `assets/` i przepisania ok. 825 znaczników; `resources/_gen` nie jest w repo, więc Cloudflare generowałby warianty przy każdym buildzie. Obrazy są już w WebP, maks. 1600 px.

## Faza 0 – Techniczne SEO (najpierw, przed nowymi treściami)

1. **baseURL i duplikat na pages.dev.** Ustaw `baseURL = "https://bestofcalabria.com/"`. Nawigacja i linki wewnętrzne mają być względne albo na domenie głównej. Dodaj `functions/_middleware.js`: jeśli host kończy się na `.pages.dev`, zwróć 301 na ten sam path pod `https://bestofcalabria.com`. Wyjątek: deploye podglądowe (`*.calabria.pages.dev`) zostaw, ale z nagłówkiem `X-Robots-Tag: noindex`.
2. **hreflang.** W `<head>` partial generujący `<link rel="alternate" hreflang="…">` z `.AllTranslations` + `x-default` → EN. Sprawdź, czy w sitemapie są alternatywy językowe (Hugo multilingual generuje sitemap index).
3. **JSON-LD** (partial `schema.html`, wybór typu po sekcji):
   - wszędzie `BreadcrumbList`;
   - `/destinations/*` → `TouristDestination`;
   - `/nature/*`, `/culture/*` → `TouristAttraction`;
   - `/blog/*`, `/practical/*` → `Article` (autor, `datePublished`, `dateModified` z `.Lastmod`);
   - strona główna → `WebSite` + `Organization`.
   Walidacja: zero błędów w Rich Results Test na 5 przykładowych URL-ach.
4. **`enableGitInfo = true`**, żeby `dateModified` było prawdziwe.
5. **Obrazy:** Hugo image processing (WebP, `srcset`, jawne width/height dla CLS, `loading="lazy"` poza pierwszym obrazem).

**Gotowe, gdy:** pages.dev przekierowuje, hreflang jest na każdej stronie z tłumaczeniem, JSON-LD przechodzi walidację, Lighthouse SEO = 100 na stronie głównej i jednej destynacji.

## Faza 1 – Infrastruktura monetyzacji

1. **Afiliacja – shortcode** `{{< aff partner="discovercars" url="…" text="…" >}}`:
   - link z `rel="sponsored nofollow noopener"` i `target="_blank"`;
   - identyfikatory partnerów w `params.affiliates` w `hugo.toml` (placeholdery `TODO_PARTNER_ID`, nie wpisuj prawdziwych ID);
   - przy pierwszym użyciu na stronie automatyczna notka o linkach afiliacyjnych (EN i PL).
2. **Uaktualnij About i Partnership** tak, żeby były zgodne z prawdą: treści dalej niesponsorowane, ale niektóre linki są afiliacyjne. Polecamy tylko miejsca odwiedzone osobiście. Dodaj stronę `/affiliate-disclosure/` (i PL).
3. **AdSense – przygotowanie, bez włączania:**
   - `static/ads.txt` z placeholderem `TODO_PUB_ID`;
   - partial `ad-slot.html` z rezerwacją wysokości (bez CLS) i przełącznikiem `params.ads.enabled = false`;
   - sloty: po 2. akapicie, w połowie artykułu, przed sekcją źródeł; nigdy nad H1;
   - **CMP:** dla ruchu z EOG Google wymaga certyfikowanej platformy zgód (Consent Mode v2). Zostaw miejsce w `<head>` i `TODO(CMP)`; konkretne narzędzie wybiorę sam.

## Faza 2 – Klaster „Living in Calabria” (najwyższy CPC)

Nowa sekcja `/living/` (PL: `/pl/zycie-w-kalabrii/`). Tematy o wysokiej wartości reklamowej: nieruchomości, podatki, przeprowadzka.

### 2.1 Hub: 7% flat tax for foreign pensioners in Calabria
`/living/7-percent-flat-tax-calabria/`

Zweryfikowane fakty (używaj tylko tych; przy innych dodaj źródło):
- Reżim z art. 24-ter TUIR, wprowadzony w 2019: zryczałtowany podatek 7% od **wszystkich dochodów ze źródeł zagranicznych**, przez maksymalnie 10 lat.
- Dla emerytów pobierających świadczenie z zagranicy, którzy przez poprzednie 5 lat nie byli rezydentami podatkowymi Włoch.
- Gminy w regionach: Sycylia, Kalabria, Sardynia, Kampania, Basilicata, Abruzja, Molise, Apulia (oraz wybrane gminy dotknięte trzęsieniami ziemi z 2009 i 2016).
- **Od 7 kwietnia 2026 limit ludności gminy podniesiono z 20 000 do 30 000 mieszkańców** (L. 11 marzo 2026, n. 34 – Legge annuale PMI).
- Źródła:
  - https://en.ilsole24ore.com/art/pensioners-arriving-from-abroad-south-flat-tax-other-81-municipalities-AIV1Y92C
  - https://www.mondaq.com/italy/property-taxes/1775004/expansion-of-italys-7-pensioners-tax-regime
  - https://feather-insurance.com/en-it/blog/flat-tax-where-to-live
  - Przed publikacją dodaj źródło pierwotne (Agenzia delle Entrate / Gazzetta Ufficiale) – `TODO(źródło)`.

### 2.2 Strony gmin (programatycznie, tylko gminy opisane w serwisie)
`/living/flat-tax-towns/{town}/` z pliku `data/towns.yaml`:

```yaml
- slug: tropea
  name: Tropea
  province: Vibo Valentia
  population: TODO   # źródło: ISTAT, podaj rok
  population_source: TODO
  flat_tax_eligible: TODO   # wylicz z population <= 30000, nie wpisuj ręcznie
  nearest_airport: TODO
  nearest_hospital: TODO
  destination_page: /destinations/tropea/
```

- `flat_tax_eligible` licz w szablonie z `population`, nie wpisuj ręcznie.
- **Nie publikuj strony** (`build.render = never`), dopóki `population` i `population_source` są puste.
- Każda strona linkuje do huba 2.1 i do strony destynacji danej miejscowości.

### 2.3 Kolejne artykuły klastra (szkielety z H2 i TODO, bez zmyślonych danych)
- `/living/buying-property-calabria-foreigner/` – codice fiscale, notariusz, koszty transakcji, podatki od zakupu.
- `/living/1-euro-houses-calabria/` – tylko programy z potwierdzonym, aktualnym źródłem gminy; przy każdej gminie data weryfikacji.
- `/living/moving-to-calabria-checklist/` – rezydencja, opieka zdrowotna (SSN), wizy dla obywateli spoza UE.

## Faza 3 – Logistyka podróży (intencja zakupowa, afiliacja)

Rozbuduj `/practical/`:
- `/practical/car-rental/` → dopisz sekcje lotnisk Lamezia Terme (SUF) i Reggio Calabria (REG), shortcode `aff`.
- `/practical/lamezia-airport-to-tropea/` – opcje transferu (pociąg, autobus, taxi, auto); czasy i ceny tylko ze źródłem lub `TODO`.
- `/practical/aeolian-islands-from-tropea/` – rejsy na Stromboli i Lipari, shortcode `aff` dla wycieczek.
- `/practical/ferry-calabria-sicily/` – przeprawa Villa San Giovanni–Messyna.
- W każdej destynacji box „Where to stay in {town}” (shortcode `aff`, partner noclegowy).

## Faza 4 – „Calabria in {month}”

- 12 stron regionalnych: `/when-to-visit/calabria-in-{month}/`, plik `data/climate.yaml`.
- Pola: średnia temp. powietrza, temp. morza, opady, dni słoneczne, wydarzenia, co jest zamknięte poza sezonem.
- **Każda liczba ze źródłem** (normy klimatyczne, np. Aeronautica Militare / Copernicus Marine). Brak danych → strona się nie buduje.
- Strony dla poszczególnych miast dopiero po regionalnych i tylko dla 5 największych destynacji (Tropea, Scilla, Pizzo, Reggio Calabria, Capo Vaticano), żeby nie tworzyć cienkich stron.

## Linkowanie wewnętrzne (każda faza)

- Destynacja ↔ strona gminy (2.2) ↔ hub flat tax.
- Destynacja → logistyka dojazdu (faza 3) → „Calabria in {month}”.
- Bez pętli i bez linków do stron, które się nie budują.

## Czego NIE robić

- Nie generuj masowo stron bez danych (ryzyko „scaled content abuse”).
- Nie wpisuj prawdziwych ID partnerów ani kodu AdSense – zostaw placeholdery.
- Nie usuwaj istniejących treści i tłumaczeń PL.


## Postęp 9.12.2026 – przygotowanie do kroku 4 (AdSense)

- Filmy YouTube ładują się z `youtube-nocookie.com` – strony z filmem nie zapisują już plików cookie (zmierzone na produkcji).
- Polityka prywatności PL+EN napisana jako wersja robocza (`/pl/polityka-prywatnosci/`, `/privacy-policy/`, `draft: true`). Do publikacji brakuje: działającej skrzynki `contact@bestofcalabria.com`, imienia i nazwiska administratora oraz kraju, decyzji o skrypcie Travelpayouts, akceptacji tekstu. Lista warunków: CLAUDE.md, „Stan 2026-12-09”.
- Poczta: domena nie ma rekordów MX; Email Routing włącza właściciel w panelu Cloudflare (z tego komputera wrangler widzi inne konto).
- Nadal przed AdSense: wybór CMP, decyzja o licencji Open-Meteo.
- **9.12.2026, później:** polityka prywatności opublikowana PL+EN (administrator: Karina Wiśniewska), link w stopce; poczta `contact@bestofcalabria.com` działa (Cloudflare Email Routing); skrypt Travelpayouts wyłączony (`script = false`). Stan i sposób cofnięcia: CLAUDE.md, „Stan 2026-12-09 (2)”.
- **9.12.2026, krok 3 wstrzymany:** Travelpayouts odrzucił projekt w przeglądzie programów dodatkowych (m.in. Booking.com i GetYourGuide) – za mały ruch; ponowny wniosek po trzech kolejnych miesiącach stabilnego ruchu, czyli najwcześniej w marcu 2027. Szczegóły: CLAUDE.md, „Stan 2026-12-09 (3)”.
