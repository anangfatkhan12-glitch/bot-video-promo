# Bot Video Promo

Program Python sederhana untuk membuat video promo vertikal 9:16 (1080x1920)
dari satu gambar, teks judul/hook, dan audio narasi — cocok untuk TikTok,
Reels, dan YouTube Shorts.

Dibuat oleh **Damian Haxen** bersama JARVIS.

## Cara pakai di komputer sendiri

Butuh Python 3 dan FFmpeg.

```bash
python buat_video.py --gambar input/sampul.jpg --judul "Judul Buku" --teks "Chapter 1 GRATIS" --audio input/narasi.mp3
```

Hasilnya di `output/video-promo.mp4`. Tanpa `--audio`, video dibuat 10 detik
(atur dengan `--durasi`).

## Cara pakai lewat GitHub Actions (tanpa menyalakan laptop)

1. Unggah gambar ke folder `input/` dengan nama `sampul.jpg`
   dan audio (opsional) dengan nama `narasi.mp3`.
2. Buka tab **Actions** -> **Buat Video Promo** -> **Run workflow**,
   isi judul dan teks hook.
3. Setelah selesai, unduh hasilnya dari bagian **Artifacts**
   (`video-promo`).

## Catatan

- Video hasil rakitan gambar bergerak (zoom perlahan) + teks + audio.
- Beri label AI pada platform bila gambar/audio dibuat AI.
