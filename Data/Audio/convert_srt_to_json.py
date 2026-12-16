import os
import sys
import json
import re
import argparse
from pathlib import Path

def parse_timestamp(ts: str) -> int:
    ts = ts.strip().replace(',', '.')
    match = re.match(r"(\d+):(\d+):(\d+)(?:\.(\d+))?", ts)
    if not match:
        return 0
    h, m, s, ms = match.groups()
    ms = ms.ljust(3, '0')[:3] if ms else '0'
    return (int(h) * 3600 + int(m) * 60 + int(s)) * 1000 + int(ms)

def parse_srt_content(raw_text: str) -> list:

    cues = []
    normalized = raw_text.replace('\r\n', '\n').replace('\r', '\n')
    blocks = re.split(r'\n\s*\n+', normalized.strip())

    for block in blocks:
        lines = [line.strip() for line in block.split('\n') if line.strip()]
        if len(lines) < 2:
            continue

        time_line_idx = -1
        start_ms, end_ms = 0, 0

        for idx, line in enumerate(lines):
            match = re.match(r'([\d:.,]+)\s*-->\s*([\d:.,]+)', line)
            if match:
                time_line_idx = idx
                start_ms = parse_timestamp(match.group(1))
                end_ms = parse_timestamp(match.group(2))
                break

        if time_line_idx != -1 and end_ms > start_ms:
            text_lines = lines[time_line_idx + 1:]
            text = "\n".join(text_lines).strip()
            if text:
                cues.append({
                    "start": start_ms,
                    "end": end_ms,
                    "text": text
                })

    return cues

def read_file_safely(file_path: Path) -> str:
    for encoding in ("utf-8-sig", "utf-8", "cp1251", "latin-1"):
        try:
            with open(file_path, "r", encoding=encoding) as f:
                return f.read()
        except UnicodeDecodeError:
            continue
    raise UnicodeDecodeError(f"Failed to decode file: {file_path}")

def main():
    parser = argparse.ArgumentParser(description="Convert .srt subtitle files to optimized JSON for Custom Radio mod.")
    parser.add_argument(
        "--path", "-p",
        default=".",
        help="Path to the folder containing .srt files (default: current folder)"
    )
    parser.add_argument(
        "--overwrite", "-w",
        action="store_true",
        help="Overwrite existing .json files"
    )
    parser.add_argument(
        "--indent", "-i",
        type=int,
        default=2,
        help="JSON indentation level (default: 2)"
    )

    args = parser.parse_args()

    search_path = Path(args.path)
    if not search_path.exists():
        print(f"Error: The specified path does not exist: {search_path}", file=sys.stderr)
        sys.exit(1)

    # Поиск файлов .srt
    if search_path.is_file() and search_path.suffix.lower() == ".srt":
        files = [search_path]
    else:
        files = [f for f in search_path.iterdir() if f.is_file() and f.suffix.lower() == ".srt"]

    files.sort(key=lambda x: x.name.lower())

    if not files:
        print(f"Warning: No .srt files were found in '{search_path}'.")
        sys.exit(0)

    print(f"{'Source File':<40} {'Status':<12} {'Cues':<8} {'Output File'}")
    print("-" * 90)

    success_count = 0

    for file in files:
        output_file = file.with_suffix(".json")

        if output_file.exists() and not args.overwrite:
            print(f"{file.name:<40} {'Skipped':<12} {'-':<8} {output_file.name} (Already exists)")
            continue

        try:
            content = read_file_safely(file)
            cues = parse_srt_content(content)

            output_data = {
                "subtitles": cues
            }

            with open(output_file, "w", encoding="utf-8") as f:
                json.dump(output_data, f, ensure_ascii=False, indent=args.indent)

            print(f"{file.name:<40} {'Converted':<12} {len(cues):<8} {output_file.name}")
            success_count += 1

        except Exception as e:
            print(f"{file.name:<40} {'Failed':<12} {'-':<8} Error: {e}", file=sys.stderr)

    print("-" * 90)
    print(f"Conversion complete. Successfully converted {success_count} of {len(files)} file(s).")

if __name__ == "__main__":
    main()