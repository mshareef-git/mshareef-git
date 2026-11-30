from html import escape
from pathlib import Path

OUT = Path("assets")
OUT.mkdir(exist_ok=True)
FONT = "'IBM Plex Mono','Berkeley Mono','DejaVu Sans Mono',monospace"
RED = "#E32222"
WHITE = "#F5F5F5"
MUTED = "#B4B4B4"
BLACK = "#111111"


def write(name, contents):
    (OUT / name).write_text(contents, encoding="utf-8")


def svg(width, height, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">
{body}
</svg>
'''


write("redline.svg", svg(1000, 32, f'''
<defs><linearGradient id="line"><stop stop-color="{RED}" stop-opacity="0"/><stop offset=".16" stop-color="{RED}"/><stop offset=".84" stop-color="{RED}"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></linearGradient><filter id="glow" x="-20%" y="-500%" width="140%" height="1100%"><feGaussianBlur stdDeviation="4"/></filter></defs>
<path d="M0 16H1000" stroke="url(#line)" stroke-width="9" filter="url(#glow)" opacity=".8"/>
<path d="M0 16H1000" stroke="url(#line)" stroke-width="2"/>
<path d="M492 16h16" stroke="{WHITE}" stroke-width="3"/>
'''))

write("intro.svg", svg(690, 285, f'''
<rect x="1" y="1" width="688" height="283" rx="16" fill="{BLACK}" stroke="#363636" stroke-width="2"/>
<path d="M1 46H689" stroke="#333"/><path d="M24 24h8m8 0h8m8 0h8" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>
<text x="666" y="30" text-anchor="end" font-family="{FONT}" font-size="11" font-weight="bold" fill="{MUTED}">ABOUT / 001</text>
<text x="27" y="92" font-family="{FONT}" font-size="30" font-weight="bold" fill="{WHITE}">Hi, I'm <tspan fill="{RED}">Shareef.</tspan></text>
<text x="27" y="124" font-family="{FONT}" font-size="16" font-weight="bold" fill="{WHITE}">AI &amp; Data Science Engineering student</text>
<path d="M27 139H663" stroke="{RED}" stroke-width="2"/>
<g font-family="{FONT}" font-size="14" fill="{WHITE}">
<text x="27" y="167">I like solving real-life problems with code</text>
<text x="27" y="187">and data (actually). I'm curious about new</text>
<text x="27" y="207">ideas and learn best by building things.</text>
<text x="27" y="235">In my free time, I explore open-source</text>
<text x="27" y="255">projects and contribute where I can.</text>
</g>
'''))

headings = [
    ("heading-stack.svg", "01", "TOOLKIT", "languages / data / tools"),
    ("heading-projects.svg", "02", "SELECTED WORK", "projects / open source"),
    ("heading-stats.svg", "03", "BY THE NUMBERS", "live GitHub stats"),
    ("heading-activity.svg", "04", "CONTRIBUTIONS", "activity / snake"),
]
for filename, num, title, subtitle in headings:
    write(filename, svg(1000, 92, f'''
<rect width="1000" height="92" rx="12" fill="{BLACK}"/>
<rect x="0" y="0" width="7" height="92" rx="3" fill="{RED}"/>
<text x="27" y="58" font-family="{FONT}" font-size="34" font-weight="bold" fill="{RED}">{num}</text>
<text x="93" y="58" font-family="{FONT}" font-size="33" font-weight="bold" fill="{WHITE}">{title}</text>
<text x="974" y="54" text-anchor="end" font-family="{FONT}" font-size="13" font-weight="bold" fill="{MUTED}">{escape(subtitle)}</text>
'''))

projects = [
    ("project-omavibes.svg", "01", "OMAVIBES", "Omarchy typing sound widget", "40+ sounds / local typing analytics", "QML  /  OPEN SOURCE"),
    ("project-crime.svg", "02", "INDIA CRIME ANALYTICS", "Interactive crime data dashboard", "Maps, filters, and city comparisons", "PYTHON  /  STREAMLIT"),
    ("project-nlp.svg", "03", "NLP WEB APP", "Text analysis with a Flask interface", "Named entity recognition", "PYTHON  /  FLASK"),
    ("project-monkeytype.svg", "04", "MONKEYTYPE", "Added 14 mechanical soundpacks", "Merged open-source contribution", "CONTRIBUTION  /  TYPESCRIPT"),
]
for filename, num, title, line1, line2, tag in projects:
    write(filename, svg(480, 194, f'''
<rect x="1" y="1" width="478" height="192" rx="13" fill="{BLACK}" stroke="#353535" stroke-width="2"/>
<path d="M1 59H479" stroke="#353535"/>
<rect x="16" y="18" width="30" height="24" rx="4" fill="{RED}"/>
<text x="31" y="35" text-anchor="middle" font-family="{FONT}" font-size="12" font-weight="bold" fill="{WHITE}">{num}</text>
<text x="60" y="37" font-family="{FONT}" font-size="19" font-weight="bold" fill="{WHITE}">{escape(title)}</text>
<text x="23" y="89" font-family="{FONT}" font-size="14" fill="{WHITE}">{escape(line1)}</text>
<text x="23" y="111" font-family="{FONT}" font-size="13" fill="{MUTED}">{escape(line2)}</text>
<path d="M23 140H457" stroke="#353535"/>
<text x="23" y="169" font-family="{FONT}" font-size="11" font-weight="bold" fill="{RED}">{escape(tag)}</text>
<path d="M435 164h19m-7-7 7 7-7 7" fill="none" stroke="{RED}" stroke-width="2"/>
'''))
