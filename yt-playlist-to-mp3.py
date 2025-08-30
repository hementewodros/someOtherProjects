#!/usr/bin/env python3
"""
download_playlist_audio.py
Downloads audio from a YouTube playlist and converts to MP3.
Requires: pip install yt-dlp mutagen
Only use for content you own or have permission to use.
"""

import sys
from yt_dlp import YoutubeDL
from mutagen.easyid3 import EasyID3
from pathlib import Path

PLAYLIST_URL = sys.argv[1] if len(sys.argv) > 1 else "https://youtu.be/8iHx-46TDmM"

OUTDIR = Path.home() / "Downloads" / "playlist_mp3"
OUTDIR.mkdir(parents=True, exist_ok=True)

ydl_opts = {
    'format': 'bestaudio/best',
    'outtmpl': str(OUTDIR / '%(playlist_index)02d - %(title)s.%(ext)s'),
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '0',
    }],
    'quiet': False,
    'no_warnings': True,
    # 'skip_download': True,  # uncomment to test metadata fetch without downloading
}

def tag_mp3(path):
    try:
        audio = EasyID3(path)
    except Exception:
        audio = EasyID3()
    # Simple tags — adapt to whatever metadata you want in the story
    audio['artist'] = 'YouTube Playlist'
    audio['album'] = 'Downloaded Lectures'
    audio['title'] = path.stem
    audio.save(path)

def main(url):
    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        # if it's a playlist, iterate entries and tag mp3 files
        entries = info.get('entries') or [info]
        for e in entries:
            idx = e.get('playlist_index')
            title = e.get('title')
            filename = OUTDIR / f"{idx:02d} - {title}.mp3"
            if filename.exists():
                tag_mp3(filename)
                print(f"Saved: {filename}")

if __name__ == "__main__":
    main(PLAYLIST_URL)
