# Snipe

Make original breakbeats as MIDI files, in the spirit of the classic breaks and without copying one.

Snipe writes 23 clips: a four-bar home break called the Stagger, versions that drift further from it, chopped versions for a sliced sample, and a set that repairs itself step by step. The same seed always gives the same clips.

It is written for Python 3.8 or later and needs nothing else. It is tested on 3.9, 3.10, 3.12 and 3.14.

```sh
python3 snipe.py                  # all the clips, in ./snipe_out
python3 snipe.py --seed 8086      # a different set
python3 snipe.py --home-only      # just the home break
python3 -m unittest discover -s tests
```

Load the drum clips on any General MIDI drum kit. The chop clips expect one bar cut into sixteen slices starting at C1. `manifest.md` in the output folder explains each clip.

[stagger_break_design.md](stagger_break_design.md) is the design document. It covers the break, building a kit, chopping, and arranging the clips into a 20-minute piece in Ableton Live.

- The tests check that the files are valid MIDI and repeatable. They cannot tell you whether a clip sounds good.
- Nobody has recorded a check of the clips in Ableton Live for this release.
- The clips are MIDI notes only. Snipe includes no recordings or samples.

**The clips you make with Snipe are yours to use, including in music you sell.** You do not need a commercial licence for that.

Licensed under AGPL-3.0; see [LICENSE](LICENSE). Commercial licences are available from Griswold & Hamilton Technologies LLC.
