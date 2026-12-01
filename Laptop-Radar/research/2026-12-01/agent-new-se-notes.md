# Agent new-SE, 2026-12-01 (första dagen efter Black Week, decemberkampanjer)

Segment: Elgiganten (laptopkategori + Outlet laptop + Outlet gaming-laptop), POWER (sökningar "laptop 32gb", "laptop 16gb", "bärbar dator"; Outlet-startsida), NetOnNet (laptop-12-14-tum, laptop-15-16-tum, sökning "laptop 32gb", Outlet), Webhallen (sökningar "laptop 32gb", "laptop 16gb", "32gb ddr5 laptop", "fyndvara laptop"). Alla sidor öppnade med verify.js (PW). Inet/Proshop/Dustin/Komplett hoppades över (tas via Prisjakt). Blocket/Tradera ej med.

RAM-priser (från NetOnNet 2026-11-30, enligt uppdraget): DDR4 SO-DIMM 1×16 GB 1 990 kr, DDR5 1×16 GB 3 749 kr. (DDR4 2×16-kit 4 990, DDR5 2×16-kit 7 999 enligt gårdagens notes.)

## Resultat: 0 nya kvalificerade erbjudanden
`agent-new-se.json` = `[]`. Inga nya erbjudanden i segmentet klarade ≤15 000 kr (inkl. RAM) med verifierad 32 GB eller verifierad uppgradering till ≥32 GB.

## Kontrollerade men uteslutna (produktsidor öppnade i dag)
| Produkt | Butik / art.nr | Pris i dag | Varför inte med |
|---|---|---|---|
| Lenovo LOQ Essential 15ARP10E (83S0008CMX) R7-170/16/512/RTX 4050, 15,6" 144 Hz, Outlet "Nyskick – i originalförpackning", laddare ingår, i lager online | Elgiganten Outlet 1127815 | 10 392 (ny 12 990) | PSREF (öppnad i dag, raw-newse-5): 1×16 GB SO-DIMM, två DDR5-platser, men **Max Memory "Up to 16GB DDR5-4800 offering"**. Databladet bekräftar inte ≥32 GB → får inte tas med som uppgraderbar. (Med 1×16 DDR5 skulle totalen bli 14 141 kr; Lenovo-forum tyder på att 32 GB fungerar, men det är inte datablad.) Tangentbord enligt PSREF: Nordic. Kan bli aktuell bara om användaren accepterar forumbelägg. |
| Lenovo LOQ Essential samma modell, ny | Elgiganten 1013397 | 12 990 | Samma PSREF-max 16 GB; dessutom 12 990 + 3 749 = 16 739 → NO. |
| ASUS ExpertBook P3 PM3406CKA-LY0674XWEW R5/16/512 14" (ny) | Elgiganten 1055062 | 12 995 (JSON-LD; 10 396 = exkl. moms) | 12 995 + 3 749 = 16 744 > 15 000 → NO. Outlet-varianten 1184395 finns redan i kända erbjudanden. |
| Lenovo Yoga Slim 7 Ultra 14 U7-355/32/1TB, Outlet | Elgiganten Outlet 1154203 | 18 897 | Över budget. |
| HP OmniBook X 14 U7-356H/32/512 OLED, Outlet | Elgiganten Outlet 1127234 / 1125173 | 16 096 / 18 396 (endast butik) | Över budget. |
| Lenovo LOQ 15IRX10 i5-14HX/24/512/5050, Outlet | Elgiganten Outlet 1118659 / 1076742 | 16 118 / 17 192 | Över budget redan före RAM. |
| HP Victus i5-13420HX/16/512/RTX4050 15,6", Outlet | Elgiganten Outlet 1147478 | 13 992 | + DDR5 ≥ 3 749 → >15 000 → NO. |
| HP HyperX Omen R7-260/16/512/RTX5060 15,3", Outlet | Elgiganten Outlet 1142538 | 17 992 | Över budget. |
| ASUS VS14 D3407GA-SF034W R AI 7 445/32/1TB | Webhallen 394557 | 14 990 | Webblager "Ej i lager" (1 st i butik Ringen); samma modell finns redan hos NetOnNet 1062158 för 10 990 och POWER 4213612. Inget bättre erbjudande. Webhallen-spec: 1 plats, 0 tomma, max 32 GB. |
| ASUS VivoBook S14 S5406SAL-SF312W | Webhallen 402308 | 10 990 | 16 GB LPDDR5X "Memory on Package" (lött) → NO. Dessutom OutOfStock i JSON-LD. |
| ASUS Zenbook S 14 UX5406SA-PV243X U7/32/512 | NetOnNet 1068125 | 24 490 | Över budget, ej i lager. |
| Acer Predator Helios 300 PH315-55 i7-12700H/32/1TB fyndvara klass 1 | Webhallen 355596 | 26 590 | Över budget. |
| MSI Stealth 15M A11UEK fyndvara klass 1 | Webhallen 344390 | 18 990 | Över budget; 2×8 DDR4, 0 tomma. |
| Acer Aspire Go 15 AG15-42P-R1G2 (NX.J7WED.001), 8 GB | POWER 4208134 | 10 999 (Outlet från 8 799) | Bara 8 GB – utanför profilen (16 GB uppgraderbar). Med 2×16 DDR4-kit (4 990): 15 989 ny / 13 789 outlet. Outlet-exemplaret inte öppnat. Den kända 16 GB-varianten (Webhallen 399456, 7 990) är bättre. |
| Acer Aspire Go 15 AG15-72P-53JZ (NX.JRRED.003) C5-120U/16/512 | POWER 4161440 | 11 999 | "16 GB DDR4 i en dubbelmodulkonfiguration" (2×8) → + 4 990 = 16 989 → NO. |
| Acer Aspire Lite AL15-45P-R0H6 R7-5825U/8/512 | POWER 4309127 | 8 299 | Bara 8 GB, laddare ingår inte – utanför profilen. |
| Acer Nitro V 15 ANV15-52-56HF C5-210H/16/512/5050 | POWER 4315516 | 17 999 | Över budget. |
| Övriga nya listträffar | | | Apple M5/M6, Snapdragon (Vivobook 16 F1607QA, ProBook 4 G1q, EliteBook Ultra G1q, IdeaPad Slim 3x, Zenbook 14 Snapdragon, OmniBook 5 Snap), Chromebooks, 16"-modeller (Galaxy Book6 16, Vivobook M1605/M1607, ExpertBook P3 16", V16, Aspire Go 16, OmniBook X-Flip NG 16), lött minne (Yoga Slim 7, Yoga 7 2-in-1, Swift Edge 14 AI, Galaxy Book4 Pro, Envy x360) eller gaming över budget (Legion 5a/5+, Legion 5 15IAX10, LOQ 15AHP11) → NO. |

## Källstatus 2026-12-01
| Källa | Resultat |
|---|---|
| Elgiganten | Kategori OK (PW). Rätt Outlet-URL: `/outlet/outlet-datorer-kontor/outlet-laptop` och `/outlet/outlet-gaming/outlet-gaming-laptop` (OK, 48 resp. 12 länkar). `/outlet/datorer-kontor/datorer/laptop` ger "Sidan hittades inte". JSON-LD har två offers: inkl. moms och exkl. moms (×0,8) – använd den högre. |
| POWER | Sökningar OK. `/datorer-och-surfplattor/datorer/barbar-dator/` ger 404; sökning "bärbar dator" fungerar som kategori (36 länkar). `/outlet/` visar blandade varor, inga laptops i första vyn. Kampanj "BLACK XMAS". |
| NetOnNet | laptop-12-14-tum, laptop-15-16-tum och sökning OK. Outlet-sidorna (`/art/outlet`, `/art/outlet/dator-surfplatta[/laptop]`) visar bara blandade outletprodukter – filtret laddas inte via URL; inga laptops hittade där. |
| Webhallen | Sökningar och produktsidor OK. |
| Lenovo PSREF | OK med PW. |

Råfiler: raw-newse-1 … raw-newse-7.json.
