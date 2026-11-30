#!/usr/bin/env python3
"""Tolkar ett sparat Alexandria-svar (prisjakt-nu search_products/get_product) till läsbar lista.
Användning: python3 prisjakt_parse.py <svarsfil.json> [maxpris]
- search_products: listar produkter med 32 GB, ≤maxpris, ej 15,3"+/16"/ARM/Mac/Chromebook; markerar kända (price-history/candidates.json).
- get_product: listar butikserbjudanden (pris, ord.pris, lager, kampanjslut, skick) + tangentbord/minne från specen."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
d = json.load(open(sys.argv[1]))
maxp = float(sys.argv[2]) if len(sys.argv) > 2 else 15000
known = json.dumps(json.load(open(ROOT / "price-history/candidates.json"))).lower()
SKIP = re.compile(r'1[5-8](,|\.)\d"|1[5-8]"|Snapdragon|MacBook|Chromebook|X Elite|X Plus|X1E|X1P', re.I)
for res in d["data"]["alexandria"]:
    cap = res.get("capability", "")
    p = res.get("data") or {}
    if "search_products" in cap:
        print(f"\n## SÖK: {p.get('query')}")
        for it in p.get("items", []):
            if it.get("kind") != "product":
                continue
            n = it["name"]; pr = (it.get("price") or {}).get("lowest")
            if not pr or pr > maxp or not re.search(r"32 ?GB", n) or SKIP.search(n):
                continue
            flag = "känd" if str(it["product_id"]) in known or n.lower()[:30] in known else "NY?"
            print(f"  {it['product_id']} | {pr:>7} kr | {(it.get('price') or {}).get('offer_count')} butiker | {flag} | {n[:100]}")
    elif "get_product" in cap:
        props = {x["name"]: x["value"] for g in p.get("properties", []) for x in g["properties"] if x.get("value")}
        print(f"\n## PRODUKT {p.get('product_id')}: {p.get('name')}")
        print(f"   tangentbord: {props.get('Tangentbordsspråk')} | minne: {props.get('Minnesplats')} max {props.get('Max minne')} | OS: {props.get('Operativsystem')} | {p.get('url')}")
        for o in p.get("offers", []):
            print(f"   {o['store']['name']:<18} {o['price']:>8} kr (ord {o.get('original_price')}) | {o.get('stock_status')} {o.get('availability_condition') or ''} | {o.get('condition')} | slut {o.get('price_end_date')} | frakt {(o.get('shipping_cheapest') or {}).get('cost')}")
