"""Diagram sheets in the house style: 1200 px wide at 2x (2400 px images), Inter type, the series colours."""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle
from matplotlib import font_manager as fm

from theory import KEYS, STRING_NAMES, SHAPES, shape, note_names, key_label, disp, broken

for f in fm.findSystemFonts():
    if 'Inter' in os.path.basename(f):
        try: fm.fontManager.addfont(f)
        except Exception: pass
plt.rcParams['font.family'] = ['Inter', 'DejaVu Sans']

INK, MUTE, LINE = '#1f2430', '#6b7280', '#d5dae3'
TONE, TONE_E = '#dbe6f7', '#3b6fb6'
ACC, ACC_E = '#f4a340', '#c97a12'
PANEL, BOARD = '#f5f6fa', '#fbfaf7'
OUT = 'output/diagrams'
COURSE = 'Guitar course'


class Canvas:
    def __init__(self, W, H):
        self.W, self.H = W, H
        self.fig = plt.figure(figsize=(W / 100, H / 100), dpi=200)
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, W); self.ax.set_ylim(H, 0); self.ax.axis('off')

    def text(self, x, y, s, size=12, color=INK, weight='normal', ha='left', va='center', z=6):
        self.ax.text(x, y, s, fontsize=size * 0.75, color=color, weight=weight, ha=ha, va=va, zorder=z)

    def rect(self, x, y, w, h, fc=PANEL, ec='none', lw=1, r=0, z=1):
        if r:
            p = FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc, ec=ec, lw=lw, zorder=z)
        else:
            p = Rectangle((x, y), w, h, fc=fc, ec=ec, lw=lw, zorder=z)
        self.ax.add_patch(p)

    def line(self, x1, y1, x2, y2, c=LINE, lw=1, z=2):
        self.ax.plot([x1, x2], [y1, y2], color=c, lw=lw, zorder=z, solid_capstyle='butt')

    def dot(self, x, y, r, fc, ec, label='', tc='#fff', size=9, lw=1.1):
        self.ax.add_patch(Circle((x, y), r, fc=fc, ec=ec, lw=lw, zorder=5))
        if label:
            self.text(x, y + 0.5, label, size=size, weight='bold', color=tc, ha='center', z=7)

    def save(self, name):
        os.makedirs(OUT, exist_ok=True)
        path = os.path.join(OUT, name)
        self.fig.savefig(path, dpi=200, facecolor='white')
        plt.close(self.fig)
        return path


def header(c, code, title, sub):
    c.rect(30, 26, 92, 54, fc=INK, r=8)
    c.text(76, 53, code, size=22 if len(code) < 4 else 19, weight='bold', color='#fff', ha='center')
    c.text(140, 42, title, size=25, weight='bold')
    c.text(140, 72, sub, size=13, color=MUTE)
    c.text(c.W - 34, 53, COURSE, size=13, color=MUTE, ha='right')


def deg_style(d):
    """Root dark; notes that differ from the major scale orange; the rest light blue."""
    if d == '1':
        return INK, INK, '#ffffff'
    if d[0] in '♭#':
        return ACC, ACC_E, INK
    return TONE, TONE_E, INK


def neck(c, x, y, w, notes, first, nfrets=5, sp=18, label='deg', names=None, r=9.5, size=8.5, num_gap=18):
    """A horizontal neck: high e at the top, low E at the bottom. notes = (string, fret, degree, midi)."""
    fw = w / nfrets
    c.rect(x, y, fw * nfrets, sp * 5, fc=BOARD, z=1)
    for k in range(nfrets + 1):
        c.line(x + k * fw, y, x + k * fw, y + sp * 5, c=LINE, lw=1.1)
    for i in range(6):
        c.line(x, y + i * sp, x + nfrets * fw, y + i * sp, c='#4b5563', lw=0.7 + i * 0.18)
        c.text(x - 14, y + i * sp, STRING_NAMES[5 - i], size=9.5, color=MUTE, ha='center')
    for k in range(nfrets):
        c.text(x + (k + 0.5) * fw, y + sp * 5 + num_gap, str(first + k), size=9.5, color=MUTE, ha='center')
    for s, f, d, p in notes:
        fc, ec, tc = deg_style(d)
        lab = d if label == 'deg' else disp(names[d])
        c.dot(x + (f - first + 0.5) * fw, y + (5 - s) * sp, r, fc, ec, lab, tc, size if len(lab) == 1 else size - 1.2)
    return fw


def legend(c, y, items, note=''):
    x = 40
    for d, lab in items:
        fc, ec, tc = deg_style(d)
        c.dot(x + 10, y, 10, fc, ec, d, tc, 8.4 if len(d) == 1 else 7.4)
        c.text(x + 28, y, lab, size=12, color=MUTE)
        x += 64 + len(lab) * 7.4
    if note:
        c.text(c.W - 40, y, note, size=12, color=MUTE, ha='right')


# ---------------------------------------------------------------- Section 1 sheets
def shape_sheet(code, kind, title, sub, example='C'):
    """The shape itself, big, with degrees and the fret-hand fingers, shown in one example key."""
    fret = dict(KEYS)[example]
    notes = shape(kind, fret)
    sp_ = SHAPES[kind]
    first = fret + sp_['lo']
    W, H = 1200, 640
    c = Canvas(W, H)
    header(c, code, title, sub)
    c.rect(30, 104, W - 60, 470, fc=PANEL, r=10, z=0)
    c.text(60, 140, f'The shape, shown in {key_label(example, "major" if "major" in kind else "minor")} '
                    f'(root on the 6th string, fret {fret})', size=17, weight='bold')
    c.text(60, 166, 'Numbers are scale degrees. Play from the low root up two octaves and back down.', size=13, color=MUTE)
    fw = neck(c, 110, 210, W - 230, notes, first, nfrets=4, sp=40, r=17, size=13, num_gap=34)
    # fret-hand fingers under the board: one finger per fret
    lo = fret + sp_['lo']
    for k in range(4):
        c.text(110 + (lo - first + k + 0.5) * fw, 478, f'finger {k + 1}', size=12, color=TONE_E, ha='center', weight='bold')
    names = note_names(kind, example)
    order = '  '.join(disp(names[d]) for d in sp_['deg'])
    c.text(60, 520, f'Notes in {key_label(example, "major" if "major" in kind else "minor")}:  {order}', size=14, weight='bold', color=TONE_E)
    c.text(60, 548, 'Move the whole shape so the dark root sits on the fret for your key: the same fingers, a new key.',
           size=13, color=MUTE)
    degs = sp_['deg']
    legend(c, 604, [('1', 'Root')] + [(d, '') for d in degs[1:]][:0] +
           ([('♭3', 'Differs from the major scale')] if any(d[0] == '♭' for d in degs) else []),
           'One finger per fret: finger 1 on the lowest fret of the shape.')
    return c.save(f'{code}-{kind.replace(" ", "-")}-shape.png')


def keys_sheet(code, kind, title, sub):
    """The same shape in all 12 keys, in course order: pairs a fifth apart."""
    W, cw, ch = 1200, 560, 186
    H = 112 + 6 * ch + 56
    c = Canvas(W, H)
    header(c, code, title, sub)
    q = 'major' if 'major' in kind else 'minor'
    sp_ = SHAPES[kind]
    for i, (name, fret) in enumerate(KEYS):
        row, col = divmod(i, 2)
        x, y = 30 + col * (cw + 20), 104 + row * ch
        c.rect(x, y, cw, ch - 16, fc=PANEL, r=8, z=0)
        names = note_names(kind, name)
        c.text(x + 18, y + 26, f'{key_label(name, q)} {q}' if 'scale' in kind else f'{key_label(name, q)} {kind.split()[0]}',
               size=16, weight='bold')
        c.text(x + cw - 18, y + 27, f'6th string, fret {fret}', size=12.5, color=MUTE, ha='right')
        c.text(x + 18, y + 50, '  '.join(disp(names[d]) for d in sp_['deg']), size=12.5, color=TONE_E, weight='bold')
        first = fret + sp_['lo']
        neck(c, x + 40, y + 70, cw - 64, shape(kind, fret), first, nfrets=4,
             sp=14, label='name', names=names, r=8.2, size=7.6)
        if col == 0:
            c.text(x + cw + 10, y + (ch - 16) / 2, '→', size=16, color=MUTE, ha='center')
    legend(c, 104 + 6 * ch + 20, [('1', 'Root')],
           'Each row is a pair a fifth apart: the second key is 7 frets up or 5 frets down from the first.')
    return c.save(f'{code}-{kind.replace(" ", "-")}-12-keys.png')
