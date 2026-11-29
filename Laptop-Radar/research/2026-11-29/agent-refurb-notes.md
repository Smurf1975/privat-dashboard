# Refurb-segment – daglig upptäckt 2026-11-29

Underlag: raw-refurb-1…3.json (Playwright, verify.js), Shopify-flöden (Looptop products.json s.1–2 + /products/dell-latitude-7410.js; Nuvoo products.json s.1–6, 1 073 produkter), Firecrawl (Reuseit kategorisida, maxAge 0).
Kända erbjudanden i price-history/offers-latest.json har inte verifierats om. Blocket/Tradera har inte besökts. Inga köpknappar klickades.

**Resultat: 0 nya erbjudanden** → `agent-refurb.json` = `[]`.

## Källstatus
| Källa | Status | Kommentar |
|---|---|---|
| Looptop | OK | 88 produkter. Ingen 32 GB-variant skapad efter 2026-11-26 (variant `created_at`). Alla tillgängliga 32 GB-varianter ≤15 000 kr är antingen kända, 16" (T16 G1/G2, P16s G2, EliteBook 6 G1i 16, Summit A16), tysk/US-layout (T14 G3/G4 DEU, T14s G3 DEU, X13 G3/G4 US, T15 US, P15v G1 US), eller äldre generation (Latitude 7410 i7-10610U, ZBook 15 G6 Xeon E-2286M). |
| Inrego | OK | 32 GB-filter: 6 produkter (Vector 17, MBP 14, EliteBook 860 G9 16", Elite x360 830 G11, Precision 3490 14 999, ProArt PX13). Inga nya. P14s G4 (12 499) och Precision 3490 9 999 syns fortsatt inte i listan. |
| Reuseit | OK via FC | Kategorisida: alla 32 GB-poster ≤15 000 redan kända (840 G9 32/1TB 6 999 och 7 999, Latitude 7430 32/256, P15v G3, Precision 7560-varianter 7 999–9 499 i 11:e gen). Dell Pro 14 Premium 32/512 = 16 999 (>budget). |
| Refurbed.se | OK | Sök: 32gb, thinkpad t14, elitebook 845, latitude 5430, thinkpad x1 carbon, elitebook 840 g9. Produktsidor öppnade: 845 G9 R7 6850U, T14 G3 i7-1265U, T14 G4 i7-1365U, Latitude 7430 i7-1265U. Inget nytt som slår kända. |
| Nuvoo | OK | Inga 32 GB-varianter skapade ≥2026-11-27. |
| POWER RePOWER | OK | Kategori-URL `/datorer/repower-barbar-pc/` ger 404; sök "repower laptop" ger 1 träff: ThinkPad T480s i5-8350U 8 GB (irrelevant). |
| Begagnad.se | FEL 520 (Cloudflare origin) | Två försök (06:46 UTC + retry), båda 520. |
| Back Market | BLOCKED | Ett försök, Cloudflare-verifiering. Inte kringgått. |

## Granskade men ej medtagna (32 GB)
| Modell | Konfig | KB | Pris | Butik | Skäl |
|---|---|---|---|---|---|
| Dell Latitude 7410 | i7-10610U / 32 / 512 | SWE/NORD | 4 595–4 995 | Looptop | 10:e gen; varianter skapade 2026-06 – 2026-11-17 (inte nya sedan i går) |
| Dell Latitude 7430 touch | i5-1245U / 32 / 256 | SWE | 5 995 | Looptop | Samma pris/konfig som känd NORD-variant; varianten fanns redan 2026-11-26 |
| Lenovo T14 G4 i7-1365U | 32 / 512 | DEU | 9 995 | Looptop (ny 2026-11-26) / Refurbed (Recosi) 9 995 | Tysk layout; nordisk T14 G4 AMD 32/512 känd 10 195 |
| Lenovo T14 G3 i7-1265U | 32 / 256 | DE | 8 795 | Refurbed (Recosi, SI) | Tysk layout, 256 GB |
| Dell Latitude 7430 i7-1265U | 32 / 256 | SE | 7 785 | Refurbed (belco24, DE) | Dyrare än känd Looptop 32/256 nordisk 5 995 |
| HP ZBook 15 G6 | Xeon E-2286M / 32 / 1 TB / T2000 | SWE | 7 995 | Looptop | 9:e gen, tung arbetsstation |

## 16 GB uppgraderbar – kalkyl (ingen medtagen)
RAM-priser (NetOnNet 2026-11-28, från uppdraget): DDR5 SO-DIMM 1×16 = 3 749 kr; DDR4 1×16 = 1 990, 2×16 = 4 990. Referens att slå: EliteBook 840 G9 32/1TB 6 999 (Reuseit).
Brytpunkt: en 16 GB DDR5-dator måste kosta < 3 250 kr (bästa fall 1×16 + ledig plats) för att slå referensen; DDR4 < 5 009 kr (1×16 + ledig plats) – och då med motsvarande SSD.

| Kandidat | Pris | Bästa fall (1×16 + ledig plats) | Sämsta fall (2×8) | Bedömning |
|---|---|---|---|---|
| Refurbed HP EliteBook 845 G9 R7 PRO 6850U 16 DDR5/256, Svensk QWERTY (TERA.cz, CZ) | 6 699 | 6 699 + 3 749 = 10 448 | 6 699 + 7 999 = 14 698 | Sämre än 6 999-referensen även i bästa fall, och 256 GB. Datablad ej kontrollerat eftersom beslutet inte påverkas. |
| Reuseit HP EliteBook 840 G9 i5-1235U 16/512 | 6 499 | 6 499 + 3 749 = 10 248 | – | Sämre |
| Reuseit Dell Latitude 7430 i5-1245U 16/256 (DDR4) | 4 499 | 4 499 + 1 990 = 6 489 | 4 499 + 4 990 = 9 489 | Bara 510 kr billigare i bästa fall men 256 GB mot 1 TB och modulkonfig okänd → ingen affär |
| Looptop Dell Latitude 7430 i7-1265U NORD 16/512 (DDR4) | 6 595 | 6 595 + 1 990 = 8 585 | 6 595 + 4 990 = 11 585 | Sämre |
| Reuseit/Refurbed ThinkPad X1 Carbon G10 16 GB | 5 799–8 649 | – | – | Lött minne → NO |

Slutsats: inga nya erbjudanden i refurb-segmentet i dag som klarar kraven eller slår kända 32 GB-erbjudanden (EliteBook 840 G9 32/1TB 6 999; EliteBook 640 G9 32/512 SWE 6 595).
