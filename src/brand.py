"""Build the Conlee identity: mark, lockups, favicons, as standalone SVG files
and as inline snippets for the site templates.

The mark is an American Standard channel (C-shape) drawn with the 1:6 inner
flange slope rolled into every C-shape, plus a small root fillet.
"""
import os
from glyphs import text_path

NAVY = '#0A2342'
BLUE = '#1F5BFF'
WHITE = '#FFFFFF'

MW, MH, TF, TW, R = 88, 100, 15, 27, 4


def channel_d(w=MW, h=MH, tf=TF, tw=TW, r=R, ox=0, oy=0, k=1.0):
    """Path data for the channel mark, scaled by k and offset by (ox, oy)."""
    s = (w - tw) / 6
    y1 = tf + s
    P = lambda x, y: f'{ox + x * k:.2f} {oy + y * k:.2f}'
    return (f'M{P(0,0)}L{P(w,0)}L{P(w,tf)}L{P(tw+r, y1-r/6)}Q{P(tw,y1)} {P(tw,y1+r)}'
            f'L{P(tw,h-y1-r)}Q{P(tw,h-y1)} {P(tw+r,h-y1+r/6)}L{P(w,h-tf)}L{P(w,h)}L{P(0,h)}Z')


SIZE = 100  # font size used to build lockups (units)


def _full_text(x0, base):
    d1, a1, cap = text_path('THE', 112, 520, SIZE, x0, base, 10)
    sp = SIZE * 0.27
    d2, a2, _ = text_path('CONLEE', 125, 860, SIZE, x0 + a1 + sp, base, -8)
    d3, a3, _ = text_path('COMPANY', 112, 520, SIZE, x0 + a1 + sp + a2 + sp, base, 10)
    return f'{d1} {d2} {d3}', a1 + sp + a2 + sp + a3, cap


def _short_text(x0, base):
    d, a, cap = text_path('CONLEE', 125, 860, SIZE, x0, base, -8)
    return d, a, cap


def lockup(kind='full'):
    """Return (mark_d, text_d, width, height) in a coordinate box starting at 0,0."""
    # cap height for SIZE
    _, _, cap = text_path('C', 125, 860, SIZE)
    mh = cap * 2.0
    k = mh / MH
    mw = MW * k
    gap = cap * 0.62
    pad_top = 0
    base = pad_top + mh / 2 + cap / 2
    mark = channel_d(k=k, oy=pad_top)
    if kind == 'full':
        td, tw, _ = _full_text(mw + gap, base)
    else:
        td, tw, _ = _short_text(mw + gap, base)
    width = mw + gap + tw + 2
    return mark, td, width, mh


def svg_file(kind, mark_fill, text_fill, bg=None, pad=0):
    mark, td, w, h = lockup(kind)
    vb = f'{-pad:.0f} {-pad:.0f} {w + 2 * pad:.0f} {h + 2 * pad:.0f}'
    bgr = f'<rect x="{-pad}" y="{-pad}" width="{w + 2 * pad:.0f}" height="{h + 2 * pad:.0f}" fill="{bg}"/>' if bg else ''
    title = 'The Conlee Company' if kind == 'full' else 'Conlee'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{bgr}<path fill="{mark_fill}" d="{mark}"/><path fill="{text_fill}" d="{td}"/></svg>')


def inline(kind='full', cls='logo'):
    """Inline SVG for templates: mark uses var(--mark), text uses currentColor."""
    mark, td, w, h = lockup(kind)
    return (f'<svg class="{cls}" viewBox="0 0 {w:.0f} {h:.0f}" aria-hidden="true" focusable="false">'
            f'<path class="logo-m" d="{mark}"/><path fill="currentColor" d="{td}"/></svg>')


def mark_svg(fill=BLUE, size=100, pad=0):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad} {-pad} {MW + 2 * pad} {MH + 2 * pad}">'
            f'<path fill="{fill}" d="{channel_d()}"/></svg>')


def mark_inline(cls='mk'):
    return (f'<svg class="{cls}" viewBox="0 0 {MW} {MH}" aria-hidden="true" focusable="false">'
            f'<path d="{channel_d()}"/></svg>')


def favicon(bg=BLUE, fg=WHITE):
    k = 0.56
    ox = (100 - MW * k) / 2
    oy = (100 - MH * k) / 2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
            f'<rect width="100" height="100" rx="20" fill="{bg}"/>'
            f'<path fill="{fg}" d="{channel_d(k=k, ox=ox, oy=oy)}"/></svg>')


def write_assets(outdir):
    os.makedirs(outdir, exist_ok=True)
    files = {
        'conlee-logo.svg': svg_file('full', BLUE, NAVY),
        'conlee-logo-reverse.svg': svg_file('full', BLUE, WHITE),
        'conlee-logo-navy.svg': svg_file('full', NAVY, NAVY),
        'conlee-logo-white.svg': svg_file('full', WHITE, WHITE),
        'conlee-short.svg': svg_file('short', BLUE, NAVY),
        'conlee-short-reverse.svg': svg_file('short', BLUE, WHITE),
        'conlee-mark.svg': mark_svg(BLUE),
        'conlee-mark-navy.svg': mark_svg(NAVY),
        'conlee-mark-white.svg': mark_svg(WHITE),
        'favicon.svg': favicon(),
    }
    for n, s in files.items():
        with open(os.path.join(outdir, n), 'w') as f:
            f.write(s)
    return list(files)


if __name__ == '__main__':
    print(write_assets('/home/user/conlee-company/site/assets/brand'))
    m, t, w, h = lockup('full')
    print('full', w, h)
    m, t, w, h = lockup('short')
    print('short', w, h)
