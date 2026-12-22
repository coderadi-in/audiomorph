![audiomorph](/docs/title.svg)

<p align='center'>
    <a href='https://www.python.org/downloads'>
        <img src='https://img.shields.io/badge/python-3.13-fff'>
    </a>
    <a href='https://numpy.org/'>
        <img src='https://img.shields.io/badge/numpy-32936F'>
    </a>
    <a href='https://librosa.org/doc/'>
        <img src='https://img.shields.io/badge/librosa-E3DC95'>
    </a>
    <a href='https://matplotlib.org/'>
        <img src='https://img.shields.io/badge/matplotlib-FF3C38'>
    </a>
</p>

---

## Overview
**audiomorph** is a fun project, won't be big.

**audiomorph** is a python project which turns audio into [numpy](https://numpy.org/) arrays and let us play with that. Playing means modifying the values and see how the audio is morphed into something strange.

This helps us understand that even a sound wave can be written in numerical format, and let people understand how and why AI (Artificial Intelligence) only understands numbers. Even our "Hello" message is read in numbers.

## Mathematics of Sound Waves
Here're some formulas pasted below that're important to understand while working with sound waves. After-all, we're working with sound waves *in* mathematics.

### 1. Sample Rate
How much samples does the computer record each second.
```
N = fs * T
```

Where;
- N = Total Samples
- fs = Sample rate
- T = Duration (seconds)

### 2. Amplitude
The strength of sound wave.
- Low amplitude: Quieter sound.
- High amplitude: Louder sound.

**Low Amplitude**
![Low Amplitude](/docs/amplitude.svg)

**High Amplitude**
![High Amplitude](/docs/amplitude2.svg)

### 3. Frequency
Number of wave-oscillations performed each second.

**Low Frequency**
![Low Frequency](/docs/frequency.svg)

**High Frequency**
![High Frequency](/docs/frequency2.svg)

```
f = 1/T
```

Where;
- f = Frequency (Hz)
- T = Time period (seconds)

### 4. Amplitude + Frequency together
This mathematical equation if very useful in digital audio fundamentals.

```
x(t) = A sin(2πft)
```

Where;
- x(t) = Value of signal at a particular moment.
- A: Amplitude
- f: Frequency
- t: Time
- π: Pi (3.1415)

---

Last updated: Dec 19, 2027<br>
`python` &bull; `numpy` &bull; `FourierTransforms` &bull; `Spectrogram` <br>
[coderadi](https://coderadi.in) &bull; [@coderadi.in](https://instagram.com/coderadi.in)