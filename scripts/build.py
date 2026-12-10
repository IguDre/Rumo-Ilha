import json, re
o = json.load(open('/home/claude/viagem/gen/mapa.json'))
W, H, P = o['W'], o['H'], o['pts']
land = "".join(o['land'])
ix, iy = P['cais'][0]+28, P['cais'][1]+46
cx, cy = P['cais']
# marcadores alinhados com a rota
mk = {'pirai': (465, 300), 'sero': (703, 452), 'itaguai': (585, 640)}
def lab(x, y, t, sub=None, anchor='start', big=False):
    s = f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="{"lb big" if big else "lb"}">{t}</text>'
    if sub: s += f'<text x="{x}" y="{y+20}" text-anchor="{anchor}" class="ls">{sub}</text>'
    return s
svg = f'''<svg viewBox="0 0 {W} {H}" role="img" aria-label="Mapa da rota de Volta Redonda até a Ilha de Itacuruçá: 97 km pela Dutra, Arco Metropolitano e Rio-Santos, depois barco">
<defs>
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1aa3b8"/><stop offset="1" stop-color="#0b4f63"/></linearGradient>
<radialGradient id="landg" cx=".35" cy=".25" r=".9"><stop offset="0" stop-color="var(--l1)"/><stop offset="1" stop-color="var(--l2)"/></radialGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#06303c" flood-opacity=".35"/></filter>
<pattern id="wave" width="28" height="14" patternUnits="userSpaceOnUse"><path d="M0 7q7-6 14 0t14 0" fill="none" stroke="#ffffff" stroke-opacity=".12" stroke-width="1.5"/></pattern>
</defs>
<rect width="{W}" height="{H}" fill="url(#sea)"/><rect width="{W}" height="{H}" fill="url(#wave)"/>
<path d="{land}" fill="url(#landg)" fill-rule="evenodd" stroke="#f7efe0" stroke-width="3" stroke-opacity=".8" filter="url(#sh)"/>
<ellipse cx="{ix+6}" cy="{iy+4}" rx="26" ry="9" fill="#5aa874" stroke="#f7efe0" stroke-width="2.5" filter="url(#sh)"/>
<g stroke="var(--grid)" stroke-width="1" opacity=".5">{"".join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}"/>' for x in range(150, W, 150))}{"".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}"/>' for y in range(150, H, 150))}</g>
<g fill="none" stroke-linecap="round" stroke-linejoin="round">
<path id="rt" d="{o['route']}" stroke="#fff" stroke-width="16" stroke-opacity=".75"/>
<path d="{o['route']}" stroke="#ff6b4a" stroke-width="7"/>
<path class="flow" d="{o['route']}" stroke="#ffd9b0" stroke-width="2.5" stroke-dasharray="2 14"/>
<path id="bt" d="M{cx} {cy} Q{cx+24} {cy+8} {ix} {iy-2}" stroke="#fff" stroke-width="3" stroke-dasharray="5 6"/>
</g>
<g class="mv"><circle r="11" fill="#0b3a4a" stroke="#fff" stroke-width="3"/><circle r="4" fill="#ffd9b0"/><animateMotion dur="9s" repeatCount="indefinite" rotate="0"><mpath href="#rt"/></animateMotion></g>
<g class="mv"><path d="M-9 0h18l-4 5h-10z M0 -12v11 M0 -12l8 9h-8z" fill="#fff" stroke="#fff" stroke-width="1.5" stroke-linejoin="round"/><animateMotion dur="3s" repeatCount="indefinite" keyPoints="0;1;0" keyTimes="0;.5;1" calcMode="linear"><mpath href="#bt"/></animateMotion></g>
<g class="pin"><circle cx="{P['vr'][0]}" cy="{P['vr'][1]}" r="13" fill="#0b3a4a" stroke="#fff" stroke-width="4"/>
{"".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" stroke="#0b3a4a" stroke-width="3"/>' for x, y in mk.values())}
<circle cx="{cx}" cy="{cy}" r="10" fill="#ff6b4a" stroke="#fff" stroke-width="4"/>
<path d="M{ix} {iy-34}c-11 0-18 8-18 17 0 12 18 27 18 27s18-15 18-27c0-9-7-17-18-17z" fill="#ff6b4a" stroke="#fff" stroke-width="3"/><circle cx="{ix}" cy="{iy-17}" r="6" fill="#fff"/></g>
{lab(P['vr'][0]+22, P['vr'][1]-6, 'Volta Redonda', 'saída', big=True)}
{lab(P['bm'][0], P['bm'][1]+30, 'Barra Mansa', anchor='middle')}
{lab(mk['pirai'][0]+18, mk['pirai'][1]-10, 'Piraí')}
{lab(mk['sero'][0]+18, mk['sero'][1]+4, 'Seropédica', 'Arco')}
{lab(mk['itaguai'][0]+18, mk['itaguai'][1]-6, 'Itaguaí')}
{lab(cx-18, cy-22, 'Cais de Itacuruçá', anchor='end')}
{lab(P['mang'][0]-40, P['mang'][1]+40, 'Mangaratiba', anchor='middle')}
{lab(ix+40, iy+34, 'Ilha de Itacuruçá', 'praia da Gâmboa · a casa', big=True)}
<text x="260" y="250" class="rd" transform="rotate(-8 260 250)">BR-116 · Dutra</text>
<text x="660" y="560" class="rd" transform="rotate(-48 660 560)">BR-493 · Arco</text>
<text x="420" y="900" class="sea">Baía de Sepetiba</text>
<g transform="translate({W-70} 70)"><circle r="34" fill="#0b3a4a" opacity=".85"/><path d="M0-24l7 24h-14z" fill="#ff6b4a"/><path d="M0 24l7-24h-14z" fill="#f7efe0"/><text y="-30" text-anchor="middle" class="ls" fill="#fff" style="fill:#fff">N</text></g>
</svg>'''
html = open('/home/claude/viagem/index.html').read()
html = re.sub(r'<svg viewBox="0 0 800 740".*?</svg>', lambda m: svg, html, flags=re.S)
open('/home/claude/viagem/index.html', 'w').write(html)
open('/home/claude/viagem/gen/final.svg', 'w').write(svg.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" ', 1))
print(len(html))
