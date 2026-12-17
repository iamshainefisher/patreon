"""The Patreon About section, written from the section list in posts.py."""
from posts import SECTIONS
from theory import KEYS

def about_text():
    order = ', '.join(f'{a}–{b}' for (a, _), (b, _) in zip(KEYS[::2], KEYS[1::2]))
    lines = ['A weekly guitar course for beginners: one movable shape at a time, played in all 12 keys.', '',
             'Every Monday you get one idea: a shape on the fretboard, the notes in every key and one thing to try. '
             f'The keys always come in the same order, in pairs a fifth apart ({order}), so you learn the shape once and use it everywhere. '
             'No reading music needed.', '', "What's in each post", '',
             '* About 300 words of notes (free)', '* Diagram sheets: the shape, and the shape in all 12 keys (free)',
             '* Two minutes of audio, music only (members)', '* Guitar tab in all 12 keys (members)', '', '', 'The course:']
    for n, name, what in SECTIONS:
        lines.append(f'Part {n}, {name}: {what}')
    lines += ['Each part ends with a recap and a five-question quiz.']
    return '\n'.join(lines) + '\n'
