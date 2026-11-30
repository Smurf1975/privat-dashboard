#!/usr/bin/env python3
"""Steg 2 automatiserat: jämför research/<DATUM>/raw-recheck.json mot price-history/offers-latest.json
och skriver research/<DATUM>/agent-recheck.json.

- Butiker med JSON-LD (Elgiganten, Webhallen, NetOnNet, POWER, Dell, Lenovo, asus.com): pris/lager från JSON-LD.
  Pris 0/saknas eller sida som hamnat på startsida/lista → UNKNOWN/GONE + markeras för manuell koll.
- Looptop: pris/lager per variant från /products/<handle>.js (butikens egen produktdata).
- Reuseit, Refurbed, HP: renderas inte pålitligt → listas som FC-behov (verification ERROR tills Claude
  kontrollerat med Firecrawl och uppdaterat filen).
- Blocket/Tradera hoppas över (uteslutna från 2026-11-28).
Användning: python3 autocompare.py <DATUM>   → skriver agent-recheck.json och skriver ut avvikelser."""
import datetime, json, re, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = sys.argv[1]
day = ROOT / "research" / D
lat = json.loads((ROOT / "price-history/offers-latest.json").read_text())
raw = {r["url"]: r for r in json.loads((day / "raw-recheck.json").read_text())}
now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
EXCL = re.compile(r"blocket|tradera", re.I)
FCDOM = re.compile(r"reuseit|refurbed|hp\.com", re.I)
AV = {"InStock": "IN_STOCK", "OutOfStock": "OUT_OF_STOCK", "SoldOut": "OUT_OF_STOCK", "BackOrder": "OUT_OF_STOCK",
      "InStoreOnly": "LIMITED", "LimitedAvailability": "LIMITED", "PreOrder": "OUT_OF_STOCK"}


def av(x):
    s = str(x or "")
    for k, v in AV.items():
        if s.endswith(k):
            return v
    return None


def looptop(url):
    m = re.search(r"/products/([^?]+)\?variant=(\d+)", url)
    if not m:
        return None
    try:
        d = json.load(urllib.request.urlopen(f"https://www.looptop.se/products/{m.group(1)}.js", timeout=30))
    except Exception:
        return None
    v = [x for x in d["variants"] if str(x["id"]) == m.group(2)]
    return (v[0]["price"] / 100, v[0]["available"]) if v else ("GONE", False)


out, notes, fc = [], [], []
for oid, o in lat.items():
    if o.get("qualifies") not in ("YES", "SECONDARY") or o.get("stock") == "GONE" or EXCL.search(oid + o.get("url", "")):
        continue
    n = {k: v for k, v in o.items() if k != "date"}
    n["checked_at"] = now
    url = o.get("url", "")
    if "looptop.se" in url:
        r = looptop(url)
        if r is None:
            n["verification"] = "ERROR"; notes.append(f"FEL Looptop-data: {oid}")
        elif r[0] == "GONE":
            n["stock"] = "GONE"; notes.append(f"BORTA variant: {oid}")
        else:
            n["price_sek"], n["stock"], n["buyable"] = r[0], ("IN_STOCK" if r[1] else "OUT_OF_STOCK"), r[1]
            n["source"] = "shopify.js"
    elif FCDOM.search(url):
        n["verification"] = "ERROR"; fc.append(f"{oid} {url}")
    else:
        r = raw.get(url)
        if not r or r.get("status") != "OK":
            n["verification"] = "ERROR"; notes.append(f"EJ ÖPPNAD/BLOCKERAD: {oid}")
        else:
            offs = [x for p in r.get("jsonld", []) for x in p.get("offers", [])]
            final = r.get("finalUrl", "")
            if final and re.sub(r"[?#].*", "", final).rstrip("/").count("/") <= 3 and final != url:
                n["stock"] = "GONE"; notes.append(f"OMDIRIGERAD till start/lista → GONE?: {oid} → {final}")
            elif offs:
                p = offs[0].get("price")
                try:
                    p = float(p)
                except Exception:
                    p = None
                if p and p > 0:
                    n["price_sek"] = p
                    a = av(offs[0].get("availability"))
                    if a:
                        n["stock"] = a
                else:
                    notes.append(f"INGET PRIS i JSON-LD (lager oförändrat): {oid}")
                if ":outlet" in oid:  # outlet-exemplar = butiksoffer (InStoreOnly) i JSON-LD
                    so = [x for x in offs if av(x.get("availability")) == "LIMITED"]
                    if so:
                        n["stock"], n["price_sek"] = "LIMITED", float(so[0].get("price") or o.get("price_sek"))
                    else:
                        n["stock"] = "OUT_OF_STOCK"; n["price_sek"] = o.get("price_sek")
                n["source"] = "PW/JSON-LD"
            elif r.get("oosText"):
                n["stock"], n["buyable"], n["source"] = "OUT_OF_STOCK", False, "PW"
                notes.append(f"SLUT enligt sidtext ({r['oosText'][0]}): {oid}")
            else:
                n["source"] = "PW"; notes.append(f"ingen JSON-LD – pris oförändrat antaget, kontrollera: {oid}")
    if o.get("price_sek") != n.get("price_sek") or o.get("stock") != n.get("stock"):
        notes.append(f"ÄNDRING {oid}: {o.get('price_sek')} {o.get('stock')} → {n.get('price_sek')} {n.get('stock')}")
    out.append(n)
(day / "agent-recheck.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(f"{len(out)} erbjudanden → {day/'agent-recheck.json'}")
print("\n".join(notes))
print("\nFIRECRAWL BEHÖVS (uppdatera agent-recheck.json efteråt):\n" + "\n".join(fc))
