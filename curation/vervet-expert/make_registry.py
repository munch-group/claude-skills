"""Build papers.tsv from selection.tsv: slug, Author-Year label, DOI, PMID, PMCID,
journal, content note, section and status. Metadata from PubMed esummary."""
import csv, json, time, urllib.parse, urllib.request

B = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
sel = list(csv.DictReader(open("selection.tsv"), delimiter="\t"))
ids = [r["pmid"] for r in sel]
meta = {}
for k in range(0, len(ids), 100):
    q = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(ids[k:k + 100]),
                                "retmode": "json", "tool": "litscreen"})
    meta.update(json.load(urllib.request.urlopen(B + "esummary.fcgi?" + q, timeout=60))["result"])
    time.sleep(0.4)


def label(s):
    au = [a["name"].rsplit(" ", 1)[0] for a in s.get("authors", []) if a.get("authtype", "Author") == "Author"]
    y = s.get("pubdate", "")[:4]
    if not au:
        return f"Anon., {y}"
    if len(au) == 1:
        return f"{au[0]}, {y}"
    if len(au) == 2:
        return f"{au[0]} and {au[1]}, {y}"
    return f"{au[0]} et al., {y}"


with open("papers.tsv", "w") as f:
    f.write("slug\tcite\tdoi\tpmid\tpmcid\tjournal\tcontent\tsection\tstatus\ttitle\n")
    for r in sel:
        s = meta[r["pmid"]]
        doi = next((a["value"] for a in s.get("articleids", []) if a["idtype"] == "doi"), "")
        pmc = next((a["value"] for a in s.get("articleids", []) if a["idtype"] == "pmc"), "")
        f.write("\t".join([r["slug"], label(s), doi, r["pmid"], pmc, s.get("source", ""),
                           r["note"], r["section"], r["status"], s.get("title", "")]) + "\n")
FIX = {"vanderValk-2020-dryas": "van der Valk et al., 2020", "colyer-1948-teeth": "Colyer, 1948",
       "ashton-1950-skull": "Ashton and Zuckerman, 1950"}
rows = list(csv.reader(open("papers.tsv"), delimiter="\t"))
for r in rows[1:]:
    r[1] = FIX.get(r[0], r[1])
with open("papers.tsv", "w") as f:
    f.write("".join("\t".join(r) + "\n" for r in rows))
print(len(sel), "papers")
