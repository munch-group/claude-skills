"""Collect candidate vervet (Chlorocebus) genomics papers from PubMed via E-utilities.
Writes candidates.tsv: pmid, year, first author, last author, journal, doi, pmc, hits, title."""
import json, time, urllib.parse, urllib.request, collections, sys

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
P = "(vervet OR vervets OR Chlorocebus OR \"African green monkey\" OR \"African green monkeys\" OR grivet OR malbrouck OR \"Cercopithecus aethiops\")"
TOPIC = ("(genome OR genomic OR genomics OR sequencing OR admixture OR hybrid OR hybridization "
         "OR introgression OR phylogeography OR phylogeny OR phylogenetic OR mitochondrial OR mtDNA "
         "OR microsatellite OR \"population genetic\" OR \"gene flow\" OR \"genetic structure\" "
         "OR \"genetic diversity\" OR pedigree OR \"mutation rate\" OR recombination OR \"Y chromosome\" "
         "OR ancestry OR \"population history\" OR divergence OR taxonomy OR morphometric OR dispersal)")
QUERIES = {
    "topic-title": "(vervet[Title] OR vervets[Title] OR Chlorocebus[Title] OR \"African green monkey\"[Title] OR \"African green monkeys\"[Title]) AND " + TOPIC,
    "species": ("(\"Chlorocebus sabaeus\"[tiab] OR \"Chlorocebus aethiops\"[tiab] OR \"Chlorocebus pygerythrus\"[tiab] "
                "OR \"Chlorocebus tantalus\"[tiab] OR \"Chlorocebus cynosuros\"[tiab] OR \"Chlorocebus djamdjamensis\"[tiab] "
                "OR \"Bale monkey\"[tiab] OR vervet[tiab] OR vervets[tiab]) AND " + TOPIC + " NOT (Vero[tiab] OR \"Vero cells\"[MeSH])"),
    "caribbean": "(vervet OR \"green monkey\" OR Chlorocebus) AND (\"St. Kitts\" OR \"Saint Kitts\" OR Nevis OR Barbados OR Caribbean)",
}
AUTHORS = ["Freimer NB", "Jasinska AJ", "Warren WC", "Turner TR", "Schmitt CA", "Svardal H",
           "Nordborg M", "Haus T", "Roos C", "Zinner D", "Dolotovskaya S", "Mekonnen A",
           "Wertheim JO", "Worobey M", "Pfeifer SP", "Huang YS", "Service SK", "Cramer JD",
           "Gaetano J", "Kaplan JR", "Jorgensen MJ", "Ma D", "van der Valk T", "Lorenz JG",
           "Wimmer B", "Kunz B", "Tosi AJ", "Ervin FR", "Palmour RM", "Grobler JP",
           "Dracopoli NC", "Cardini A", "Elton S", "Pozzi L", "Disotell TR"]
for a in AUTHORS:
    QUERIES["author:" + a] = f"{a}[Author] AND {P} NOT (Vero[tiab] OR \"Vero cells\"[MeSH])"


def get(url, params):
    params = dict(params, tool="litscreen")
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url + "?" + urllib.parse.urlencode(params), timeout=60) as r:
                return json.load(r)
        except Exception as e:  # rate limit or transient
            time.sleep(2 + 2 * attempt)
    raise RuntimeError(f"failed: {params}")


hits = collections.defaultdict(set)
for name, q in QUERIES.items():
    d = get(BASE + "esearch.fcgi", {"db": "pubmed", "term": q, "retmode": "json", "retmax": 3000})
    ids = d["esearchresult"]["idlist"]
    print(f"{name}: {d['esearchresult']['count']} hits", file=sys.stderr)
    for i in ids:
        hits[i].add(name)
    time.sleep(0.4)

ids = sorted(hits)
rows = []
for k in range(0, len(ids), 150):
    d = get(BASE + "esummary.fcgi", {"db": "pubmed", "id": ",".join(ids[k:k + 150]), "retmode": "json"})
    for i in ids[k:k + 150]:
        s = d["result"].get(i)
        if not s:
            continue
        doi = next((a["value"] for a in s.get("articleids", []) if a["idtype"] == "doi"), "")
        pmc = next((a["value"] for a in s.get("articleids", []) if a["idtype"] == "pmc"), "")
        au = s.get("authors", [])
        rows.append([i, s.get("pubdate", "")[:4], au[0]["name"] if au else "", au[-1]["name"] if au else "",
                     s.get("source", ""), doi, pmc, ";".join(sorted(hits[i])), s.get("title", "")])
    time.sleep(0.4)

with open("candidates.tsv", "w") as f:
    f.write("pmid\tyear\tfirst\tlast\tjournal\tdoi\tpmc\thits\ttitle\n")
    for r in sorted(rows, key=lambda r: r[1]):
        f.write("\t".join(x.replace("\t", " ") for x in r) + "\n")
print(len(rows), "records", file=sys.stderr)
