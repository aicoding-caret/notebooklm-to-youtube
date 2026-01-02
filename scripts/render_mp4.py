#!/usr/bin/env python3
import argparse
import subprocess
from pathlib import Path

from imageio_ffmpeg import get_ffmpeg_exe


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Render an MP4 from a still image and an audio track."
    )
    parser.add_argument("--image", required=True, help="Path to the infographic PNG.")
    parser.add_argument("--audio", required=True, help="Path to the M4A audio file.")
    parser.add_argument("--out", required=True, help="Path to the output MP4 file.")
    parser.add_argument("--fps", type=int, default=30, help="Output frame rate.")
    args = parser.parse_args()

    image_path = Path(args.image)
    audio_path = Path(args.audio)
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    ffmpeg = get_ffmpeg_exe()
    cmd = [
        ffmpeg,
        "-y",
        "-loop",
        "1",
        "-i",
        str(image_path),
        "-i",
        str(audio_path),
        "-c:v",
        "libx264",
        "-tune",
        "stillimage",
        "-r",
        str(args.fps),
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-pix_fmt",
        "yuv420p",
        "-shortest",
        "-movflags",
        "+faststart",
        str(out_path),
    ]
    subprocess.run(cmd, check=True)


if __name__ == "__main__":
    main()
