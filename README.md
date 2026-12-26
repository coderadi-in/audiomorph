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

## Setup
Setting up **audiomorph** is pretty simple.

### 1. Clone Repository
```bash
git clone https://github.com/coderadi-in/audiomorph
```

### 2. Install dependencies
```cmd
uv sync
```

<p align='center'>or</p>

```bash
pip install -r requirements.txt
```

## Usage Guide
Using **audiomorph** is way easier than understanding it, however if it was that easy to understand these things, won't everybody will build his own AI? 😂

Jokes aside, using **audiomorph** needs you to understand two commands. That's it, and these commands are;
1. `load` command
2. `modify` command

### 1. Loading Audio
To modify audio (or to play with with) using **audiomorph**, first you need to load an audio file inside the **audiomorph** engine. And that's pretty simple. Just copy the command and paste in your project's terminal.

```cmd
uv run main.py audio load <filename> --start <start_timestamp> --duration 10
```

<p align='center'>or</p>

```cmd
uv run main.py audio load <filename> -st <start_timestamp> -du 10
```

This command will load the audio from the file specified in `<filename>` argument, starting from `<start_timestamp>` and load 10 seconds of it.

Let's make it easier, let's say you have an audio file `music.mp3` inside `/audio` directory and you want to start loading to from second 30, and you want to load 10 seconds of audio. In other words we can say you want to load audio from second 30 to second 40 (10 seconds).

This command line will load the audio and save a test file in `/data` directory as `test.wav`.

### 2. Modifying Audio
After loading you can modify the audio, increase or decrease its bass, low-mids, highs, and vocals.

```cmd
uv run main.py audio modify <element> <operation> <value>
```

`<element>` means what you want to modify in the audio; bass, low-mids, highs, or vocals.

Element | Alias | Example
-|-|-
Bass | bass | `bass decrease 30`
Low-mids | lowmid | `lowmid increase 30`
Highs | high | `high increase 30`
Vocals | vocal | `vocal decrease 80`

`<operation>` means how you want to modify it; increase it, or decrease it.

Operation | Alias |
-|-
Increase | `increase`
Decrease | `decrease`

`<value>` means the how much you want to modify an element; 30, 40, or maybe 80.

**Complete Examples**
```cmd
uv run main.py audio modify bass decrease 30
```
```cmd
uv run main.py audio modify lowmid increase 30
```
```cmd
uv run main.py audio modify high increase 30
```
```cmd
uv run main.py audio modify vocal increase 30
```

## Standard Values
**audiomorph** has some recommended standard values to use while modifying an audio.

### 1. Basic modification
For basic audio modification, like normal you can say, use `30`. For example;
```cmd
uv run main.py audio modify bass increase 30
```

### 2. Extreme modification
For extreme modification, use `80`. For example;
```cmd
uv run main.py audio modify vocal decrease 80
```

These values aren't mandatory, you can always use your own values, these are just recommendation for best quality. Don't expect this would give you studio level finishing. This was just a fun project, won't be big, I've mentioned above.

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

Last updated: Dec 26, 2026<br>
`python` &bull; `numpy` &bull; `FourierTransforms` &bull; `Spectrogram` <br>
[coderadi](https://coderadi.in) &bull; [@coderadi.in](https://instagram.com/coderadi.in)