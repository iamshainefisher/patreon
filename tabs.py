"""Guitar tabs, built from the checked shapes in theory.py."""
from theory import KEYS, STRING_NAMES, shape, key_label


def shape_tab(kind, fret):
    """Up two octaves and back down, one note per column, high e on top."""
    notes = shape(kind, fret)
    seq = notes + notes[-2::-1]
    rows = [n + '|-' for n in reversed(STRING_NAMES)]
    for s, f, _, _ in seq:
        for r in range(6):
            rows[r] += (str(f) if 5 - s == r else '').ljust(3, '-')
    return '\n'.join(r + '|' for r in rows)


def post_tabs(post):
    if not post.get('kind'):
        return ''
    q = 'major' if 'major' in post['kind'] else 'minor'
    out = [f'## {post["code"]}: {post["title"]}\n']
    for name, fret in KEYS:
        out.append(f'**{key_label(name, q)}** (root on the 6th string, fret {fret})\n\n```text\n{shape_tab(post["kind"], fret)}\n```\n')
    return '\n'.join(out)
