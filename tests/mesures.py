"""Mesures objectives : hauteur d'x, condensation, contraste, paires confusables, couverture FR."""
import sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.boundsPen import BoundsPen
import pathops
def load(path, wght=None, ital=False):
    f = TTFont(path)
    if 'fvar' in f: f = instantiateVariableFont(f, {'wght': wght, 'wdth': 100})
    return f
def cross(f, ch, axis, v, tan=0):
    gs = f.getGlyphSet(); p = pathops.Path(); gs[f.getBestCmap()[ord(ch)]].draw(p.getPen(glyphSet=gs))
    ins = [p.contains((t, v) if axis == 'x' else (v, t)) for t in range(-300, 2300)]
    return [i - 300 for i in range(1, len(ins)) if ins[i] != ins[i-1]]
def adv(f, s): cm = f.getBestCmap(); return sum(f['hmtx'][cm[ord(c)]][0] for c in s)
rows = []
lc = 'abcdefghijklmnopqrstuvwxyz'
for label, f in [('Cabin Regular', load('src/Cabin-VF.ttf', 400)), ('equinoxe Regular', TTFont('fonts/equinoxe-Regular.ttf')),
                 ('Cabin Bold', load('src/Cabin-VF.ttf', 700)), ('equinoxe Bold', TTFont('fonts/equinoxe-Bold.ttf'))]:
    x = f['OS/2'].sxHeight; c = f['OS/2'].sCapHeight
    cm = f.getBestCmap(); w = f['hmtx'][cm[ord('o')]][0]
    l = cross(f, 'l', 'x', 600); stem = l[1] - l[0]
    ov = cross(f, 'o', 'y', w // 2 + 0); top = ov[-1] - ov[-2]
    H = cross(f, 'H', 'y', f['hmtx'][cm[ord('H')]][0] // 2); bar = H[1] - H[0]
    print(f"{label:17s} x/cap={x/c:.3f} x={x} chasse a-z={adv(f, lc)} fût l={stem} haut o={top} barre H={bar} ratio horiz/vert={top/stem:.2f}")
    # confusables : différence de silhouette
    def bb(ch):
        b = BoundsPen(f.getGlyphSet()); f.getGlyphSet()[cm[ord(ch)]].draw(b); return b.bounds
    print('   I', bb('I'), 'l', bb('l'), '1', bb('1'), '| O', bb('O'), '0', bb('0'))
    print(f"   rn={adv(f,'rn')} m={adv(f,'m')}  cl={adv(f,'cl')} d={adv(f,'d')}")
need = "éèêëàâäîïôöùûüçœæÿÉÈÊËÀÂÎÏÔÙÛÜÇŒÆŸ«»\u202f\u00a0’–—…"
for fn in sys.argv[1:] or ['fonts/equinoxe-Regular.ttf']:
    cm = TTFont(fn).getBestCmap(); miss = [c for c in need if ord(c) not in cm]
    print(fn, 'manquants FR:', miss or 'aucun')
