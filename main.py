import librosa
import matplotlib.pyplot as plt
import numpy as np
import sys

# 1. Load the sample audio
audio_file = sys.argv[1]
data, sr = librosa.load(audio_file, duration=10)

# 2. Convert to Frequency Domain (Fast Fourier Transform)
window = np.hanning(len(data))
spectrum = np.fft.rfft(data * window)
magnitudes = librosa.amplitude_to_db(np.abs(spectrum), ref=np.max)
frequency = np.fft.rfftfreq(len(data), d=1/sr)

# 3. Create a line chart
fig, ax = plt.subplots()
ax.plot(frequency, magnitudes)
ax.set(xlabel='Frequency (Hz)', ylabel='Magnitude (dB)', title='Frequency Domain')
ax.grid(True)
plt.show()