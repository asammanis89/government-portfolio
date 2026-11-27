"""
Generates the logo set for the 10 portfolio apps.

For every app it writes, into brand/logos/<slug>/:
  icon.svg          512x512 app icon / favicon (rounded square, gradient, unique glyph)
  logo.svg          horizontal logo for light backgrounds (icon + wordmark + tagline)
  logo-on-dark.svg  same layout for dark backgrounds
  wordmark-on-dark.svg  wordmark only, white/accent (for app sidebars)

Wordmarks are converted to SVG paths with fontTools from Plus Jakarta Sans (OFL-1.1),
so the files render identically everywhere without the font installed.
Run:  python -I brand/build_logos.py
"""
from __future__ import annotations

import pathlib
from xml.sax.saxutils import escape

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = pathlib.Path(__file__).resolve().parent
FONT_DIR = ROOT.parent / "projects" / "01-simpeg-lite" / "node_modules" / "@fontsource" / "plus-jakarta-sans" / "files"
OUT = ROOT / "logos"

FONTS = {
    800: TTFont(FONT_DIR / "plus-jakarta-sans-latin-800-normal.woff"),
    600: TTFont(FONT_DIR / "plus-jakarta-sans-latin-600-normal.woff"),
}


def text_path(text: str, size: float, x: float, baseline: float, weight: int = 800, tracking: float = 0.0) -> tuple[str, float]:
    """Returns (svg path data, advance width in px) for `text` set at `size` px."""
    font = FONTS[weight]
    glyph_set = font.getGlyphSet()
    cmap = font.getBestCmap()
    scale = size / font["head"].unitsPerEm
    pen = SVGPathPen(glyph_set)
    cursor = x
    for ch in text:
        name = cmap.get(ord(ch))
        if name is None:
            continue
        glyph = glyph_set[name]
        glyph.draw(TransformPen(pen, (scale, 0, 0, -scale, cursor, baseline)))
        cursor += glyph.width * scale + tracking
    return pen.getCommands(), cursor - x


# ---------------------------------------------------------------------------
# App definitions: colours + glyph drawn in a 512x512 box.
#   c1 = gradient start (lighter), c2 = gradient end (darker), ac = accent
# ---------------------------------------------------------------------------
APPS = [
    dict(
        slug="01-simpeg-lite", words=("SIMPEG", "Lite"), gap=30, tagline="Sistem Informasi Kepegawaian",
        c1="#2563A8", c2="#0D2240", ac="#E0A526",
        glyph="""
  <rect x="104" y="146" width="288" height="220" rx="32" fill="#fff"/>
  <rect x="216" y="164" width="64" height="14" rx="7" fill="{c2}" opacity=".25"/>
  <circle cx="186" cy="244" r="34" fill="{c1}"/>
  <path d="M132 336a54 48 0 0 1 108 0z" fill="{c1}"/>
  <rect x="262" y="222" width="100" height="16" rx="8" fill="{c2}"/>
  <rect x="262" y="254" width="74" height="14" rx="7" fill="{c2}" opacity=".35"/>
  <rect x="262" y="282" width="88" height="14" rx="7" fill="{c2}" opacity=".35"/>
  <circle cx="378" cy="352" r="60" fill="{ac}" stroke="{c2}" stroke-width="14"/>
  <path d="M350 352l20 20 36-40" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>""",
    ),
    dict(
        slug="02-laporwarga", words=("Lapor", "Warga"), tagline="Pengaduan & Aspirasi Warga",
        c1="#14A090", c2="#0B4440", ac="#FF7A59",
        glyph="""
  <path d="M164 124h184a56 56 0 0 1 56 56v112a56 56 0 0 1-56 56H236l-76 60v-60h4a56 56 0 0 1-56-56V180a56 56 0 0 1 56-56z" fill="#fff"/>
  <path d="M170 210h36l76-42v148l-76-42h-36a14 14 0 0 1-14-14v-36a14 14 0 0 1 14-14z" fill="{c2}"/>
  <rect x="180" y="262" width="26" height="46" rx="10" fill="{c2}"/>
  <path d="M308 206a46 46 0 0 1 0 70M334 178a84 84 0 0 1 0 126" fill="none" stroke="{ac}" stroke-width="16" stroke-linecap="round"/>""",
    ),
    dict(
        slug="03-satudata-daerah", words=("SatuData", "Daerah"), gap=30, tagline="Portal Data Terbuka Daerah",
        c1="#5B4BDB", c2="#1E1B5C", ac="#22D3EE",
        glyph="""
  <path d="M112 166v170c0 18 42 32 94 32s94-14 94-32V166z" fill="#fff"/>
  <path d="M112 224c0 18 42 32 94 32s94-14 94-32M112 282c0 18 42 32 94 32s94-14 94-32" fill="none" stroke="{c1}" stroke-width="10" opacity=".55"/>
  <ellipse cx="206" cy="166" rx="94" ry="32" fill="{ac}"/>
  <ellipse cx="206" cy="166" rx="94" ry="32" fill="none" stroke="#fff" stroke-width="8"/>
  <rect x="326" y="270" width="36" height="98" rx="12" fill="#fff" opacity=".6"/>
  <rect x="374" y="196" width="36" height="172" rx="12" fill="{ac}"/>
  <circle cx="344" cy="230" r="12" fill="#fff"/>
  <path d="M344 230l48-60" stroke="#fff" stroke-width="8" stroke-linecap="round"/>
  <circle cx="392" cy="166" r="12" fill="#fff"/>""",
    ),
    dict(
        slug="04-arsipdigital", words=("Arsip", "Digital"), tagline="Manajemen Arsip & Dokumen",
        c1="#A3386A", c2="#3D0F2A", ac="#F5B041",
        glyph="""
  <rect x="180" y="92" width="152" height="120" rx="16" fill="{ac}"/>
  <rect x="204" y="118" width="80" height="12" rx="6" fill="{c2}" opacity=".55"/>
  <rect x="204" y="142" width="104" height="12" rx="6" fill="{c2}" opacity=".35"/>
  <rect x="112" y="176" width="288" height="66" rx="20" fill="#fff"/>
  <path d="M132 250h248v118a24 24 0 0 1-24 24H156a24 24 0 0 1-24-24z" fill="#fff" opacity=".9"/>
  <rect x="212" y="282" width="88" height="20" rx="10" fill="{c2}"/>
  <rect x="318" y="338" width="18" height="18" rx="4" fill="{ac}"/>
  <rect x="342" y="338" width="18" height="18" rx="4" fill="{c1}"/>
  <rect x="342" y="314" width="18" height="18" rx="4" fill="{ac}"/>""",
    ),
    dict(
        slug="05-desahub", words=("Desa", "Hub"), tagline="Layanan Administrasi Desa",
        c1="#22A35A", c2="#0C3D22", ac="#FACC15",
        glyph="""
  <path d="M256 128l136 110v142a20 20 0 0 1-20 20H140a20 20 0 0 1-20-20V238z" fill="#fff"/>
  <path d="M96 246L256 116l160 130" fill="none" stroke="{ac}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M256 196c46 12 52 66 0 88-52-22-46-76 0-88z" fill="{c1}"/>
  <path d="M256 214v58" stroke="#fff" stroke-width="7" stroke-linecap="round"/>
  <rect x="222" y="318" width="68" height="82" rx="14" fill="{c2}"/>
  <circle cx="160" cy="330" r="14" fill="{c1}" opacity=".45"/>
  <circle cx="352" cy="330" r="14" fill="{c1}" opacity=".45"/>""",
    ),
    dict(
        slug="06-rencanakita", words=("Rencana", "Kita"), tagline="Monitoring Program & Kegiatan",
        c1="#7C3AED", c2="#2E1065", ac="#A3E635",
        glyph="""
  <circle cx="232" cy="284" r="132" fill="#fff"/>
  <circle cx="232" cy="284" r="94" fill="{c1}"/>
  <circle cx="232" cy="284" r="58" fill="#fff"/>
  <circle cx="232" cy="284" r="24" fill="{ac}"/>
  <path d="M240 276L380 136" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>
  <path d="M380 136V88l44-4-4 44z" fill="{ac}"/>
  <path d="M380 136l-20-2 22-44" fill="none"/>
  <path d="M226 290l34-6-28-28z" fill="{c2}"/>""",
    ),
    dict(
        slug="07-geopelayanan", words=("Geo", "Pelayanan"), tagline="Peta Fasilitas Layanan Publik",
        c1="#0EA5E9", c2="#0B3B5C", ac="#FB923C",
        glyph="""
  <path d="M104 314l92-30 120 32 92-30v120l-92 30-120-32-92 30z" fill="#fff" opacity=".95"/>
  <path d="M196 284v120l120 32V316z" fill="{c2}" opacity=".18"/>
  <path d="M256 84c-68 0-118 50-118 114 0 86 118 194 118 194s118-108 118-194c0-64-50-114-118-114z" fill="{ac}"/>
  <path d="M256 84c-68 0-118 50-118 114 0 86 118 194 118 194s118-108 118-194c0-64-50-114-118-114z" fill="none" stroke="#fff" stroke-width="10"/>
  <circle cx="256" cy="198" r="46" fill="#fff"/>
  <path d="M232 214v-22l24-20 24 20v22z" fill="{c2}"/>""",
    ),
    dict(
        slug="08-asetku", words=("Aset", "Ku"), tagline="Manajemen Inventaris Instansi",
        c1="#475569", c2="#0B1220", ac="#34D399",
        glyph="""
  <path d="M236 104l140 70-140 70-140-70z" fill="#fff"/>
  <path d="M96 174l140 70v156L96 330z" fill="#fff" opacity=".78"/>
  <path d="M376 174L236 244v156l140-70z" fill="#fff" opacity=".55"/>
  <path d="M166 139l140 70" stroke="{c1}" stroke-width="16" opacity=".5"/>
  <rect x="300" y="292" width="128" height="128" rx="24" fill="{ac}" stroke="{c2}" stroke-width="10"/>
  <g fill="none" stroke="{c2}" stroke-width="7"><rect x="322" y="314" width="30" height="30" rx="5"/><rect x="376" y="314" width="30" height="30" rx="5"/><rect x="322" y="368" width="30" height="30" rx="5"/></g>
  <g fill="{c2}"><rect x="332" y="324" width="10" height="10"/><rect x="386" y="324" width="10" height="10"/><rect x="332" y="378" width="10" height="10"/>
  <rect x="378" y="370" width="11" height="11"/><rect x="395" y="387" width="11" height="11"/><rect x="395" y="362" width="11" height="11"/></g>""",
    ),
    dict(
        slug="09-antrianpintar", words=("Antrian", "Pintar"), tagline="Sistem Antrean Layanan Publik",
        c1="#EA580C", c2="#5C1A06", ac="#7DD3FC",
        glyph="""
  <path d="M132 160h236a24 24 0 0 1 24 24v48a32 32 0 0 0 0 64v48a24 24 0 0 1-24 24H132a24 24 0 0 1-24-24v-48a32 32 0 0 0 0-64v-48a24 24 0 0 1 24-24z" fill="#fff"/>
  <path d="M286 182v164" stroke="{c1}" stroke-width="6" stroke-dasharray="10 12" stroke-linecap="round" opacity=".6"/>
  {number}
  <circle cx="328" cy="264" r="25" fill="{c1}"/>
  <path d="M320 250l15 14-15 14" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M392 104a44 44 0 0 1 44 44M392 72a76 76 0 0 1 76 76" fill="none" stroke="{ac}" stroke-width="14" stroke-linecap="round"/>""",
    ),
    dict(
        slug="10-kinerjaku", words=("Kinerja", "Ku"), tagline="Monitoring & Evaluasi Kinerja",
        c1="#E11D48", c2="#4C0519", ac="#FBBF24",
        glyph="""
  <path d="M112 330a144 144 0 0 1 288 0" fill="none" stroke="#fff" stroke-width="38" stroke-linecap="round" opacity=".35"/>
  <path d="M112 330a144 144 0 0 1 233-113" fill="none" stroke="{ac}" stroke-width="38" stroke-linecap="round"/>
  <path d="M256 330l64-84" stroke="#fff" stroke-width="16" stroke-linecap="round"/>
  <circle cx="256" cy="330" r="28" fill="#fff"/>
  <circle cx="256" cy="330" r="11" fill="{c2}"/>
  <rect x="160" y="384" width="34" height="28" rx="8" fill="#fff" opacity=".55"/>
  <rect x="208" y="372" width="34" height="40" rx="8" fill="#fff" opacity=".75"/>
  <rect x="270" y="360" width="34" height="52" rx="8" fill="#fff" opacity=".9"/>
  <rect x="318" y="344" width="34" height="68" rx="8" fill="{ac}"/>""",
    ),
]


def icon_body(app: dict, uid: str) -> str:
    glyph = app["glyph"]
    if "{number}" in glyph:
        # "07" ticket number for AntrianPintar, as outlined text
        d, w = text_path("07", 84, 0, 0, 800)
        glyph = glyph.replace("{number}", f'<path transform="translate({212 - w / 2:.1f} 294)" d="{d}" fill="{{c2}}"/>')
    glyph = glyph.format(**app)
    return f"""<defs>
  <linearGradient id="g{uid}" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{app['c1']}"/><stop offset="1" stop-color="{app['c2']}"/>
  </linearGradient>
  <radialGradient id="h{uid}" cx=".22" cy=".12" r=".75">
    <stop offset="0" stop-color="#fff" stop-opacity=".28"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </radialGradient>
</defs>
<rect width="512" height="512" rx="116" fill="url(#g{uid})"/>
<rect width="512" height="512" rx="116" fill="url(#h{uid})"/>
<rect x="6" y="6" width="500" height="500" rx="110" fill="none" stroke="#fff" stroke-opacity=".12" stroke-width="4"/>
{glyph}"""


def write_icon(app: dict, folder: pathlib.Path) -> str:
    body = icon_body(app, "i")
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" role="img" aria-label="{app["words"][0]} {app["words"][1]} icon">\n<title>{app["words"][0]} {app["words"][1]}</title>\n{body}\n</svg>\n'
    (folder / "icon.svg").write_text(svg, encoding="utf-8")
    return body


def wordmark(app: dict, x: float, dark: bool) -> tuple[str, float]:
    w1, w2 = app["words"]
    p1, a1 = text_path(w1, 118, x, 168, 800, -2)
    gap = app.get("gap", 4)
    p2, a2 = text_path(w2, 118, x + a1 + gap, 168, 800, -2)
    t, at = text_path(app["tagline"].upper(), 30, x + 4, 238, 600, 3.2)
    first = "#FFFFFF" if dark else app["c2"]
    second = app["ac"] if dark else app["c1"]
    tag = "#FFFFFF" if dark else "#5B6678"
    tag_op = ".72" if dark else "1"
    svg = f'<path d="{p1}" fill="{first}"/>\n<path d="{p2}" fill="{second}"/>\n<path d="{t}" fill="{tag}" fill-opacity="{tag_op}"/>'
    return svg, max(a1 + gap + a2, at + 4)


def write_logo(app: dict, folder: pathlib.Path, dark: bool) -> None:
    text, width = wordmark(app, 312, dark)
    total = 312 + width + 40
    icon = icon_body(app, "d" if dark else "l")
    name = "logo-on-dark.svg" if dark else "logo.svg"
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total:.0f} 288" role="img" aria-label="{app["words"][0]} {app["words"][1]}">\n'
        f'<title>{app["words"][0]} {app["words"][1]} — {escape(app["tagline"])}</title>\n'
        f'<g transform="translate(24 24) scale(.46875)">\n{icon}\n</g>\n{text}\n</svg>\n'
    )
    (folder / name).write_text(svg, encoding="utf-8")


def write_wordmark_dark(app: dict, folder: pathlib.Path) -> None:
    text, width = wordmark(app, 0, True)
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 60 {width + 8:.0f} 192" role="img" aria-label="{app["words"][0]} {app["words"][1]}">\n'
        f"{text}\n</svg>\n"
    )
    (folder / "wordmark-on-dark.svg").write_text(svg, encoding="utf-8")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for app in APPS:
        folder = OUT / app["slug"]
        folder.mkdir(parents=True, exist_ok=True)
        write_icon(app, folder)
        write_logo(app, folder, dark=False)
        write_logo(app, folder, dark=True)
        write_wordmark_dark(app, folder)
        print("wrote", folder.relative_to(ROOT))


if __name__ == "__main__":
    main()
