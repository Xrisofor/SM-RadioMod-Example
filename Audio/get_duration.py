import os
import sys
import subprocess
import argparse
import shutil
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description="Get the duration of audio files using ffprobe.")
    parser.add_argument(
        "--path", "-p", 
        default=".", 
        help="Path to the folder containing audio files (default: current folder)"
    )
    parser.add_argument(
        "--ffprobe-path", "-f", 
        default=r"C:\Program Files\FFmpeg\ffprobe.exe", 
        help="Path to the ffprobe executable"
    )
    parser.add_argument(
        "--extensions", "-e", 
        nargs="+", 
        default=[".ogg", ".mp3", ".wav", ".flac", ".m4a", ".wma"], 
        help="List of file extensions to scan"
    )

    args = parser.parse_args()

    ffprobe_path = Path(args.ffprobe_path)
    if not ffprobe_path.exists():
        system_ffprobe = shutil.which("ffprobe")
        if system_ffprobe:
            ffprobe_path = Path(system_ffprobe)
        else:
            print(f"Error: ffprobe was not found at '{args.ffprobe_path}' and is not in the system PATH.", file=sys.stderr)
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
                files.append(entry)
    except Exception as e:
        print(f"Error reading directory: {e}", file=sys.stderr)
        sys.exit(1)

    files.sort(key=lambda x: x.name.lower())

    if not files:
        readable_exts = ", ".join(args.extensions)
        print(f"Warning: No files with extensions ({readable_exts}) were found in '{search_path}'.")
        sys.exit(0)

    print(f"{'File':<50} {'Seconds':<12} {'Duration (ms)'}")
    print("-" * 90)

    success_count = 0

    for file in files:
        try:
            cmd = [
                str(ffprobe_path),
                "-v", "error",
                "-show_entries", "format=duration",
                "-of", "csv=p=0",
                str(file.resolve())
            ]
            
            result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
            seconds_raw = result.stdout.strip()
            
            if not seconds_raw:
                continue

            seconds = float(seconds_raw)
            ms = round(seconds * 1000)
            seconds_rounded = round(seconds, 6)

            print(f"{file.name:<50} {str(seconds_rounded):<12} {ms}")
            success_count += 1

        except subprocess.CalledProcessError as e:
            print(f"Error processing {file.name} with ffprobe: {e.stderr.strip()}", file=sys.stderr)
        except ValueError:
            print(f"Could not parse duration for: {file.name}", file=sys.stderr)
        except Exception as e:
            print(f"Unexpected error processing {file.name}: {e}", file=sys.stderr)

    if success_count == 0:
        print("No duration data could be retrieved.", file=sys.stderr)

if __name__ == "__main__":
    main()