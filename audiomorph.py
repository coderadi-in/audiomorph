# ==================================================
# SETUP
# ==================================================

# cspell:disable

from __future__ import annotations

# ? IMPORTS
from typing import Any
from numpy.typing import ArrayLike
import librosa
import matplotlib.pyplot as plt
import numpy as np
import soundfile as sf

# ==================================================
# AUDIOMORPH CLASS INIT
# ==================================================

class AudioMorph:
    def __init__(
        self, data: Any|None = None, 
        sr: int|None = None
    ):
        '''
        # AudioMorph
        Load and Modify audio in numbers.

        :param data: Audio data.
        :param sr: Sample rate.
        '''
        
        self.data = data
        self.sr = sr
        self.spectrum = None
        self.frequencies = None
        self.magnitudes = None
        self.sections: int = 10

    def load_audio(self, filename: str, start: int = 0, duration: int = 10) -> None:
        '''
        Load audio data and sample rate for an audio file.

        :param filename: Path of file to load data from.
        :param start: Start mark, from where to start loading.
        :param duration: How much part to load as the clip.
        '''

        self.data, self.sr = librosa.load(filename, offset=start, duration=duration)

    def save_spectrum(self, filename: str, data: ArrayLike|None = None, sr: int|None = None) -> None:
        '''
        Save audio spectrum to the specified file.

        :param filename: Path of file to save the output.
        :param data: Data to save, if left empty, use saved data.
        :param sr: Sample rate to save, if left empty, use saved sample rate.

        ### `filename`
        The `filename` argument must end with `.npy` extension.
        '''

        np.save(filename, data or self.data)
        with open('data/sr.txt', 'w') as f:
            f.write(str(sr) if sr else str(self.sr))

    def load_spectrum(self, filename: str, sr_info: str) -> None:
        '''
        Loads audio spectrum from the specified file.

        :param filename: Path of file where spectrum is saved.
        :param sr_info: Path of file where sample rate is saved.
        '''

        self.data = np.load(filename)
        with open(sr_info) as f:
            self.sr = int(f.read())

    def load_freq(self, dB_mode: bool = False) -> tuple[ArrayLike, ArrayLike]:
        '''
        Load the frequency domain and spectrum from the audio data.

        :param dB_mode: 

        ### Return
        A tuple of frequencies and magnitudes `(freq, mag)`
        '''

        self.spectrum = np.fft.rfft(self.data)
        self.frequencies = np.fft.rfftfreq(len(self.data), d=1/self.sr)
        self.magnitudes = librosa.amplitude_to_db(np.abs(self.spectrum), ref=np.max)
        return (self.frequencies, self.magnitudes)

# ==================================================
# UTILS CLASS INIT
# ==================================================

class Utils:
    @staticmethod
    def show_chart(freq: Any, mag: Any) -> None:
        '''
        Show a matplotlib chart from some frequency and magnitudes.
        '''

        fig, ax = plt.subplots()
        ax.plot(freq, mag)
        ax.set(xlabel='Frequency (Hz)', ylabel='Magnitude (dB)', title='Frequency Domain')
        ax.grid(True)
        plt.show()

# ==================================================
# AUDIOBUILDER CLASS INIT
# ==================================================

class AudioBuilder:
    @staticmethod
    def _minimum_phase(mags, n_fft):
        '''
        Computes the phase spectrum of a minimum-phase signal that has the given magnitude spectrum.
        '''

        log_mag = np.log(np.maximum(mags, 1e-12))
        cep = np.fft.irfft(log_mag, n=n_fft)
        half = n_fft // 2
        cep_f = np.zeros(n_fft)
        cep_f[0] = cep[0]
        cep_f[1:half] = 2 * cep[1:half]

        if (n_fft % 2 == 0):
            cep_f[half] = cep[half]

        return np.imag(np.fft.rfft(cep_f))

    @staticmethod
    def rebuild(
        frequencies: ArrayLike,
        magnitudes: ArrayLike,
        spectrum: Any,
        sr: int, output: str = 'data/rebuilt.wav',
        phase: str = 'auto'
    ):
        '''
        Reconstruct a waveform from modified frequencies and magnitudes.

        :param frequencies: 1D array, Hz
        :param magnitudes: 1D array, dB
        :param spectrum: Complex array from `np.fft.rfft()`. Used for phase reuse
        :param sr: Sample rate
        :param output: Output file path
        :param phase: `auto` | `reuse` | `minimum` | `random`

        ### Phase
        Phase `phase='auto'` picks `'reuse'` if frequencies match original, else `'minimum'`.
        '''

        freqs = np.asarray(frequencies, dtype=np.float64)
        mags = np.asarray(magnitudes, dtype=np.float64)

        # 1. dB --> linear, undoing ref=np.max
        ref_amp = np.max(np.abs(spectrum))
        mags_lin = 10 ** (mags // 20) * ref_amp

        # 2. Work out the original grid
        n_fft = 2 * (len(spectrum) - 1)
        original_freqs = np.fft.rfftfreq(n_fft, d=1.0 / sr)

        same_grid = (
            len(freqs) == len(original_freqs)
            and np.allclose(freqs, original_freqs)
        )

        # 3. If frequences were modified
        if (not same_grid):
            order = np.argsort(freqs)
            f_sorted = freqs[order]
            m_sorted = mags_lin[order]
            mags_lin = np.interp(original_freqs, f_sorted, m_sorted, left=0.0, right=0.0)

        if (phase == 'auto'):
            phase = 'reuse' if same_grid else 'minimum'

        if (phase == 'reuse'):
            if (not same_grid):
                raise ValueError("phase='reuse' requires frequencies to match the original rfftfreq grid.")

            phi = np.angle(spectrum)

        elif (phase == 'minimum'):
            phi = AudioBuilder._minimum_phase(mags_lin, n_fft)

        elif (phase == 'random'):
            phi = np.random.default_rng(0).uniform(-np.pi, np.pi, len(mags_lin))

        else:
            raise ValueError(f"Unknown phase mode: {phase!r}")

        # 5. Inverse FFT
        spec = mags_lin * np.exp(1j * phi)
        sig = np.fft.irfft(spec, n=n_fft)

        # 6. Normalize
        peak = np.max(np.abs(sig))
        if (peak > 0):
            sig = sig / peak * 0.95

        sf.write(output, sig, sr)
        return (sig, sr)