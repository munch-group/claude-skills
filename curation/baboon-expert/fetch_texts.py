"""Fetch open full texts into private/ and convert all sources to private/<slug>.txt.

Sources, in order of preference per paper:
  1. private/<slug>.pdf supplied by Kasper (published version)
  2. PubMed Central via Europe PMC full-text XML (published or author manuscript)
  3. a legal open copy listed in OA_COPIES (repository or publisher open version)
Writes private/sources.tsv with the source used for each paper. Everything in
private/ is git-ignored: full texts never go in the repo.
Run with a Python that has pypdf installed.
"""
import csv, re, sys, time, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRIV = HERE / "private"
UA = {"User-Agent": "Mozilla/5.0 (literature curation)"}
OA_COPIES = {  # slug: (url, version) found via OpenAlex, December 2026
    "elton-2020-biogeography": ("https://durham-repository.worktribe.com/file/1304835/1/Accepted%20Journal%20Article", "accepted manuscript"),
    "lawson-handley-2006-ychrom": ("https://www.nature.com/articles/6800803.pdf", "published"),
    "disotell-1992-papionini": ("https://academic.oup.com/mbe/article-pdf/9/1/1/11167915/1DISO.PDF", "published"),
    "storz-2002-decline": ("https://academic.oup.com/mbe/article-pdf/19/11/1981/23453154/mbev_19_11_1981.pdf", "published"),
    "storz-2002-ne": ("https://digitalcommons.unl.edu/cgi/viewcontent.cgi?article=1016&context=bioscistorz", "submitted manuscript"),
    "storz-2001-inheritance": ("https://digitalcommons.unl.edu/context/bioscistorz/article/1034/viewcontent", "submitted manuscript"),
    "martinez-2019-gorongosa": ("https://ora.ox.ac.uk/objects/uuid:6893f64d-5e14-4589-8a2e-161fd189bfad", "repository copy"),
    "cox-2006-linkage": ("https://www.sciencedirect.com/science/article/pii/S0888754306001017/pdf", "published"),
    "ferreira-da-silva-2026-mozambique": ("https://link.springer.com/content/pdf/10.1007/s10329-026-01309-5.pdf", "published"),
}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read(), r.headers.get("Content-Type", "")


def pdf_text(path):
    import pypdf, logging
    logging.disable(logging.CRITICAL)
    try:
        r = pypdf.PdfReader(str(path))
        text = "\n\n".join((p.extract_text() or "") for p in r.pages)
        if len(text) > 3000:
            return text
    except Exception:  # noqa: BLE001
        pass
    from pdfminer.high_level import extract_text  # fallback for PDFs pypdf cannot parse
    return extract_text(str(path))


def get_pmc(pmcid):
    """JATS XML from NCBI PMC (efetch), falling back to Europe PMC; retries with backoff."""
    urls = [f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmcid}&tool=litscreen",
            f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"]
    last = None
    for attempt in range(3):
        for u in urls:
            try:
                xml, _ = get(u)
                if b"<body" in xml:
                    return xml
                last = "no <body> in XML"
            except Exception as e:  # noqa: BLE001
                last = e
            time.sleep(1.5)
        time.sleep(5 * (attempt + 1))
    raise ValueError(f"PMC fetch failed: {last}")


SKIP_SEC = re.compile(r"^(references|literature cited|acknowledg|author contributions|competing|funding|data availability|supplementary)", re.I)


def jats_text(xml):
    root = ET.fromstring(xml)
    art = root.find(".//article")
    root = art if art is not None else root
    out = []
    title = root.find(".//article-meta//article-title")
    if title is not None:
        out.append("TITLE: " + "".join(title.itertext()).strip())
    ab = root.find(".//abstract")
    if ab is not None:
        out.append("ABSTRACT: " + " ".join("".join(ab.itertext()).split()))

    def walk(sec, depth):
        t = sec.find("title")
        name = "".join(t.itertext()).strip() if t is not None else ""
        if name and SKIP_SEC.match(name):
            return
        if name:
            out.append("\n" + "#" * (depth + 1) + " " + name)
        for ch in sec:
            if ch.tag == "p":
                out.append(" ".join("".join(ch.itertext()).split()))
            elif ch.tag == "sec":
                walk(ch, depth + 1)
            elif ch.tag in ("fig", "table-wrap"):
                cap = ch.find(".//caption")
                if cap is not None:
                    out.append("[" + ch.tag + "] " + " ".join("".join(cap.itertext()).split()))
    body = root.find(".//body")
    if body is not None:
        for sec in body:
            if sec.tag == "sec":
                walk(sec, 1)
            elif sec.tag == "p":
                out.append(" ".join("".join(sec.itertext()).split()))
    return "\n".join(out)


rows = list(csv.DictReader(open(HERE / "papers.tsv"), delimiter="\t"))
REDO = "--redo" in sys.argv
PREV = {}
if (PRIV / "sources.tsv").exists():
    PREV = {r["slug"]: r["source"] for r in csv.DictReader(open(PRIV / "sources.tsv"), delimiter="\t")}
log = []
for r in rows:
    slug, pmcid = r["slug"], r["pmcid"]
    pdf, txt = PRIV / f"{slug}.pdf", PRIV / f"{slug}.txt"
    src = ""
    if txt.exists() and len(txt.read_text()) > 3000 and not REDO:
        prev = PREV.get(slug, "")
        if prev and not prev.startswith(("FAILED", "missing")):
            log.append((slug, prev)); continue
    try:
        if pdf.exists():
            txt.write_text(pdf_text(pdf)); src = "pdf supplied (published)"
        elif pmcid:
            xml = get_pmc(pmcid)
            (PRIV / f"{slug}.xml").write_bytes(xml)
            text = jats_text(xml)
            if len(text) < 3000:
                raise ValueError("PMC XML has no body text")
            txt.write_text(text); src = f"PMC {pmcid}"
            time.sleep(0.3)
        elif slug in OA_COPIES:
            url, version = OA_COPIES[slug]
            data, ctype = get(url)
            if not data.startswith(b"%PDF"):
                raise ValueError(f"not a PDF ({ctype})")
            pdf.write_bytes(data)
            txt.write_text(pdf_text(pdf)); src = f"open copy: {version}"
    except Exception as e:  # noqa: BLE001
        src = f"FAILED: {e}"[:120]
    if src and not src.startswith("FAILED"):
        n = len(txt.read_text())
        if n < 3000:
            src = f"FAILED: text too short ({n} chars)"
    log.append((slug, src or "missing: needs PDF"))
    print(f"{slug:36} {src or 'missing: needs PDF'}", flush=True)

with open(PRIV / "sources.tsv", "w") as f:
    f.write("slug\tsource\n" + "".join(f"{s}\t{v}\n" for s, v in log))
print(sum(1 for _, v in log if not v.startswith(("FAILED", "missing"))), "of", len(log), "have text", file=sys.stderr)
