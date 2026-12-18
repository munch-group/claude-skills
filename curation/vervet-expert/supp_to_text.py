#!/usr/bin/env python3
"""Convert supplementary files in private/supp/<slug>/ to plain text.

Usage: ~/.venvs/curation/bin/python -I supp_to_text.py [SLUG ...]
(no SLUG = all). Writes <file>.txt next to each docx/doc-less/xlsx/xls/
pdf/csv/pptx file and unpacks ZIPs first. Tables become tab-separated rows.
Needs: pypdf, pdfminer.six, python-docx, openpyxl, xlrd, python-pptx.
"""
import os, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "private", "supp")


def docx_text(p):
    import docx
    d = docx.Document(p)
    out = [para.text for para in d.paragraphs]
    for t in d.tables:
        out.append("")
        for row in t.rows:
            out.append("\t".join(c.text.strip().replace("\n", " ") for c in row.cells))
    return "\n".join(out)


def xlsx_text(p):
    import openpyxl
    wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
    out = []
    for ws in wb.worksheets:
        out.append(f"### sheet: {ws.title}")
        for row in ws.iter_rows(values_only=True):
            if any(v is not None for v in row):
                out.append("\t".join("" if v is None else str(v) for v in row))
    return "\n".join(out)


def xls_text(p):
    import xlrd
    wb = xlrd.open_workbook(p)
    out = []
    for ws in wb.sheets():
        out.append(f"### sheet: {ws.name}")
        for i in range(ws.nrows):
            out.append("\t".join(str(v) for v in ws.row_values(i)))
    return "\n".join(out)


def pdf_text(p):
    try:
        from pypdf import PdfReader
        t = "\n".join(pg.extract_text() or "" for pg in PdfReader(p).pages)
        if len(t.strip()) > 200:
            return t
    except Exception:
        pass
    from pdfminer.high_level import extract_text
    return extract_text(p)


def pptx_text(p):
    from pptx import Presentation
    out = []
    for i, s in enumerate(Presentation(p).slides, 1):
        out.append(f"### slide {i}")
        for sh in s.shapes:
            if sh.has_text_frame:
                out.append(sh.text_frame.text)
            if getattr(sh, "has_table", False) and sh.has_table:
                for r in sh.table.rows:
                    out.append("\t".join(c.text for c in r.cells))
    return "\n".join(out)


CONV = {".docx": docx_text, ".xlsx": xlsx_text, ".xls": xls_text,
        ".pdf": pdf_text, ".pptx": pptx_text}


def convert(d):
    for name in sorted(os.listdir(d)):
        p = os.path.join(d, name)
        if name.lower().endswith(".zip"):
            with zipfile.ZipFile(p) as z:
                for m in z.namelist():
                    base = os.path.basename(m)
                    if base and ".." not in m and not m.startswith("/"):
                        open(os.path.join(d, "zip_" + base), "wb").write(z.read(m))
    for name in sorted(os.listdir(d)):
        ext = os.path.splitext(name)[1].lower()
        p = os.path.join(d, name)
        if ext in CONV and not os.path.exists(p + ".txt"):
            try:
                open(p + ".txt", "w").write(CONV[ext](p))
                print("  ok", name)
            except Exception as e:
                print("  FAILED", name, type(e).__name__, e)
        elif ext == ".doc":
            print("  skip (old .doc, needs antiword/libreoffice):", name)


def main(slugs):
    for s in slugs or sorted(os.listdir(ROOT)):
        print(s)
        convert(os.path.join(ROOT, s))


if __name__ == "__main__":
    main(sys.argv[1:])
