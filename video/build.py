"""Inline the Outside logo SVGs into the launch film pages."""
import pathlib

here = pathlib.Path(__file__).parent


def svg(name):
    return (here / "assets" / name).read_text().strip()


for src in here.glob("*.template.html"):
    out = src.read_text().replace("{{WORDTYPE}}", svg("wordtype.svg")).replace("{{LOGOMARK}}", svg("logomark.svg"))
    dst = here / src.name.replace(".template", "")
    dst.write_text(out)
    print("wrote", dst.name)
