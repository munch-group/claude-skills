"""Print every table in a JATS XML file as tab-separated rows (curation input only).
Usage: python3 -I xml_tables.py FILE.xml > FILE.tables.txt"""
import sys, xml.etree.ElementTree as ET
root = ET.parse(sys.argv[1]).getroot()
for tw in root.iter("table-wrap"):
    lab = tw.find("label"); cap = tw.find(".//caption")
    print("\n## " + " ".join(("".join(x.itertext()) for x in (lab, cap) if x is not None)).strip()[:300])
    for tr in tw.iter("tr"):
        print("\t".join(" ".join("".join(c.itertext()).split()) for c in tr if c.tag in ("td", "th")))
    for fn in tw.iter("table-wrap-foot"):
        print("FOOT: " + " ".join("".join(fn.itertext()).split()))
