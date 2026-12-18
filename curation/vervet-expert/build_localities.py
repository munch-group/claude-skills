#!/usr/bin/env python3
"""Build the vervet-expert locality gazetteer from curated inputs.

Usage: python3 -I build_localities.py

Inputs (curation/vervet-expert/sites/):
  raw_mentions.tsv     site mentions with coordinates, from build_sites.py
  named_mentions.tsv   hand-written links for papers that name places
                       without coordinates (paper, name, target, note)
  areas.tsv            hand-written areas (parks, field sites, colonies)
                       with a regex that claims sampling sites by name
  areas_geocoded.tsv   Wikidata coordinates for areas (geocode_areas.py)
  corrections.tsv      known errors in published coordinates (column code
                       holds name@lat for one row, else the site code, or
                       the site name if it has none):
                       exclude_coords (not used for clustering or distance)
                       or unparent (site does not belong to the area its
                       name suggests)
  area_coords_manual.tsv  hand-checked coordinates that override Wikidata

Outputs (skills/vervet-expert/references/):
  localities.tsv          one row per area or site (canonical record)
  locality-mentions.tsv   one row per paper x place, linked to a locality
and curation/vervet-expert/sites/qc_report.md (problems to review).

Method
  1. Mentions with point or minute precision are clustered per country:
     two mentions join the same site when they lie within LINK_KM.
     Codes are not used for merging, because the same code labels
     different places in different papers (e.g. Kib1/Kb1).
  2. A site's coordinate is the most frequent coordinate among its
     mentions (ties: first listed); its name is the most frequent name.
  3. A site belongs to an area when one of its names matches the area's
     regex (same country).
  4. An area's coordinate comes from area_coords_manual.tsv, else from
     Wikidata unless that point is more than AREA_REJECT_KM from every
     one of its sites, else from the centroid of its sites.
  5. Degree- or text-precision mentions and named mentions link to the
     area whose regex matches them (or to an explicit target).
"""
import csv, difflib, math, os, re, unicodedata
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(HERE, "sites")
REF = os.path.join(HERE, "..", "..", "skills", "vervet-expert", "references")
LINK_KM = 1.0
AREA_FLAG_KM = 40.0     # Wikidata point this far from every site: flag
AREA_REJECT_KM = 80.0   # ... this far: use the centroid of the sites
ISO2 = {"Kenya": "KE", "Tanzania": "TZ", "Uganda": "UG", "Ethiopia": "ET",
        "Eritrea": "ER", "Zambia": "ZM", "Mozambique": "MZ", "Malawi": "MW",
        "South Africa": "ZA", "Lesotho": "LS", "Namibia": "NA",
        "Botswana": "BW", "Zimbabwe": "ZW", "Angola": "AO", "Senegal": "SN",
        "Guinea": "GN", "Guinea-Bissau": "GW", "Côte d'Ivoire": "CI",
        "Nigeria": "NG", "DR Congo": "CD", "Saudi Arabia": "SA",
        "Yemen": "YE", "Somalia": "SO", "Egypt": "EG", "United States": "US",
        "Mali": "ML", "Mauritania": "MR", "Sierra Leone": "SL",
        "Cameroon": "CM", "Niger": "NE", "Chad": "TD", "Togo": "TG",
        "Ghana": "GH", "Burkina Faso": "BF", "Cabo Verde": "CV",
        "The Gambia": "GM", "Saint Kitts and Nevis": "KN", "Liberia": "LR",
        "Central African Republic": "CF", "Barbados": "BB", "Germany": "DE",
        "Sudan": "SD"}


def km(a, b):
    (la1, lo1), (la2, lo2) = a, b
    p1, p2 = math.radians(la1), math.radians(la2)
    dp, dl = p2 - p1, math.radians(lo2 - lo1)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371.0088 * math.asin(math.sqrt(h))


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"\b(national park|nat\.? park|np|nature reserve|nr|game reserve|gr)\b",
               "", s.lower())
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:40] or "site"


def norm(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def read(path):
    return list(csv.DictReader(open(path, encoding="utf-8"), delimiter="\t"))


def main():
    raw = read(os.path.join(S, "raw_mentions.tsv"))
    areas = read(os.path.join(S, "areas.tsv"))
    geo = {r["id"]: r for r in read(os.path.join(S, "areas_geocoded.tsv"))}
    named = read(os.path.join(S, "named_mentions.tsv"))
    manual = {r["id"]: r for r in read(os.path.join(S, "area_coords_manual.tsv"))}
    area_by_id = {a["id"]: a for a in areas}
    qc = defaultdict(list)
    corr = {(c["paper"], c["code"]): c for c in read(os.path.join(S, "corrections.tsv"))}

    def ckey(r):  # corrections name a row by "name@lat", or a site by its code, else its name
        exact = (r["paper"], f"{r['name']}@{r['lat']}")
        return exact if exact in corr else (r["paper"], r["code"] or r["name"])
    for r in raw:
        c = corr.get(ckey(r))
        if c and c["action"] == "exclude_coords":
            r["precision"] = "error"
            r["note"] = "; ".join(filter(None, [r["note"], "coordinates not used: " + c["note"]]))
        elif c:
            r["note"] = "; ".join(filter(None, [r["note"], c["note"]]))
    used_corr = set()

    def match_area(name, country):
        hits = [a["id"] for a in areas if a["country"] == country and a["match"]
                and re.search(a["match"], norm(name))]
        return hits

    # 1. cluster point/minute mentions per country -------------------------
    pts = [i for i, r in enumerate(raw) if r["precision"] in ("point", "minute")]
    parent = list(range(len(raw)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for x in range(len(pts)):
        for y in range(x + 1, len(pts)):
            a, b = raw[pts[x]], raw[pts[y]]
            if a["country"] != b["country"]:
                continue
            if km((float(a["lat"]), float(a["lon"])),
                  (float(b["lat"]), float(b["lon"]))) <= LINK_KM:
                parent[find(pts[x])] = find(pts[y])
    clusters = defaultdict(list)
    for i in pts:
        clusters[find(i)].append(i)

    # 2-3. site records ---------------------------------------------------
    sites, mention_site = [], {}
    used_ids = set(area_by_id)
    for members in sorted(clusters.values(), key=lambda m: m[0]):
        rows = [raw[i] for i in members]
        names = Counter(r["name"] for r in rows if r["name"] not in ("?", ""))
        name = names.most_common(1)[0][0] if names else rows[0]["code"]
        coords = Counter((float(r["lat"]), float(r["lon"])) for r in rows)
        top = coords.most_common()
        lat, lon = top[0][0]
        best = max(top, key=lambda c: c[1])[1]
        firsts = [c for c, n in top if n == best]
        for r in rows:  # tie -> first listed mention
            c = (float(r["lat"]), float(r["lon"]))
            if c in firsts:
                lat, lon = c
                break
        country = rows[0]["country"]
        cand = set()
        for r in rows:
            cand.update(match_area(r["name"], country))
        cand = sorted(cand, key=lambda a: [x["id"] for x in areas].index(a))
        if len(cand) > 1:
            qc["Site names match more than one area (first used)"].append(
                f"{name} ({country}): {', '.join(cand)}")
        par = cand[0] if cand else ""
        unpar = [corr[ckey(r)] for r in rows
                 if corr.get(ckey(r), {}).get("action") == "unparent"]
        site_note = ""
        if unpar:
            par, site_note = "", unpar[0]["note"]
            used_corr.update((c["paper"], c["code"]) for c in unpar)
        base = (par if par else ISO2[country]) + "." + slug(name)
        sid, k = base, 2
        while sid in used_ids:
            sid, k = f"{base}-{k}", k + 1
        used_ids.add(sid)
        prec = "point" if all(r["precision"] == "point" for r in rows) else "minute"
        aliases = sorted({r["name"] for r in rows if r["name"] not in ("?", "", name)}
                         | {r["code"] for r in rows if r["code"] and
                            not r["code"].isdigit() and " " not in r["code"]})
        taxa = sorted({t for r in rows for t in r["taxon"].split("; ")
                       if t.startswith(("P.", "Rungwecebus"))})
        papers = sorted({r["paper"] for r in rows})
        src = Counter(f"{r['paper']} {r['source']}" for r in rows
                      if (float(r["lat"]), float(r["lon"])) == (lat, lon))
        sites.append(dict(id=sid, kind="site", name=name, parent=par,
                          country=country, lat=round(lat, 5), lon=round(lon, 5),
                          precision=prec, coord_source=src.most_common(1)[0][0],
                          aliases="; ".join(aliases), taxa="; ".join(taxa),
                          papers="; ".join(papers), note=site_note))
        spread = max(km((lat, lon), (float(r["lat"]), float(r["lon"]))) for r in rows)
        for i in members:
            mention_site[i] = sid
        if len(coords) > 1 and spread > 0.2:
            qc["Same site, slightly different coordinates (merged, within 1 km chain)"].append(
                f"{sid}: {len(coords)} variants, max {spread:.2f} km from canonical")

    site_by_id = {s["id"]: s for s in sites}
    children = defaultdict(list)
    for s in sites:
        if s["parent"]:
            children[s["parent"]].append(s)

    # 4. area records -----------------------------------------------------
    recs = []
    for a in areas:
        g = geo.get(a["id"], {})
        kids = children.get(a["id"], [])
        lat = lon = ""
        src, prec, note = "", "", a["note"]
        if a["id"] in manual:
            mr = manual[a["id"]]
            lat, lon = float(mr["lat"]), float(mr["lon"])
            src, prec = mr["source"], mr["precision"]
        elif g.get("lat"):
            lat, lon = float(g["lat"]), float(g["lon"])
            src, prec = f"Wikidata {g['qid']} ({g['label']})", "area"
            if kids:
                dmin = min(km((lat, lon), (k["lat"], k["lon"])) for k in kids)
                dmax = max(km((lat, lon), (k["lat"], k["lon"])) for k in kids)
                if dmin > AREA_REJECT_KM:
                    qc["Wikidata point rejected (far from every sampled site; centroid used)"].append(
                        f"{a['id']}: {g['qid']} {g['label']} is {dmin:.0f} km from nearest site")
                    lat = lon = ""
                elif dmin > AREA_FLAG_KM:
                    qc["Wikidata point kept but >40 km from every sampled site (check)"].append(
                        f"{a['id']}: {g['qid']} {g['label']} is {dmin:.0f} km from nearest site")
                elif dmax > 2 * AREA_FLAG_KM:
                    qc["Area spans a wide region (sites far from area point)"].append(
                        f"{a['id']}: farthest site {dmax:.0f} km from {g['qid']}")
        if lat == "" and kids:
            lat = sum(k["lat"] for k in kids) / len(kids)
            lon = sum(k["lon"] for k in kids) / len(kids)
            src, prec = f"centroid of {len(kids)} sampled site(s)", "centroid"
        if lat == "":
            qc["Area without coordinates"].append(f"{a['id']} ({a['name']})")
        recs.append(dict(id=a["id"], kind=a["kind"], name=a["name"], parent="",
                         country=a["country"],
                         lat="" if lat == "" else round(lat, 5),
                         lon="" if lon == "" else round(lon, 5),
                         precision=prec, coord_source=src, aliases=a["aliases"],
                         taxa="", papers="", note=note))
    area_rec = {r["id"]: r for r in recs}

    # 5. mentions ---------------------------------------------------------
    mentions = []
    for i, r in enumerate(raw):
        if i in mention_site:
            loc = mention_site[i]
            s = site_by_id[loc]
            d = km((s["lat"], s["lon"]), (float(r["lat"]), float(r["lon"])))
        else:
            hits = match_area(r["name"], r["country"])
            loc = hits[0] if hits else ""
            d = ""
            if loc and r["lat"] and area_rec[loc]["lat"] != "":
                d = km((area_rec[loc]["lat"], area_rec[loc]["lon"]),
                       (float(r["lat"]), float(r["lon"])))
            if r["precision"] == "error":
                d = ""
            if not loc and r["lat"] and r["precision"] != "error":
                # low-precision mention outside any area: own site record
                sid = ISO2[r["country"]] + "." + slug(r["name"])
                if sid not in site_by_id:
                    s = dict(id=sid, kind="site", name=r["name"], parent="",
                             country=r["country"], lat=round(float(r["lat"]), 5),
                             lon=round(float(r["lon"]), 5), precision=r["precision"],
                             coord_source=f"{r['paper']} {r['source']}",
                             aliases="", taxa=r["taxon"], papers=r["paper"], note="")
                    sites.append(s)
                    site_by_id[sid] = s
                loc, d = sid, 0.0
            if not loc:
                qc["Mention not linked to any locality"].append(
                    f"{r['paper']}: {r['code']} {r['name']} ({r['country']})")
        mentions.append(dict(paper=r["paper"], code=r["code"], name=r["name"],
                             country=r["country"], lat=r["lat"], lon=r["lon"],
                             precision=r["precision"], source=r["source"],
                             taxon=r["taxon"], n=r["n"], locality=loc,
                             km_from_locality="" if d == "" else f"{d:.1f}",
                             note=r["note"]))
        if d != "" and d > 25 and r["precision"] in ("degree", "approx", "minute"):
            qc["Low-precision coordinate far from its locality"].append(
                f"{r['paper']}: {r['name']} {r['lat']},{r['lon']} is {d:.0f} km from {loc}")

    all_ids = set(site_by_id) | set(area_rec)
    for m in named:
        tgt = m["target"]
        if tgt.startswith("="):  # resolve via another paper's site name
            want = norm(tgt[1:])
            hit = [s["id"] for s in sites if norm(s["name"]) == want
                   or want in [norm(x) for x in s["aliases"].split("; ")]]
            tgt = hit[0] if len(hit) == 1 else ""
            if len(hit) != 1:
                qc["Named mention: site name not resolved uniquely"].append(
                    f"{m['paper']}: {m['target']} -> {hit}")
        if tgt not in all_ids:
            qc["Named mention: unknown target"].append(f"{m['paper']}: {m['name']} -> {m['target']}")
            continue
        mentions.append(dict(paper=m["paper"], code="", name=m["name"], country="",
                             lat="", lon="", precision="none", source="text",
                             taxon="", n="", locality=tgt, km_from_locality="",
                             note=m["note"]))

    # papers and taxa per area (own + children) ----------------------------
    by_loc = defaultdict(set)
    for m in mentions:
        if m["locality"]:
            by_loc[m["locality"]].add(m["paper"])
    for s in sites:
        s["papers"] = "; ".join(sorted(by_loc[s["id"]]))
    for r in recs:
        ps = set(by_loc[r["id"]])
        tx = set()
        for k in children.get(r["id"], []):
            ps |= by_loc[k["id"]]
            tx |= set(filter(None, k["taxa"].split("; ")))
        r["papers"] = "; ".join(sorted(ps))
        r["taxa"] = "; ".join(sorted(tx))

    # QC: same code, different places; same name, far apart; shared coords
    code_locs = defaultdict(set)
    for m in mentions:
        if m["code"] and not m["code"].isdigit() and m["locality"]:
            code_locs[m["code"]].add(m["locality"])
    for code, locs in sorted(code_locs.items()):
        locs = [l for l in locs if l in site_by_id]
        if len(locs) > 1:
            far = max(km((site_by_id[a]["lat"], site_by_id[a]["lon"]),
                         (site_by_id[b]["lat"], site_by_id[b]["lon"]))
                      for a in locs for b in locs)
            if far > LINK_KM:
                qc["Same code used for different sites"].append(
                    f"{code}: {', '.join(sorted(locs))} (up to {far:.0f} km apart)")
    by_name = defaultdict(set)
    for s in sites:
        by_name[norm(re.sub(r"\s*\d+$", "", s["name"]))].add(s["id"])
    for n, ids in sorted(by_name.items()):
        ids = sorted(ids)
        far = max((km((site_by_id[a]["lat"], site_by_id[a]["lon"]),
                      (site_by_id[b]["lat"], site_by_id[b]["lon"]))
                   for a in ids for b in ids), default=0)
        if far > 50:
            qc["Same name, places far apart"].append(f"{n}: {', '.join(ids)} ({far:.0f} km)")
    coord_names = defaultdict(set)
    for r in raw:
        if r["precision"] == "point":
            coord_names[(r["lat"], r["lon"])].add((r["name"], r["country"], r["paper"]))
    def similar(a, b):
        a, b = norm(a), norm(b)
        return (difflib.SequenceMatcher(None, a, b).ratio() >= 0.6
                or a in b or b in a
                or set(re.findall(r"[a-z]{4,}", a)) & set(re.findall(r"[a-z]{4,}", b)))
    for c, ns in coord_names.items():
        names = sorted({n for n, _, _ in ns})
        countries = {ct for _, ct, _ in ns}
        odd = len(countries) > 1 or any(not similar(a, b) for a in names for b in names)
        if len(names) > 1 and odd:
            key = ("Identical coordinates for places in different countries"
                   if len(countries) > 1 else
                   "Identical coordinates for differently named places")
            qc[key].append(f"{c[0]},{c[1]}: " + "; ".join(
                f"{n} ({ct}, {p})" for n, ct, p in sorted(ns)))
    for k, c in corr.items():
        if c["action"] == "unparent" and k not in used_corr:
            qc["Correction not applied (no matching site)"].append(f"{k}")

    # write ---------------------------------------------------------------
    cols = ["id", "kind", "name", "parent", "country", "lat", "lon", "precision",
            "coord_source", "aliases", "taxa", "papers", "note"]
    allrecs = recs + sorted(sites, key=lambda s: s["id"])
    os.makedirs(REF, exist_ok=True)
    with open(os.path.join(REF, "localities.tsv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, cols, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(allrecs)
    mcols = ["paper", "code", "name", "country", "lat", "lon", "precision", "source",
             "taxon", "n", "locality", "km_from_locality", "note"]
    with open(os.path.join(REF, "locality-mentions.tsv"), "w", newline="",
              encoding="utf-8") as fh:
        w = csv.DictWriter(fh, mcols, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(sorted(mentions, key=lambda m: (m["paper"], m["locality"], m["name"])))
    with open(os.path.join(S, "qc_report.md"), "w", encoding="utf-8") as fh:
        fh.write("# Locality QC report (generated by build_localities.py)\n")
        for k, v in qc.items():
            fh.write(f"\n## {k} ({len(v)})\n\n" + "\n".join(f"- {x}" for x in v) + "\n")
    print(f"areas {len(recs)}, sites {len(sites)}, mentions {len(mentions)}")
    for k, v in qc.items():
        print(f"  QC {k}: {len(v)}")


if __name__ == "__main__":
    main()
