import os
import subprocess

try:
    from tulip_geometry import AUDIO_TRACK
except ImportError:
    from src.tulip_geometry import AUDIO_TRACK


def mux_video_and_audio(
    video_path: str = "media/1000050553.mp4",
    audio_path: str = "media/amor_mio.mp3",
    output_path: str = "dist/salida_con_musica.mp4",
    start_time: str = AUDIO_TRACK["suggested_start"],
    duration: str = str(AUDIO_TRACK["duration_sec"]),
):
    out_dir = os.path.dirname(output_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        video_path,
        "-ss",
        start_time,
        "-t",
        duration,
        "-i",
        audio_path,
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "aac",
        "-shortest",
        output_path,
    ]
    print(f"Mezclando '{AUDIO_TRACK['title']}' ({AUDIO_TRACK['artist']})...")
    subprocess.run(cmd, check=True)
    print(f"Listo: {output_path}")


if __name__ == "__main__":
    mux_video_and_audio(
        start_time=os.environ.get("START_TIME", AUDIO_TRACK["suggested_start"]),
        duration=os.environ.get("DURATION", str(AUDIO_TRACK["duration_sec"])),
    )
