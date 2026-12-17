"""Every post in publishing order. Add a post here and run make_all.py."""

SECTIONS = [
    (1, 'Scales in every key', 'the major scale, major and minor arpeggios, major and minor pentatonic, and the major scale in broken 3rds to octaves, all in 12 keys.'),
    (2, 'Chords in every key', 'the seven chords of each major key, the common progressions and 7th chords.'),
    (3, 'Modes', 'the seven modes as shapes from the 6th string, each in 12 keys.'),
    (4, 'Chords in each mode', "each mode's seven chords, its home chord and its signature move."),
    (5, 'Styles by mode', 'chord sequences for different styles of music, grouped by mode, with reference songs.'),
]

# kind = the shape in theory.SHAPES; built = True once the post's diagrams are made
POSTS = [
    dict(code='1.1', section=1, title='The major scale', kind='major scale', built=True,
         shape_title='The major scale: one shape, every key',
         shape_sub='Seven notes, two octaves, one hand position. Learn it once, then move it.',
         keys_title='The major scale in all 12 keys',
         keys_sub='The same shape at a new fret. Keys come in pairs a fifth apart, round the circle of fifths.'),
    dict(code='1.2', section=1, title='Major triad arpeggios', kind='major arpeggio'),
    dict(code='1.3', section=1, title='Major pentatonic', kind='major pentatonic'),
    dict(code='1.4', section=1, title='Minor triad arpeggios', kind='minor arpeggio'),
    dict(code='1.5', section=1, title='Minor pentatonic', kind='minor pentatonic'),
] + [dict(code=f'1.{5 + i}', section=1, title=f'Major scale in broken {w}', broken=n)
     for i, (n, w) in enumerate([(3, '3rds'), (4, '4ths'), (5, '5ths'), (6, '6ths'), (7, '7ths'), (8, 'octaves')], 1)] + [
    dict(code='R1', section=1, title='Section 1 recap'),
]
