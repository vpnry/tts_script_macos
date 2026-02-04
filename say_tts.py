#!/usr/bin/env python3
import subprocess
import argparse
import os
import re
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

def speak_line(line, output_dir, filename=None):
    """
    Generate audio for a single line or block of text using the 'say' command,
    then convert it to mp3 using ffmpeg.
    """
    line = line.strip()
    if not line:
        return

    if not filename:
        filename = sanitize_filename(line)
        if not filename:
            filename = "empty_line"
    
    # Ensure unique filename
    base_filename = filename
    counter = 1
    while os.path.exists(os.path.join(output_dir, f"{filename}.mp3")):
        filename = f"{base_filename}_{counter}"
        counter += 1
    
    aiff_path = os.path.join(output_dir, f"{filename}.aiff")
    mp3_path = os.path.join(output_dir, f"{filename}.mp3")
    
    print(f"Speaking: '{line}' -> {mp3_path}")
    
    # Simple 'say' command as requested
    say_cmd = ["say", "-o", aiff_path, line]
    try:
        subprocess.run(say_cmd, check=True)
        
        # Convert to mp3 using ffmpeg
        ffmpeg_cmd = ["ffmpeg", "-i", aiff_path, "-y", mp3_path]
        subprocess.run(ffmpeg_cmd, check=True, capture_output=True)
        
        # Remove the temporary aiff file
        os.remove(aiff_path)
    except subprocess.CalledProcessError as e:
        print(f"Error processing line: {e}")
    except FileNotFoundError:
        print("Error: ffmpeg not found. Please ensure it is installed.")

def main():
    parser = argparse.ArgumentParser(description="macOS 'say' CLI tool with ffmpeg mp3 conversion.")
    parser.add_argument("input_file", help="Path to the text file input.")
    parser.add_argument("--output-dir", default="say_output", help="Directory to save MP3 files (default: say_output).")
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
        speak_line(content, args.output_dir, filename=filename)
    else:
        # Process lines individually
        print(f"\nProcessing {len(lines)} lines...\n")
        for line in lines:
            speak_line(line, args.output_dir)

if __name__ == "__main__":
    main()
