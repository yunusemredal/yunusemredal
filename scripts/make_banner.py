"""Animated neural-network banner for the GitHub profile README (dark and light).

Usage: python scripts/make_banner.py assets
"""
import random, sys
from pathlib import Path

W, H = 1280, 320
LAYERS = [4, 6, 6, 5, 3]
X0, X1, Y0, Y1 = 690, 1210, 46, 274

THEMES = {
    'dark': dict(bg0='#050b14', bg1='#0b1a2a', grid='#12324a', edge='#1d4a63', node='#0b1a2a', ring='#00f0ff',
                 fwd=['#00ff66', '#00f0ff'], back='#ff9f0a', name='#e8f4ff', title='#00f0ff', text='#8fa8bf', chip='#0f2a3d', chipText='#bfe9ff'),
    'light': dict(bg0='#fdfbf7', bg1='#f1ece2', grid='#e4dccd', edge='#c9d6e3', node='#ffffff', ring='#0f4c81',
                 fwd=['#2e7d5a', '#0f4c81'], back='#c85a32', name='#0f2a44', title='#0f4c81', text='#52606d', chip='#e8eef5', chipText='#0f4c81'),
}

def nodes():
    out = []
    for li, n in enumerate(LAYERS):
        x = X0 + (X1 - X0) * li / (len(LAYERS) - 1)
        ys = [Y0 + (Y1 - Y0) * (i + 0.5) / n for i in range(n)]
        out.append([(round(x, 1), round(y, 1)) for y in ys])
    return out

def build(theme):
    t = THEMES[theme]
    rnd = random.Random(7)
    L = nodes()
    edges = [(a, b, li) for li in range(len(L) - 1) for a in L[li] for b in L[li + 1]]
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">',
         '<title id="t">Yunus Emre Dal, AI &amp; Machine Learning Engineer</title>',
         '<desc id="d">A small neural network with signals flowing forward and gradients flowing back.</desc>',
         '<defs>',
         f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["bg0"]}"/><stop offset="1" stop-color="{t["bg1"]}"/></linearGradient>',
         f'<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="{t["grid"]}"/></pattern>',
         '<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>',
         '<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".12" stop-color="#fff" stop-opacity="1"/></linearGradient>',
         '<mask id="m"><rect width="100%" height="100%" fill="url(#fade)"/></mask>',
         '</defs>',
         '<style>',
         '@keyframes breathe{0%,100%{opacity:.55}50%{opacity:1}}',
         '.n{animation:breathe 3.2s ease-in-out infinite}',
         '@media (prefers-reduced-motion: reduce){.n{animation:none}.p{display:none}}',
         '</style>',
         f'<rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/>',
         f'<rect width="{W}" height="{H}" rx="18" fill="url(#dots)" opacity=".7"/>',
         '<g mask="url(#m)">']
    for (x1, y1), (x2, y2), li in edges:
        s.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{t["edge"]}" stroke-width="1" opacity=".75"/>')
    # forward pulses: a chain through the layers, staggered
    for k in range(16):
        path = [rnd.choice(layer) for layer in L]
        d = 'M' + ' L'.join(f'{x},{y}' for x, y in path)
        col = t['fwd'][k % 2]
        dur = round(rnd.uniform(3.2, 4.6), 2); begin = round(rnd.uniform(0, 6), 2)
        s.append(f'<circle class="p" r="3.2" fill="{col}" filter="url(#glow)" opacity="0">'
                 f'<animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" path="{d}"/>'
                 f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.08;.9;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></circle>')
    # backward (gradient) pulses: right to left, fainter
    for k in range(6):
        path = [rnd.choice(layer) for layer in reversed(L)]
        d = 'M' + ' L'.join(f'{x},{y}' for x, y in path)
        dur = round(rnd.uniform(4.5, 6), 2); begin = round(rnd.uniform(1, 8), 2)
        s.append(f'<circle class="p" r="2.4" fill="{t["back"]}" opacity="0">'
                 f'<animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" path="{d}"/>'
                 f'<animate attributeName="opacity" values="0;.85;.85;0" keyTimes="0;.1;.9;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></circle>')
    for li, layer in enumerate(L):
        for i, (x, y) in enumerate(layer):
            delay = round((li * 0.45 + i * 0.17) % 3.2, 2)
            s.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{t["node"]}" stroke="{t["ring"]}" stroke-width="1.6"/>'
                     f'<circle class="n" cx="{x}" cy="{y}" r="4" fill="{t["fwd"][li % 2]}" style="animation-delay:{delay}s"/>')
    s.append('</g>')
    font = "font-family=\"'Segoe UI',Inter,'Helvetica Neue',Arial,sans-serif\""
    s.append(f'<text x="64" y="118" {font} font-size="46" font-weight="700" fill="{t["name"]}">Yunus Emre Dal</text>')
    s.append(f'<text x="66" y="160" {font} font-size="22" font-weight="600" fill="{t["title"]}">AI &amp; Machine Learning Engineer</text>')
    s.append(f'<text x="66" y="194" {font} font-size="16" fill="{t["text"]}">Building LLM, RAG and predictive ML systems, measured honestly.</text>')
    x = 66
    for chip in ['LLM', 'RAG', 'Fine-tuning', 'Predictive ML', 'PyTorch']:
        w = 18 + 8.6 * len(chip)
        s.append(f'<rect x="{x}" y="222" width="{w:.0f}" height="30" rx="15" fill="{t["chip"]}"/>'
                 f'<text x="{x + w / 2:.0f}" y="242" text-anchor="middle" {font} font-size="14" font-weight="600" fill="{t["chipText"]}">{chip}</text>')
        x += w + 10
    s.append('</svg>')
    return '\n'.join(s)

out = Path(sys.argv[1])
for theme in THEMES:
    (out / f'banner-{theme}.svg').write_text(build(theme), encoding='utf-8')
    print(theme, len(build(theme)) // 1024, 'KB')
