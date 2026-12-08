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
