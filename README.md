# Edge TTS and macOS 'say' scripts

Scripts to generate high-quality text-to-speech audio files from text input.

## Installation

### 1. Install Dependencies

You need `ffmpeg` for audio conversion and `edge-tts` for the Microsoft Edge TTS functionality.

```bash
# Install ffmpeg using Homebrew (if not installed)
brew install ffmpeg


```

### 2. Setup

```bash
uv venv .venv
source .venv/bin/activate
uv pip install edge-tts
```

## Usage

### Microsoft Edge TTS (`tts_edge.py`)

Uses Microsoft Edge's online TTS service.

```bash
# Process line by line
python3 tts_edge.py text.txt --output-dir edge_output

# Process entire file into a single timestamped MP3
python3 tts_edge.py text.txt --single
```

### macOS 'say' command (`say_tts.py`)

Uses the native macOS `say` command and converts to MP3.

```bash
# Process line by line
python3 say_tts.py text.txt --output-dir say_output

# Process entire file into a single timestamped MP3
python3 say_tts.py text.txt --single
```

## CLI Options

Both scripts support:
- `input_file`: Path to the text file.
- `--output-dir`: Directory to save MP3 files.
- `--single`: Speak the entire file and save to a single timestamped MP3.

`tts_edge.py` additionally supports:
- `--voice`: Voice to use (default: `de-DE-ConradNeural`).
- `--rate`: Speaking rate (default: `-25%`).
