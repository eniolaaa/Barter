"""Inline the Outside logo SVGs and UI icons into the launch film pages."""
import pathlib

here = pathlib.Path(__file__).parent


def svg(name):
    return (here / "assets" / name).read_text().strip()


def icon(body, stroke="currentColor", w=24):
    return (f'<svg viewBox="0 0 24 24" width="{w}" height="{w}" fill="none" stroke="{stroke}" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round">{body}</svg>')


ICONS = {
    "I_SEARCH": icon('<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>', "#262626"),
    "I_FILTER": icon('<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>', "#262626", 20),
    "I_CAL": icon('<rect x="3.5" y="5" width="17" height="15" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/>'),
    "I_CAL_W": icon('<rect x="3.5" y="5" width="17" height="15" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/>', "#fff"),
    "I_PIN": icon('<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>'),
    "I_HEART": icon('<path d="M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7.6 4.3 4.3 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10z"/>', "#fff"),
    "I_HEART_DARK": icon('<path d="M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7.6 4.3 4.3 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10z"/>', "#262626"),
    "I_BACK": icon('<path d="M15 5l-7 7 7 7"/>', "#262626"),
    "I_SHARE": icon('<path d="M12 15V4M8 8l4-4 4 4"/><path d="M5 12v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6"/>', "#262626"),
    "I_CLOSE": icon('<path d="M5 5l14 14M19 5L5 19"/>', "#262626", 28),
    "I_WALK": ('<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor"><circle cx="13" cy="4" r="2"/>'
               '<path d="M9.8 8.9L7 23h2.1l1.8-8 2.1 2v6h2v-7.5l-2.1-2 .6-3C14.8 12 16.8 13 19 13v-2c-1.9 0-3.5-1-4.3-2.4l-1-1.6'
               'c-.4-.6-1-1-1.7-1-.3 0-.5.1-.8.1L6 8.3V13h2V9.6l1.8-.7"/></svg>'),
    "STATUS": ('<svg viewBox="0 0 70 14" width="70" height="14"><g fill="#262626"><rect x="0" y="9" width="3" height="5" rx="1"/>'
               '<rect x="5" y="6" width="3" height="8" rx="1"/><rect x="10" y="3" width="3" height="11" rx="1"/><rect x="15" y="0" width="3" height="14" rx="1"/>'
               '<path d="M30 4.5a9 9 0 0 1 12 0l-1.4 1.5a7 7 0 0 0-9.2 0zM32.6 7.3a5.2 5.2 0 0 1 6.8 0L36 11z"/>'
               '<rect x="47" y="1" width="20" height="12" rx="3" fill="none" stroke="#262626" stroke-width="1.4"/><rect x="49" y="3" width="15" height="8" rx="1.5"/></g></svg>'),
}

for src in here.glob("*.template.html"):
    out = src.read_text().replace("{{WORDTYPE}}", svg("wordtype.svg")).replace("{{LOGOMARK}}", svg("logomark.svg"))
    for k, v in ICONS.items():
        out = out.replace("{{" + k + "}}", v)
    dst = here / src.name.replace(".template", "")
    dst.write_text(out)
    left = [p for p in ICONS if "{{" + p + "}}" in out]
    print("wrote", dst.name, "unfilled:", out.count("{{"))
