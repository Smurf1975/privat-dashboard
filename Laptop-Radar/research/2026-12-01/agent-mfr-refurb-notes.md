# Tillverkare + refurb – daglig upptäckt 2026-12-01

**Underlag**
- `raw-mfr-1.json` (verify.js/PW): Looptop-produktsidor för XPS 15 9530, ZBook Fury 15 G8 i7 och T14 G4, plus Shopify `/products/<handle>.js` för dessa tre.
- `raw-mfr-2.json` (verify.js/PW): Lenovo deals/laptops och Lenovo sale, Dell laptop-deals, shop.asus.com (403), EL Green ASUS, Inrego barbara, Refurbed-sökning.
- Shopify-flöden öppnade med Playwright (curl fick "Verifying your connection"-sida): Looptop products.json (88 produkter) och Nuvoo products.json sida 1–5 (sida 2 trunkerad vid 3 MB). Rådata ligger i scratchpad, inte i repo (12 MB).
- Firecrawl (`maxAge 0`): HP-butikens startsida och HP "Topp 10 högsta rabatterna BÄRBART", Reuseit professional-kategorin.

**Avgränsningar**
- Kända erbjudanden i offers-latest.json har inte verifierats om.
- Blocket och Tradera har inte besökts.
- Inga köpknappar har klickats.

## Resultat: 3 nya erbjudanden (`agent-mfr-refurb.json`)

| Erbjudande | Pris | Status |
|---|---|---|
| **Looptop Dell XPS 15 9530**: i9-13900H, 32 GB, **1 TB**, RTX 4060, 15,6" 3.5K OLED touch, **nordiskt**, Win 11 Pro, 1,9 kg, skick "Bättre" | **13 995 kr** | YES, VERIFIED |
| **Looptop HP ZBook Fury 15 G8 (i7)**: i7-11800H, 32 GB (4 SO-DIMM-platser), **1 TB**, RTX A3000, 15,6" FHD, **nordiskt**, Win 11 Pro, 2,35 kg, "Bättre" | **10 995 kr** | YES, VERIFIED |
| **Looptop ThinkPad T14 Gen 4 (Intel)**: i7-1365U, 32 GB, 512 GB, 14" WUXGA, **nordiskt**, Win 11 Pro, 1,32 kg, "Bättre" | **9 495 kr** | YES, VERIFIED |

- **XPS 15 9530:** https://www.looptop.se/products/dell-xps-15-9530?variant=55251454099784 (öppnad i dag). Ny produkt i flödet, skapad 2026-11-30 20:37. JSON-LD visar 13 995 kr, InStock, och köpknappen syns. Det är den starkaste maskinen under taket, men den är 15,6", har bara USB-C-portar och RAM-max 64 GB enligt Looptops text (inte datablad).
- **ZBook Fury 15 G8 i7:** https://www.looptop.se/products/hp-zbook-fury-15-g8-i7?variant=55251449938248 (öppnad i dag). Ny produkt, skapad 2026-11-30 20:37. Den kostar 500 kr mindre än den kända Xeon-varianten (11 495, svenskt tangentbord). Den är tung och av 11:e generationen. Syskonvarianten 32/512 med RTX A2000 och 4K-skärm kostar 9 995 kr (variant 55251449905480).
- **T14 Gen 4 i7:** https://www.looptop.se/products/lenovo-thinkpad-t14-gen-4?variant=52371850854728 (öppnad i dag). Varianten fanns i flödet 2026-11-29 men var inte tillgänglig då. I dag är available=true, och sidan visar "Nypris 16 000 kr, Du sparar 6 505 kr", alltså 9 495 kr. Den är 700 kr billigare än den kända T14 G4 AMD Nordic B (10 195).
- **Laddare:** Looptop anger inte laddare per variant (känt beteende), så fältet charger = UNKNOWN för alla tre.

## Ändringar på kända erbjudanden (inte omverifierade, bara sedda i listor i dag)
- **Lenovo ThinkBook 14 G9 AHP 21V0002BMX** kostar nu **12 999 kr** på Lenovo sale-listan (raw-mfr-2.json). Igår var priset 7 499 under Cyber Monday. Med 1×16 GB DDR5 (3 749 kr) blir totalen 16 748 kr, alltså **över taket**. Erbjudandet bör sannolikt ändras till NO, eller kontrolleras om. Tilen visar "Använd e-kupong BLACK", men kupongens värde syns inte i listan.
- **Looptop T14 G4 AMD:** en ny variant med SWE-layout (B/T14G4/32/512/SWE) kostar 10 195 kr, samma pris som den kända ND-varianten. Den tillför inget och är inte medtagen.

## Källstatus

| Källa | Status | Kommentar |
|---|---|---|
| Lenovo SE | OK (PW) | Cyber Monday är slut. E-kuponger: BLACK, BLACKFRIDAY och XMAX. Ingen ny ≤15,6" 32 GB-dator med SO-DIMM under 15 000. L14 Gen 6 AMD 32/1TB (2×16 SO-DIMM) är CTO för 25 744. Yoga 7i 2-in-1 14 har 16 GB MOP (lött). |
| HP SE | OK (FC) | "Topp 10 högsta rabatterna": X Flip 14 kc0013nox 9 990 och kb0074nox 12 490 (16 GB, lött). Resten är 16" eller över 30 000 kr. Kampanjtext: "Black Friday Deal", 100 dagars förlängd retur. Inget nytt. |
| Dell SE | OK (PW) | Oförändrat jämfört med igår: dc14255 12 324, pv14250_fixed_01 13 580, Pro 14 Essential pv14250_so_1 14 451 (16 GB) och 15,6" so_6 i7-1355U 14 610 (16 GB). Med RAM hamnar alla över 15 000. |
| ASUS | BLOCKED | shop.asus.com/se/laptops.html gav 403 vid ett försök. |
| EL Green | OK (PW) | Oförändrat. Zenbook 14 UX3405CA 32/1TB kostar 15 590 (SU864X och PZ092X). ProArt PX13 17 990, Zenbook Duo 16 490. Zenbook A14 32/1TB 11 990 är Snapdragon. Zenbook 14 Ultra 5 16 GB 8 990 har lött LPDDR. |
| Looptop | OK (flöde + PW) | 3 nya erbjudanden (se ovan). Övriga nya varianter är US- eller DEU-layout, 16" eller 17" (Precision 5770), eller 16 GB lött eller äldre (T580, x360 1030 G8, Fury G7 DK). |
| Nuvoo | OK (flöde, sida 2 trunkerad) | Inga nya 32 GB-varianter. Nya 16 GB: T14 G2 R3P 4 790 och X13 G3 i5 16/256 5 790–6 190. Lött eller gammal, ingen affär. X1 Carbon G10 tillbaka på 10 790/11 190 (Cyber Monday-priset 9 711 har upphört). |
| Inrego | OK (PW), begränsat | Filtret ram=32 tillämpades inte i URL:en. Listan visar 16 GB/240 GB-kampanjer (830 G8 2 499, ProBook 440 G9 3 999). Inget nytt i 32 GB-klassen hittat. |
| Reuseit | FC, inga produkter | Kategorisidan renderade bara SEO-text, inga produktkort. Den har inte gjorts om (anropsbudget). |
| Refurbed | OK (PW), begränsat | Sökningen "thinkpad 32gb" gav bara äldre generationer (8:e–11:e gen) för 4 375–5 805 utan RAM-angivelse. Ingen produktsida öppnades. |

## 16 GB uppgraderbar – granskade men inte medtagna

| Kandidat | Kalkyl | Skäl |
|---|---|---|
| Lenovo Yoga Slim 7 14 (AI-R5 430) 16 GB "DDR5 SODIMM" | 10 990 + 3 749 = 14 739 | Under taket, men PSREF är inte kontrollerat (antal platser och konfiguration okända) och det är ingen affär mot kända 32/1TB för 14 499 eller refurb 32 GB för 7 000–11 000 |
| Lenovo ThinkPad T16 AMD G4 16 GB SODIMM | 14 199 + 3 749 | 16", och över taket |
| Lenovo ThinkPad E16 Gen 3 | 16 699 | 16", och över taket |
| Dell Pro 14 Essential pv14250_so_1 | 14 451 + 3 749 = 18 200 | Över taket |

## Till huvudsessionen
- **ThinkBook 14 G9 AHP (lenovo-se:21V0002BMX):** priset är tillbaka på 12 999 kr och totalen blir 16 748 kr, över taket. Gör en omkontroll och nedgradera sannolikt till NO.
- **Nuvoo X1 Carbon G10:** Cyber Monday-priset har upphört och den kostar åter 10 790 kr (B) och 11 190 kr (A).
- **Reuseit:** gör ett nytt Firecrawl-försök om tid finns, gärna på kategorin /sv/category/laptops med waitFor.
