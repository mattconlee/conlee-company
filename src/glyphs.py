"""Turn text into SVG outline paths from Mona Sans at a chosen width/weight.

Used to build the logo so it never depends on a web font being loaded.
"""
from functools import lru_cache
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FONT = '/tmp/claude-0/s/128381204745/scratchpad/fonts/mona-latin.woff2'


@lru_cache(maxsize=None)
def inst(wdth, wght):
    f = TTFont(FONT)
    return instancer.instantiateVariableFont(f, {'wdth': wdth, 'wght': wght})


def text_path(text, wdth=125, wght=800, size=100, x=0, baseline=0, tracking=0, kern=True):
    """Return (svg path d, advance width, cap height) for text at font-size `size`.

    tracking is in thousandths of an em, added after each glyph except the last.
    """
    f = inst(wdth, wght)
    upm = f['head'].unitsPerEm
    cmap = f.getBestCmap()
    gs = f.getGlyphSet()
    hmtx = f['hmtx']
    s = size / upm
    pen = SVGPathPen(gs, ntos=lambda v: f'{v:.2f}'.rstrip('0').rstrip('.'))
    cx = 0.0
    names = [cmap[ord(c)] for c in text]
    kerns = _kern_pairs(f) if kern else {}
    for i, n in enumerate(names):
        tp = TransformPen(pen, (s, 0, 0, -s, x + cx * s, baseline))
        gs[n].draw(tp)
        adv = hmtx[n][0]
        if i < len(names) - 1:
            adv += kerns.get((n, names[i + 1]), 0)
            adv += tracking * upm / 1000
        cx += adv
    cap = f['OS/2'].sCapHeight * s
    return pen.getCommands(), cx * s, cap


def text_bounds(text, wdth=125, wght=800, size=100, tracking=0):
    f = inst(wdth, wght)
    upm = f['head'].unitsPerEm
    cmap = f.getBestCmap()
    gs = f.getGlyphSet()
    hmtx = f['hmtx']
    s = size / upm
    bp = BoundsPen(gs)
    cx = 0.0
    names = [cmap[ord(c)] for c in text]
    kerns = _kern_pairs(f)
    for i, n in enumerate(names):
        tp = TransformPen(bp, (1, 0, 0, 1, cx, 0))
        gs[n].draw(tp)
        adv = hmtx[n][0]
        if i < len(names) - 1:
            adv += kerns.get((n, names[i + 1]), 0) + tracking * upm / 1000
        cx += adv
    xmin, ymin, xmax, ymax = bp.bounds
    return xmin * s, ymin * s, xmax * s, ymax * s


@lru_cache(maxsize=None)
def _kern_pairs_cached(key):
    return {}


def _kern_pairs(f):
    """Read simple pair kerning (PairPos format 1 and 2) from GPOS."""
    key = id(f)
    cache = getattr(f, '_kp', None)
    if cache is not None:
        return cache
    pairs = {}
    if 'GPOS' in f:
        gpos = f['GPOS'].table
        for lookup in gpos.LookupList.Lookup:
            for st in lookup.SubTable:
                if lookup.LookupType == 9:
                    st = st.ExtSubTable
                if getattr(st, 'LookupType', lookup.LookupType) != 2 and lookup.LookupType not in (2, 9):
                    continue
                if not hasattr(st, 'Format'):
                    continue
                cov = st.Coverage.glyphs
                if st.Format == 1:
                    for i, g1 in enumerate(cov):
                        for pvr in st.PairSet[i].PairValueRecord:
                            v = pvr.Value1
                            if v is not None and getattr(v, 'XAdvance', 0):
                                pairs.setdefault((g1, pvr.SecondGlyph), v.XAdvance)
                elif st.Format == 2:
                    cd1 = st.ClassDef1.classDefs
                    cd2 = st.ClassDef2.classDefs
                    glyphs2 = set(cd2.keys())
                    for g1 in cov:
                        c1 = cd1.get(g1, 0)
                        rec = st.Class1Record[c1]
                        for g2 in glyphs2:
                            c2 = cd2.get(g2, 0)
                            v = rec.Class2Record[c2].Value1
                            if v is not None and getattr(v, 'XAdvance', 0):
                                pairs.setdefault((g1, g2), v.XAdvance)
    f._kp = pairs
    return pairs
