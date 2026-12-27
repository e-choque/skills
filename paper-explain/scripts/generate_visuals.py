#!/usr/bin/env python3
"""Generate two ORIGINAL, SYNTHETIC SVG teaching diagrams. No third-party dependencies.

Examples:
  python scripts/generate_visuals.py
  python scripts/generate_visuals.py --out ./my-paper/figures

All values and visual patterns are illustrative and are not paper results.
"""
from __future__ import annotations
import argparse
from pathlib import Path
from xml.sax.saxutils import escape


def ring_svg() -> str:
    treated = [(178, 110), (211, 129), (147, 151), (180, 179), (133, 128), (219, 161)]
    control = [(260, 92), (263, 191), (106, 225), (97, 76), (202, 50), (294, 151), (138, 53), (92, 166)]
    trdots = '\n'.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#B45309"/>' for x,y in treated)
    codots = '\n'.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#2563EB"/>' for x,y in control)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="850" height="440" viewBox="0 0 850 440" role="img" aria-labelledby="title desc">
<title id="title">Illustrative inner treated ring and outer comparison ring</title>
<desc id="desc">A point treatment at the center. Small inner circle is treated; surrounding annulus is comparison; outside is excluded. All positions synthetic.</desc>
<rect width="850" height="440" fill="#ffffff"/>
<text x="50" y="48" font-family="Arial, sans-serif" font-size="26" font-weight="700" fill="#152238">Spatial ring design</text>
<text x="50" y="79" font-family="Arial, sans-serif" font-size="16" fill="#465569">Illustrative geometry — not a measured study area</text>
<g transform="translate(0 65)">
<circle cx="187" cy="147" r="133" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
<circle cx="187" cy="147" r="76" fill="#FFF3E2" stroke="#D97706" stroke-width="2.5"/>
{trdots}{codots}
<path d="M187 135 L197 157 L177 157Z" fill="#1E40AF"/>
<line x1="187" y1="147" x2="320" y2="147" stroke="#2563EB" stroke-dasharray="5,6" stroke-width="1.5"/>
<line x1="187" y1="147" x2="263" y2="147" stroke="#D97706" stroke-dasharray="4,5" stroke-width="1.5"/>
<text x="341" y="63" font-family="Arial, sans-serif" font-size="18" fill="#172036" font-weight="700">Inner band: treated</text>
<text x="341" y="87" font-family="Arial, sans-serif" font-size="15" fill="#465569">0 ≤ distance ≤ dₜ</text>
<text x="341" y="141" font-family="Arial, sans-serif" font-size="18" fill="#172036" font-weight="700">Outer band: comparison</text>
<text x="341" y="165" font-family="Arial, sans-serif" font-size="15" fill="#465569">dₜ &lt; distance ≤ d꜀</text>
<text x="341" y="226" font-family="Arial, sans-serif" font-size="17" fill="#172036">Center: hypothetical intervention</text>
<text x="341" y="253" font-family="Arial, sans-serif" font-size="15" fill="#465569">Outside the outer circle: omitted</text>
</g>
<line x1="50" y1="381" x2="800" y2="381" stroke="#CBD5E1"/>
<text x="50" y="410" font-family="Arial, sans-serif" font-size="14" fill="#64748B">SYNTHETIC TEACHING FIGURE • not a source-paper result</text>
</svg>'''


def response_svg() -> str:
    # Distances 0, 200, 400, 600, 800, 1000 meters. Totally artificial response.
    values = [(0, 13.5), (200, 9.0), (400, 5.2), (600, 2.0), (800, 0), (1000, 0)]
    x0, y0 = 95, 270
    xs = lambda d: x0 + 0.60*d
    ys = lambda t: y0 - t*13.5
    coords = ' '.join(f'{xs(d):.1f},{ys(t):.1f}' for d,t in values)
    ticks = '\n'.join(f'<line x1="{xs(d):.1f}" y1="270" x2="{xs(d):.1f}" y2="276" stroke="#64748B"/><text x="{xs(d):.1f}" y="299" font-family="Arial" font-size="14" text-anchor="middle" fill="#475569">{d}</text>' for d in (0,200,400,600,800,1000))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="850" height="440" viewBox="0 0 850 440" role="img" aria-labelledby="title desc">
<title id="title">Synthetic treatment-effect curve decaying to zero with distance</title>
<desc id="desc">Illustrative effect falls from 13.5 units at 0 meters to zero by 800 meters. Not an empirical estimate.</desc>
<rect width="850" height="440" fill="white"/>
<text x="50" y="48" font-family="Arial, sans-serif" font-size="26" font-weight="700" fill="#152238">Distance-response intuition</text>
<text x="50" y="79" font-family="Arial, sans-serif" font-size="16" fill="#465569">Hypothetical treatment effects that fade with distance</text>
<g>
<line x1="95" y1="95" x2="95" y2="270" stroke="#475569" stroke-width="1.5"/>
<line x1="95" y1="270" x2="717" y2="270" stroke="#475569" stroke-width="1.5"/>
<line x1="95" y1="270" x2="717" y2="270" stroke="#94A3B8" stroke-dasharray="4,6"/>
<text x="82" y="275" text-anchor="end" font-family="Arial" font-size="15" fill="#475569">0</text>
<text x="82" y="95" text-anchor="end" font-family="Arial" font-size="15" fill="#475569">+</text>
<polyline points="{coords}" fill="none" stroke="#0D9488" stroke-linejoin="round" stroke-linecap="round" stroke-width="4"/>
{ticks}
<line x1="575" y1="120" x2="575" y2="270" stroke="#64748B" stroke-dasharray="4,5"/>
<text x="594" y="144" font-family="Arial" font-size="16" fill="#334155">Assumed zero after 800 m</text>
<text x="405" y="336" text-anchor="middle" font-family="Arial" font-size="17" fill="#334155">Distance from intervention (meters)</text>
<text x="33" y="200" text-anchor="middle" transform="rotate(-90 33 200)" font-family="Arial" font-size="17" fill="#334155">Treatment effect (arbitrary units)</text>
</g>
<line x1="50" y1="381" x2="800" y2="381" stroke="#CBD5E1"/>
<text x="50" y="410" font-family="Arial, sans-serif" font-size="14" fill="#64748B">SYNTHETIC TEACHING FIGURE • not a source-paper result</text>
</svg>'''


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out', type=Path, default=Path(__file__).resolve().parents[1] / 'assets')
    a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    for name, contents in [('rings-illustrative.svg', ring_svg()), ('response-illustrative.svg', response_svg())]:
        dest = a.out / name
        dest.write_text(contents, encoding='utf-8')
        print(f'Created {dest}')


if __name__ == '__main__':
    main()
