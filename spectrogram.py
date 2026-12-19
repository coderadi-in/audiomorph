import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np
from scipy.ndimage import maximum_filter
import sys

# 1. Load the sample audio
audio_file = sys.argv[1]
y, sr = librosa.load(audio_file, duration=10)

# 2. Convert to Frequency Domain (Short-Time Fourier Transform)
stft = np.abs(librosa.stft(y))
spectrogram_db = librosa.amplitude_to_db(stft, ref=np.max)

# 3. Extract Audio Fingerprint Peaks (Local Maxima)
neighborhood = maximum_filter(spectrogram_db, size=(20, 20))
peaks_mask = (spectrogram_db == neighborhood) & (spectrogram_db > -20)
freq_idx, time_idx = np.where(peaks_mask)

# 4. Plot Spectrum, Spectrogram, and Fingerprint Peaks
fig, ax = plt.subplots(2, 1, figsize=(10, 7))

# Top Plot: Single-Moment Frequency Spectrum (at frame 10)
freqs = librosa.fft_frequencies(sr=sr)
ax[0].plot(freqs, spectrogram_db[:, 10], color="#1f77b4")
ax[0].set_title("1. Frequency Spectrum (Single Moment)")
ax[0].set_xlabel("Frequency (Hz)")
ax[0].set_ylabel("Amplitude (dB)")
ax[0].set_xlim(0, 2000)

# Bottom Plot: Spectrogram + Fingerprint Constellation Map
img = librosa.display.specshow(
    spectrogram_db, sr=sr, x_axis="time", y_axis="hz", ax=ax[1], cmap="magma"
)
times = librosa.frames_to_time(time_idx, sr=sr)
peak_freqs = freqs[freq_idx]
ax[1].scatter(times, peak_freqs, color="cyan", s=15, label="Fingerprint Peaks")
ax[1].set_title("2. Spectrogram with Audio Fingerprint Peaks")
ax[1].set_ylim(0, 2000)
ax[1].legend(loc="upper right")
fig.colorbar(img, ax=ax[1], format="%+2.0f dB")

plt.tight_layout()
plt.show()
