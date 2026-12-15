# Music and SFX kit · You Open a Business

All music and sound effects are composed and synthesized in code. Nothing is sampled from third-party recordings.

- `componer.py`: composes MIDI with mido, renders it with FluidSynth (FluidR3_GM) to 48 kHz stereo, applies a fixed gain to −20 LUFS (loudnorm measurement), runs the quality check and builds the demo.
- `../sfx/hacer_sfx.py`: synthesizes the 12 sound effects with numpy (48 kHz stereo, peak −4 dBFS, short fades).
- `lyria.py` / `lyria_rt.py` are an older API experiment. This kit does not use them.

## Music (loops at −20 LUFS, so they sit under the voice)

| File | Length | Tempo / key | Instruments | Mood | Use in the video |
|---|---|---|---|---|---|
| `tema_apertura.wav` | 68.6 s | 112 bpm, D major, light swing | marimba lead, nylon strum, piano, acoustic bass, brushes, glockenspiel on the last pass | bright, curious | cold open / hook, "POV: you open a…" |
| `tema_construccion.wav` | 64.0 s | 120 bpm, G major, straight | pizzicato 8ths, marimba 16ths, xylophone lead, clarinet in the B section, fingered bass, shaker + brushes | busy, upbeat | act 1: setup, renovation, buying equipment, first numbers |
| `tema_verano.wav` | 73.8 s | 104 bpm, F major, swing 62% | ukulele-style nylon (island strum), marimba, recorder, vibraphone, claves | happy, sunny | good months, peak season, revenue climbing |
| `tema_tension.wav` | 64.0 s | 90 bpm, E minor | pulsing low strings, piano octaves, contrabass, celesta, slow strings, timpani, heartbeat kick | worried, sparse | hidden costs, bad surprises, "but then…" |
| `tema_invierno.wav` | 75.8 s | 76 bpm, E♭ major, 3/4 | celesta, waltz piano, slow strings, music box, cello | melancholic but cozy | slow season, empty shop, rent still due |
| `tema_cierre.wav` | 80.0 s | 96 bpm, B♭ major, light swing | piano lead, fingerpicked nylon, warm strings, bass, light brushes, glockenspiel at the end | reflective, warm | year-one results, lessons, outro |
| `stinger_nivel.wav` | 1.2 s | D major | glock + marimba rising arpeggio, vibes ring, triangle | level-up | milestone hit, upgrade bought, first profitable month |
| `stinger_costo.wav` | 1.5 s | E minor | falling minor third (marimba, pizz, bassoon), low piano, tremolo strings, timpani | "uh-oh" | hidden-cost reveal; it leads naturally into `tema_tension` |
| `demo_mezcla.wav` | 40 s | | apertura → nivel → construcción → costo → tensión, with ka_ching, pop, impresora, golpe_grave, drain | | listening reference only |

Each loop starts and ends on the tonic, so it can be repeated or stretched in the editor without a seam.

### Suggested map for a 15–18 min video

1. **Cold open (0:00–0:45)**: `tema_apertura`. Put `stinger_nivel` on the title card.
2. **Setup / build (act 1)**: `tema_construccion`, with `pop` on each piece that lands, `sello` for permits and `impresora` for quotes.
3. **Good times (act 2a)**: `tema_verano`, with `ka_ching`, `monedas` and `puerta_campanita` for customers.
4. **Hidden cost (act 2b)**: `stinger_costo` then `tema_tension`, with `drain`, `golpe_grave` for the big number and `tic_tac` for deadlines.
5. **Slow season (act 3)**: `tema_invierno`, with `ding` for the few notifications and `click_luz` for closing at night.
6. **Year-one results / outro**: `tema_cierre`, with `stinger_nivel` on the final profit figure.

Keep the voice at about −14 LUFS and leave the music at its −20 LUFS (duck 3–4 dB more under dense narration). Place the SFX between −6 and −12 dB.

## Sound effects (`../sfx/`)

`ka_ching` (drawer clack + two bells + coins, 1.5 s), `drain` (descending filtered whoosh + falling tone + coins + glug, 1.6 s), `pop` (snap into place, 0.18 s), `impresora` (receipt printer chatter + tear, 1.05 s), `whoosh` (left→right, 0.75 s), `click_luz` (light switch, 0.2 s), `golpe_grave` (cinematic low boom, 2.4 s), `tic_tac` (clock, 2 ticks/s, 4 s), `ding` (soft notification, 1.3 s), `sello` (rubber stamp thud, 0.45 s), `monedas` (coin pile spilling, 1.8 s), `puerta_campanita` (shop door bell, 2.6 s).

## How to regenerate

```bash
cd estudio-moni/canal3d/sfx && python3 hacer_sfx.py        # ~2 s
cd ../musica && python3 componer.py                         # ~1 min: everything + QC + demo
python3 componer.py tema_verano stinger_nivel               # only these (+ QC)
python3 componer.py --demo                                  # rebuild demo_mezcla.wav only
```

Requirements: python3 with `mido` and `numpy`, `fluidsynth` (2.x), `ffmpeg`, and `/usr/share/sounds/sf2/FluidR3_GM.sf2` (`apt install fluid-soundfont-gm`). The output is deterministic, because the seeds are fixed. To get a different melody for a track, change its `seed=` in `componer.py`.

### How it works

- **Harmony**: each track is a 24–32-bar chord chart written by hand (I–V–vi–IV variants, ii–V–I, minor plagal iv, i–VI–iv–V with the harmonic-minor V7, and so on). Chords are voice-led: each voicing is the one that moves least from the previous chord.
- **Melody**: generated from 2-bar motifs, set out in forms such as `A A+2 B C` (statement, sequence a step higher, contrast, cadence). Strong beats and long notes land on chord tones, while passing tones stay in the chord's scale. Phrases end on the root or the third. Fixed seeds and no quoted material keep it original.
- **Feel**: humanized timing (Gaussian, clipped to ±8 ms) and velocity (±6), per-track swing, and strums spread string by string (11 ms down, 8 ms up). Drums use GM channel 10 with the Brush kit at soft velocities.
- **Seamless loops**: the MIDI holds [empty bar][pass 1][pass 2][first bar of pass 3] with identical events. The renderer cuts exactly pass 2, so the start already carries the reverb tail of the last bar. FluidSynth's player drifts by a few tens of samples per pass, so the true pass length is measured by cross-correlation. The last 60 ms are then crossfaded into the audio that precedes bar 1 in the continuous render, which makes the last sample continue straight into the first one. Chorus is off, and reverb is time-invariant.
- **Loudness**: `ffmpeg loudnorm` measures the input (pass 1). A fixed linear gain then brings it to −20 LUFS, capped at −3 dBTP. Dynamic loudnorm is not used, because it would break the loop seam.
- **QC** (printed at the end of `componer.py`): duration, sample peak, true peak, integrated LUFS (`ebur128`), and a seam check for loops. The check compares the RMS of the last and first 20 ms against the level jump at every other bar line of the same track, and compares the sample jump at the seam against the track's 99.9th-percentile sample step.

## License

- The music, melodies, chord charts and SFX are original works generated by these scripts for this channel. They are not sampled and do not quote existing melodies.
- The instrument sounds come from the **FluidR3_GM** SoundFont by Frank Wen (MIT license), which may be used in rendered music, including commercially.
- The tools are mido (MIT), FluidSynth (LGPL, used as an external program) and ffmpeg.
