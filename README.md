# Songsify

Songsify is a simple Python tool that automatically downloads YouTube songs as MP3 files. It monitors your clipboard and, whenever you copy a valid YouTube video link, it downloads the audio and saves it in the current directory. Songsify keeps track of downloaded links to avoid duplicate downloads, even across multiple sessions.

## Features
- Monitors your clipboard for YouTube video links
- Automatically downloads audio as MP3 using `yt-dlp` and `ffmpeg`
- Only downloads each song once (persistent across sessions)
- Works on Linux (no window detection required)

## Requirements
- Python 3.7+
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- [ffmpeg](https://ffmpeg.org/)
- Python packages: `pyperclip`, `yt-dlp` (if running as a Python module)

## Installation
1. **Clone the repository**
   ```sh
   git clone <your-repo-url>
   cd Songsify
   ```
2. **(Recommended) Create a virtual environment**
   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. **Install Python dependencies**
   ```sh
   pip install pyperclip
   ```
4. **Install yt-dlp and ffmpeg**
   - On Ubuntu/Debian:
     ```sh
     sudo apt-get install ffmpeg
     pip install yt-dlp
     ```
   - On Fedora:
     ```sh
     sudo dnf install ffmpeg
     pip install yt-dlp
     ```
   - Or install yt-dlp as a standalone binary from their GitHub releases.

   - On Windows:(Best practice is to install globally)
   winget install yt-dlp
   winget install ffmpeg

## Usage
1. Start the script:
   ```sh
   python main.py
   ```
2. Copy any YouTube video link to your clipboard.
3. Songsify will automatically download the song as an MP3 and save it in the current directory.
4. Downloaded links are stored in `downloaded_links.txt` to prevent duplicate downloads.
5. Press `Ctrl+C` to stop monitoring.

## Notes
- Only valid YouTube video links are accepted (not playlists or channels).
- If you want to clear the download history, delete the `downloaded_links.txt` file.

## License
MIT
