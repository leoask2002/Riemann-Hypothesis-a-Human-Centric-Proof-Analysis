"""Build a continuous Markdown reader and a deterministic source bundle."""
import hashlib
import json
import re
import zipfile
from pathlib import Path

EDITION = Path(__file__).resolve().parents[1]
OUT = EDITION.parent
STEM = "proof-comprehension-iteration-2"
MARKDOWN = OUT / (STEM + ".md")
BUNDLE = OUT / (STEM + ".zip")
LINK = re.compile(r"(\[[^\]\n]*\])\(([^)\s]+)\)")


def make_book(pages):
    sources = [p for p in pages if p.startswith("chapters/")]
    page_to_source = {v: k for k, v in pages.items()}
    slugs = {p: "part-" + Path(p).stem.split("-")[0] for p in sources}
    names = {p: (EDITION / p).read_text(encoding="utf-8").splitlines()[0][2:] for p in sources}
    parts = ["# Reading the Alpöge–Claude argument", "",
             "An expert reading edition of the pinned classical RH and Dirichlet GRH formalization. "
             "23 November 2026. The companion repository supplies the course, evidence registers, checks and separate final examination.",
             "", "## Contents", ""]
    parts.extend(f"- [{names[p]}](#{slugs[p]})" for p in sources)
    parts.extend(["", f"[Course and source bundle]({EDITION.name}/README.md)", ""])
    for source in sources:
        source_path = EDITION / source
        body = source_path.read_text(encoding="utf-8")
        body = body.split("\n", 1)[1]
        def resolve_link(match):
            label, url = match.groups()
            if url.startswith("[workspace reference]"):
                dest = page_to_source.get(url.split("/")[-1])
                if not dest:
                    return match.group()
            elif not url.startswith(("#", "http:", "https:")) and Path(url).suffix in {
                    ".md", ".html", ".csv", ".tsv", ".py", ".json"}:
                target = (source_path.parent / url).resolve()
                if not target.is_relative_to(EDITION) or not target.is_file():
                    raise ValueError(f"{source} has an unresolved local link to {url}")
                dest = target.relative_to(EDITION).as_posix()
            else:
                return match.group()
            return f"{label}(#{slugs[dest]})" if dest in slugs else f"{label}({EDITION.name}/{dest})"
        body = LINK.sub(resolve_link, body)
        parts.extend([f'<a id="{slugs[source]}"></a>', "", f"# {names[source]}", "",
                      body.strip(), "", "[Back to contents](#contents)", ""])
    return "\n".join(parts).encode("utf-8")


def main():
    pages = json.loads((EDITION / "checks/notion-pages.json").read_text(encoding="utf-8"))
    book = make_book(pages)
    MARKDOWN.write_bytes(book)
    members = {MARKDOWN.name: book}
    for path in sorted(EDITION.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts or path.suffix == ".pyc":
            continue
        relative = path.relative_to(OUT).as_posix()
        members[relative] = path.read_bytes()
    checksums = [f"{hashlib.sha256(data).hexdigest()}  {name}" for name, data in sorted(members.items())]
    members["SHA256SUMS.txt"] = ("\n".join(checksums)+"\n").encode()
    with zipfile.ZipFile(BUNDLE, "w") as handle:
        for name, data in sorted(members.items()):
            entry = zipfile.ZipInfo(name, date_time=(2026, 11, 23, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            handle.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(BUNDLE) as handle:
        assert handle.testzip() is None
        assert all(handle.read(k) == v for k, v in members.items())
    print(json.dumps({"chapters": sum(p.startswith("chapters/") for p in pages),
                      "book_bytes": len(book), "archive_members": len(members),
                      "archive_bytes": BUNDLE.stat().st_size,
                      "archive_sha256": hashlib.sha256(BUNDLE.read_bytes()).hexdigest()}, indent=2))


if __name__ == "__main__":
    main()
