#!/usr/bin/env python3
"""Bot Video Promo - buat video vertikal 9:16 dari gambar + teks + audio.
Pemakaian:
  python buat_video.py --gambar input/sampul.jpg --judul "Judul" --teks "Hook" --audio input/narasi.mp3
Audio opsional; tanpa audio, durasi default 10 detik.
Butuh FFmpeg terpasang.
"""
import argparse, subprocess, sys, os

def main():
    p = argparse.ArgumentParser(description="Buat video promo vertikal 1080x1920")
    p.add_argument("--gambar", required=True, help="path gambar latar (jpg/png)")
    p.add_argument("--judul", default="", help="judul besar di atas")
    p.add_argument("--teks", default="", help="teks hook di bawah")
    p.add_argument("--audio", default="", help="path audio mp3 (opsional)")
    p.add_argument("--durasi", type=int, default=10, help="durasi detik bila tanpa audio")
    p.add_argument("--keluar", default="output/video-promo.mp4")
    a = p.parse_args()
    if not os.path.exists(a.gambar):
        sys.exit(f"Gambar tidak ditemukan: {a.gambar}")
    os.makedirs(os.path.dirname(a.keluar) or ".", exist_ok=True)
    def esc(t): return t.replace("\\","\\\\").replace(":","\\:").replace("'","\\'").replace("%","\\%")
    vf = ["scale=1080:1920:force_original_aspect_ratio=increase","crop=1080:1920",
          "zoompan=z='min(zoom+0.0008,1.12)':d=1:s=1080x1920:fps=30"]
    font = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    if a.judul:
        vf.append(f"drawtext=fontfile={font}:text='{esc(a.judul)}':fontsize=64:fontcolor=white:borderw=3:bordercolor=black:x=(w-text_w)/2:y=140")
    if a.teks:
        vf.append(f"drawtext=fontfile={font}:text='{esc(a.teks)}':fontsize=48:fontcolor=yellow:borderw=3:bordercolor=black:x=(w-text_w)/2:y=h-320")
    cmd = ["ffmpeg","-y","-loop","1","-i",a.gambar]
    if a.audio:
        cmd += ["-i",a.audio,"-shortest"]
    else:
        cmd += ["-t",str(a.durasi)]
    cmd += ["-vf",",".join(vf),"-c:v","libx264","-pix_fmt","yuv420p","-r","30"]
    if a.audio:
        cmd += ["-c:a","aac","-b:a","160k"]
    cmd += [a.keluar]
    print("Menjalankan:", " ".join(cmd))
    r = subprocess.run(cmd)
    if r.returncode == 0:
        print(f"Selesai: {a.keluar}")
    sys.exit(r.returncode)

if __name__ == "__main__":
    main()
