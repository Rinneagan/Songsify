import subprocess
import pyperclip
import time
import re

def get_youtube_url_from_clipboard():
    time.sleep(0.5)
    url = pyperclip.paste().strip()
    # Regex for YouTube video URLs (not playlists, not channels)
    youtube_pattern = re.compile(r"^(https?://)?(www\.)?(youtube\.com/watch\?v=|youtu\.be/)[\w-]{11}([&?][^\s]*)?$", re.IGNORECASE)
    if youtube_pattern.match(url):
        return url
    return None

import shutil

def download_audio(url):
    print(f"Downloading from: {url}")
    if not shutil.which("ffmpeg"):
        print("ERROR: ffmpeg is not installed. Please install ffmpeg to enable audio conversion.")
        print("On Ubuntu/Debian: sudo apt-get install ffmpeg\nOn Fedora: sudo dnf install ffmpeg")
        return
    subprocess.run([
        "yt-dlp",
        "--no-playlist",
        "-x", "--audio-format", "mp3",
        "--output", "%(title)s.%(ext)s",
        url
    ])

import os

def load_downloaded_links(filepath):
    if not os.path.exists(filepath):
        return set()
    with open(filepath, 'r') as f:
        return set(line.strip() for line in f if line.strip())

def append_downloaded_link(filepath, url):
    with open(filepath, 'a') as f:
        f.write(url + '\n')

def main():
    print("Songsify is now monitoring your clipboard. Copy any YouTube song link to automatically download it as MP3. Press Ctrl+C to stop.")
    history_file = "downloaded_links.txt"
    downloaded_links = load_downloaded_links(history_file)
    try:
        while True:
            url = get_youtube_url_from_clipboard()
            if url and url not in downloaded_links:
                print(f"Detected new YouTube URL in clipboard: {url}")
                download_audio(url)
                downloaded_links.add(url)
                append_downloaded_link(history_file, url)
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopped clipboard monitoring. Goodbye!")

if __name__ == "__main__":
    main()
