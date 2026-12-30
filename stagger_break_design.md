# The Stagger — Home Break Design & 20-Minute Piece Roadmap

Companion document to `snipe.py`. This is the build spec: the break itself, the kit that plays it, the signal chain that fakes 1969, the chop workflow, and the arrangement map that turns 23 generated clips into one 20-minute piece.

Working tempos: **compose and print at 136 BPM**, then repitch the audio to **~170 BPM** (Re-Pitch warp). The shift is 12 × log₂(170/136) = **+3.86 semitones** — the same pitch lie that made jungle sound like jungle. All Snipe MIDI embeds 136.

---

## 1. The home break: "The Stagger"

Four bars, one narrative: **taught → echoed → stretched → snapped.** Bars 1–2 state the rules, bar 3 delays the signature accent by one 16th (suspension), bar 4 pulls it one 16th *early* and marks the scar with a crash. Same grammar class as the Amen's turnaround, none of the same notes.

The six behaviors it satisfies: double-kick launch (1 and the "a" of 1), backbeat anchor on 2, second accent arriving *early* (the "&" of 3 — the lope), ghost-note connective tissue, cymbal wash as glue, one crash-marked displacement per phrase.

Steps are 1–16 (beat 1 = step 1, beat 2 = step 5, beat 3 = step 9, beat 4 = step 13). Velocities in parentheses; timing offsets in ticks at 480 tpq, where **10 ticks ≈ 9.2 ms at 136 BPM**. Positive = drags behind the grid, negative = pushes ahead.

**Bar 1 — statement**

```
step:   1    2  3    4    5    6  7    8  9    10   11   12  13   14   15   16
kick:   X                 x                    X                            x
        (118,-4)      (96,-2)              (112,-4)                     (88,-2)
snare:                 X         g             X              g
                    (116, 0)  (28,+9)      (121,-3)        (26,+11)
hat:    c    .  c    .  c    .  c    .  c    .    c    .    c    .    O    .
        74      56      74      56      74        56        74        92(open)
```

All hats drag +7 as a lane (laid back); alternating strong-on-the-quarters velocities. The snare on beat 2 sits **dead on the grid** — it is the anchor everything else leans against. Kicks push ahead (urgent), ghosts drag late (loose wrists).

**Bar 2 — echo.** Identical, except the tail ghost moves from step 14 to step 15 (v30, +10). One changed detail per repeat is what makes a loop feel played, not programmed.

**Bar 3 — suspension.** The accent taught at step 11 arrives at **step 12** (v122, −2). The kick at step 10 now fires into empty space — that's the hole. The hat at step 11 drops out so the hole breathes (Tony Allen dropout), and the mid-bar ghost shifts to step 8 (v30, +8), leaning into the gap. No tail ghost: starker.

**Bar 4 — snap + scar.** The accent lands at **step 10** (v124, −2) — one 16th *earlier* than taught — with a **crash** (v110) on the same step and a kick at step 9 driving into it. The pickup kick arrives early too (step 15 instead of 16, v92): the bar tumbles into the loop restart. Hats vacate steps 9 and 15 to clear room for crash decay and the tumble. Aftershock ghost at step 13 (v32, +10).

The single rule that regenerates this grammar in any pattern you write later: **pick exactly one accent, displace it by one 16th, land a crash on it.**

Two companion patterns ship as authored clips: the **Tresillo Engine** (kicks on the 3+3+2 cross-rhythm — steps 1, 7, 13 — ride dropout over beat 3) and a **half-time recast** (snare moves to beat 3, doubling the perceived bar at the same tempo). Both live in section 4 of the arc.

---

## 2. Building the kit (no Amen anywhere near it)

The sound design goal is a *recording*, not a sample pack: one kit, one room, one tape pass. You fabricate that in three moves — sources, bleed, print.

**Sources.** Two honest paths, mix freely:

*Synthesis path (Drift — included in every Live 12 edition):* Kick: sine oscillator, fundamental landing ~50–55 Hz (play around F1/G1), pitch envelope +25–35 st dropping over ~35–45 ms (the knock), amp decay 200–260 ms, sustain 0. Add a click layer: ~2 ms of noise, high-passed ~2 kHz, layered on top. Snare: triangle body at 180–200 Hz plus Drift's noise oscillator mixed hot (the wires), small pitch env (+4–6 st, ~20 ms) for crack, amp decay 120–180 ms; shape the noise brightness with EQ Eight afterward (cut below ~150 Hz on the noise's contribution to taste).

*Library path:* pull **individual acoustic one-shots** from Live's Core Library — kick, snare, closed/open hat, ride, crash — deliberately from *different* kits. Isolated hits from mismatched sources are fine, because the next stage is what welds them into one drummer.

Load into a Drum Rack on GM mapping so Snipe's kit clips land correctly: kick **C1/36**, snare **D1/38**, closed hat **F#1/42**, open hat **A#1/46**, crash **C#2/49**, ride **D#2/51**.

**Bleed fabrication — the bus chain.** On the drum group, in this order:

1. **Reverb** (stock): small room. Size ~15–25, decay 0.4–0.6 s, predelay 3–5 ms, dry/wet 18–25%, cut the reverb's lows below ~250 Hz. This is the shared air.
2. **Compressor**: ratio 4:1, attack 18–25 ms (transients pass), release ~90 ms or Auto, threshold set for 3–6 dB of gain reduction, makeup to match.
3. **Saturator**: Soft Sine, drive +6–9 dB, output trimmed ~−6 dB. Optional Redux *before* it (12-bit, mild downsample) for grit.
4. **EQ Eight** last: high-pass 30 Hz, gentle +1–1.5 dB shelf at 8 kHz.

The order is the trick: **reverb before compression** means the compressor pumps the room tail with every hit — the wash swells and breathes exactly the way shared microphones and tape glue did on the original recordings. Reverse the order and you get a polite modern mix.

**Print.** Drop `s01_statement_stagger_home.mid` on the Drum Rack track, resample the 4-bar loop to audio (Resampling input, or Freeze + Flatten), and then **forget you made it**. That printed file is now "the recording" — every slice you cut from it carries residue of the whole kit, which is the property that makes chopped breaks feel alive.

---

## 3. Bounce → chop → repitch

1. **Chop.** Drop **bar 1** of the print into Simpler → **Slice mode** → Slice by Beat, **1/16** → sixteen slices mapped chromatically from **C1 (note 36)**. All Snipe chop clips assume this 36-base map; if your first slice lands elsewhere, transpose the clip to match. Set a 0.5–1 ms fade per slice to de-click.
2. **Repitch.** When arranging the final piece, set clip warp to **Re-Pitch** and the set tempo to 170. Everything rises +3.86 st — and you will hear your snare turn into *that* snare.

---

## 4. Snipe usage

```
python3 snipe.py                 # full arc -> ./snipe_out (seed 1969, 136 BPM)
python3 snipe.py --seed 8086     # a parallel universe of the same arc
python3 snipe.py --home-only     # just the home break
```

Fully deterministic: one master seed derives every clip's child seed in fixed order, so the same seed regenerates byte-identical files. `manifest.md` / `manifest.json` in the output map every clip to its section, timeline slot, entropy, measured disorder (τ), and seed.

Two engines, one escalation curve. **Kit mode** mutates the authored break: velocity jitter and 16th-nudges at low entropy; swaps, ghost/accent inversions, ratchets and drops unlock as entropy climbs. Below **e = 0.55** the identity anchors (every bar's beat-2 snare, the bar-1 downbeat kick) are untouchable — that's why low-entropy variations stay recognizably *the* break. Above it, nothing is sacred. **Chop mode** permutes slice order; disorder is reported as normalized **Kendall tau** (0 = home order, 1 = full reversal), with ratchets switching on above e = 0.5 and drops above 0.6.

The reconstitution clips are generated by **annealing**: one maximally wrong order (jittered reversal, τ ≈ 0.85 after jitter) repaired by successive bubble-sort passes — adjacent swaps only, the smallest audible correction — snapshotted as τ falls: 0.85 → 0.73 → 0.53 → 0.29 → 0.12 → **0.00**. The final clip is the identity: the break has sorted itself home.

---

## 5. Arrangement roadmap (minutes at ~170 playback)

| Min | Section | Clips | Move |
|---|---|---|---|
| 0:00–2:00 | Statement | `s01` home | The print, nearly naked; minimal sub. Establish home. |
| 2:00–4:30 | First variations | `s02` × 4 (e .08–.30) | Anchors intact; the break twitches. |
| 4:30–7:00 | Contortion I | `s03` × 4 (e .35–.55) | Ratchets appear; bass enters as counter-rhythm — bass owns everything below ~100 Hz, mono down there. |
| 7:00–9:30 | Meter games | `s04` tresillo + halftime | Overlay against the home loop; implied half-time; one 7/8 lurch if you dare. |
| 9:30–12:00 | Decomposition | `s05` chop × 3 (e .70–1.0) | Slices scramble and thin; hand off to Texture-warp smears of the print; the beatless eye. |
| 12:00–14:30 | Wrong reconstitution | `s06` anneal × 6 (τ .85→0) | The break re-forms incorrectly and repairs itself in five audible corrections. Run the clips in order. |
| 14:30–17:30 | Second climax | `s07` × 3 (e .85–1.0) | Anchor protection is off; full stack, hardest edits, bass modulates. |
| 17:30–20:00 | Home | the literal `s01` audio | Recapitulation contract: same file, transformed by everything since. End on the bar-4 scar or the room tail alone. |

**The phase spine.** Underneath sections 2–7, run two copies of the printed loop with **Warp off**, one detuned. Detune-to-drift math: cents = 1200 × log₂(1 + Δ); bar-lock time = bar length ÷ Δ. At 170 (bar = 1.412 s): **−3 cents ≈ 0.2 % → re-lock every ~11.8 min** (one full Reich cycle spanning the piece); **−7 cents ≈ 0.4 % → ~5.9 min** (two cycles). The copies pass through flamming → slapback → canon → re-lock while everything above them mutates.

**Generation loss as composition.** At each section boundary, resample that section's output through a light Vinyl Distortion or Redux pass and use the print as the *source* for the next section. The track literally consumes and rewrites itself — by the recapitulation, "home" is the only clean thing left.

---

## 6. Sources

MIDI Manufacturers Association, *Standard MIDI Files 1.0* (RP-001, 1996) and *MIDI 1.0 Detailed Specification* — the SMF writer is built directly from these. M. Butler, *Unlocking the Groove* (Indiana UP, 2006) — metric dissonance and displacement. S. Reich, "Music as a Gradual Process" (1968), in *Writings on Music* — the arc contract. C. Roads, *Microsound* (MIT Press, 2001) — the decomposition section. N. Harrison, *Can I Get An Amen?* (video essay, 2004) — history of the source culture. Attack Magazine, *Beat Dissected* series — grid-notation conventions. Naming: the common snipe's "drumming" courtship display, produced by aeroelastic flutter of the outer tail feathers (studied in e.g. van Casteren et al., *J. Exp. Biol.*, 2010) — a bird that drums without a drum.
