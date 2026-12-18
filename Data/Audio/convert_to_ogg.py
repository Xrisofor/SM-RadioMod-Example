import os
import sys
import subprocess
import argparse
import shutil
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description="Convert audio files to OGG format using ffmpeg.")
    parser.add_argument(
        "--path", "-p", 
        default=".", 
        help="Path to the folder containing audio files (default: current folder)"
    )
    parser.add_argument(
        "--ffmpeg-path", "-f", 
        default=r"C:\Program Files\FFmpeg\ffmpeg.exe", 
        help="Path to the ffmpeg executable"
    )
    parser.add_argument(
        "--extensions", "-e", 
        nargs="+", 
        default=[".mp3", ".wav", ".flac", ".m4a", ".wma"], 
        help="List of source file extensions to convert"
    )
    parser.add_argument(
        "--overwrite", "-w",
        action="store_true",
        help="Overwrite existing .ogg files if they already exist"
    )
    parser.add_argument(
        "--quality", "-q",
        default="4",
        help="Ogg Vorbis quality level (0-10, where 10 is highest. Default: 4)"
    )

    args = parser.parse_args()

    ffmpeg_path = Path(args.ffmpeg_path)
    if not ffmpeg_path.exists():
        system_ffmpeg = shutil.which("ffmpeg")
        if system_ffmpeg:
            ffmpeg_path = Path(system_ffmpeg)
        else:
            print(f"Error: ffmpeg was not found at '{args.ffmpeg_path}' and is not in the system PATH.", file=sys.stderr)
            sys.exit(1)

    search_path = Path(args.path)
    if not search_path.exists():
        print(f"Error: The specified path does not exist: {search_path}", file=sys.stderr)
        sys.exit(1)

    extensions = [ext.lower() if ext.startswith('.') else f".{ext.lower()}" for ext in args.extensions]

    files = []
    try:
        for entry in search_path.iterdir():
            if entry.is_file() and entry.suffix.lower() in extensions:
                if entry.suffix.lower() == ".ogg":
                    continue
                files.append(entry)
    except Exception as e:
        print(f"Error reading directory: {e}", file=sys.stderr)
        sys.exit(1)

    files.sort(key=lambda x: x.name.lower())

    if not files:
        readable_exts = ", ".join(args.extensions)
        print(f"Warning: No files with extensions ({readable_exts}) were found in '{search_path}'.")
        sys.exit(0)

    print(f"{'Source File':<45} {'Status':<12} {'Output File'}")
    print("-" * 100)

    success_count = 0

    for file in files:
        output_file = file.with_suffix(".ogg")
        
        if output_file.exists() and not args.overwrite:
            print(f"{file.name:<45} {'Skipped':<12} {output_file.name} (Already exists)")
            continue

        try:
            overwrite_flag = "-y" if args.overwrite else "-n"
            
            cmd = [
                str(ffmpeg_path),
                "-v", "error",
                overwrite_flag,
                "-i", str(file.resolve()),
                "-map", "0:a:0",
                "-vn",
                "-c:a", "libvorbis",
                "-q:a", args.quality,
                "-map_metadata", "-1",
                str(output_file.resolve())
            ]
            
            result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            
            if result.returncode == 0:
                print(f"{file.name:<45} {'Converted':<12} {output_file.name}")
                success_count += 1
            else:
                error_msg = result.stderr.strip() if result.stderr else "Unknown ffmpeg error"
                print(f"{file.name:<45} {'Failed':<12} Error: {error_msg}")

        except Exception as e:
            print(f"Unexpected error processing {file.name}: {e}", file=sys.stderr)

    print("-" * 100)
    print(f"Conversion complete. Successfully converted {success_count} of {len(files)} file(s).")

if __name__ == "__main__":
    main()