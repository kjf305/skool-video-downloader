import os
from datetime import datetime

class DownloadLogger:
    def __init__(self, log_file_path: str):
        os.makedirs(os.path.dirname(log_file_path), exist_ok=True)
        self.log_file_path = log_file_path
        self.results = []

    def log(self, message: str):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        line = f"[{timestamp}] {message}"
        print(line)
        with open(self.log_file_path, "a", encoding="utf-8") as f:
            f.write(line + "\n")

    def record(self, url: str, title: str, status: str, message: str):
        self.results.append({"url": url, "title": title, "status": status, "message": message})
        label = title if title else url
        self.log(f"{status} | {label} | {message}")

    def summary(self):
        total = len(self.results)
        succeeded = sum(1 for r in self.results if r["status"] == "SUCCESS")
        skipped = sum(1 for r in self.results if r["status"] == "SKIPPED")
        failed = sum(1 for r in self.results if r["status"] == "FAILED")
        self.log(f"--- DONE: {succeeded} downloaded, {skipped} skipped, {failed} failed ({total} total) ---")
        if failed > 0:
            self.log("Failed URLs:")
            for r in self.results:
                if r["status"] == "FAILED":
                    self.log(f"  FAILED: {r['url']} -> {r['message']}")
