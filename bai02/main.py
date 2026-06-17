from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date

raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"},
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"},
    {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"}
]

safe_create_dir("media_vault")

for file in raw_files:
    blocks = calculate_disk_blocks(file["size_bytes"])
    upload_date = parse_and_inspect_date(file["upload_at"])
    print(f"File: {file['filename']} -> {blocks} blocks. Upload date: {upload_date}")
