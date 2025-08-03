import asyncio
import os
from pathlib import Path

async def run_ffmpeg_async(input_path, output_path, width, height):
    cmd = [
        "ffmpeg",
        "-i", str(input_path),
        "-vf", f"scale={width}:{height}",
        "-c:a", "copy",
        "-y",  # Overwrite
        str(output_path)
    ]

    process = await asyncio.create_subprocess_exec(
        *cmd,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
    )
    stdout, stderr = await process.communicate()

    if process.returncode != 0:
        raise RuntimeError(f"FFmpeg error ({width}x{height}): {stderr.decode()}")
    return output_path.name

async def convert_video_to_resolutions(input_path: Path, output_dir: Path, resolutions):
    output_dir.mkdir(parents=True, exist_ok=True)
    tasks = []
    for width, height in resolutions:
        output_file = output_dir / f"{width}x{height}.mp4"
        tasks.append(run_ffmpeg_async(input_path, output_file, width, height))
    return await asyncio.gather(*tasks)
