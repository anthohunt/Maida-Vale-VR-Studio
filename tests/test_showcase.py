"""Checks that keep the showcase README honest: local links resolve,
images exist and carry alt text, EN/FR stay in sync, SVGs parse,
and no private data slips into published files."""
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
READMES = [ROOT / "README.md", ROOT / "README.fr.md"]
LINK = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)\)")
PUBLISHED = [p for p in ROOT.rglob("*")
             if p.is_file() and p.suffix in {".md", ".svg"}
             and ".git" not in p.parts and "tests" not in p.parts
             and p.name not in {"audit-0212.md", "revue-0212.FINI.md"}]


def links(path):
    return LINK.findall(path.read_text(encoding="utf-8"))


@pytest.mark.parametrize("readme", READMES, ids=lambda p: p.name)
def test_local_links_and_images_exist(readme):
    for _, _, target in links(readme):
        if re.match(r"^(https?:|mailto:|#)", target):
            continue
        assert (readme.parent / target).exists(), f"{readme.name}: missing {target}"


@pytest.mark.parametrize("readme", READMES, ids=lambda p: p.name)
def test_images_have_alt_text(readme):
    for bang, alt, target in links(readme):
        if bang:
            assert len(alt.strip()) > 20, f"{readme.name}: weak alt text for {target}"


@pytest.mark.parametrize("readme", READMES, ids=lambda p: p.name)
def test_single_h1_and_language_switch(readme):
    text = readme.read_text(encoding="utf-8")
    assert len(re.findall(r"^# ", text, re.M)) == 1
    other = "README.fr.md" if readme.name == "README.md" else "README.md"
    assert f"]({other})" in text


def test_english_and_french_share_structure():
    en, fr = (r.read_text(encoding="utf-8") for r in READMES)
    assert len(re.findall(r"^## ", en, re.M)) == len(re.findall(r"^## ", fr, re.M))
    ext = lambda t: sorted({u.split("?")[0] for _, _, u in LINK.findall(t) if u.startswith("http")})
    assert ext(en) == ext(fr)


@pytest.mark.parametrize("svg", sorted(ROOT.glob("docs/*.svg")), ids=lambda p: p.name)
def test_svg_is_well_formed_and_titled(svg):
    root = ET.parse(svg).getroot()
    assert root.find("{http://www.w3.org/2000/svg}title") is not None


@pytest.mark.parametrize("path", PUBLISHED, ids=lambda p: str(p.relative_to(ROOT)))
def test_no_private_data(path):
    text = path.read_text(encoding="utf-8")
    assert not re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text), "e-mail address"
    assert not re.search(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", text), "IP address"
    assert not re.search(r"(/home/|/Users/|[A-Z]:\\\\)", text), "local path"
    assert not re.search(r"(api[_-]?key|secret|token|password)\s*[:=]", text, re.I), "credential"
    assert not re.search(r"\bdell\b", text, re.I), "vendor name"
