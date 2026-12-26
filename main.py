'''coderadi &bull; Main running CLI app script.'''

# ==================================================
# SETUP
# ==================================================

# ! ANNOTATIONS
from __future__ import annotations

# ? IMPORTS
from audiomorph import AudioMorph, Utils, AudioBuilder
import typer
import os
from rich.console import Console
from enum import Enum

# | APPLICATION INITS
console = Console()
engine = AudioMorph()
app = typer.Typer(
    help="audiomorph CLI — Command line interface for the audiomorph application.",
    no_args_is_help=True,
    add_completion=False,
)

# | CACHE SETUP
CACHE_DIR = 'data'
os.makedirs(CACHE_DIR, exist_ok=True)
AUDIO_FILE = os.path.join(CACHE_DIR, 'spectrum.npy')
SR_FILE = os.path.join(CACHE_DIR, 'sr.txt')
OUTPUT_FILE = os.path.join(CACHE_DIR, 'output.wav')
TEST_FILE = os.path.join(CACHE_DIR, 'test.wav')

# | CLI INIT
audio_app = typer.Typer(help='Manage audio file operations', no_args_is_help=True)
app.add_typer(audio_app, name='audio')

# ==================================================
# REFERENCES
# ==================================================

# | COLOR REFERENCES
class Colors:
    success: str = '#059669'
    failure: str = '#FF5714'
    warning: str = '#41EAD4'
    message: str = '#F5EE9E'

# | ELEMENT REFERENCES
class Elements(str, Enum):
    bass = 'bass'
    vocal = 'vocal'
    lowmid = 'lowmid'
    high = 'high'

# | OPERATIONS REFERENCES
class Operations(str, Enum):
    increase = 'increase'
    decrease = 'decrease'

# ==================================================
# COMMANDS
# ==================================================

# & LOAD AUDIO
@audio_app.command('load')
def load(
    path: str = typer.Argument(..., help='Path of audio file.'),
    start: str = typer.Option('0', '--start', '-st', help='Start timestamp of the audio.'),
    end: str = typer.Option('-1', '--duration', '-du', help='Duration of audio spectrum. Use -1 for complete audio file processing.'),
) -> None:
    '''Loads an audio file.'''

    engine.load_audio(path, int(start), int(end))
    engine.load_freq()
    engine.save_spectrum(AUDIO_FILE)
    AudioBuilder.rebuild(engine.frequencies, engine.magnitudes, engine.spectrum, engine.sr, TEST_FILE)

    console.print(f"(audiomorph INFO) Test data saved in file: '{TEST_FILE}'.", style=Colors.message)
    console.print(f"(audiomorph INFO) Data loaded in file '{AUDIO_FILE}'", style=Colors.success)


# & MODIFY AUDIO
@audio_app.command('modify')
def modify(
    element: Elements = typer.Argument(..., help='Element to modify.'),
    operation: Operations = typer.Argument(..., help='Operation to perform.'),
    value: str = typer.Argument(..., help='Value processed in operation.'),
    output_path: str = typer.Option(OUTPUT_FILE, '--output-file', '-o', help='Output file path.')
) -> None:
    '''Modifies an audio data.'''

    engine.load_spectrum(AUDIO_FILE, SR_FILE)
    frequencies, magnitudes = engine.load_freq()
    spectrum, sr = engine.spectrum, engine.sr
    mags_copy = magnitudes.copy()
    mask = None

    if (element == 'bass'): mask = (frequencies >= 20) & (frequencies < 100)
    elif (element == 'vocal'): mask = (frequencies >= 400) & (frequencies < 3_000)
    elif (element == 'lowmid'): mask = (frequencies >= 100) & (frequencies < 400)
    else: mask = frequencies >= 6_000

    if (operation == 'increase'):
        mags_copy[mask] += int(value)

    else:
        mags_copy[mask] -= int(value)
    
    AudioBuilder.rebuild(frequencies, mags_copy, spectrum, sr, output=output_path)
    console.print(f"(audiomorph WARNING) Executing operation: [{operation.capitalize()} {element.value}] with value {value}.", style=Colors.warning)
    console.print(f"(audiomorph INFO) Modified audio saved in file: '{output_path}")
    
    
# engine.load_audio('audio/music.mp3', 30)
# frequencies, magnitudes = engine.load_freq()
# sr, spectrum = engine.sr, engine.spectrum
# mags_copy = magnitudes.copy()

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

# AudioBuilder.rebuild(frequencies, mags_copy, spectrum, sr)

# ==================================================
# START
# ==================================================

if (__name__ == '__main__'):
    app()