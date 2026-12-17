"""Collect candidate baboon genomics papers from PubMed via E-utilities.
Writes candidates.tsv: pmid, year, first author, last author, journal, doi, pmc, hits, title."""
import json, time, urllib.parse, urllib.request, collections, sys

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
P = "(baboon OR baboons OR Papio)"
TOPIC = ("(genome OR genomic OR genomics OR sequencing OR admixture OR hybrid OR hybridization "
         "OR introgression OR phylogeography OR phylogeny OR phylogenetic OR mitochondrial OR mtDNA "
         "OR microsatellite OR \"population genetic\" OR \"gene flow\" OR \"genetic structure\" "
         "OR \"genetic diversity\" OR pedigree OR \"mutation rate\" OR recombination OR \"Y chromosome\" "
         "OR ancestry OR \"population history\" OR divergence)")
QUERIES = {
    "topic-title": f"(baboon[Title] OR baboons[Title] OR Papio[Title]) AND {TOPIC}",
    "species": "(\"Papio anubis\" OR \"Papio cynocephalus\" OR \"Papio hamadryas\" OR \"Papio ursinus\" "
               "OR \"Papio papio\" OR \"Papio kindae\" OR \"Kinda baboon\" OR \"Guinea baboon\" "
               "OR \"chacma baboon\" OR \"hamadryas baboon\" OR \"yellow baboon\" OR \"olive baboon\") AND " + TOPIC,
}
AUTHORS = ["Zinner D", "Roos C", "Rogers J", "Tung J", "Jolly CJ", "Phillips-Conroy JE", "Chiou KL",
           "Kopp GH", "Munch K", "Schierup MH", "Wall JD", "Vilgalys TP", "Robinson JA", "Cox LA",
           "Batzer MA", "Fischer J", "Burrell AS", "Bergey CM", "Disotell TR", "Alberts SC",
           "Charpentier MJ", "Fogel AS", "Hapke A", "Storz JF", "Newman TK", "Wu FL", "Przeworski M",
           "Snyder-Mackler N", "Archie EA", "Lea AJ", "Walker JA", "Sørensen EF", "Woolley-Barker T",
           "Ferreira da Silva MJ", "Kothe M", "Haus T", "Frost SR", "Martinez FI", "Raveendran M"]
for a in AUTHORS:
    QUERIES["author:" + a] = f"{a}[Author] AND {P} AND {TOPIC}"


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
