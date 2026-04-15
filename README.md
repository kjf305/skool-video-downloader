# Skool Video Downloader

Automatically downloads all videos from a Skool classroom. Point it at a classroom URL, give it your Skool session cookies, and it finds and downloads every lesson with a video — no manual URL hunting required.

Supports YouTube, Vimeo, Loom, and any other host that yt-dlp can handle.

---

## Prerequisites

Before you start, make sure you have these installed:

| Tool | Version | Install |
|---|---|---|
| Python | 3.8+ | [python.org](https://www.python.org/downloads/) |
| yt-dlp | any | `winget install yt-dlp` or [releases page](https://github.com/yt-dlp/yt-dlp/releases) |
| Node.js | any LTS | [nodejs.org](https://nodejs.org/) — required by yt-dlp to download YouTube in HD |

---

## Installation

1. Clone the repo:
   ```
   git clone https://github.com/YOUR_USERNAME/skool-video-downloader.git
   cd skool-video-downloader
   ```

2. Install Python dependencies:
   ```
   pip install requests browser-cookie3
   ```

3. Confirm yt-dlp is working:
   ```
   yt-dlp --version
   ```

---

## Getting Your Cookies

Skool requires you to be logged in to access classroom content. This tool reads your session cookies so it can authenticate on your behalf — your password is never used or stored.

### Method 1: cookies.txt (recommended)

1. Install the **[Get cookies.txt LOCALLY](https://chrome.google.com/webstore/detail/get-cookiestxt-locally/cclelndahbckbenkjhflpdbgdldlbecc)** extension in Chrome
2. Log into [Skool](https://www.skool.com) in Chrome
3. While on any skool.com page, click the extension icon
4. Click **Export** and save the file as `cookies.txt` in the project folder

### Method 2: cookies.json

If you prefer a JSON export (e.g. using the **Cookie-Editor** extension):

1. Install **[Cookie-Editor](https://cookie-editor.com/)** in Chrome
2. Log into Skool, then click the extension icon on any skool.com page
3. Click **Export → Export as JSON** and save as `cookies.json` in the project folder

The tool auto-detects whichever file is present. If both exist, `cookies.txt` is used.

> **Note:** Your cookies expire when your Skool session ends. If you get 403 errors, re-export your cookies and run again.

---

## Configuration

1. Copy the example config:
   ```
   cp config.example.json config.json
   ```

2. Open `config.json` and set your `classroom_url`:
   - In Chrome, navigate to the Skool classroom you want to download
   - Copy the URL from the address bar — it looks like:
     `https://www.skool.com/your-community/classroom/abc12345`
   - Paste it as the value for `classroom_url`

The other defaults work out of the box. Full field reference:

| Field | Description |
|---|---|
| `classroom_url` | URL of the Skool classroom to download |
| `cookies_file` | Path to your `cookies.txt` (default: `./cookies.txt`) |
| `output_directory` | Where videos are saved (default: `./downloads`) |
| `filename_template` | yt-dlp filename format (default: video title + extension) |
| `wait_between_requests_seconds` | Delay between page requests to avoid rate limiting |
| `skip_already_downloaded` | Skip videos already in the output folder |
| `log_file` | Path to the run log (default: `./logs/download_log.txt`) |

---

## Run It

```
python main.py
```

Videos are saved to `downloads/`. A full log of every result is written to `logs/download_log.txt`.

---

## How It Works

1. Loads your Skool session cookies from `cookies.txt` or `cookies.json`
2. Fetches the classroom page and parses the embedded `__NEXT_DATA__` JSON to discover every lesson and its video URL — all in a single request, no per-lesson page fetching needed
3. Passes each video URL to `yt-dlp` for downloading
4. Logs every success and failure with timestamps

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `No skool.com cookies found` | Make sure you exported cookies while logged into Skool and saved the file as `cookies.txt` in the project folder |
| `403 Forbidden` | Your session expired — re-export your cookies and run again |
| `yt-dlp not found` | Run `winget install yt-dlp` or download from the [yt-dlp releases page](https://github.com/yt-dlp/yt-dlp/releases) |
| YouTube videos download in 360p only | Install Node.js — yt-dlp needs it to resolve HD format URLs for YouTube |
| `Could not find course structure` | Skool may have updated their page structure — open an issue with your classroom URL |
| `Lesson found but has no videoLink` | That lesson is text-only — no video to download, expected behavior |
| Downloads folder is empty after a run | Check `logs/download_log.txt` for per-lesson error details |
