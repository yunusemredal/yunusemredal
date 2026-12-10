"""Animated neural-network banner for the GitHub profile README (dark and light).

The story, left to right: who I am, a training-loss curve that keeps falling,
a network with signals flowing forward (comet trails) and gradients flowing back,
and an output layer whose softmax bars change as predictions arrive.

Usage: python scripts/make_banner.py assets
"""
import random
import sys
from pathlib import Path

W, H = 1280, 320
LAYERS = [4, 6, 6, 5, 3]
X0, X1, Y0, Y1 = 640, 1110, 52, 268
CYCLE = 9  # seconds for one rotation of the tagline

THEMES = {
    'dark': dict(bg0='#050b14', bg1='#0b1a2a', halo='#00f0ff', halo_op=.10, grid='#12324a', edge='#163e55',
                 node='#0b1a2a', ring='#00f0ff', fwd=['#00ff66', '#00f0ff'], back='#ff9f0a', name='#e8f4ff',
                 title='#00f0ff', text='#9db4c8', chip='#0f2a3d', chipText='#bfe9ff', bar='#00ff66', barBg='#12324a',
                 loss='#ff9f0a', label='#5f7f99'),
    'light': dict(bg0='#fdfbf7', bg1='#f1ece2', halo='#0f4c81', halo_op=.07, grid='#e4dccd', edge='#d2dce6',
                  node='#ffffff', ring='#0f4c81', fwd=['#2e7d5a', '#0f4c81'], back='#c85a32', name='#0f2a44',
                  title='#0f4c81', text='#52606d', chip='#e8eef5', chipText='#0f4c81', bar='#2e7d5a', barBg='#e4dccd',
                  loss='#c85a32', label='#8a8f96'),
}
FONT = "font-family=\"'Segoe UI',Inter,'Helvetica Neue',Arial,sans-serif\""
TAGLINES = ['Building LLM and RAG systems that hold up in production.',
            'Fine-tuning small language models with LoRA and QLoRA.',
            'Measuring models honestly: a baseline next to every result.']


def layout():
    out = []
    for li, n in enumerate(LAYERS):
        x = X0 + (X1 - X0) * li / (len(LAYERS) - 1)
        out.append([(round(x, 1), round(Y0 + (Y1 - Y0) * (i + .5) / n, 1)) for i in range(n)])
    return out


def path_d(points):
    return 'M' + ' L'.join(f'{x},{y}' for x, y in points)


def length(points):
    return sum(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5 for (x1, y1), (x2, y2) in zip(points, points[1:]))


def build(theme):
    t = THEMES[theme]
    rnd = random.Random(11)
    L = layout()
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">',
         '<title id="t">Yunus Emre Dal, AI &amp; Machine Learning Engineer</title>',
         '<desc id="d">A neural network learning: a falling training-loss curve, signals flowing forward, '
         'gradients flowing back, and output probabilities updating.</desc>',
         '<defs>',
         f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["bg0"]}"/><stop offset="1" stop-color="{t["bg1"]}"/></linearGradient>',
         f'<radialGradient id="halo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{t["halo"]}" stop-opacity="{t["halo_op"]}"/><stop offset="1" stop-color="{t["halo"]}" stop-opacity="0"/></radialGradient>',
         f'<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="{t["grid"]}"/></pattern>',
         '<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>',
         '<clipPath id="card"><rect width="1280" height="320" rx="18"/></clipPath>',
         '</defs>',
         '<style>',
         '@keyframes breathe{0%,100%{opacity:.5}50%{opacity:1}}',
         '.n{animation:breathe 3.2s ease-in-out infinite}',
         f'@keyframes tag{{0%{{opacity:0;transform:translateY(6px)}}4%,30%{{opacity:1;transform:none}}34%,100%{{opacity:0;transform:translateY(-6px)}}}}',
         f'.tag{{opacity:0;animation:tag {CYCLE}s ease-in-out infinite}}',
         '@media (prefers-reduced-motion: reduce){.n,.tag{animation:none}.tag{opacity:0}.tag.first{opacity:1}.p{display:none}}',
         '</style>',
         '<g clip-path="url(#card)">',
         f'<rect width="{W}" height="{H}" fill="url(#bg)"/>',
         f'<rect width="{W}" height="{H}" fill="url(#dots)" opacity=".6"/>',
         f'<ellipse cx="{(X0 + X1) / 2}" cy="{H / 2}" rx="380" ry="190" fill="url(#halo)"/>']

    # base edges
    for li in range(len(L) - 1):
        for a in L[li]:
            for b in L[li + 1]:
                s.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{t["edge"]}" stroke-width="1"/>')

    # forward passes: comet trail along a path through every layer, then a head dot
    outputs_hit = {i: [] for i in range(len(L[-1]))}
    for k in range(14):
        idx = [rnd.randrange(len(layer)) for layer in L]
        pts = [L[li][i] for li, i in enumerate(idx)]
        d, n = path_d(pts), length(pts)
        col = t['fwd'][k % 2]
        dur = round(rnd.uniform(3.0, 4.2), 2)
        begin = round(rnd.uniform(0, 7), 2)
        outputs_hit[idx[-1]].append((begin, dur))
        trail = 70
        s.append(f'<path class="p" d="{d}" fill="none" stroke="{col}" stroke-width="2.2" stroke-linecap="round" '
                 f'stroke-dasharray="{trail} {n + trail:.0f}" stroke-dashoffset="{trail}" opacity="0" filter="url(#glow)">'
                 f'<animate attributeName="stroke-dashoffset" from="{trail}" to="{trail - n:.0f}" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="opacity" values="0;.9;.9;0" keyTimes="0;.06;.92;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></path>')
        s.append(f'<circle class="p" r="3.4" fill="{col}" filter="url(#glow)" opacity="0">'
                 f'<animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" path="{d}"/>'
                 f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.06;.92;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></circle>')

    # gradients flowing back, fainter
    for k in range(6):
        pts = [rnd.choice(layer) for layer in reversed(L)]
        dur = round(rnd.uniform(4.6, 6.0), 2)
        begin = round(rnd.uniform(1, 8), 2)
        s.append(f'<circle class="p" r="2.4" fill="{t["back"]}" opacity="0">'
                 f'<animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" path="{path_d(pts)}"/>'
                 f'<animate attributeName="opacity" values="0;.8;.8;0" keyTimes="0;.1;.9;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></circle>')

    # nodes
    for li, layer in enumerate(L):
        for i, (x, y) in enumerate(layer):
            delay = round((li * .45 + i * .17) % 3.2, 2)
            s.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{t["node"]}" stroke="{t["ring"]}" stroke-width="1.6"/>'
                     f'<circle class="n" cx="{x}" cy="{y}" r="4" fill="{t["fwd"][li % 2]}" style="animation-delay:{delay}s"/>')

    # softmax bars next to the output layer: the share moves between classes
    bx = X1 + 26
    s.append(f'<text x="{bx}" y="{Y0 - 14}" {FONT} font-size="11" font-weight="600" fill="{t["label"]}" letter-spacing="1">P(class)</text>')
    seqs = [[.72, .18, .10, .64, .22], [.18, .67, .20, .26, .58], [.10, .15, .70, .10, .20]]
    for i, (x, y) in enumerate(L[-1]):
        vals = ';'.join(f'{v * 90:.1f}' for v in seqs[i] + [seqs[i][0]])
        s.append(f'<rect x="{bx}" y="{y - 5}" width="90" height="10" rx="5" fill="{t["barBg"]}"/>')
        s.append(f'<rect class="p" x="{bx}" y="{y - 5}" width="{seqs[i][0] * 90:.1f}" height="10" rx="5" fill="{t["bar"]}">'
                 f'<animate attributeName="width" values="{vals}" dur="10s" repeatCount="indefinite" calcMode="spline" '
                 f'keyTimes="0;.2;.4;.6;.8;1" keySplines="{";".join([".4 0 .2 1"] * 5)}"/></rect>')

    # left: name, role, rotating tagline, chips
    s.append(f'<text x="64" y="102" {FONT} font-size="46" font-weight="700" fill="{t["name"]}">Yunus Emre Dal</text>')
    s.append(f'<text x="66" y="142" {FONT} font-size="22" font-weight="600" fill="{t["title"]}">AI &amp; Machine Learning Engineer</text>')
    for i, line in enumerate(TAGLINES):
        cls = 'tag first' if i == 0 else 'tag'
        s.append(f'<text class="{cls}" x="66" y="176" {FONT} font-size="16" fill="{t["text"]}" '
                 f'style="animation-delay:{i * CYCLE / 3:.1f}s">{line}</text>')
    x = 66
    for chip in ['LLM', 'RAG', 'Fine-tuning', 'Predictive ML', 'PyTorch']:
        w = 18 + 8.6 * len(chip)
        s.append(f'<rect x="{x}" y="196" width="{w:.0f}" height="28" rx="14" fill="{t["chip"]}"/>'
                 f'<text x="{x + w / 2:.0f}" y="215" text-anchor="middle" {FONT} font-size="13" font-weight="600" fill="{t["chipText"]}">{chip}</text>')
        x += w + 10

    # training-loss curve that keeps drawing itself
    lx, ly, lw, lh = 66, 248, 300, 44
    pts = []
    for j in range(61):
        u = j / 60
        v = .92 * (2.718 ** (-4.2 * u)) + .08 + .035 * ((j * 7919) % 13 / 13 - .5) * (1 - u)
        pts.append((lx + lw * u, ly + lh * (1 - v) * .9 + 2))
    d = path_d([(round(a, 1), round(b, 1)) for a, b in pts])
    n = length(pts)
    s.append(f'<text x="{lx + lw + 12}" y="{ly + lh - 4}" {FONT} font-size="11" font-weight="600" fill="{t["label"]}" letter-spacing="1">training loss</text>')
    s.append(f'<line x1="{lx}" y1="{ly + lh}" x2="{lx + lw}" y2="{ly + lh}" stroke="{t["edge"]}" stroke-width="1"/>')
    s.append(f'<path d="{d}" fill="none" stroke="{t["loss"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" '
             f'stroke-dasharray="{n:.0f}" stroke-dashoffset="0">'
             f'<animate class="p" attributeName="stroke-dashoffset" values="{n:.0f};0;0;{n:.0f}" keyTimes="0;.7;.95;1" dur="8s" repeatCount="indefinite"/></path>')
    s.append('</g></svg>')
    return '\n'.join(s)


if __name__ == '__main__':
    out = Path(sys.argv[1] if len(sys.argv) > 1 else 'assets')
    for theme in THEMES:
        svg = build(theme)
        (out / f'banner-{theme}.svg').write_text(svg, encoding='utf-8')
        print(theme, len(svg) // 1024, 'KB')
