"""Read and verify BeeStack's retained manuscript without changing the live edition."""

from __future__ import annotations

import hashlib
import json
import os
import re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

# The published input set is fixed. Keep the witness outside the mutable project config.
_ARCHIVE_SHA256 = "7f178048ec26b0bafbe522822b3fbfbf0a1f875c85a10893e5df4b158481ba1b"
_PNG = re.compile(r"\]\(\.\./(figures/[A-Za-z0-9_./-]+\.png)\)")


def _sha(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def prepare_reader(base: Path, config: dict, out: Path, lua_filter: Path) -> tuple[str, dict]:
    """Bind the original manuscript and image paths to an independently verified edition."""
    snapshot = config.get("retained_snapshot")
    if not isinstance(snapshot, dict) or snapshot.get("inventory_sha256") != _ARCHIVE_SHA256:
        raise ValueError("Expected the retained BeeStack snapshot identity")
    names = config["files"]
    if len(names) != 18 or not all(n.startswith("resolved/") for n in names):
        raise ValueError("Expected the ordered retained sections")

    def path(name: str) -> Path:
        candidate = base / name
        if (
            candidate != candidate.resolve()
            or not candidate.is_relative_to(base)
            or not candidate.is_file()
        ):
            raise ValueError(f"Missing or indirect retained file {name}")
        return candidate

    sections = {n: path(n).read_bytes() for n in names}
    text = "\n\n".join(b.decode().strip() for b in sections.values()) + "\n"
    figures = sorted(set(_PNG.findall(text)))
    sources = {n: hashlib.sha256(b).hexdigest() for n, b in sections.items()}
    hashes = {n: _sha(path(n)) for n in ["references.bib", *figures]}
    identity = {k: v for k, v in snapshot.items() if k != "inventory_sha256"}
    inventory = {"snapshot": identity, "files": list((sources | hashes).items())}
    serialized = json.dumps(inventory, sort_keys=True, separators=(",", ":"))
    if hashlib.sha256(serialized.encode()).hexdigest() != _ARCHIVE_SHA256:
        raise ValueError("Retained identity, sections, bibliography or figures changed")

    def image_link(match: re.Match[str]) -> str:
        target = Path(os.path.relpath(base / match[1], out)).as_posix()
        return f"]({target})"

    version = snapshot["manuscript_version"]
    introduction = (
        f"Retained edition for package {snapshot['package_version']}, "
        f"manuscript {version}. Source revision {snapshot['source_commit']}.\n\n"
    )
    return introduction + _PNG.sub(image_link, text), {
        "title": config["paper"]["title"],
        "version": version,
        "development_version": config["paper"]["version"],
        "retained_snapshot": snapshot,
        "sources": sources,
        "bibliography": hashes["references.bib"],
        "config": _sha(path("config.yaml")),
        "crossref_filter": _sha(lua_filter),
    }


class _Targets(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: Counter[str] = Counter()
        self.fragments: Counter[str] = Counter()
        self.citations: Counter[str] = Counter()
        self.images: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if name := values.get("id"):
            self.ids[name] += 1
        href = values.get("href") or ""
        if tag == "a" and href.startswith("#"):
            self.fragments[href[1:]] += 1
        if tag == "img":
            self.images.append(values.get("src") or "")
        if cited := values.get("data-cites"):
            self.citations.update(cited.split())

    def handle_data(self, data: str) -> None:
        if "[@" in data:
            raise ValueError("Unprocessed citation in the retained HTML")


def verify_reader_html(markdown: str, output: Path) -> None:
    """Check every rendered citation, internal reference and original figure."""
    parser = _Targets()
    parser.feed(output.read_text(encoding="utf-8"))
    parser.close()
    keys = re.findall(r"(?<!\w)@([\w:-]+)", markdown)
    refs = Counter(key for key in keys if ":" in key)
    citations = Counter(key for key in keys if ":" not in key)
    # Pandoc can also add code-line permalink anchors. Check their targets
    # alongside the manuscript's named references, but count only citations here.
    linked_refs = {key: count for key, count in parser.fragments.items() if ":" in key}
    if parser.citations != citations or linked_refs != refs:
        raise ValueError("Retained citations or cross-references changed")
    for target in [*parser.fragments, *(f"ref-{key}" for key in citations)]:
        if parser.ids[target] != 1:
            raise ValueError(f"Missing or duplicate retained target {target}")
    expected = re.findall(r"\]\(([^)]+\.png)\)", markdown)
    if parser.images != expected or any(not (output.parent / src).is_file() for src in expected):
        raise ValueError("Missing or unexpected retained image")


def verify_reader(manifest: dict, metadata: dict, markdown: str, out: Path) -> None:
    """Require the correct edition, complete output inventory and rendered references."""
    if any(manifest.get(k) != v for k, v in metadata.items()):
        raise ValueError("Retained manifest identity or source mismatch")
    expected = {"_combined_manuscript.md"}
    for name in manifest["formats"]:
        if name in ("html", "pdf"):
            expected.add("manuscript." + name)
    if set(manifest["outputs"]) != expected or any(
        _sha(out / n) != manifest["outputs"][n] for n in expected
    ):
        raise ValueError("Retained output inventory mismatch")
    if (out / "_combined_manuscript.md").read_text(encoding="utf-8") != markdown:
        raise ValueError("Retained manuscript text mismatch")
    if "manuscript.html" in expected:
        verify_reader_html(markdown, out / "manuscript.html")
