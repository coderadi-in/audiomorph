from __future__ import annotations

from audiomorph import AudioMorph, Utils, AudioBuilder

engine = AudioMorph()
engine.load_audio('audio/music.mp3', 30)
frequencies, magnitudes = engine.load_freq()
sr, spectrum = engine.sr, engine.spectrum
mags_copy = magnitudes.copy()

# # 1. Bass Mask
# bass_mask = (frequencies >= 20) & (frequencies < 100)
# mags_copy[bass_mask] += 30

# # 2. Human Voice
# vocal_mask = (frequencies >= 400) & (frequencies < 3_000)
# mags_copy[vocal_mask] -= 80

# # 3.  Mud/Low-Mids
# low_mid_mask = (frequencies >= 100) & (frequencies < 400)
# mags_copy[low_mid_mask] -= 12

# # 4. Brilliance / Air / Hiss
# high_mask = frequencies >= 6_000
# mags_copy[high_mask] -= 40

AudioBuilder.rebuild(frequencies, mags_copy, spectrum, sr)