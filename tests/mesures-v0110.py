"""Avant (0.100) / après (0.110) : l, r, zéro. Unités de 2000 par cadratin, contours réels (glyf)."""
from fontTools.ttLib import TTFont
def m(path):
    f = TTFont(path); g = f['glyf']; h = f['hmtx']; cm = f.getBestCmap()
    ink = lambda n: (g[n].xMin, g[n].xMax)
    adv = lambda s: sum(h[cm[ord(c)]][0] for c in s)
    l0, l1 = ink('l'); I0, I1 = ink('I'); z0, z1 = ink('zero'); O0, O1 = ink('O'); r0, r1 = ink('r')
    return dict(l_ink=l1 - l0, I_ink=I1 - I0, l_minus_I=(l1 - l0) - (I1 - I0), r_ink=r1 - r0,
                r_rsb=h['r'][0] - r1, rn=adv('rn'), m=adv('m'), rn_minus_m=adv('rn') - adv('m'),
                zero_ink=z1 - z0, O_ink=O1 - O0, zero_over_O=round((z1 - z0) / (O1 - O0), 2))
for st in ('Light', 'Regular', 'SemiBold', 'Bold', 'Italic', 'BoldItalic'):
    a = m(f'tests/avant-v0.100/equinoxe-v0100-{st}.ttf'); b = m(f'fonts/equinoxe-{st}.ttf')
    print(st)
    for k in a: print(f'   {k:12s} {a[k]!s:>7} -> {b[k]!s:>7}')
