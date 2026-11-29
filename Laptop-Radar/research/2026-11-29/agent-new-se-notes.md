# Agent new-SE, 2026-11-29

Segment: Elgiganten (kategori, sökning och Outlet via Firecrawl), POWER (sökning, outlet, RePOWER), NetOnNet (laptop-12-14-tum, outlet, fyndvaror), Webhallen (sökning, fyndvaror), Komplett. Dustin, Inet och Proshop fick ett försök vardera. Blocket och Tradera är inte med.

RAM-priser öppnades i dag på NetOnNet, sidan sodimm-ddr4 (raw-newse-5.json): Corsair Vengeance SO-DIMM DDR4-3200 1×16 GB 1 990 kr, Kingston Fury Impact DDR4-3200 2×16 GB 4 990 kr, Kingston FURY Impact SODIMM DDR5-4800 1×16 GB 3 749 kr. Priset på DDR5 1×32 GB (5 799) och 2×16 GB (7 999) är från 2026-11-28 och öppnades inte i dag.

## Nya erbjudanden (3, alla 16 GB som går att bygga ut, alla SECONDARY)
| Erbjudande | Pris | RAM (+ laddare) | Totalt | Status |
|---|---|---|---|---|
| MSI Modern 14 F1MG-864NEU (Core 5 120U, 14" FHD, 512 GB, W11 Home), NetOnNet 1064936 | 6 990 | 1×16 och en ledig plats → +1 990, laddare ingår inte → +990 (Anker 140W, tillbehör på sidan) | **9 970** | PARTIALLY: tangentbordet anges inte, garanti anges inte |
| Samma modell, Webhallen 399522 | 6 990 | +1 990 och +399 (Centurion 65W, tillbehör på sidan) | **9 379** | PARTIALLY: tangentbordet anges inte. 1 års garanti, mer än 50 st i lager |
| ASUS ExpertBook B1 B1403CVA-S69121XAEW (Core 5 120U, 14" FHD, 256 GB, W11 Pro-licens), Elgiganten 1055059 | 7 495 | 1×16 → +3 749 = 11 244. Om 2×8: byt en mot 1×32 → +5 799 = 13 294 (40 GB) | **11 244 / 13 294** | PARTIALLY: modulfördelningen är okänd, nordisk layout bara enligt ASUS SE-spec, 256 GB. Fåtal kvar (7 online) |

Datablad:
- MSI Modern 14 F1MG: MSI:s officiella specifikation anger DDR4-3200, 2 platser, max 64 GB och 65W-adapter. NetOnNet och Webhallen anger båda 1×16 GB med 1 tom plats.
- ASUS ExpertBook B1 (B1403): asus.com/se techspec anger "2x DDR5 SO-DIMM slots", "Minne Max Upp till: 64GB" och "Nordisk tangentbordslayout". Där visas en annan SKU, B1403CVA i3 med 8 GB.

Om tangentbordet visar sig vara nordiskt ("NEU" hos MSI) blir MSI-erbjudandena YES. Det är billigaste vägen till 32 GB i dag. Nackdelen är en enklare U-serie-CPU och FHD 60 Hz.

## Kontrollerade men uteslutna
- **Elgigantens sökning med Firecrawl** visar ibland priset exkl. moms (×0,8). Exempel: L14 G5 "7 596" är 9 495 inkl. moms, E14 G7 21SX "11 196" är 13 995 och 21T0004VMX "8 796" är 10 995. Det är inga prissänkningar. Lita bara på JSON-LD:s första offer eller PW.
- Lenovo IdeaPad Slim 5 14IMH10 83V6004QMX "(KOMP)(RDKK)", NetOnNet 1065379, 11 990 kr, Ultra 9 185H 16 GB DDR5-5600, laddare ingår inte. PSREF för systermodellen 83V6004GLM anger "2x 8GB SODIMM". Redan med 1×16 blir totalen 15 739, alltså NO. "RDKK" kan betyda danskt tangentbord.
- Acer Aspire 14 AI A14 (KOMP)(REUR), NetOnNet 1065391, 10 990 kr: 16 GB LPDDR5X, alltså lött → NO.
- MSI Modern 14S AI+ G3MG, NetOnNet 1063064, 8 490 kr: inte kontrollerad mot datablad. Troligen lött LPDDR5x → inte med.
- ASUS Vivobook 14 F1404VA-EB141W, NetOnNet 1063675, 7 490 kr: X1404-serien har 1 SO-DIMM-plats och eventuellt minne på moderkortet. ASUS anger inte max för den konfigurationen → inte verifierad, inte med.
- Centurion Edge E1, NetOnNet 1061444, 6 490 kr (också Webhallen 398214): det finns inget tillverkardatablad om RAM-platser → inte med.
- HP Laptop 15-fc0852no, Elgiganten 911988, 7 495 kr (R7-7730U/16/1 TB, laddare ingår): HP:s specifikation för 15-fc0000 säger "Maximum memory: 16 GB" men listar också konfigurationen "32 GB DDR4-3200 (2 x 16 GB)" och "(2) SODIMM slots (non-accessible/upgradeable)". Uppgifterna motsäger varandra, så den är inte med. Kan bli 7 495 + 4 990 = 12 485 med 32 GB och 1 TB om HP bekräftar. Samma gäller outlet-varianten 15-fc0851no (9 097).
- MSI Venture A14 AI+ A3HMG-001NEU, Webhallen 384961: 15 990 kr (fyndvara 393014: 15 190) och 2×8 ("Tomma kortplatser: 0") → NO.
- Webhallen ASUS 32 GB: Zenbook D14 UX8406CA 20 990 (slut i lager), Zenbook Duo UX8407AA 31 990, Zenbook S14 UX5406AA 22 990 → alla NO.
- Elgiganten Outlet: inga 32 GB-datorer ≤15,6" under 15 000. HP 15-fc-outlet har R5-7520U, alltså lött LPDDR5. Galaxy Book4 Pro och Envy x360 har lött minne.
- Elgiganten refurb från tredje part (Teqcycle/upcycle it): T14 G1/G2 och T15 G2 har 8 GB lött och 1 plats. Hur 16 GB är fördelat är okänt, och det finns inget pris på 1×32 DDR4 → inte med. X1 Carbon 9, X13 G1, X1 Yoga G6 och T14s G2 har lött minne → NO.
- POWER: sökningen "laptop 32gb/16gb" ger bara gaming (Razer 16", Legion 15,1" m.fl.) → NO. /outlet/ visar inga bärbara. RePOWER-kategorin `/datorer-och-surfplattor/datorer/repower-barbar-pc/` ger 404. Inga nya RePOWER hittades i dag.

## Källstatus
| Källa | Resultat |
|---|---|
| Elgiganten | Kategorin OK med PW (48 länkar). Sökning och Outlet-filter OK med Firecrawl query-format. OBS: Firecrawl-sökningen kan visa priset exkl. moms. |
| POWER | Sökning och /outlet/ OK med PW. `/datorer-och-surfplattor/datorer/barbar-dator/` och `/repower-barbar-pc/` ger 404 (URL:erna har ändrats). |
| NetOnNet | laptop-12-14-tum OK. `?page=2` ger samma 24 som sida 1, så pagineringen fungerar inte via URL. /art/outlet och /art/fyndvaror ger inga bärbara datorer. Tekniska specifikationer renderas inte i PW men går att läsa med Firecrawl. |
| Webhallen | Sökningen fungerar i dag med PW (36–50 produktlänkar). Kategori-URL:en 4661 leder till Pokémon. Specifikationerna (RAM-platser, tomma platser) renderas i PW. |
| Komplett | 502 (ett försök). |
| Dustin / Inet / Proshop | BLOCKED: 403 "Vänta..." hos Dustin och Inet, Cloudflare hos Proshop. Ett försök vardera, inget kringgåtts. |
| ASUS SE techspec | B1403 OK med PW. |
| MSI spec | OK med Firecrawl. |

Råfiler: raw-newse-1 … -8.json.
