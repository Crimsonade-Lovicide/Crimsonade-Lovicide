# Lancer — 30s action sequence

**Final cut:** `lancer_final_30s_1080p.mp4` (Kling 3.0 Pro, 1080p, 30s, hit at ~17.3s).
Pro parts: `pro/partA_pro.mp4` (job `b316dd28-7581-485f-9011-e109ae8d1f39`) and
`pro/partB_pro.mp4` (job `a2c3c343-f589-47c8-a9b1-d6b952a7569c`, start frame
`frames/partA_pro_last.jpg`). Joined with ffmpeg, CRF 17, 0.75s fade at the very end.
Pro changes vs. the drafts: domed riveted diving-style helmet (not a T-visor), the mech
described as tall enough that its knees reach the clouds, the upright spiked lance, and
the mech toppling backward away from the lancer.

The sections below cover the earlier Standard drafts.

A lone armoured lancer anchors a seismic pile-lance on a frozen sea at night and
brings down a colossal walking fortress. Original concept, built to match the feel of
a reference brief (naval coil-cannon sequence) without copying it.

## Files

| Path | What it is |
|---|---|
| `lancer_draft_30s.mp4` | Part A + Part B joined, 1.4s fade to black at the end |
| `dl/partA_draft.mp4` | Part A raw (0–15s, the build) |
| `dl/partB_draft.mp4` | Part B raw (15–30s, the payoff) |
| `frames/partA_last.jpg` | Last frame of Part A, used as Part B's `start_image` |
| `frames/*_contact.jpg` | Contact sheets for review |
| `dl/partA_v2_draft.mp4` | Part A re-draft: walker fixed as one two-legged mech throughout |
| `frames/partA_v2_last.jpg` | Last frame of the Part A re-draft (start frame for the next Part B) |

## Generation

- Platform: Higgsfield, model `kling3_0`, mode `std`, 16:9, 15s, sound on, 30 credits per part.
- Part A job: `4f856302-86ca-4e8f-9735-c33d303304d4`
- Part B job: `2a806260-7202-43a3-8c34-a59ac9f5a07e` (start_image = Part A last frame)
- Part A re-draft job: `d7a7c647-83a9-4cdf-8f8d-156c66f7bc8a` (same settings; prompt below)
- Join: `ffmpeg` concat, re-encoded H.264 CRF 18 / AAC 192k.

## Known issues in this draft

1. The walker's design drifts: bridge-legged platform in Part A, two-legged mech in Part B.
2. The fall reads as kneeling/sinking rather than a forward topple.
3. The helmet slit does not dim on its own; the fade to black was added in the edit.
4. The spray surge over the lancer is missing; the frozen-snowflake beat is unconfirmed.
5. Audio is present but not checked by ear (the "Nå!" radio line is unverified).

**Re-draft (Part A v2):** issue 1 is fixed. The mech is the same two-legged war mech in
every shot, and the lancer is clearly visible in the closing frame. New quirks: the lance
now stands upright on a small tripod rather than pointing into the ice, and the mech reads
smaller than "hundreds of meters" in the wide shots.

Original next step: describe the walker as the Part B two-legged mech in both prompts,
re-draft Part A on Standard, then render both parts on Pro.

## Prompts

### Part A

```
Photoreal live-action sci-fi, anamorphic lens, heavy film grain, muted cold grade. Night blizzard on a frozen northern sea. Palette: blue-black, snow white, frosted gunmetal. The only warm color anywhere is amber.

Fast-cut action sequence:
1. Extreme wide from the top of a harbor wall: shore artillery fires in a rolling line, orange muzzle flashes punching through falling snow, tracers vanishing into the blizzard; far out on the ice a searchlight beam sweeps down from something hundreds of meters tall.
2. Handheld worm's-eye shot on the ice: a colossal armored mechanical foot the size of a building slams down, the ice cracking in a ring, snow blasting outward, camera shaking.
3. Tracking shot from behind: a lone armored figure in frosted gunmetal plate armor and a heavy grey fur-lined cloak drags a huge squared black steel pile-lance on a sled across the ice toward the giant, cloak whipping in the wind.
4. 200mm long-lens extreme wide: a four-legged walking fortress emerges from the blizzard, legs like bridge towers, hull lost in the snow clouds, cold searchlights sweeping the ice; the armored figure is a tiny dark speck in the foreground.
5. Close-up: the figure slams the lance's three-spike tripod anchor into the ice, ice chips flying.
6. Macro inserts: an armored gauntlet cranks a breech wheel; amber light fills the lance's charge rings one by one toward the tip; a frosted pressure gauge needle pins into the red.
7. Extreme close-up inside the sealed helmet, deep shadow, no face: a single narrow vertical amber slit of light ignites.
8. Close shot along the glowing lance: the falling snowflakes freeze motionless in mid-air around it.
9. Low symmetrical head-on wide: the figure braced behind the anchored lance, gauntlet closing on the trigger lever, the giant's foot rising in the storm far behind.

Exactly one armored figure, one lance, one walking fortress. No text, no subtitles.

Audio: no music. Booming artillery, howling wind, a thunderous footfall and groaning ice, steel scraping on ice, a rising electrical charging whine, then sudden near-silence with a thin high ringing, and a radio voice shouts "Nå!"
```

### Part B

```
Continue this exact scene. Photoreal live-action sci-fi, anamorphic lens, heavy film grain, muted cold grade. Night blizzard on a frozen sea. Palette: blue-black, snow white, frosted gunmetal; amber is the only warm color.

Fast-cut action sequence:
1. Same low head-on shot: the armored figure crouched behind the tripod-anchored lance pulls the trigger. The lance fires straight down into the ice with a blinding amber-white detonation; a shockwave ring blasts the snow flat; recoil shoves the figure backward, boots gouging the ice, grey fur cloak ripping back.
2. Over the shoulder from behind the figure, looking toward the giant foot: a visible pressure wave races away through the ice, lifting it in a rolling ridge.
3. Ice-level close-up: the tripod's steel spikes bend and shriek.
4. Extreme close-up of the sealed helmet: the vertical amber slit flares bright.
5. Aerial extreme wide: black cracks race across the frozen sea from the tiny figure to the colossal walking fortress, spreading like a web.
6. Low tracking shot along the main crack: house-sized slabs of ice tilt up, black water blasting through in tall geysers.
7. Extreme wide: the ice collapses under the walking fortress's front legs, one leg snaps, and the colossus pitches forward and crashes into the black sea, throwing up a wall of spray and shattered ice hundreds of meters high, its searchlights swinging wildly.
8. Wide handheld: a surge of broken ice and spray rolls back and slams over the armored figure, still braced at the lance, a black silhouette against white spray.
9. Long-lens wide: the giant hull sinks, its searchlights going dark one by one under the water; snow begins falling again; steam pours off the lance as its amber glow fades.
10. Extreme close-up inside the helmet, deep shadow, no face: the vertical amber slit slowly dims to nothing. Fade to black.

Exactly one armored figure, one lance, one walking fortress. No text, no subtitles.

Audio: no music. A colossal detonation thunderclap, a deep sub-bass shock rolling through the ice, shrieking steel, ice cracking like gunshots, roaring water, a grinding metal scream as the leg snaps, a titanic splash, roaring spray, then hissing steam, ticking metal, soft snowfall, a low power-down hum, and silence.
```

### Part A v2 (re-draft) — change from Part A

Adds this line after the palette, and swaps every "walking fortress" for "the mech":

```
The enemy is always the same giant: a colossal two-legged humanoid war mech, hundreds of meters tall, heavy slab-armored legs ending in huge clawed armored feet, a hunched armored torso, twin cold-white searchlights on its shoulders. It is never a building, bridge or platform.
```

Final shot changed to: "the armored figure kneels clearly visible behind the anchored lance, gauntlet on the trigger lever, amber rings glowing; behind him the mech's giant clawed foot looms in the storm."
