import json
import os
import sys

from cookie_loader import load_skool_cookies
from page_fetcher import fetch_lesson_page
from discoverer import discover_lessons
from downloader import download_video
from logger import DownloadLogger


def load_config(path="config.json"):
    if not os.path.exists(path):
        print(f"ERROR: config.json not found at {path}")
        sys.exit(1)
    with open(path, "r") as f:
        return json.load(f)


def main():
    config = load_config()
    logger = DownloadLogger(config["log_file"])
    logger.log("=== Skool Video Downloader Starting ===")

    # Step 1: Load cookies
    try:
        cookiejar, _ = load_skool_cookies(
            config.get("chrome_profile_path", ""),
            cookies_file=config.get("cookies_file")
        )
        logger.log("Cookies loaded successfully.")
    except RuntimeError as e:
        logger.log(f"FATAL: {e}")
        sys.exit(1)

    # Step 2: Fetch the classroom root page and discover all lessons
    classroom_url = config["classroom_url"]
    logger.log(f"Fetching classroom: {classroom_url}")
    try:
        classroom_html = fetch_lesson_page(classroom_url, cookiejar, wait_seconds=0)
        lessons = discover_lessons(classroom_url, classroom_html)
    except Exception as e:
        logger.log(f"FATAL: Could not discover lessons: {e}")
        sys.exit(1)

    logger.log(f"Discovered {len(lessons)} lesson(s) with videos.")

    # Step 3: Download each lesson's video
    for i, lesson in enumerate(lessons, 1):
        lesson_url = lesson["lesson_url"]
        title = lesson["lesson_title"]
        section = lesson["section_title"]
        video_url = lesson["video_url"]

        logger.log(f"--- [{i}/{len(lessons)}] [{section}] {title}")
        logger.log(f"    Video: {video_url}")

        success, message = download_video(
            video_url=video_url,
            output_dir=config["output_directory"],
            filename_template=config["filename_template"],
            skip_if_exists=config.get("skip_already_downloaded", True)
        )

        if success:
            logger.record(lesson_url, title, "SUCCESS", message)
        else:
            logger.record(lesson_url, title, "FAILED", message)

    logger.summary()


if __name__ == "__main__":
    main()
