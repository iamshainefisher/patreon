"""Build every diagram, the tabs and the Patreon About text for the guitar course.

    python3 make_all.py            everything into output/
    python3 make_all.py --check    run the music checks only
    python3 make_all.py --only 1.1 just that post

Nothing is drawn unless every key, shape and note name passes its check.
"""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import theory
from posts import POSTS


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--out', default='output'); ap.add_argument('--only', nargs='*'); ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    bad = theory.check_all()
    if bad:
        print('Stopped: fix these first:'); [print('  -', b) for b in bad]; sys.exit(1)
    print(f'Checks passed: 12 keys, {len(theory.SHAPES)} shapes, note spellings, broken intervals 3rds to octaves.')
    if a.check:
        return
    import draw, tabs, about
    draw.OUT = os.path.join(a.out, 'diagrams')
    made, tab_text = [], ['# Guitar course: tabs\n']
    for p in POSTS:
        if a.only and p['code'] not in a.only:
            continue
        if p.get('built'):
            made.append(draw.shape_sheet(p['code'], p['kind'], p['shape_title'], p['shape_sub']))
            made.append(draw.keys_sheet(p['code'], p['kind'], p['keys_title'], p['keys_sub']))
            tab_text.append(tabs.post_tabs(p))
            print(f'  {p["code"]:5} {p["title"]}')
    os.makedirs(a.out, exist_ok=True)
    open(os.path.join(a.out, 'tabs.md'), 'w').write('\n'.join(tab_text))
    open(os.path.join(a.out, 'about.txt'), 'w').write(about.about_text())
    print(f'Made {len(made)} images, output/tabs.md and output/about.txt.')


if __name__ == '__main__':
    main()
