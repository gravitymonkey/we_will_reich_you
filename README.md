# We Will Reich You

<img src="./we_will_reich_you.png" width=450>


A Steve Reich-style phase music generator. Takes a short mono audio clip and
produces a stereo track where the left and right channels loop the same sound
at slightly different speeds, so they gradually drift out of phase and
eventually realign — the technique Reich pioneered in pieces like *Come Out*
(1966) and *It's Gonna Rain* (1965), and then Clapping Music (1972) against We Will Rock You (1977).

<iframe width="100%" height="300" scrolling="no" frameborder="no" allow="autoplay" src="https://w.soundcloud.com/player/?url=https%3A//api.soundcloud.com/tracks/soundcloud%253Atracks%253A2266530203&color=%23ff5500&auto_play=false&hide_related=false&show_comments=true&show_user=true&show_reposts=false&show_teaser=true&visual=true"></iframe><div style="font-size: 10px; color: #cccccc;line-break: anywhere;word-break: normal;overflow: hidden;white-space: nowrap;text-overflow: ellipsis; font-family: Interstate,Lucida Grande,Lucida Sans Unicode,Lucida Sans,Garuda,Verdana,Tahoma,sans-serif;font-weight: 100;"><a href="https://soundcloud.com/gravitymonkey" title="gravitymonkey" target="_blank" style="color: #cccccc; text-decoration: none;">gravitymonkey</a> · <a href="https://soundcloud.com/gravitymonkey/we-will-reich-you" title="We Will Reich You" target="_blank" style="color: #cccccc; text-decoration: none;">We Will Reich You</a></div>


![Made with Claude](claude.png)

## How it works

The script `reich.py` reads a mono `.wav` file and builds a stereo output:

| Channel | Behaviour |
|---------|-----------|
| **Left** | The source clip looped **29** times at its original speed |
| **Right** | The source clip looped **30** times, resampled (linear interpolation) to fit the exact same total duration |

Because 30 copies are squeezed into the time it takes to play 29, the right
channel runs at **30/29 ≈ 1.0345x** speed. Both channels begin perfectly in
unison, then the right ear pulls ahead by one full repetition over the course
of the piece, cycling through every possible phase offset before snapping back
into sync at the very end.

With the default `clap.wav` (~6.1 s), the output is roughly **2 minutes and
57 seconds** long.

## Quick start

No dependencies beyond the Python standard library.

```bash
python3 reich.py
```

This reads `clap.wav` and writes `reich_output.wav` (stereo, 32-bit, 44100 Hz).

## Customising

Edit the constants at the top of `reich.py`:

```python
INPUT = "clap.wav"       # any mono .wav file
OUTPUT = "reich_output.wav"
LEFT_REPEATS = 29        # number of loops in the left channel
RIGHT_REPEATS = 30       # number of loops in the right channel
```

- A **smaller gap** between the two numbers (e.g. 99/100) gives a slower,
  subtler drift — the phasing takes longer to become audible.
- A **larger gap** (e.g. 9/10) makes the effect more obvious and the piece
  shorter.
- Try different source sounds: speech fragments, percussion hits, tonal drones.

## Files

| File | Description |
|------|-------------|
| `clap.wav` | Source mono sample (single clap, ~6 s) |
| `reich.py` | The phasing script (Python 3, no external deps) |
| `reich_output.wav` | Generated stereo output (29/30 phasing) |
| `we_will_reich_you.mp3` | Compressed version of the output |

## Requirements

- Python 3.6+
- A mono `.wav` file as input (32-bit expected; adjust if needed)

## License

MIT
