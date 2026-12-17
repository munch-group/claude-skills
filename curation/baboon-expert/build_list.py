"""Build the baboon candidate list (markdown) from selected PMIDs."""
import json, time, urllib.parse, urllib.request, sys

SEL = {  # pmid: (section, status, note)
 # A overview
 "36980887": ("A", "core", "Review of baboon phylogenetic history"),
 "31711570": ("A", "core", "Review: social systems and species, incl. hybridisation"),
 "32619882": ("A", "maybe", "Morphological and palaeoecological view of divergence"),
 "11786995": ("A", "maybe", "Papionins as analogues for human evolution, incl. hybridisation"),
 # B genomes
 "30854422": ("B", "core", "Reference genome + WGS of all six species; admixture history"),
 "37262153": ("B", "core", "Your group: genome-wide coancestry, male-driven reticulation"),
 "33283855": ("B", "core", "Panubis1.0 long-read assembly"),
 "25234435": ("B", "core", "Nuclear loci; evolutionary and demographic history"),
 "32022848": ("B", "core", "Ancient baboon genome, southern Africa"),
 "35410131": ("B", "core", "Gorongosa (Mozambique) genomes vs other Papio"),
 "40579882": ("B", "core", "Mozambique baboons: hybridisation and genomic links"),
 "27140612": ("B", "core", "Exomes: dopamine pathway divergence, hamadryas vs anubis"),
 "28854642": ("B", "core", "Species-indicative Alu elements"),
 "28957465": ("B", "core", "Alu polymorphisms and population structure"),
 "29632618": ("B", "core", "Papio phylogeny from Alu polymorphisms"),
 "31788036": ("B", "core", "Alu sharing Papio-Theropithecus: intertwined ancestry"),
 "29560044": ("B", "maybe", "Lineage-specific Alu subfamilies in P. anubis genome"),
 # C mtDNA / Y
 "15085544": ("C", "core", "mtDNA phylogeny and systematics"),
 "15186814": ("C", "core", "mtDNA origin of hamadryas"),
 "15315692": ("C", "core", "Hamadryas phylogeography across the Red Sea"),
 "19389236": ("C", "core", "mtDNA phylogeography; introgression (correction: PMID 31684855)"),
 "19665055": ("C", "core", "Chacma mtDNA diversification"),
 "19918986": ("C", "core", "Introgression shapes mtDNA in southern Africa"),
 "23180628": ("C", "core", "Complete mitogenome phylogeny"),
 "25257698": ("C", "core", "Hamadryas out of Africa: how and when"),
 "24523566": ("C", "core", "Social systems and mtDNA variation"),
 "25970269": ("C", "core", "Pleistocene aridification and southern African genetic structure"),
 "33244782": ("C", "core", "New mitogenomic lineages"),
 "37767965": ("C", "core", "Ancient mitogenomes of mummified baboons (Adulis/Punt)"),
 "16508662": ("C", "core", "Low Y variation in Saudi hamadryas"),
 "37620368": ("C", "core", "Y-STRs recovered from WGS (Papio, Theropithecus)"),
 "25209564": ("C", "maybe", "Papionini mitogenomics (wider tribe)"),
 "15737392": ("C", "maybe", "Catarrhine divergence dates from mitogenomes"),
 "1313138": ("C", "maybe", "Papionini mtDNA phylogeny (early)"),
 "8042705": ("C", "maybe", "Papionini generic relationships (early)"),
 "33474109": ("C", "maybe", "Data note: anubis mitogenome, Gombe"),
 # D hybrid zones
 "11283975": ("D", "core", "Amboseli: immigration and hybridisation patterns"),
 "18363664": ("D", "core", "Amboseli: temporal change in hybridisation (genetic)"),
 "21988698": ("D", "core", "Amboseli: genetic structure of the hybrid zone"),
 "27145036": ("D", "core", "Amboseli: genome-wide ancestry from low-coverage WGS"),
 "35926022": ("D", "core", "Amboseli: selection against admixture"),
 "34866638": ("D", "maybe", "Amboseli: ancestry predicts male-female affiliation"),
 "38445762": ("D", "maybe", "Amboseli: ancestry does not predict fetal loss"),
 "22673655": ("D", "maybe", "Amboseli: genetic effects on mating success"),
 "18346122": ("D", "maybe", "Amboseli: hybrid ancestry and age at maturity"),
 "10342460": ("D", "core", "Awash: Alu insertion polymorphism in the hybrid zone"),
 "4201907": ("D", "maybe", "Awash: classic morphological hybrid-zone description"),
 "1746643": ("D", "maybe", "Awash: hamadryas-like males in anubis troops"),
 "21274900": ("D", "core", "Kafue: Kinda x grayfoot chacma hybridisation"),
 "33624366": ("D", "core", "Kafue: genome-wide ancestry and introgression"),
 "19236932": ("D", "core", "Kipunji: hybrid origin (mtDNA)"),
 "19295908": ("D", "core", "Kipunji: is Rungwecebus a baboon?"),
 "29343565": ("D", "core", "Kipunji-yellow baboon inverted introgression"),
 "43179459": ("D", "core", "Mozambique: genetic assignment of grayfoot chacma (non-invasive)"),
 "24935168": ("D", "maybe", "Phenotypic signatures of hybridisation (morphology)"),
 "16962160": ("D", "maybe", "Morphological signatures of hybridisation (morphology)"),
 "31010537": ("D", "maybe", "Gorongosa phenostructure (morphology)"),
 # E population genetics
 "31918472": ("E", "core", "Mikumi: nucleotide polymorphism, Ne, dispersal"),
 "12038539": ("E", "core", "Effective size of a wild population"),
 "12411607": ("E", "core", "Long-term population decline (hierarchical Bayesian)"),
 "11948217": ("E", "maybe", "Ne for loci with different modes of inheritance"),
 "16615216": ("E", "core", "Hamadryas: female-biased dispersal and gene flow"),
 "25466516": ("E", "core", "Guinea: sex-specific dispersal (fine-scale)"),
 "25864569": ("E", "core", "Guinea: female-biased dispersal"),
 "29614097": ("E", "core", "Guinea: disrupted dispersal, protected vs threatened"),
 "42800823": ("E", "core", "Guinea: landscape genetics, agriculture and connectivity"),
 "26890431": ("E", "maybe", "Guinea: maternal kin bias (relatedness)"),
 "35216670": ("E", "maybe", "Amboseli: inbreeding avoidance"),
 "19553936": ("E", "maybe", "Selection on DARC (malaria resistance) in wild baboons"),
 "17053068": ("E", "maybe", "Ancient polymorphism in MHC-DQA1 regulatory region"),
 "27098910": ("E", "maybe", "Method: genome-wide sequencing from non-invasive samples"),
 "29386638": ("E", "maybe", "Method: methylation-based enrichment of faecal DNA"),
 # F colony
 "30926611": ("F", "core", "100 high-coverage genomes, SNPRC pedigree colony"),
 "32804933": ("F", "core", "Germline mutation rate, baboon vs human"),
 "35325119": ("F", "core", "Crossover and non-crossover recombination"),
 "38959276": ("F", "core", "Global and local ancestry in the colony"),
 "41288392": ("F", "core", "Reassessment of colony ancestry"),
 "10936045": ("F", "core", "Genetic linkage map (microsatellites)"),
 "16697552": ("F", "core", "Second-generation linkage map"),
 "8530033": ("F", "maybe", "Early linkage mapping"),
 "34490042": ("F", "maybe", "Colony WGS: RBFOX1 and seizure risk (biomedical)"),
}
TITLES = {"A": "Overview and reviews", "B": "Whole genomes, reference assemblies, phylogenomics",
          "C": "mtDNA, Y chromosome and phylogeography",
          "D": "Hybrid zones and admixture", "E": "Population genetics, dispersal and structure",
          "F": "Captive colony genomics"}

ids = list(SEL)
p = {"db": "pubmed", "id": ",".join(ids), "retmode": "json", "tool": "litscreen"}
with urllib.request.urlopen("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?"
                            + urllib.parse.urlencode(p), timeout=60) as r:
    res = json.load(r)["result"]


def surname(name):
    parts = name.split()
    return " ".join(parts[:-1]) if len(parts) > 1 else name


out = {k: {"core": [], "maybe": []} for k in TITLES}
n = {"core": 0, "maybe": 0}
for pid, (sec, st, note) in SEL.items():
    s = res[pid]
    au = [a["name"] for a in s["authors"] if a.get("authtype") == "Author"] or [a["name"] for a in s["authors"]]
    if len(au) == 1:
        cite = surname(au[0])
    elif len(au) == 2:
        cite = f"{surname(au[0])} and {surname(au[1])}"
    else:
        cite = f"{surname(au[0])} et al."
    year = s["pubdate"][:4]
    doi = next((a["value"] for a in s["articleids"] if a["idtype"] == "doi"), "")
    pmc = any(a["idtype"] == "pmc" for a in s["articleids"])
    link = f"https://doi.org/{doi}" if doi else f"https://pubmed.ncbi.nlm.nih.gov/{pid}/"
    out[sec][st].append((year, f"| [{cite}, {year}]({link}) | {s['source']} | {note} | {'yes' if pmc else ''} |"))
    n[st] += 1

lines = ["# Baboon-expert: candidate papers for approval", "",
         f"{n['core']} core and {n['maybe']} maybe. Source: PubMed searches, December 2026.",
         "\"Open\" = full text in PubMed Central (can be read in full); otherwise abstract only unless you supply the PDF.", ""]
for k, t in TITLES.items():
    lines += [f"## {k}. {t}", ""]
    for st in ("core", "maybe"):
        if out[k][st]:
            lines += [f"**{st.capitalize()}**", "", "| Paper | Journal | Content | Open |", "|---|---|---|---|"]
            lines += [r for _, r in sorted(out[k][st])] + [""]
open("baboon-candidates.md", "w").write("\n".join(lines))
print(n, file=sys.stderr)
