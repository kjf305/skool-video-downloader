# Skool Video Downloader

## What this does
Discovers and downloads all videos from a Skool classroom in one run.
Authenticates via exported browser cookies — no browser automation, no passwords.

## Stack
- browser-cookie3: fallback for reading Chrome cookies directly from disk
- requests: fetches Skool classroom and lesson pages
- discoverer.py: parses __NEXT_DATA__ JSON to build the full lesson list from one classroom fetch
- extractor.py: fallback per-lesson video URL extraction (not used when discoverer finds URLs)
- yt-dlp: downloads videos (supports YouTube, Vimeo, Loom, etc.)
- Node.js: required by yt-dlp to resolve HD YouTube format URLs

## Key config
config.json (gitignored — copy from config.example.json). Key field: `classroom_url`.

## Cookie loading priority
1. cookies.txt (Netscape format) — auto-detected in project root
2. cookies.json (Chrome extension JSON export) — auto-detected, converted to Netscape for yt-dlp
3. browser-cookie3 direct Chrome read — fallback, may fail on Chrome 127+ (App-Bound Encryption)

## To run
pip install requests browser-cookie3
python main.py

## Error handling rules
- Never crash the full run due to a single lesson failure
- Log every failure with a clear reason and continue
- If cookies fail to load or classroom discovery fails, exit early with a helpful message
