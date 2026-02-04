#!/bin/bash

# This script tests all the German voices listed in voices.txt
# It generates an MP3 file for each voice.

TEXT="Hallo, ich bin Bhante. Ich esse oft am Morgen Brot."

# Check if voices.txt exists
if [ ! -f "voices.txt" ]; then
    echo "Error: voices.txt not found!"
    exit 1
fi

# Read each line from voices.txt
grep "^de-" voices.txt | while IFS= read -r line || [[ -n "$line" ]]; do
    # Skip empty lines
    if [ -z "$line" ]; then
        continue
    fi

    # Extract the voice name (the first word on the line)
    voice=$(echo "$line" | awk '{print $1}')
    gender=$(echo "$line" | awk '{print $2}')

    # Check if a voice name was extracted
    if [ -n "$voice" ]; then
        filename="${gender}-${voice}.mp3"
        echo "Processing voice: $voice"
        # Generate the audio file
        edge-tts --voice "$voice" --text "$TEXT" --write-media "$filename"
        echo "Created ${filename}"
    fi
done

echo "All German voices processed."
