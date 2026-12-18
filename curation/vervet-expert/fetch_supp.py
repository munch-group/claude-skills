#!/usr/bin/env python3
"""Fetch open-access article packages (text XML + supplementary files)
from the PMC Open Access dataset on AWS (pmc-oa-opendata bucket).

Usage: python3 -I fetch_supp.py SLUG [SLUG ...]

Files land in private/supp/<slug>/ (git-ignored). Images are skipped.
Only papers with a PMCID in papers.tsv that are in the PMC OA subset can
be fetched. Supplementary files are curation input only: the repo gets
locality facts extracted from them, never the files themselves.
"""
import csv, os, re, sys, time, urllib.request, xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
BUCKET = "https://pmc-oa-opendata.s3.amazonaws.com"
UA = "skill-curation-script/1.0 (literature curation)"
SKIP = re.compile(r"\.(jpe?g|gif|png|tiff?|bmp|svg|mp4|avi|mov)$", re.I)
NS = "{http://s3.amazonaws.com/doc/2006-03-01/}"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    return urllib.request.urlopen(req, timeout=120).read()


def keys_for(pmc):
    xml = get(f"{BUCKET}/?list-type=2&prefix={pmc}.")
    root = ET.fromstring(xml)
    keys = [c.find(NS + "Key").text for c in root.iter(NS + "Contents")]
    if not keys:
        return []
    latest = max({k.split("/")[0] for k in keys},
                 key=lambda v: int(v.rsplit(".", 1)[1]))
    return [k for k in keys if k.startswith(latest + "/")]


def main(slugs):
    reg = {r["slug"]: r for r in csv.DictReader(
        open(os.path.join(HERE, "papers.tsv")), delimiter="\t")}
    for slug in slugs:
        pmc = reg.get(slug, {}).get("pmcid", "")
        if not pmc:
            print(f"{slug}: no PMCID, skipped")
            continue
        try:
            keys = [k for k in keys_for(pmc) if not SKIP.search(k)]
        except Exception as e:
            print(f"{slug}: listing FAILED {e}")
            continue
        if not keys:
            print(f"{slug}: not in PMC OA dataset")
            continue
        out = os.path.join(HERE, "private", "supp", slug)
        os.makedirs(out, exist_ok=True)
        got = []
        for k in keys:
            name = os.path.basename(k)
            if not name or ".." in name:
                continue
            try:
                open(os.path.join(out, name), "wb").write(get(f"{BUCKET}/{k}"))
                got.append(name)
            except Exception as e:
                print(f"{slug}: {name} FAILED {e}")
            time.sleep(0.3)
        print(f"{slug}: {', '.join(got)}")


if __name__ == "__main__":
    main(sys.argv[1:])
