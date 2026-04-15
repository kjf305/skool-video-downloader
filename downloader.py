import subprocess
import os


def download_video(video_url: str, output_dir: str, filename_template: str,
                   skip_if_exists: bool = True) -> tuple:
    """
    Download a video using yt-dlp.
    Returns (success: bool, message: str)
    """
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, filename_template)

    cmd = [
        "yt-dlp",
        "--output", output_path,
        "--no-warnings",
        "--newline",        # print progress on new lines so it shows cleanly in the terminal
        "--js-runtimes", "nodejs",  # use Node.js to resolve HD format URLs (required for YouTube)
        "--format", "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
    ]

    if skip_if_exists:
        cmd.append("--no-overwrites")

    cmd.append(video_url)

    try:
        result = subprocess.run(
            cmd,
            stderr=subprocess.PIPE,  # capture stderr for error messages
            text=True,
            timeout=3600
        )
        if result.returncode == 0:
            return True, "Downloaded successfully"
        else:
            error_msg = result.stderr.strip() or "Unknown yt-dlp error"
            return False, error_msg

    except subprocess.TimeoutExpired:
        return False, "Timed out after 1 hour"
    except FileNotFoundError:
        return False, (
            "yt-dlp not found. Install it:\n"
            "  Windows: winget install yt-dlp\n"
            "  Or download from: https://github.com/yt-dlp/yt-dlp/releases"
        )
    except Exception as e:
        return False, str(e)
