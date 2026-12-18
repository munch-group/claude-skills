"""Write skills/vervet-expert/references/papers.md: every summarised paper by
theme, with citation links taken from the summaries' Citation and DOI lines,
and the not-yet-summarised papers from papers.tsv listed at the end."""
import csv, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
SK = HERE.parent.parent / "skills" / "vervet-expert"
ROWS = {  # slug: (theme, taxa, data, what it is)
 "warren-2015-genome": (1, "sabaeus (ref); 5 taxa", "Genome assembly, WGS", "Reference genome ChlSab1.1 from a VRC male; karyotype, SVs, one genome per subspecies, Caribbean MHC."),
 "svardal-2017-hybridization": (1, "6 African taxa + Caribbean", "WGS (163)", "Range-wide genomes: phylogeny, ancient gene flow, Caribbean founders, polygenic selection linked to SIV. Best entry point."),
 "pfeifer-2017-demography": (1, "5 taxa", "WGS (25)", "Demography, structure and sweeps; aethiops-first tree; disputed by Svardal et al. Read from preprint."),
 "seshadri-2024-bale": (1, "all 6 incl. djamdjamensis", "WGS", "First Bale monkey genomes; sister to grivet; grivet introgression into the fragmented-forest population; EPAS1."),
 "colmonero-2025-islands": (1, "sabaeus (+2 Cercopithecus)", "WGS", "Bijagós island vs mainland Guinea-Bissau: inbreeding, ROH, genetic load."),
 "haus-2013-mtdna": (2, "all 6", "mtDNA cyt b", "Range-wide mtDNA clades C1–C9; paraphyly; contact zones; type specimens; St Kitts origin."),
 "haus-2013-ychrom": (2, "aethiops, pygerythrus, sabaeus, tantalus", "Y + mtDNA", "Y vs mtDNA discordance; male-mediated introgression in East Africa; Volta contact zone."),
 "wertheim-2007-mitogenomes": (2, "sabaeus, tantalus, aethiops, pygerythrus", "Mitogenomes, SIV genomes", "Host and SIVagm trees incongruent; mitochondrial dates; host-switching."),
 "turner-2016-southafrica": (2, "pygerythrus", "mtDNA control region", "Three regional mtDNA clusters across South Africa."),
 "mekonnen-2018-bale": (2, "djamdjamensis", "mtDNA", "Bale monkey continuous vs fragmented forest: no shared haplotypes; introgression into FF."),
 "xing-2007-alu": (2, "Chlorocebus in guenons", "Alu insertions", "Guenon phylogeny: Chlorocebus in a terrestrial clade with Erythrocebus and C. lhoesti."),
 "almeida-2024-caboverde": (3, "sabaeus", "mtDNA", "Origins of the introduced Cabo Verde population: several possible West African sources."),
 "huang-2015-721genomes": (4, "sabaeus (VRC)", "WGS (721)", "Vervet Research Colony pedigree sequencing strategy and SNP panels."),
 "jasinska-2017-expression": (4, "sabaeus (VRC)", "RNA, eQTL", "Multi-tissue developmental eQTL resource; CAE9 master regulator via IFIT1B."),
 "coetzer-2018-adaptive": (4, "pygerythrus", "Candidate genes", "TLR4, TLR7, acrosin variation in South Africa; selection across primates."),
 "turner-2018-morphology": (5, "sabaeus, aethiops, hilgerti, pygerythrus", "Morphometrics (1,613)", "Body mass, limbs and dimorphism vs latitude, climate and human impact."),
 "turner-2016-stkitts-size": (5, "sabaeus", "Morphometrics", "Captive vs wild body size and condition on St Kitts."),
 "henzi-2025-lifehistory": (5, "pygerythrus", "Demographic records", "Life-history parameters at Samara, Eastern Cape."),
 "minkner-2018-skew": (5, "pygerythrus", "Microsatellites, behaviour", "Paternity and weak reproductive skew at Samara."),
 "carvalho-2025-gorongosa": (5, "pygerythrus (and baboons)", "Editorial", "Special-issue introduction on Gorongosa primates; little vervet content."),
}
THEMES = {1: "Genomes, phylogeny and gene flow", 2: "mtDNA, Y chromosome and phylogeography",
          3: "Introduced populations", 4: "Colony genomics and candidate genes",
          5: "Morphology, life history and behaviour"}
LAB = {}
for f in sorted((SK / "summaries").glob("*.md")):
    if f.stem != "TEMPLATE":
        m = re.search(r"Citation:\*\* \[([^\]]+)\]\((\S+?)\)", f.read_text())
        LAB[f.stem] = (m.group(1), m.group(2))
SAME = {}
for slug in sorted(LAB):
    SAME.setdefault(LAB[slug][0], []).append(slug)
def cite(slug):  # shared labels get a, b in slug order (as in overview.md)
    lab, url = LAB[slug]
    grp = SAME[lab]
    if len(grp) > 1:
        lab += "abcdefgh"[grp.index(slug)]
    return f"[{lab}]({url})"
have = {f.stem for f in (SK / "summaries").glob("*.md")} - {"TEMPLATE"}
assert have == set(ROWS), (have ^ set(ROWS))
reg = list(csv.DictReader(open(HERE / "papers.tsv"), delimiter="\t"))
out = ["# Paper index", "",
 "Every paper with a summary in `summaries/`, grouped by theme. Open the",
 "summary before stating what a paper found: this index is for finding",
 "papers, not for citing numbers.", "",
 "- **Summary**: the file name in `summaries/` (add `.md`).",
 "- **Paper**: where two papers share a label they get a letter in the",
 "  alphabetical order of their file names: Haus et al., 2013a (mtdna) and",
 "  2013b (ychrom); Turner et al., 2016a (southafrica) and 2016b",
 "  (stkitts-size). Use the letter when both could be meant.",
 "- **Taxa**: as sampled, in the six-species scheme (sabaeus, tantalus,",
 "  aethiops, djamdjamensis, pygerythrus incl. hilgerti, cynosuros).", ""]
for k, name in THEMES.items():
    out += [f"## {k}. {name}", "", "| Paper | Summary | Taxa | Data | What it is |", "|---|---|---|---|---|"]
    for slug, (t, taxa, data, what) in sorted(ROWS.items(), key=lambda x: x[0]):
        if t == k:
            out.append(f"| {cite(slug)} | {slug} | {taxa} | {data} | {what} |")
    out.append("")
out += ["## Not yet summarised", "",
 "On the curated list but without a summary (no open full text yet). Say",
 "so if a question depends on one of them; do not describe their findings.", "",
 "| Paper | Topic |", "|---|---|"]
for r in reg:
    if r["slug"] not in have:
        out.append(f"| [{r['cite']}](https://doi.org/{r['doi']}) | {r['content']} |")
(SK / "references" / "papers.md").write_text("\n".join(out) + "\n")
print(len(have), "summarised,", len(reg) - len(have), "listed as not yet summarised")
