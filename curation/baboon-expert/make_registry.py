"""Build papers.tsv: one row per approved paper with a stable slug, DOI, PMCID and
full-text source. Slugs name both the PDF in private/ and the summary file."""
import json, re, urllib.request, urllib.parse
SLUG = {  # DOI -> slug (first-author-year-keyword)
"10.7554/eLife.50989":"fischer-2019-review","10.3390/genes14030614":"kopp-2023-review",
"10.1002/ajpa.10021":"jolly-2001-papionins","10.1016/j.jhevol.2020.102799":"elton-2020-biogeography",
"10.1002/ajpa.22618":"boissinot-2014-nuclear","10.1073/pnas.1525530113":"bergey-2016-dopamine",
"10.1093/gbe/evx184":"steely-2017-alu-structure","10.1093/gbe/evx130":"walker-2017-alu-species",
"10.1186/s13100-018-0118-3":"jordan-2018-alu-phylogeny","10.1126/sciadv.aau6947":"rogers-2019-genomes",
"10.1186/s13100-019-0187-y":"walker-2019-alu-gelada","10.1093/gigascience/giaa134":"batra-2020-assembly",
"10.1093/gbe/evaa019":"mathieson-2020-ancient","10.1186/s12862-022-01999-7":"santander-2022-gorongosa",
"10.1126/science.abn8153":"sorensen-2023-coancestry","10.1002/ajpa.70082":"caldon-2025-mozambique",
"10.1186/s13100-018-0115-6":"steely-2018-alu-subfamilies","10.1002/ajpa.10340":"newman-2004-mtdna",
"10.1016/j.ympev.2003.12.014":"wildman-2004-hamadryas","10.1111/j.1365-294X.2004.02288.x":"winney-2004-redsea",
"10.1038/sj.hdy.6800803":"lawson-handley-2006-ychrom","10.1016/j.ympev.2009.07.038":"sithaldeen-2009-chacma",
"10.1186/1471-2148-9-83":"zinner-2009-phylogeography","10.1002/ajpa.21209":"keller-2010-southern",
"10.1002/ajpa.22185":"zinner-2013-mitogenomes","10.1007/s10764-013-9725-5":"kopp-2014-social-mtdna",
"10.1016/j.jhevol.2014.08.003":"kopp-2014-outofafrica","10.1371/journal.pone.0123207":"sithaldeen-2015-aridification",
"10.1002/ajpa.24186":"roos-2021-mitolineages","10.7554/eLife.87513":"grathwol-2023-mummies",
"10.1038/s41598-023-40931-x":"mutti-2023-ystr","10.1093/oxfordjournals.molbev.a040700":"disotell-1992-papionini",
"10.1002/ajpa.1330940105":"disotell-1994-papionini","10.1016/j.jhevol.2004.11.007":"raaum-2005-catarrhine",
"10.1186/s12862-014-0176-1":"liedigk-2014-papionini","10.1080/23802359.2018.1437813":"roos-2018-gombe",
"10.1007/978-1-4419-7403-7_7":"zinner-2011-voyagers","10.2982/028.104.0111":"zinner-2015-eastafrica",
"10.1002/(SICI)1096-8644(199905)109:1<1::AID-AJPA1>3.0.CO;2-X":"szmulewicz-1999-awash-alu",
"10.1002/ajp.1":"alberts-2001-amboseli","10.1111/j.1365-294X.2008.03723.x":"tung-2008-amboseli",
"10.1016/j.ympev.2009.02.004":"burrell-2009-kipunji","10.1371/journal.pone.0004859":"zinner-2009-kipunji",
"10.1002/ajp.20896":"jolly-2011-kafue","10.1111/j.1365-294X.2011.05302.x":"charpentier-2012-amboseli",
"10.1111/mec.13684":"wall-2016-amboseli","10.1098/rsbl.2017.0729":"zinner-2018-kipunji",
"10.1111/mec.15858":"chiou-2021-kafue","10.1126/science.abm4917":"vilgalys-2022-selection",
"10.1007/s10329-026-01309-5":"ferreira-da-silva-2026-mozambique","10.1159/000155536":"nagel-1973-awash",
"10.1002/ajpa.1330860304":"phillips-conroy-1991-awash-males","10.1016/j.jhevol.2006.07.009":"ackermann-2006-morphology",
"10.1111/j.1365-294X.2008.03724.x":"charpentier-2008-maturity","10.1086/665993":"tung-2012-mating",
"10.1016/j.jhevol.2014.05.004":"ackermann-2014-phenotype","10.1016/j.jhevol.2019.01.007":"martinez-2019-gorongosa",
"10.1016/j.anbehav.2021.07.009":"fogel-2021-affiliation","10.1002/ajpa.24686":"fogel-2023-fetalloss",
"10.1002/ajpa.1330710309":"phillips-conroy-1986-awash","10.1023/A:1026367307470":"jolly-1997-intergeneric",
"10.1098/rsbl.2009.0741":"roberts-2010-kipunji","10.1016/j.jhevol.2016.02.007":"eichel-2016-nasal",
"10.1002/(SICI)1098-2345(1996)38:2<157::AID-AJP4>3.0.CO;2-Y":"rogers-1996-mikumi",
"10.1093/oxfordjournals.molbev.a004022":"storz-2002-decline","10.1111/j.0014-3820.2002.tb01392.x":"storz-2002-ne",
"10.1098/rspb.2005.3257":"hammond-2006-dispersal","10.1002/ajp.22415":"kopp-2015-guinea-dispersal",
"10.1016/j.jhevol.2014.10.019":"stadele-2015-hamadryas-dispersal","10.1371/journal.pone.0194189":"ferreira-da-silva-2018-guinea",
"10.1038/s41437-026-00880-3":"pizzigalli-2026-guinea-landscape","10.1093/jhered/92.6.497":"storz-2001-inheritance",
"10.1038/nature08149":"tung-2009-darc","10.1534/genetics.116.187492":"snyder-mackler-2016-noninvasive",
"10.1002/ajp.22537":"stadele-2016-hamadryas-kin","10.1038/s41598-018-20427-9":"chiou-2018-fecal-enrichment",
"10.1016/j.cub.2022.01.082":"galezo-2022-inbreeding","10.1006/geno.2000.6245":"rogers-2000-linkage",
"10.1016/j.ygeno.2006.03.020":"cox-2006-linkage","10.1101/gr.247122.118":"robinson-2019-colony",
"10.1371/journal.pbio.3000838":"wu-2020-mutation","10.1093/gbe/evac040":"wall-2022-recombination",
"10.1371/journal.pone.0305157":"kendall-2024-colony-ancestry","10.1002/ajp.70096":"mercuri-2025-colony-ancestry",
"10.1006/geno.1995.1138":"rogers-1995-linkage","10.3389/fgene.2021.714282":"kos-2021-seizure",
"10.1023/A:1021402730111":"jolly-2003-testis","10.1159/000362545":"winder-2014-ranges",
"10.1016/j.jhevol.2018.04.012":"gilbert-2018-fossils","10.1016/j.jhevol.2020.102819":"jolly-2020-philopatry",
}
t = open("candidates.md").read()
rows = re.findall(r"^\| \[([^\]]+)\]\(https://doi.org/(.+?)\) \| ([^|]+) \| ([^|]+) \| ([^|]*) \|", t, re.M)
assert len(rows) == len(SLUG) == len(set(SLUG.values())), (len(rows), len(SLUG))
dois = [r[1] for r in rows]
pmc = {}
for k in range(0, len(dois), 50):
    q = urllib.parse.urlencode({"ids": ",".join(dois[k:k+50]), "format": "json", "tool": "litscreen"})
    with urllib.request.urlopen("https://www.ncbi.nlm.nih.gov/pmc/utils/idconv/v1.0/?" + q, timeout=60) as r:
        for rec in json.load(r)["records"]:
            if rec.get("pmcid"):
                pmc[rec["doi"].lower()] = (str(rec.get("pmid", "")), rec["pmcid"])
with open("papers.tsv", "w") as f:
    f.write("slug\tcite\tdoi\tpmid\tpmcid\tjournal\tcontent\n")
    for cite, doi, jour, content, _ in rows:
        pmid, pmcid = pmc.get(doi.lower(), ("", ""))
        f.write("\t".join([SLUG[doi], cite, doi, pmid, pmcid, jour.strip(), content.strip()]) + "\n")
print(len(rows), "papers,", sum(1 for d in dois if d.lower() in pmc), "with PMCID")
