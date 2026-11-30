# Tillverkare + refurb – daglig upptäckt 2026-11-30 (Cyber Monday)

**Underlag**
- Råfiler från verify.js (Playwright):
  - `raw-mfr-1.json`: Lenovo-rea, Dell-deals och ASUS-butik
  - `raw-mfr-2/3.json`: Lenovo-listor
  - `raw-mfr-4.json`: ThinkBook-produktsidan och PSREF
  - `raw-mfr-5.json`: PSREF-modellsida, gav 404
  - `raw-mfr-refurb-1..3.json`: EL Green, Inrego och Refurbed
- Firecrawl (`maxAge 0`): HP-listan, Reuseit-kategorin och Inrego-listan.
- Shopify-flöden: Looptop products.json (84 produkter) och Nuvoo products.json sida 1–5.

**Avgränsningar**
- Kända erbjudanden i offers-latest.json har inte verifierats om.
- Blocket och Tradera har inte besökts.
- Inga köpknappar har klickats.

## Resultat: 1 nytt erbjudande (`agent-mfr-refurb.json`)

| Erbjudande | Beräkning | Status |
|---|---|---|
| **Lenovo ThinkBook 14 G9 AHP (21V0002BMX)**: Ryzen 5 220, 16 GB DDR5-5600 SO-DIMM, 512 GB, 14" WUXGA IPS 400 nits, **nordiskt tangentbord**, 65 W-laddare ingår, i lager, köpknapp syns, **inget OS** | 7 499 (Cyber Monday, ord. 21 449) + 3 749 (1×16 GB DDR5) = **11 248 kr** | YES (flaggat: inget OS), PARTIALLY VERIFIED |

- **Länk:** https://www.lenovo.com/se/sv/p/laptops/thinkbook/thinkbook-series/lenovo-thinkbook-14-gen-9-14-inch-amd/21v0002bmx (öppnad i dag).
- **Datablad:** PSREF ThinkBook_14_G9_AHP_Spec, öppnat i dag. Det anger "Two DDR5 SO-DIMM slots", max 64 GB och två M.2-platser (2242 + 2280).
- **RAM-konfiguration:** PSREF:s modellista visar "1x 16GB SODIMM" för 16 GB-modellerna. Den exakta modellen 21V0002BMX ger 404 i PSREF, så konfigurationen är inte bekräftad för just den.
- **Sämsta fall:** om datorn har 2×8 GB behövs ett 2×16-kit för 7 999 kr. Totalen blir då 15 498 kr, alltså över taket.
- **RAM-pris:** från uppdraget (NetOnNet). Butikssidan öppnades inte i dag.
- **Övrigt:** 1 års garanti. Windows-licens tillkommer om den behövs.
- **Varför erbjudandet är en affär:** det är den billigaste nya 32 GB-vägen med nordiskt tangentbord. Bästa kända nya YES-alternativet (Webhallen Vivobook S14 32/1TB) kostar 14 499 kr. Refurb-referensen EliteBook 840 G9 32/1TB för 6 999 kr är fortfarande billigare men begagnad och 12:e gen Intel.

## Källstatus

| Källa | Status | Kommentar |
|---|---|---|
| Lenovo SE | OK (PW) | Cyber Monday är live: "Spara upp till 65 %", e-kupongen CYBERMONDAY och SAVEMORE (-1 500 kr vid köp över 15 000 kr, bara i dag). Övriga deals uppfyller inte kraven: X1 Carbon G13 32 GB lött 22 499, L13 G6 lött, T14 G6 32 GB lött 18 090, Yoga lött, E16 16", Legion >22 000. |
| HP SE | OK (FC) | **OmniBook X Flip 14 kb0074nox** Ultra 7 355/16/512 kostar nu 12 490 (ord. 18 990). X Flip har lött LPDDR, så den uteslöts. kc0013nox 9 990, 16 GB lött, uteslöts. OmniBook 5 14 hh0078nox oförändrad 14 990. he0831no är Snapdragon. Banner: "Black Friday Deal/Utförsäljning, 20 % skärmar, 30 % tillbehör". |
| Dell SE | OK (PW) | Inga sänkningar på laptops. Koden **PROMO20** gäller bara tillbehör och skärmar vid PC-köp, inte datorn. dc14255 12 324 och pv14250_fixed_01 13 580 är oförändrade. Pro 14 Essential (pv14250_so_1) Core 7 150U 16 GB "från 14 451" ger +3 749 = 15 310 kr, över taket. |
| ASUS | BLOCKED | shop.asus.com/se/laptops.html gav 403 vid ett försök. Det kringgicks inte. |
| EL Green | OK (PW) | Oförändrat. Zenbook 14 UX3405CA 32/1TB kostar fortfarande 15 590 (två ex: SU864X och PZ092X). Vivobook S16 32/1TB 11 990 är 16". Zenbook A14 och Vivobook S15 är Snapdragon. Inga kampanjer på relevanta modeller. |
| Looptop | OK (feed) | Ingen variant skapad efter 2026-11-26. Alla tillgängliga 32 GB-varianter har samma pris som kända erbjudanden, eller är 16", tysk eller US-layout, eller äldre generation. T14 G4 AMD 10 195-varianten syns inte som tillgänglig. |
| Nuvoo | OK (feed) | **Cyber Monday cirka -10 %** (compare_at satt). **X1 Carbon G10 32/512 (känd)** kostar nu 9 711 i skick Bra och 10 071 i skick Utmärkt, mot 10 790 tidigare. Prisändringen gäller ett känt erbjudande och är inte omverifierad. Övrigt: Latitude 7440 outlet 32/256 9 350 (sämre än Looptop 7430 32/256 för 5 995), ZBook Fury 15 G8 32/512 13 311 (sämre än känd Looptop Fury G8 32/1TB 11 495). EliteBook 840 G9 7 790 syns inte längre som tillgänglig. |
| Inrego | OK (PW + FC) | Black Month med upp till 50 %. Kampanjerna gäller nästan bara 16 GB/240 GB-datorer. Öppnade sidor: T14 G4 i7-1355U 16/480 9 499, 845 G11 16/240 11 874, Latitude 7440 16/240 9 374, 840 G10 16/480 10 749, X13 G4 16/240 9 374. Ingen av dem slår kända 32 GB-erbjudanden. |
| Reuseit | OK (FC) | Oförändrat. 840 G9 32/1TB 6 999 och 7 999, P15v G3 7 499 och Precision 7560 7 999–9 499 är kända. Latitude 7430 32/256 visas nu för 5 499 (Bra skick). Den är känd för 5 999 och kan vara en prisändring. |
| Refurbed | OK (PW), begränsat | Cyber Week, men koden CYBER5 gäller bara smartphones. Sökningen på "32gb laptop" gav bara generiska träffar. Inga nya produktsidor öppnades. |

## 16 GB uppgraderbar – granskade men inte medtagna

| Kandidat | Kalkyl | Skäl |
|---|---|---|
| Inrego HP EliteBook 845 G9 R5 6600U 16/240 (Black Month) | 4 849 + 3 749 = 8 598 | Sämre än 840 G9 32/1TB för 6 999 |
| Inrego HP ProBook 440 G9 16/240 (-33 %) | 3 999 + 1 990 = 5 989 i bästa fall | Modulkonfiguration okänd (2×8 ger 3 999 + 4 990 = 8 989), 240 GB. Ingen affär mot 6 999/1TB. |
| Inrego HP EliteBook 640 G10 16/240 (-27 %) | 5 499 + 1 990 = 7 489 i bästa fall | Sämre |
| Inrego HP EliteBook 1040 G9 16/240 | – | Lött minne, NO |
| Dell 14 DC14250 dc14250_reg_01 | 12 733 + 3 749 = 16 482 | Över taket, eftersom PROMO20 inte gäller datorer |

## Till huvudsessionen
- **Prisändring på känt erbjudande:** Nuvoo X1 Carbon G10 32/512 kostar 9 711 kr (variant 43774688493671), mot 10 790 tidigare.
- **Reuseit:** Latitude 7430 32/256 visas för 5 499 kr i kategorin.
- **Lenovos e-kupong CYBERMONDAY** och SAVEMORE gäller "endast idag". ThinkBook-priset 7 499 kan därför vara tidsbegränsat till 2026-11-30.
