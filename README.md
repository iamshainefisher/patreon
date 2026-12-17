# Guitar course generator

Builds the diagram sheets, guitar tabs and Patreon About text for the guitar course.

## Setup

Python 3 with matplotlib (`python3 -m pip install matplotlib`). The Inter font is used if installed, otherwise DejaVu Sans.

## Run

| Command | What it does |
| --- | --- |
| `python3 make_all.py` | Checks, then builds everything into `output/` |
| `python3 make_all.py --check` | Runs the music checks only |
| `python3 make_all.py --only 1.1` | Builds one post |

## Files

| File | What it holds |
| --- | --- |
| `theory.py` | The 12 keys in course order, root frets, note spellings, every shape, and the checks |
| `draw.py` | House colours and the diagram sheets |
| `tabs.py` | Tabs for each shape in all 12 keys |
| `posts.py` | The sections and every post in publishing order |
| `about.py` | The Patreon About text |
| `posts/` | Post drafts as written into the doc |

## Adding a post

Add an entry to `POSTS` in `posts.py`. A new kind of shape goes in `SHAPES` in `theory.py`; the checks cover it automatically.
