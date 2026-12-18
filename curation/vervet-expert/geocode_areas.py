#!/usr/bin/env python3
"""Look up coordinates for the areas in sites/areas.tsv on Wikidata.

Usage: python3 -I geocode_areas.py [--refresh]

For each area with a query, searches Wikidata (wbsearchentities) and
takes the first of the top 7 hits that has a coordinate (P625) and lies
in the expected country (P17). Results are cached in
sites/wikidata_cache.json and written to sites/areas_geocoded.tsv
(qid, label, description, lat, lon). Every match must still be checked
by eye: build_localities.py reports how far each area's point is from
the sampling sites assigned to it.
"""
import csv, json, os, sys, time, urllib.error, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(HERE, "sites")
UA = "skill-curation-script/1.0 (literature curation)"
API = "https://www.wikidata.org/w/api.php"
COUNTRY_QID = {
    "Kenya": "Q114", "Tanzania": "Q924", "Uganda": "Q1036", "Ethiopia": "Q115",
    "Eritrea": "Q986", "Zambia": "Q953", "Mozambique": "Q1029",
    "Malawi": "Q1020", "South Africa": "Q258", "Lesotho": "Q1013",
    "Namibia": "Q1030", "Botswana": "Q963", "Zimbabwe": "Q954",
    "Angola": "Q916", "Senegal": "Q1041", "Guinea": "Q1006",
    "Guinea-Bissau": "Q1007", "Côte d'Ivoire": "Q1008", "Nigeria": "Q1033",
    "DR Congo": "Q974", "Saudi Arabia": "Q851", "Yemen": "Q805",
    "Somalia": "Q1045", "Egypt": "Q79", "United States": "Q30",
    "Niger": "Q1032", "Chad": "Q657", "Ghana": "Q117", "Burkina Faso": "Q965",
    "Cabo Verde": "Q1011", "The Gambia": "Q1005", "Saint Kitts and Nevis": "Q763",
    "Barbados": "Q244", "Germany": "Q183", "Liberia": "Q1014"}


def get(params):
    url = API + "?" + urllib.parse.urlencode(dict(params, format="json"))
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(5):
        try:
            return json.load(urllib.request.urlopen(req, timeout=60))
        except urllib.error.HTTPError as e:
            # 429 = rate limited: honour Retry-After, else back off
            wait = int(e.headers.get("Retry-After") or 0) or 15 * (attempt + 1)
            time.sleep(wait)
        except Exception:
            time.sleep(5 * (attempt + 1))
    raise RuntimeError("Wikidata request failed: " + url)


def lookup(query, country):
    hits = get(dict(action="wbsearchentities", search=query, language="en",
                    limit=7, type="item")).get("search", [])
    if not hits:
        return None
    ents = get(dict(action="wbgetentities", ids="|".join(h["id"] for h in hits),
                    props="claims|labels|descriptions",
                    languages="en"))["entities"]
    for h in hits:
        e = ents.get(h["id"], {})
        cl = e.get("claims", {})
        if "P625" not in cl:
            continue
        ctry = {c["mainsnak"].get("datavalue", {}).get("value", {}).get("id")
                for c in cl.get("P17", [])}
        if COUNTRY_QID[country] not in ctry:
            continue
        v = cl["P625"][0]["mainsnak"]["datavalue"]["value"]
        return dict(qid=h["id"], label=e.get("labels", {}).get("en", {}).get("value", ""),
                    description=e.get("descriptions", {}).get("en", {}).get("value", ""),
                    lat=round(v["latitude"], 5), lon=round(v["longitude"], 5))
    return None


def main(refresh):
    cpath = os.path.join(S, "wikidata_cache.json")
    cache = json.load(open(cpath)) if os.path.exists(cpath) and not refresh else {}
    areas = list(csv.DictReader(open(os.path.join(S, "areas.tsv")), delimiter="\t"))
    out = []
    for a in areas:
        key = f"{a['query']}|{a['country']}"
        if a["query"] and key not in cache:
            cache[key] = lookup(a["query"], a["country"])
            json.dump(cache, open(cpath, "w"), indent=1, ensure_ascii=False)
            time.sleep(2)
        r = cache.get(key) if a["query"] else None
        out.append(dict(id=a["id"], qid=(r or {}).get("qid", ""),
                        label=(r or {}).get("label", ""),
                        description=(r or {}).get("description", ""),
                        lat=(r or {}).get("lat", ""), lon=(r or {}).get("lon", "")))
        print(f"{a['id']:22s} {out[-1]['qid']:11s} {out[-1]['label'][:40]:40s} "
              f"{out[-1]['description'][:50]}")
    json.dump(cache, open(cpath, "w"), indent=1, ensure_ascii=False)
    with open(os.path.join(S, "areas_geocoded.tsv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, ["id", "qid", "label", "description", "lat", "lon"],
                           delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(out)


if __name__ == "__main__":
    main("--refresh" in sys.argv)
