#!/usr/bin/env python3
"""Look up vervet (Chlorocebus) study localities and compute distances between them.

Reads references/localities.tsv and references/locality-mentions.tsv
(next to this script's parent folder). Standard library only.

Commands
  find TEXT              localities whose id, name, alias or paper code
                         contains TEXT (accents and case ignored)
  show PLACE             one locality: record, sub-sites, and every paper
                         mention with the name/code the paper used
  paper SLUG             every locality a paper mentions, with its codes
  dist PLACE PLACE ...   great-circle distances (km) between places;
                         with 3+ places prints a matrix
  near PLACE [--km R] [--n N] [--areas] [--captive]
                         nearest other localities (default: 10 nearest
                         sites and areas, wild only)
  within LAT LON KM [--captive]
                         localities within KM of a point

PLACE is a locality id (e.g. KN-st-kitts, ZA-samara) or any text
that identifies exactly one locality (e.g. "Samara", "St Kitts", "Bale").
Distances are great-circle (haversine, mean Earth radius 6371 km) and
inherit the precision of the coordinates: see the precision column.
"""
import csv, math, os, sys, unicodedata

REF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references")
PREC_NOTE = {"point": "sampling point from a paper",
             "minute": "degree-minute coordinates (~2 km)",
             "degree": "whole degrees (~100 km)",
             "approx": "rounded value from running text",
             "area": "gazetteer point for the whole area",
             "centroid": "centroid of the area's sampled sites",
             "none": "no coordinates"}


def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode()
    return " ".join(s.lower().replace("’", "'").split())


def load():
    with open(os.path.join(REF, "localities.tsv"), encoding="utf-8") as fh:
        locs = list(csv.DictReader(fh, delimiter="\t"))
    with open(os.path.join(REF, "locality-mentions.tsv"), encoding="utf-8") as fh:
        ments = list(csv.DictReader(fh, delimiter="\t"))
    for l in locs:
        l["_lat"] = float(l["lat"]) if l["lat"] else None
        l["_lon"] = float(l["lon"]) if l["lon"] else None
    return locs, ments


def km(a, b):
    p1, p2 = math.radians(a["_lat"]), math.radians(b["_lat"])
    dp, dl = p2 - p1, math.radians(b["_lon"] - a["_lon"])
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371.0088 * math.asin(math.sqrt(h))


def search(text, locs, ments):
    q = norm(text)
    by_id = {l["id"]: l for l in locs}
    exact, part = [], []
    for l in locs:
        keys = [l["id"], l["name"]] + [a for a in l["aliases"].split("; ") if a]
        ks = [norm(k) for k in keys]
        if q in ks:
            exact.append(l)
        elif any(q in k for k in ks):
            part.append(l)
    for m in ments:  # names/codes as written in papers
        ks = [norm(m["name"]), norm(m["code"])]
        if m["locality"] in by_id:
            if q in ks:
                exact.append(by_id[m["locality"]])
            elif any(q and q in k for k in ks):
                part.append(by_id[m["locality"]])
    uniq = lambda xs: list({x["id"]: x for x in xs}.values())
    return uniq(exact), uniq(part)


def resolve(text, locs, ments):
    for l in locs:
        if l["id"] == text:
            return l
    exact, part = search(text, locs, ments)
    hits = exact or part
    if len(hits) == 1:
        return hits[0]
    if not hits:
        sys.exit(f"No locality matches '{text}'. Try: geo.py find {text}")
    # several hits: an area and only its own sites -> the area
    areas = [h for h in hits if not h["parent"]]
    if len(areas) == 1 and all(h["parent"] in ("", areas[0]["id"]) for h in hits):
        return areas[0]
    lines = "\n".join(f"  {h['id']:34s} {h['name']} ({h['country']})" for h in hits[:25])
    sys.exit(f"'{text}' matches {len(hits)} localities; use an id:\n{lines}")


def fmt(l):
    c = f"{l['_lat']:.4f}, {l['_lon']:.4f}" if l["_lat"] is not None else "no coordinates"
    par = f" in {l['parent']}" if l["parent"] else ""
    return f"{l['id']:34s} {l['kind']:7s} {l['name']} ({l['country']}){par} [{c}; {l['precision']}]"


def need_coords(p):
    if p["_lat"] is None:
        sys.exit(f"{p['id']} has no coordinates." + (f" Note: {p['note']}" if p["note"] else ""))


def cmd_find(args, locs, ments):
    exact, part = search(" ".join(args), locs, ments)
    hits = exact + [p for p in part if p not in exact]
    if not hits:
        print("no match")
    for h in hits:
        print(fmt(h))


def cmd_show(args, locs, ments):
    l = resolve(" ".join(args), locs, ments)
    print(fmt(l))
    for k in ("aliases", "taxa", "coord_source", "note"):
        if l[k]:
            print(f"  {k}: {l[k]}")
    print(f"  precision: {l['precision']} ({PREC_NOTE.get(l['precision'], '')})")
    kids = [k for k in locs if k["parent"] == l["id"]]
    if kids:
        print(f"  sites ({len(kids)}):")
        for k in kids:
            d = f"{km(l, k):6.1f} km from area point" if l["_lat"] is not None else ""
            print(f"    {k['id']:34s} {k['name']}  {d}")
    ids = {l["id"]} | {k["id"] for k in kids}
    ms = [m for m in ments if m["locality"] in ids]
    if ms:
        print("  mentions (paper: code / name as written -> locality):")
        for m in ms:
            code = f"{m['code']} / " if m["code"] else ""
            n = f", n={m['n']}" if m["n"] else ""
            print(f"    {m['paper']}: {code}{m['name']} -> {m['locality']}{n}"
                  + (f"  [{m['note']}]" if m["note"] else ""))


def cmd_paper(args, locs, ments):
    by_id = {l["id"]: l for l in locs}
    ms = [m for m in ments if m["paper"] == args[0]]
    if not ms:
        sys.exit(f"no mentions for paper '{args[0]}'")
    for m in ms:
        l = by_id.get(m["locality"])
        code = f"{m['code']:6s} " if m["code"] else "       "
        print(f"{code}{m['name'][:40]:40s} -> {m['locality']}"
              + (f" (area {l['parent']})" if l and l["parent"] else ""))


def cmd_dist(args, locs, ments):
    ps = [resolve(a, locs, ments) for a in args]
    for p in ps:
        need_coords(p)
        if p["kind"] == "captive":
            print(f"note: {p['id']} is a captive colony, not a wild population")
    if len(ps) == 2:
        a, b = ps
        print(f"{a['id']} -> {b['id']}: {km(a, b):.1f} km "
              f"(precision: {a['precision']} / {b['precision']})")
        return
    w = max(len(p["id"]) for p in ps)
    print(" " * w + "  " + "  ".join(f"{i + 1:>7d}" for i in range(len(ps))))
    for i, a in enumerate(ps):
        print(f"{a['id']:{w}s}  " + "  ".join(f"{km(a, b):7.1f}" for b in ps)
              + f"   ({i + 1})")


def options(args):
    opt = {"km": None, "n": 10, "areas": False, "captive": False}
    rest, i = [], 0
    while i < len(args):
        if args[i] in ("--km", "--n"):
            opt[args[i][2:]] = float(args[i + 1])
            i += 2
        elif args[i] in ("--areas", "--captive"):
            opt[args[i][2:]] = True
            i += 1
        else:
            rest.append(args[i])
            i += 1
    return opt, rest


def cmd_near(args, locs, ments):
    opt, rest = options(args)
    p = resolve(" ".join(rest), locs, ments)
    need_coords(p)
    cands = [l for l in locs if l["_lat"] is not None and l["id"] != p["id"]
             and l["parent"] != p["id"] and p["parent"] != l["id"]
             and (opt["captive"] or l["kind"] != "captive")
             and (l["kind"] != "site" if opt["areas"] else True)]
    ds = sorted(((km(p, l), l) for l in cands), key=lambda x: x[0])
    if opt["km"] is not None:
        ds = [d for d in ds if d[0] <= opt["km"]]
    else:
        ds = ds[:int(opt["n"])]
    print(f"from {fmt(p)}")
    for d, l in ds:
        print(f"  {d:7.1f} km  {fmt(l)}")


def cmd_within(args, locs, ments):
    opt, rest = options(args)
    lat, lon, r = map(float, rest[:3])
    p = {"_lat": lat, "_lon": lon}
    hits = sorted(((km(p, l), l) for l in locs if l["_lat"] is not None
                   and (opt["captive"] or l["kind"] != "captive")), key=lambda x: x[0])
    for d, l in hits:
        if d <= r:
            print(f"  {d:7.1f} km  {fmt(l)}")


def main():
    if len(sys.argv) < 3 and not (len(sys.argv) == 2 and sys.argv[1] in ("-h", "--help")):
        sys.exit(__doc__)
    if sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return
    locs, ments = load()
    cmds = {"find": cmd_find, "show": cmd_show, "paper": cmd_paper,
            "dist": cmd_dist, "near": cmd_near, "within": cmd_within}
    if sys.argv[1] not in cmds:
        sys.exit(__doc__)
    cmds[sys.argv[1]](sys.argv[2:], locs, ments)


if __name__ == "__main__":
    main()
