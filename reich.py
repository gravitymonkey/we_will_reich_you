"""
Steve Reich-style phasing script.

Takes clap.wav (mono) and creates a stereo output where:
  - Left channel: the clip looped 29 times at original speed
  - Right channel: the clip looped 30 times, time-stretched to fit
    the same total duration (i.e. played slightly faster)

The two channels start in unison and gradually drift out of phase,
producing the classic Reich phasing effect.
"""

import wave
import struct
import array
import math

INPUT = "clap.wav"
OUTPUT = "reich_output.wav"
LEFT_REPEATS = 29
RIGHT_REPEATS = 30

# --- Read the source mono wav ---
with wave.open(INPUT, "rb") as w:
    n_channels = w.getnchannels()
    sampwidth = w.getsampwidth()
    framerate = w.getframerate()
    n_frames = w.getnframes()
    raw = w.readframes(n_frames)

assert n_channels == 1, "Expected mono input"
assert sampwidth == 4, "Expected 32-bit samples"

# Decode to list of ints (signed 32-bit)
samples = array.array("i", raw)
clip_len = len(samples)

# Total duration = LEFT_REPEATS * clip_len samples
total_len = LEFT_REPEATS * clip_len

# --- Build left channel: simple concatenation ---
left = array.array("i")
for _ in range(LEFT_REPEATS):
    left.extend(samples)

# --- Build right channel: resample RIGHT_REPEATS copies into same duration ---
# The right channel needs to fit RIGHT_REPEATS copies of the clip into
# total_len samples. That means the right side's "virtual" length is
# RIGHT_REPEATS * clip_len samples, mapped onto total_len output samples.
# We use linear interpolation for smooth resampling.

right_virtual_len = RIGHT_REPEATS * clip_len
rate_ratio = right_virtual_len / total_len  # > 1.0, so right plays faster

right = array.array("i")
for i in range(total_len):
    # Position in the virtual (right) sample stream
    pos = i * rate_ratio
    idx = int(pos)
    frac = pos - idx

    # Wrap-safe indexing into the looped clip
    s0 = samples[idx % clip_len]
    s1 = samples[(idx + 1) % clip_len]

    # Linear interpolation
    val = s0 + frac * (s1 - s0)
    right.append(int(val))

# --- Interleave into stereo and write ---
print(f"Clip duration:  {clip_len / framerate:.3f}s")
print(f"Output duration: {total_len / framerate:.3f}s")
print(f"Left repeats:   {LEFT_REPEATS}")
print(f"Right repeats:  {RIGHT_REPEATS} (speed ratio {RIGHT_REPEATS/LEFT_REPEATS:.6f}x)")

stereo = array.array("i", [0]) * (total_len * 2)
for i in range(total_len):
    stereo[i * 2] = left[i]
    stereo[i * 2 + 1] = right[i]

with wave.open(OUTPUT, "wb") as out:
    out.setnchannels(2)
    out.setsampwidth(sampwidth)
    out.setframerate(framerate)
    out.writeframes(stereo.tobytes())

print(f"Wrote {OUTPUT}")
