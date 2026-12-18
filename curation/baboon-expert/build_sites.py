#!/usr/bin/env python3
"""Extract sampling-site mentions (names, codes, coordinates) from paper
texts and supplements in private/ into sites/raw_mentions.tsv.

Usage: python3 -I build_sites.py

Inputs are the git-ignored full texts (private/<slug>.txt) and
supplements (private/supp/<slug>/*.txt, made by supp_to_text.py). The
output holds facts only (place names, site codes, coordinates, sample
sizes), one row per paper x site, and is committed.

Coordinates are stored exactly as the paper gives them after fixing
text-extraction artefacts (PDF minus signs rendered as a leading "2",
Unicode minus/en-dash). Sign errors or swapped values in the papers
themselves are NOT corrected here; they are flagged later in
build_localities.py and localities.md.

precision values:
  point   decimal degrees with >= 3 significant decimals in lat or lon
  minute  degrees + minutes (about 2 km)
  degree  whole degrees only (about 100 km)
  approx  rounded values (<= 2 significant decimals in both lat and lon,
          e.g. Mikumi "36.00000 -7.00000", or "~7.3 S" in running text)
"""
import csv, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "private")
OUT = os.path.join(HERE, "sites", "raw_mentions.tsv")
COLS = ["paper", "code", "name", "country", "lat", "lon", "precision",
        "source", "taxon", "n", "note"]

COUNTRY = {
    "RSA": "South Africa", "NAM": "Namibia", "TZA": "Tanzania", "KEN": "Kenya",
    "ETH": "Ethiopia", "ERI": "Eritrea", "ZAM": "Zambia", "MLW": "Malawi",
    "UGA": "Uganda", "DCR": "DR Congo", "DRC": "DR Congo", "SOM": "Somalia",
    "SEN": "Senegal", "GUI": "Guinea", "ARA": "Saudi Arabia",
    "Ivory Coast": "Côte d'Ivoire", "Côte d’Ivoire": "Côte d'Ivoire",
    "Mauretania": "Mauritania",
}
TAXON = {"Pa": "P. anubis", "Pc": "P. cynocephalus", "Ph": "P. hamadryas",
         "Pp": "P. papio", "Pu": "P. ursinus", "Pk": "P. kindae",
         "Pg": "P. ursinus griseipes", "PX": "P. anubis x hamadryas",
         "P.h.": "P. hamadryas", "P.p.": "P. papio", "P.u.": "P. ursinus",
         "P.a.": "P. anubis", "P.c.": "P. cynocephalus",
         "PU": "P. ursinus", "PC": "P. cynocephalus", "PK": "P. kindae",
         "PH": "P. hamadryas", "PP": "P. papio"}

rows = []


def coarse(v):
    """True if a decimal-degree value has at most 2 significant decimals."""
    d = f"{float(v):.6f}".split(".")[1].rstrip("0")
    return len(d) <= 2


def add(paper, code, name, country, lat, lon, precision, source,
        taxon="", n="", note=""):
    country = COUNTRY.get(country, country)
    if precision == "point" and lat not in ("", None) and coarse(lat) and coarse(lon):
        # e.g. Mikumi "36.00000 -7.00000": a rounded value printed as decimals
        precision = "approx"
    rows.append(dict(paper=paper, code=code or "", name=" ".join(name.split()),
                     country=country,
                     lat="" if lat in ("", None) else round(float(lat), 6),
                     lon="" if lon in ("", None) else round(float(lon), 6),
                     precision=precision if lat not in ("", None) else "none",
                     source=source, taxon=taxon, n=n, note=note))


def text(slug):
    t = open(os.path.join(P, slug + ".txt"), errors="ignore").read()
    return t.replace("−", "-").replace("–", "-")


def supp(slug, name):
    t = open(os.path.join(P, "supp", slug, name), errors="ignore").read()
    return t.replace("−", "-").replace("–", "-")


def merge_taxa(seen, key, tx):
    if tx and tx not in seen[key]["taxon"].split("; "):
        seen[key]["taxon"] = (seen[key]["taxon"] + "; " + tx).strip("; ")


# 1. Zinner et al. 2009 (BMC Evol Biol), Additional file 1 -----------------
def zinner2009():
    t = supp("zinner-2009-phylogeography", "1471-2148-9-83-S1.pdf.txt")
    flat = " ".join(t.split())
    C = ("Côte d’Ivoire|Nigeria|Cameroon|Uganda|DRC|Eritrea|Ethiopia|Kenya|"
         "Tanzania|Somalia|Malawi|Zambia|Yemen|Senegal|Guinea|Zimbabwe|"
         "Mozambique|Botswana|RSA|Namibia|Angola")
    seen = {}
    for tx, ctry, name, code, lon, lat in re.findall(
            r"(P\. ?\w+|Papio \w+) (" + C + r") ([^()]+?) \((\w+)\) "
            r"(-?\d+\.\d+) (-?\d+\.\d+)", flat):
        tx = tx.replace("Papio ", "P. ")
        if code not in seen:
            seen[code] = dict(name=name, country=ctry, lat=lat, lon=lon,
                              taxon=tx, n=0)
        merge_taxa(seen, code, tx)
        seen[code]["n"] += 1
    # Mt Assirik row is broken across columns by the PDF layout
    m = re.search(r"Mt\. Assirik, NK NP (-?\d+\.\d+) P01 \S+ \S+ \(Ass\) "
                  r"(-?\d+\.\d+)", flat)
    seen["Ass"] = dict(name="Mt. Assirik, NK NP", country="Senegal",
                       lat=m.group(2), lon=m.group(1), taxon="P. papio", n=1)
    for code, v in seen.items():
        add("zinner-2009-phylogeography", code, v["name"], v["country"],
            v["lat"], v["lon"], "point", "Additional file 1", v["taxon"],
            v["n"])


# 2. Zinner et al. 2011 (book chapter), Table 7.1 -----------------------------
def zinner2011():
    t = text("zinner-2011-voyagers")
    seg = t[t.find("Table 7.1 Sample localities"):][:30000]
    C = ["Ivory Coast", "Saudi Arabia", "Sierra Leone", "Nigeria", "Cameroon",
         "Uganda", "DRC", "Eritrea", "Ethiopia", "Kenya", "Tanzania",
         "Somalia", "Malawi", "Zambia", "Yemen", "Senegal", "Guinea",
         "Zimbabwe", "Mozambique", "Botswana", "RSA", "Namibia", "Angola"]
    seen = {}
    for line in seg.splitlines():
        m = re.match(r"^(\S+)\s+(P[acphuk])\s+(.+?)\s+(\S+)\s+(-?\d+\.\d+|\?)"
                     r"\s+(-?\d+\.\d+|\?)\s+(\w\d\d)\s+(\S+)\s*$", line.strip())
        if not m:
            continue
        sid, tx, cs, code, lon, lat, hap, acc = m.groups()
        ctry = next(c for c in C if cs.startswith(c + " "))
        name = cs[len(ctry) + 1:]
        if code not in seen:
            seen[code] = dict(name=name, country=ctry,
                              lat="" if lat == "?" else lat,
                              lon="" if lon == "?" else lon,
                              taxon=TAXON[tx], n=0)
        merge_taxa(seen, code, TAXON[tx])
        seen[code]["n"] += 1
    for code, v in seen.items():
        add("zinner-2011-voyagers", code, v["name"], v["country"], v["lat"],
            v["lon"], "point", "Table 7.1", v["taxon"], v["n"],
            "GenBank sequence; no locality given" if v["name"] == "?" else "")


# 3. Kopp et al. 2014 (J Hum Evol), Table 1 ----------------------------------
def kopp2014ooa():
    t = text("kopp-2014-outofafrica")
    seg = t[t.find("Geographic coordinates (decimal degrees) of Papio"):][:5000]
    C = r"Saudi Arabia|Yemen|Eritrea|Ethiopia|Somalia"
    for m in re.finditer(r"^\d+ (Ph|Pa|PX|Pc) (" + C + r") (.+?) (\w{2,3}) "
                         r"(\d+) (-?\d+\.\d+) (-?\d+\.\d+)$", seg, re.M):
        tx, ctry, name, code, n, lon, lat = m.groups()
        add("kopp-2014-outofafrica", code, name, ctry, lat, lon, "point",
            "Table 1", TAXON[tx], n)


# 4. Kopp et al. 2014 (Int J Primatol), Table S1 -----------------------------
def kopp2014social():
    t = supp("kopp-2014-social-mtdna", "10764_2013_9725_MOESM1_ESM.docx.txt")
    for line in t.splitlines():
        f = line.split("\t")
        if len(f) < 9 or not re.match(r"-?\d+\.\d+$", f[4].strip()):
            continue
        code, name, ctry, region, lon, lat, n, tx = [x.strip() for x in f[:8]]
        add("kopp-2014-social-mtdna", code, name, ctry, lat, lon, "point",
            "Table S1", TAXON.get(tx, tx), n, "AMOVA region " + region)


# 5. Keller et al. 2010 (Am J Phys Anthropol), Table 1 -----------------------
def keller2010():
    t = text("keller-2010-southern")
    seen = {}
    for m in re.finditer(r"^(\d{1,2}) (.+?) (RSA|Namibia|Zambia|Botswana|"
                         r"Zimbabwe|Mozambique|Angola|Malawi|Tanzania) "
                         r"(Chacma|Yellow|Kinda) (PU|PC|PK) (?:\S+ )?"
                         r"(2\d{1,2}\.\d+) (\d+\.\d+) ", t, re.M):
        no, name, ctry, common, tx, lat, lon = m.groups()
        # every Keller locality is south of the equator; the PDF renders
        # the minus sign as a leading "2"
        lat = -float(lat[1:])
        key = no
        if key not in seen:
            seen[key] = dict(name=name, country=ctry, lat=lat, lon=lon,
                             taxon=TAXON[tx], n=0)
        seen[key]["n"] += 1
    for no, v in seen.items():
        add("keller-2010-southern", no, v["name"], v["country"], v["lat"],
            v["lon"], "point", "Table 1", v["taxon"], v["n"],
            "code is Keller's locality number")
    add("keller-2010-southern", "", "Awash Station", "Ethiopia", 8.992683,
        40.17775, "point", "Table 1", "P. hamadryas", 1,
        "reference sequence from zinner-2009-phylogeography")
    add("keller-2010-southern", "", "Bakaria, Haute Niger", "Guinea",
        10.542667, -10.315417, "point", "Table 1", "P. papio", 1,
        "reference sequence from zinner-2009-phylogeography")


# 6. Zinner et al. 2015 (J East Afr Nat Hist), Appendix 2 --------------------
def zinner2015():
    t = text("zinner-2015-eastafrica")
    seg = t[t.find("Appendix 2. List of Papio spp. samples"):]
    flat = " ".join(seg.split())
    seen = {}
    for m in re.finditer(r"\b(P[acphukg]) (\S+) ([A-Z]{3}) (\S+) (.+?) "
                         r"(-?\d{1,2}\.\d{4,5}) (-?\d{1,2}\.\d{4,5}) "
                         r"(?:\d{1,2} )?([A-Z]{1,2}\d{5,6})", flat):
        tx, sid, ctry, code, name, lon, lat, acc = m.groups()
        if code not in seen:
            seen[code] = dict(name=name, country=ctry, lat=lat, lon=lon,
                              taxon=TAXON[tx], n=0)
        merge_taxa(seen, code, TAXON[tx])
        seen[code]["n"] += 1
    for code, v in seen.items():
        add("zinner-2015-eastafrica", code, v["name"], v["country"], v["lat"],
            v["lon"], "point", "Appendix 2", v["taxon"], v["n"])
    add("zinner-2015-eastafrica", "", "Malagarasi River mouth, Lake Tanganyika",
        "Tanzania", -5.25, 29.81, "approx", "text (Discussion)",
        "P. cynocephalus", "", "western limit of yellow baboons")


# 7. Sithaldeen et al. 2015 (PLoS One), S2 Table -----------------------------
def sithaldeen2015():
    t = supp("sithaldeen-2015-aridification", "pone.0123207.s002.docx.txt")
    for line in t.splitlines():
        f = [x.strip() for x in line.split("\t")]
        if len(f) >= 7 and f[0].isdigit() and re.match(r"-?\d+\.\d+$", f[3]):
            no, loc, ctry, lon, lat, veg, ssp = f[:7]
            m = re.match(r"(.+?) \(n=(\d+)\)", loc)
            name, n = (m.group(1), m.group(2)) if m else (loc, "")
            add("sithaldeen-2015-aridification", no, name, ctry, lat, lon,
                "point", "S2 Table", "P. ursinus " + ssp, n,
                "vegetation: " + veg)


# 8. Chiou et al. 2021 (Mol Ecol), Table 1 ----------------------------------
def chiou2021():
    t = text("chiou-2021-kafue")
    seg = t[t.find("Collection locations for samples"):][:1600]
    flat = " ".join(seg.split())
    for m in re.finditer(r"((?:[A-Z][a-z]+ ){1,4})- ([\d. ]+?)° ([\d.]+)° "
                         r"([\d, ]+?) (Kinda|Mostly Kinda|Mixed|Mostly chacma|"
                         r"Chacma) (Blood|Faeces) (\d+)", flat):
        name, lat, lon, yrs, phen, tissue, n = m.groups()
        lat = -float(lat.replace(" ", ""))
        add("chiou-2021-kafue", "", name.strip(), "Zambia", lat, lon, "point",
            "Table 1", "phenotype: " + phen, n, "years " + yrs.strip())


# 9. Roberts et al. 2010 (Biol Lett), Table 1 (kipunji) ----------------------
def roberts2010():
    # lat values print with the minus sign rendered as a leading "2"
    pts = [("FMNH 187122", "Mt Rungwe", -9.16412, 33.632),
           ("SHCP 2458", "Livingstone Forest, ~2.5 km E of Kiguru village",
            -9.20483, 33.89046),
           ("WTS 9308", "Mt Rungwe, Syukula village", -9.16651, 33.63304),
           ("UAM 103004-103010", "Ndundulu Forest Reserve", -7.7973,
            36.51195)]
    t = text("roberts-2010-kipunji")
    for code, name, lat, lon in pts:
        token = "2" + f"{abs(lat):.5f}".rstrip("0")
        assert token[:6] in t.replace(" ", ""), (code, token)
        add("roberts-2010-kipunji", code, name, "Tanzania", lat, lon, "point",
            "Table 1", "Rungwecebus kipunji",
            6 if code.startswith("UAM") else 1)


# 10. Wildman et al. 2004 (Mol Phylogenet Evol), Table 1 ---------------------
def wildman2004():
    t = text("wildman-2004-hamadryas")
    seg = t[t.find("Samples, localities, and Accession numbers"):][:6000]
    flat = " ".join(seg.split()).replace("/C176", "°").replace("/C213", "'")
    seen = {}
    for m in re.finditer(r"(P\. \w+|Papio \w+) (\S+) ([A-Z][A-Za-z'’ ]{1,20}?), ?"
                         r"(Ethiopia|Kenya|Tanzania|Yemen|Saudi Arabia|"
                         r"South Africa) (\d+) ?° ?(\d{2}0)? ?([NS]), "
                         r"(\d+) ?° ?(\d{2}0)? ?([ENS])", flat):
        tx, sid, name, ctry, d1, m1, h1, d2, m2, h2 = m.groups()
        lat = (int(d1) + (int(m1[:2]) / 60 if m1 else 0)) * (-1 if h1 == "S" else 1)
        lon = int(d2) + (int(m2[:2]) / 60 if m2 else 0)
        prec = "minute" if m1 and m2 else "degree"
        note = ""
        if h2 != "E":
            note = f"longitude printed with hemisphere '{h2}' (typo for E)"
        key = (name, lat, lon)
        if key not in seen:
            seen[key] = dict(name=name, country=ctry, lat=lat, lon=lon,
                             prec=prec, taxon=tx.replace("Papio ", "P. "),
                             n=0, note=note)
        merge_taxa(seen, key, tx.replace("Papio ", "P. "))
        seen[key]["n"] += 1
    for v in seen.values():
        add("wildman-2004-hamadryas", "", v["name"], v["country"], v["lat"],
            v["lon"], v["prec"], "Table 1", v["taxon"], v["n"], v["note"])
    if not any(v["name"].startswith("Jabal Raymah") for v in seen.values()):
        add("wildman-2004-hamadryas", "", "Jabal Raymah", "Yemen",
            14 + 40 / 60, 43 + 26 / 60, "minute", "Table 1", "P. hamadryas", 1)
    # specimen ID with spaces ("H677 = TM40952") defeats the regex
    add("wildman-2004-hamadryas", "H677", "South Africa (no locality name)",
        "South Africa", -(22 + 12 / 60), 29 + 23 / 60, "minute", "Table 1",
        "P. ursinus", 1, "same coordinates as Limpopo (Lim) in zinner-2011-voyagers")


# 12. Sithaldeen et al. 2009 (Mol Phylogenet Evol), Table 1 ------------------
def sithaldeen2009():
    """DMS coordinates; the PDF renders the prime as "0" and the double prime as "00".
    Samples sharing a coordinate are merged into one row; codes are the map IDs."""
    flat = " ".join(text("sithaldeen-2009-chacma").split())
    seg = flat[flat.find("Collection details and GenBank"):][:4000]
    pat = re.compile(r"P\. ursinus ((?:[A-Z][A-Za-z]+(?: District)?, (?:SA|Namibia|Botswana|"
                     r"Zambia))|Namibia) (\d+)/C176(\d{2})0(\d{2})00S, (\d+)/C176(\d{2})0(\d{2})00E "
                     r"(U\d+) (FJ\d+|Burrell et al\.) (\d+)")
    groups = {}
    for m in pat.finditer(seg):
        reg, d1, m1, s1, d2, m2, s2, hap, acc, mid = m.groups()
        lat = -(int(d1) + int(m1) / 60 + int(s1) / 3600)
        lon = int(d2) + int(m2) / 60 + int(s2) / 3600
        groups.setdefault((reg, round(lat, 5), round(lon, 5)), []).append(mid)
    assert sum(len(v) for v in groups.values()) == 36, groups
    for (reg, lat, lon), ids in groups.items():
        place, _, c = reg.rpartition(", ")
        if not place:
            place, c = "", reg
        c = {"SA": "South Africa"}.get(c, c)
        label = (place.replace("Cape", " Cape").replace("KwaZuluNatal", "KwaZulu-Natal")
                 .replace("FreeState", "Free State").strip() or c)
        add("sithaldeen-2009-chacma", ids[0] if len(ids) == 1 else f"{ids[0]}-{ids[-1]}",
            f"{label} (map {'/'.join(ids)})", c, lat, lon, "point", "Table 1",
            "P. ursinus", len(ids), "")


# 11. Coordinates given in running text --------------------------------------
def text_mentions():
    T = [("steely-2017-alu-structure", "Amboseli National Park (SNPRC founder origin)",
          "Kenya", -2.6, 37.0, "SNPRC yellow founders captured nearby"),
         ("steely-2017-alu-structure", "Mikumi National Park", "Tanzania",
          -7.3, 37.0, ""),
         ("steely-2017-alu-structure", "Chunga, Kafue National Park HQ",
          "Zambia", -15.05, 26.00, ""),
         ("santander-2022-gorongosa", "Chitengo Safari Camp, Gorongosa NP",
          "Mozambique", -18.97727, 34.35140, "infanticide sample site"),
         ("santander-2022-gorongosa", "~8 km N of Chitengo, Gorongosa NP",
          "Mozambique", -18.9051644, 34.3760742, "sample GNP"),
         ("kopp-2015-guinea-dispersal", "Simenti (CRP Simenti), Niokolo-Koba NP",
          "Senegal", 13.03, -13.29, ""),
         ("roos-2018-gombe", "Gombe National Park", "Tanzania",
          -(4 + 40 / 60), 29 + 37 / 60, "")]
    for paper, name, ctry, lat, lon, note in T:
        prec = "point" if len(str(lat).split(".")[-1]) >= 4 else "approx"
        if paper == "roos-2018-gombe":
            prec = "minute"
        add(paper, "", name, ctry, lat, lon, prec, "text", "", "", note)
    # Ferreira da Silva 2018: study-area limits (north and south corners)
    fds = [("Cantanhez Woodlands National Park", "Guinea-Bissau",
            (11.389835, -14.810265), (11.010386, -15.234415)),
           ("Cufada Lagoons Natural Park", "Guinea-Bissau",
            (11.753801, -15.185281), (11.627405, -14.903575)),
           ("Boé Natural Park", "Guinea-Bissau",
            (12.206995, -14.005278), (11.825659, -13.863576)),
           ("Niokolo-Koba National Park (study area)", "Senegal",
            (13.329490, -13.442568), (12.644166, -13.094790))]
    for name, ctry, a, b in fds:
        add("ferreira-da-silva-2018-guinea", "", name, ctry,
            (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, "approx", "text (Methods)",
            "P. papio", "",
            f"midpoint of study-area limits N {a[0]},{a[1]} / S {b[0]},{b[1]}")
    # Zinner et al. 2013: Table 1, one faecal sample per site (decimal degrees)
    z13 = [("Managasha NP", "Ethiopia", 8.96838, 38.57125, "P. anubis", "haplogroup G"),
           ("Komoe NP", "Côte d'Ivoire", 8.80000, -3.79000, "P. anubis", "haplogroup D"),
           ("Gashaka-Gumti NP", "Nigeria", 7.31667, 11.58333, "P. anubis", "haplogroup F"),
           ("Mikumi NP", "Tanzania", -7.34651, 37.16463, "P. cynocephalus", "haplogroup G"),
           ("Amani", "Tanzania", -11.26054, 37.51363, "P. cynocephalus",
            "haplogroup B; Zinner et al. 2015 call this site Amani, south of Tunduru (not Amani in the Usambara Mountains)"),
           ("Furrus", "Eritrea", 15.01148, 38.97115, "P. hamadryas", "haplogroup G"),
           ("Niokolo Koba NP", "Senegal", 12.88333, -12.76667, "P. papio", "haplogroup E"),
           ("Kasanka NP", "Zambia", -12.59059, 30.25202, "P. kindae", "haplogroup C"),
           ("DeHoop NR", "South Africa", -34.45621, 20.40658, "P. ursinus",
            "Table 1 says haplogroup B; De Hoop is in the southern (A) range"),
           ("Blyde River", "South Africa", -24.68000, 30.79000, "P. ursinus",
            "Table 1 says haplogroup A; Blyde River is in the northern (B) range")]
    for name, ctry, lat, lon, taxon, note in z13:
        prec = "point" if len(str(lat).split(".")[-1]) >= 4 else "approx"
        add("zinner-2013-mitogenomes", "", name, ctry, lat, lon, prec,
            "Table 1", taxon, "1", note)
    # Rogers et al. 1996: Mikumi study groups at 7 deg 15' S, 37 deg 10' E
    add("rogers-1996-mikumi", "", "Mikumi National Park, central study groups",
        "Tanzania", -(7 + 15 / 60), 37 + 10 / 60, "minute", "text (Methods)",
        "P. cynocephalus", "27", "four social groups")
    # Bergey et al. 2016: one coordinate given for the Awash trapping area
    add("bergey-2016-dopamine", "", "Awash National Park (trapping area)",
        "Ethiopia", 8.86, 40.06, "approx", "text (Methods)", "P. anubis x P. hamadryas",
        "", "single coordinate for the study area; animals trapped 1984-1998")
    # Ferreira da Silva et al. 2026: site reference points given to the second
    add("ferreira-da-silva-2026-mozambique", "", "Gorongosa National Park (GNP)",
        "Mozambique", -(18 + 43 / 60 + 56.54 / 3600), 34 + 16 / 60 + 31.58 / 3600,
        "approx", "text (Methods)", "P. ursinus griseipes", "198",
        "reference point for a 3,770 km2 park; sample GPS points not given")
    add("ferreira-da-silva-2026-mozambique", "", "Catapu Forest Reserve (CFR)",
        "Mozambique", -(16 + 50 / 60 + 54.11 / 3600), 34 + 11 / 60 + 11.94 / 3600,
        "approx", "text (Methods)", "P. ursinus griseipes", "64",
        "reference point for a 250 km2 reserve")
    # Elton and Dunn 2020 Table 4: museum-skull provenances (0.1 degree),
    # each linked to the diet data of a field site named in the note
    elton = [("P. papio", "Senegal", 13.3, -12.9, 6, "Mount Assirik"),
             ("P. hamadryas", "Ethiopia", 9.6, 41.9, 5, "Erer-Gota"),
             ("P. anubis", "Togo", 9.3, 0.8, 1, "Comoe"),
             ("P. anubis", "Togo", 9.4, 1.5, 1, "Comoe"),
             ("P. anubis", "Ghana", 9.7, -1.8, 1, "Comoe"),
             ("P. anubis", "Togo", 9.4, 0.6, 1, "Comoe"),
             ("P. anubis", "Tanzania", -5.2, 30.3, 1, "Gombe"),
             ("P. anubis", "Tanzania", -4.0, 29.6, 1, "Gombe"),
             ("P. anubis", "Kenya", -2.1, 34.6, 1, "Masai Mara"),
             ("P. anubis", "Kenya", -1.8, 34.5, 2, "Masai Mara"),
             ("P. anubis", "Tanzania", -2.3, 34.8, 1, "Masai Mara"),
             ("P. anubis", "Kenya", -1.3, 35.6, 1, "Masai Mara"),
             ("P. anubis", "Kenya", -1.0, 36.3, 1, "Chololo"),
             ("P. anubis", "Kenya", -1.2, 36.4, 3, "Chololo"),
             ("P. anubis", "Kenya", -0.2, 37.3, 1, "Gilgil"),
             ("P. anubis", "Kenya", -0.4, 37.0, 1, "Gilgil"),
             ("P. anubis", "Kenya", -0.2, 36.8, 1, "Gilgil"),
             ("P. anubis", "Kenya", -0.2, 37.0, 2, "Gilgil"),
             ("P. cynocephalus", "Kenya", -2.6, 38.1, 1, "Amboseli"),
             ("P. cynocephalus", "Kenya", -2.4, 37.9, 3, "Amboseli"),
             ("P. cynocephalus", "Tanzania", -3.4, 37.3, 1, "Amboseli"),
             ("P. cynocephalus", "Tanzania", -6.8, 37.0, 4, "Mikumi"),
             ("P. cynocephalus", "Tanzania", -7.3, 37.0, 1, "Mikumi"),
             ("P. ursinus", "South Africa", -31.8, 22.8, 1, "Giant's Castle"),
             ("P. ursinus", "South Africa", -32.3, 24.5, 2, "Giant's Castle"),
             ("P. ursinus", "South Africa", -31.0, 23.8, 1, "Giant's Castle")]
    for taxon, ctry, lat, lon, n, site in elton:
        ns, ew = ("S" if lat < 0 else "N"), ("W" if lon < 0 else "E")
        add("elton-2020-biogeography", "",
            f"museum skull, {taxon} ({abs(lat)}{ns} {abs(lon)}{ew})",
            ctry, lat, lon, "approx", "Table 4", taxon, str(n),
            f"skull linked to diet data from {site}")


for f in (zinner2009, zinner2011, kopp2014ooa, kopp2014social, keller2010,
          zinner2015, sithaldeen2015, sithaldeen2009, chiou2021, roberts2010, wildman2004,
          text_mentions):
    before = len(rows)
    f()
    print(f"{f.__name__:16s} {len(rows) - before:4d} rows")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", newline="") as fh:
    w = csv.DictWriter(fh, COLS, delimiter="\t", lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print("total", len(rows), "->", os.path.relpath(OUT, HERE))
