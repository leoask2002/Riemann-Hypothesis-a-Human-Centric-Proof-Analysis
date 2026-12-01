"""Join the readable proof, its printed source folios and the complete offline source archive."""
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

from pypdf import PdfReader, PdfWriter, apply_configuration
from pypdf.constants import PageLabelStyle
from pypdf.generic import ArrayObject, DictionaryObject, FloatObject, NameObject, NullObject, NumberObject, TextStringObject

EDITION = Path(__file__).resolve().parent
BUILD = EDITION / ".build"
STEM = "proof-comprehension-iteration-5"
PIN = "40e56bab026552e089d7afcfeff08d2defb9c005"
PREFIX = "/leanprover-community/riemann-hypothesis/blob/" + PIN + "/"


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def attach(writer, source, name, description):
    asset = writer.add_attachment(name, source.read_bytes())
    asset.description = TextStringObject(description)
    asset.subtype = NameObject("/application/zip")
    asset.size = NumberObject(source.stat().st_size)


def source_target(address):
    url = urlsplit(address)
    path = unquote(url.path)
    if url.hostname != "github.com" or not path.startswith(PREFIX + "src/") or not path.endswith(".lean"):
        return None
    key = path[len(PREFIX):]
    label = re.fullmatch(r"L(\d+)(?:-L\d+)?", url.fragment)
    return key + ("#L" + label[1] if label else "")


def relink(writer, locations, line_y, main_pages):
    count = 0
    for page in writer.pages[:main_pages]:
        for reference in page.get("/Annots", []):
            annotation = reference.get_object()
            action = annotation.get("/A")
            if not action or action.get("/S") != "/URI":
                continue
            key = source_target(str(action.get("/URI")))
            if key is None:
                continue
            if key not in locations:
                raise ValueError("Missing printed Lean location: " + key)
            page_index = locations[key]
            target = writer.pages[main_pages + page_index].indirect_reference
            position = ArrayObject([target, NameObject("/Fit")])
            if key in line_y:
                position = ArrayObject([target, NameObject("/XYZ"), NullObject(),
                                        FloatObject(line_y[key] + 10), NullObject()])
            annotation[NameObject("/A")] = DictionaryObject({
                NameObject("/S"): NameObject("/GoTo"),
                NameObject("/D"): position,
            })
            count += 1
    if not count:
        raise ValueError("No citations were localized")
    return count


def main():
    folios = BUILD / "folios"
    lookup = json.loads((folios / "source-locations.json").read_text(encoding="utf-8"))
    reader_path = BUILD / "reader" / (STEM + ".pdf")
    folio_pdf = folios / "source-folios.pdf"
    full_source = BUILD / "formal/formal-proof-sources.zip"
    citation_source = folios / "sources.zip"
    store = BUILD / "delivery"
    store.mkdir(parents=True, exist_ok=True)
    printed = store / "iteration-5-print-and-source-folios.pdf"
    target = EDITION.parent / (STEM + ".pdf")
    working = store / "complete.partial.pdf"
    text = PdfReader(reader_path)
    n = len(text.pages)
    writer = PdfWriter(clone_from=text)
    writer.append(folio_pdf, import_outline=False)
    total = len(writer.pages)
    writer.set_page_label(0, n-1, PageLabelStyle.DECIMAL, start=1)
    writer.set_page_label(n, total-1, PageLabelStyle.DECIMAL, prefix="S", start=1)
    appendix = writer.add_outline_item("Appendix S. Complete source of the cited modules", n, is_open=False)
    for module in lookup["modules"]:
        name = module["path"].removeprefix("src/")
        writer.add_outline_item(name, n + module["first_page_index"], parent=appendix, is_open=False)
    localized = relink(writer, lookup["page_index"], lookup.get("line_y", {}), n)
    attach(writer, citation_source, "cited-lean-modules.zip", "Byte-exact UTF-8 files from the printed source folios.")
    with printed.open("wb") as out:
        writer.write(out)
    writer.close()
    del writer
    # The compact printing copy is a byte-for-byte prefix of the complete edition.
    writer = PdfWriter(str(printed), incremental=True)
    attach(writer, full_source, "formal-proof-sources.zip", "Full formal project, pinned imported libraries and offline source lookup.")
    with working.open("wb") as out:
        writer.write(out)
    writer.close()
    del writer
    doc = PdfReader(working)
    if len(doc.pages) != total or doc.page_labels[n] != "S1":
        raise ValueError("Folio pagination did not survive PDF assembly")
    for name, asset in [("formal-proof-sources.zip", full_source), ("cited-lean-modules.zip", citation_source)]:
        with apply_configuration(maximum_declared_stream_length=full_source.stat().st_size):
            copies = doc.attachments[name]
        if len(copies) != 1 or hashlib.sha256(copies[0]).hexdigest() != digest(asset):
            raise ValueError("Embedded source differs from its validated archive: " + name)
        del copies
    del doc
    working.replace(target)
    receipt = {"file": target.name, "main_pages": n, "source_pages": total-n,
               "total_pages": total, "modules": len(lookup["modules"]),
               "source_lines": sum(m["source_lines"] for m in lookup["modules"]),
               "localized_link_annotations": localized, "bytes": target.stat().st_size,
               "sha256": digest(target), "archive_sha256": digest(full_source)}
    (store / "edition-receipt.json").write_text(json.dumps(receipt, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(receipt))


if __name__ == "__main__":
    main()
