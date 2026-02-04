#!/usr/bin/env python3
import asyncio
import argparse
import os
import re
import edge_tts
from datetime import datetime

def sanitize_filename(text):
    """
    Sanitize the text to be used as a filename.
    Removes special characters, replaces spaces with underscores, and truncates.
    """
    # Remove non-alphanumeric characters (except spaces, underscores, hyphens)
    text = re.sub(r'[^\w\s-]', '', text)
    # Replace spaces and multiple underscores with a single underscore
    text = re.sub(r'[\s_]+', '_', text).strip('_')
    # Truncate to avoid too long filenames (e.g., 100 chars)
    return text[:100]

async def speak_line(line, voice, rate, output_dir, filename=None):
    """
    Generate audio for a single line or block of text and save it to the output directory.
    """
    line = line.strip()
    if not line:
        return

    if not filename:
        filename = sanitize_filename(line)
        if not filename:
            filename = "empty_line"
    
    # Ensure unique filename if multiple lines result in same sanitized name
    base_filename = filename
    counter = 1
    while os.path.exists(os.path.join(output_dir, f"{filename}.mp3")):
        filename = f"{base_filename}_{counter}"
        counter += 1
    
    output_path = os.path.join(output_dir, f"{filename}.mp3")
    
    print(f"Speaking: '{line}' -> {output_path}")
    
    communicate = edge_tts.Communicate(line, voice, rate=rate)
    await communicate.save(output_path)

async def main():
    parser = argparse.ArgumentParser(description="Edge TTS CLI tool to speak lines from a file.")
    parser.add_argument("input_file", help="Path to the text file input.")
    
    #  multilingual voice sometimes switches to English for words like "orange". Here using a dedicated German voice.
    parser.add_argument("--voice", default="de-DE-ConradNeural", help="Voice to use (default: de-DE-KillianNeural).")
    parser.add_argument("--rate", default="-25%", help="Speaking rate (default: -25% for 75%% speed).")
    parser.add_argument("--output-dir", default="edge_tts_output", help="Directory to save MP3 files (default: output).")
    parser.add_argument("--single", action="store_true", help="Speak the entire file and save to a single timestamped MP3.")

    args = parser.parse_args()

    if not os.path.exists(args.input_file):
        print(f"Error: Input file '{args.input_file}' not found.")
        return

    if not os.path.exists(args.output_dir):
        os.makedirs(args.output_dir)
        print(f"Created output directory: {args.output_dir}")

    with open(args.input_file, 'r', encoding='utf-8') as f:
        # Read lines, strip whitespace, and remove duplicates while preserving order
        lines = list(dict.fromkeys(line.strip() for line in f if line.strip()))

    if args.single:
        # Process as a single block
        content = " ".join(lines)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"full_text_{timestamp}"
        print(f"\nProcessing as a single file...\n")
        await speak_line(content, args.voice, args.rate, args.output_dir, filename=filename)
    else:
        # Process lines individually
        print(f"\nProcessing {len(lines)} lines...\n")
        for line in lines:
            await speak_line(line, args.voice, args.rate, args.output_dir)

if __name__ == "__main__":
    asyncio.run(main())
