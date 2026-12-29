# Video toolkit starter for Windows
Extract all files together. Use Python 3.11 or 3.12 and install FFmpeg with ffprobe on PATH.
Open PowerShell in this folder. Use a local copy of a trusted video named input.mp4.
Keep private footage outside your public repository.

## Basic editing
No pip packages needed. Use a fresh output name each time.
Run these commands separately.

    python main.py trim input.mp4 clip.mp4 --start 2 --length 10
    python main.py silence input.mp4 speech.mp4

Silence removal targets speech recorded with one audio track, aligned with video.
It cuts quiet intervals of at least 0.6 seconds below -35 dB.
Review cuts before publishing. Music and background noise can affect detection.

## Optional transcription and MCP
    python -m pip install -r requirements.txt
    python main.py subs input.mp4 captions.srt

First transcription downloads the multilingual small model. Check spelling and timing.
For local MCP use a stdio client with your Python executable as command and the
absolute path to mcp_server.py as its only argument. Put approved MP4 files in
a media subfolder beside the script. The make_clip tool creates a new clip there.
Keep media/ out of Git. No Adobe integration is included.
