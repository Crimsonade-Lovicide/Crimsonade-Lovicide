# The Hoffman Files, Ep. 3: Loving v. Virginia

Production doc: the Episode 3 production doc in Claude Docs (fact base, script draft, 3D plan, music, clearance, sources).

Status: script drafted and cleared for recording; 3D scenes built (look-check renders); nothing recorded yet.

- `edit/episode.py` is the beat list (27 beats). Its text matches the doc's Script draft; each beat lists the fact-base numbers it rests on.
- `edit/recording_script.py` builds `recording_script.md` (table in reel order) and `recording_script.pdf` (print copy: the five on-camera pieces, then the 20 voice-over lines, one sentence per line, with slates, delivery notes and pronunciations).

```
FONT_DIR=<dir with Inter.ttf, BebasNeue.ttf, PlexMonoSemi.ttf> python3 edit/recording_script.py
```

## 3D (`blender/`)

Same clay look as eps. 1 and 2, built on the ep. 2 kit (`kit3.py` adds hinged doors, gable roofs, clapboard, bars and
"writing" marks that never form letters). No people, no faceless figures, no likeness.

| Scene | File | Beats | What it shows | Label on screen |
|---|---|---|---|---|
| L1 | `l1_door.py` | s01–s02 | Bedroom at night: flashlight light under the door, the door opens, the beam crosses to a framed certificate | Central Point, Caroline County · July 1958 · reconstruction |
| L3 | `l3_house.py` | s07 | Two-storey frame house at a crossroads, summer dusk, lit downstairs | Central Point · reconstruction, illustrative |
| L3B | `l3b_newer.py` | s25 | A one-storey house alone at dusk, porch light on | Illustration |
| L4 | `l4_jail.py` | s08 | County jail corridor, two barred cells, one bulb | Caroline County jail, Bowling Green · July 1958 · illustration |
| L5 | `l5_courthouse.py` | s09, s14 | Brick county courthouse with an arcade and cupola, winter daylight | Caroline County Circuit Court · January 6, 1959 · illustration |
| L5B | `l5b_bench.py` | s09, s14 | Inside a small county courtroom, empty bench | Illustration |
| L7 | `l7_letter.py` | s13 | Kitchen table: addressed envelope, unfolded letter, pen | 1151 Neal Street NE, Washington · 1963 · reconstruction, illustrative |
| L9 | `l9_court.py` | s18, s21 | High courtroom: columns, red drapery, nine empty chairs, lectern | Supreme Court of the United States · April 10, 1967 · illustration |
| L10 | `l10_map.py` | s24 | The states as clay tiles; the sixteen of 388 U.S. 1, n. 5 glow amber, go dark together; Alabama keeps a faint glow, then goes out | States with laws banning interracial marriage, June 12, 1967 (388 U.S. 1, n. 5) |

Choices that differ from the production doc's first plan:

- **The map goes dark all at once**, not state by state: the ruling ended all sixteen laws on the same day, so a staggered fade would suggest dates that did not exist. Alabama's lingering glow stands for the words left in its constitution until November 7, 2000; the edit adds the "2000" tag.
- **The courthouse, the jail and the house are generic.** No photographs were used, so none is a model of the real building, and each is labelled "illustration" or "illustrative".
- **The closing house stands alone.** Where Richard Loving's house stood relative to the Jeter house is not in the record we hold, so it is not placed beside it.
- **The certificate, the envelope and the letter carry marks, not words.** Their real wording is not in hand, and legible invented text would be a fabrication.

Camera work (all scenes): slow push-ins or pull-aways, shallow focus, a slight handheld drift on the night scenes,
and darkened frame edges (`kit3.py`: `focus`, `focus_empty`, `handheld`, `zoom`, `flicker`, `vignette`). L1 creeps
toward the door and flinches when it opens, then racks focus to the certificate; the L4 bulb stutters twice.

## Music

Three cues from the YouTube Audio Library (free, cleared for monetized YouTube videos). Human-composed tracks only, no
vocals, no AI music. Tracks to be picked; the Epidemic Sound tracks used in the scored preview set the brief:

| Cue | File in `music/` | Reel time | Over | Brief (preview track) |
|---|---|---|---|---|
| 1 | `cue1_tense.mp3` | 0:00–0:43, must hit hard at the door (0:20) | Arrest, jail | Dark, tense strings or pulses ("Shifting Angles", Experia) |
| 2 | `cue2_sorrow.mp3` | 0:41–1:13 | Trial, exile, the letter | Slow, sad, orchestral or piano ("Reflections", Erik Fernholm) |
| 3 | `cue3_resolve.mp3` | 1:11–1:48, peaks as the map goes dark (1:34) | Supreme Court, the map, the last house | Solemn build to a hopeful swell ("Moon Child", Bonnie Grace) |

Prefer tracks marked "No attribution required"; if one needs attribution, its credit line goes in the episode
description. The tracks are not committed. Set each cue's in-point, timing and volume in the `CUE1`–`CUE3` lines at
the top of `./score_ep3.sh`, which lays them under the story-order reel.

The map uses the Census Bureau's state boundaries via `us-atlas` (`blender/data/SOURCE.md`).

```
pip install "bpy==4.2.*" shapely     # Blender 4.2 as a Python module (Python 3.11)
./render_ep3.sh                      # look-check renders: 960x540, 8 samples, every 2nd frame
```

Fonts come from `../ep01-hot-coffee/fonts` (see the ep. 1 README).

Rules for this episode: the Lovings are never depicted, no Grey Villet photographs, no AI imagery, no synthetic voice. Quotations go on screen word for word from the opinions and the oral-argument transcript.
