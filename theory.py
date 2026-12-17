"""Music data and checks for the guitar course. Every shape is worked out here and checked before drawing."""

LETTERS = 'CDEFGAB'
LETTER_PC = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
OPEN = [40, 45, 50, 55, 59, 64]          # E A D G B e as MIDI numbers, low E = string 0
STRING_NAMES = ['E', 'A', 'D', 'G', 'B', 'e']

# The course's key order: pairs a fifth apart, running round the circle of fifths.
# (name as taught, root fret on the 6th string)
KEYS = [('C', 8), ('G', 3), ('D', 10), ('A', 5), ('E', 12), ('B', 7),
        ('F#', 2), ('C#', 9), ('G#', 4), ('D#', 11), ('A#', 6), ('F', 13)]

STEPS = {'major': [0, 2, 4, 5, 7, 9, 11], 'minor': [0, 2, 3, 5, 7, 8, 10]}
DEGREES = {'major': ['1', '2', '3', '4', '5', '6', '7'], 'minor': ['1', '2', '♭3', '4', '5', '♭6', '♭7']}


def pc(name):
    return (LETTER_PC[name[0]] + name.count('#') - name.count('b')) % 12


def disp(n):
    return n.replace('bb', '𝄫').replace('b', '♭') if len(n) > 1 else n


def spell(root, steps):
    """Spell a seven-note scale with one of each letter."""
    out = []
    for k, st in enumerate(steps):
        letter = LETTERS[(LETTERS.index(root[0]) + k) % 7]
        d = (pc(root) + st - LETTER_PC[letter]) % 12
        d = d - 12 if d > 6 else d
        out.append(letter + {-2: 'bb', -1: 'b', 0: '', 1: '#', 2: '##'}[d])
    return out


def enharmonic(name):
    flats = {'C#': 'Db', 'D#': 'Eb', 'F#': 'Gb', 'G#': 'Ab', 'A#': 'Bb'}
    return flats.get(name, name)


def key_spelling(name, quality):
    """The usual written name of the key: the spelling with no double sharps and fewer accidentals.
    Returns (written root, notes). G# major is written A♭ major, A# minor is written B♭ minor."""
    options = [name] + ([enharmonic(name)] if enharmonic(name) != name else [])
    best = None
    for r in options:
        notes = spell(r, STEPS[quality])
        score = (sum('##' in n or 'bb' in n for n in notes), sum(len(n) > 1 for n in notes))
        if best is None or score < best[0]:
            best = (score, r, notes)
    return best[1], best[2]


def key_label(name, quality='major'):
    written, _ = key_spelling(name, quality)
    return disp(written) if written == name else f'{disp(written)} ({name})'


# ---------------------------------------------------------------- one-position shapes
# Each shape is found by walking up the scale from the root on the 6th string, staying on a string
# while the next note fits inside the hand position, then moving to the next string.
# lo/hi are frets relative to the root fret: -1..2 is "root under the 2nd finger" (major shapes),
# 0..3 is "root under the 1st finger" (minor shapes and the minor pentatonic box).
SHAPES = {
    'major scale':      dict(steps=[0, 2, 4, 5, 7, 9, 11], deg=['1', '2', '3', '4', '5', '6', '7'], lo=-1, hi=2),
    'major arpeggio':   dict(steps=[0, 4, 7], deg=['1', '3', '5'], lo=-1, hi=2),
    'major pentatonic': dict(steps=[0, 2, 4, 7, 9], deg=['1', '2', '3', '5', '6'], lo=-1, hi=2),
    'minor arpeggio':   dict(steps=[0, 3, 7], deg=['1', '♭3', '5'], lo=0, hi=3),
    'minor pentatonic': dict(steps=[0, 3, 5, 7, 10], deg=['1', '♭3', '4', '5', '♭7'], lo=0, hi=3),
}
SHAPE_QUALITY = {'major scale': 'major', 'major arpeggio': 'major', 'major pentatonic': 'major',
                 'minor arpeggio': 'minor', 'minor pentatonic': 'minor'}


def shape(kind, root_fret):
    """Notes from the root on the 6th string up two octaves, as (string, fret, degree, midi)."""
    sp = SHAPES[kind]
    lo, hi = root_fret + sp['lo'], root_fret + sp['hi']
    root = OPEN[0] + root_fret
    # every scale pitch from the root up two octaves
    pitches = [root + 12 * o + s for o in range(2) for s in sp['steps']] + [root + 24]
    degs = sp['deg'] * 2 + ['1']
    out, string = [], 0
    for p, d in zip(pitches, degs):
        while string < 6 and not (lo <= p - OPEN[string] <= hi):
            string += 1
        assert string < 6, (kind, root_fret, p)
        out.append((string, p - OPEN[string], d, p))
    return out


def note_names(kind, key_name):
    """Note names for a shape in a key, using the key's written spelling."""
    q = SHAPE_QUALITY[kind]
    written, scale = key_spelling(key_name, q)
    full = DEGREES[q]
    return {d: scale[full.index(d)] for d in SHAPES[kind]['deg']}


def broken(n):
    """Broken intervals in the major scale shape: index pairs up the shape, then back down.
    n = 3 for 3rds ... 8 for octaves."""
    k = n - 1
    up = [(i, i + k) for i in range(0, 15 - k)]
    down = [(j, j - k) for j in range(14, k - 1, -1)]
    return up, down


def check_all():
    bad = []
    for name, fret in KEYS:
        if (OPEN[0] + fret) % 12 != pc(name):
            bad.append(('root fret', name, fret))
        for kind, sp in SHAPES.items():
            try:
                notes = shape(kind, fret)
            except AssertionError as e:
                bad.append(('shape', kind, name, str(e))); continue
            ps = [p for *_, p in notes]
            n_expected = 2 * len(sp['steps']) + 1
            if len(notes) != n_expected or ps != sorted(ps) or len(set(ps)) != len(ps):
                bad.append(('shape order', kind, name))
            if ps[0] != OPEN[0] + fret or ps[-1] != OPEN[0] + fret + 24:
                bad.append(('two octaves', kind, name))
            frets = [f for _, f, _, _ in notes]
            if min(frets) < 1 or max(frets) - min(frets) > 3:
                bad.append(('hand position', kind, name, frets))
            for s, f, d, p in notes:
                if OPEN[s] + f != p or (p - OPEN[0] - fret) % 12 != sp['steps'][sp['deg'].index(d)]:
                    bad.append(('note', kind, name, s, f, d))
            names = note_names(kind, name)
            for s, f, d, p in notes:
                if pc(names[d]) != p % 12:
                    bad.append(('spelling', kind, name, d, names[d]))
        for q in ('major', 'minor'):
            w, sc = key_spelling(name, q)
            if any('##' in n or 'bb' in n for n in sc) or len({n[0] for n in sc}) != 7:
                bad.append(('key spelling', name, q, sc))
    for n in range(3, 9):
        up, down = broken(n)
        if any(b - a != n - 1 for a, b in up) or any(a - b != n - 1 for a, b in down):
            bad.append(('broken', n))
    return bad
