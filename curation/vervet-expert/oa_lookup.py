"""For papers without a PMCID, ask OpenAlex for a legal open-access copy.
Writes oa_copies.tsv (slug, url, version) for PDFs that OpenAlex lists as OA."""
import csv, json, time, urllib.parse, urllib.request

rows = [r for r in csv.DictReader(open("papers.tsv"), delimiter="\t") if not r["pmcid"] and r["doi"]]
out = []
for r in rows:
    url = "https://api.openalex.org/works/doi:" + urllib.parse.quote(r["doi"], safe="")
    try:
        w = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "litscreen"}), timeout=60))
    except Exception as e:  # noqa: BLE001
        print(f"{r['slug']:28} openalex error {e}"); continue
    locs = [l for l in w.get("locations", []) if l.get("is_oa") and l.get("pdf_url")]
    if locs:
        l = locs[0]
        out.append((r["slug"], l["pdf_url"], (l.get("version") or "oa").replace("Version", " version")))
    print(f"{r['slug']:28} {w.get('open_access', {}).get('oa_status')}  {locs[0]['pdf_url'][:90] if locs else '-'}")
    time.sleep(0.2)
with open("oa_copies.tsv", "w") as f:
    f.write("slug\turl\tversion\n" + "".join("\t".join(x) + "\n" for x in out))
print(len(out), "open copies")
