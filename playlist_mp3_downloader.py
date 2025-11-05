import os
from moviepy.editor import AudioFileClip
from yt_dlp import YoutubeDL

# pip install yt-dlp
# pip install moviepy==1.0.3
# pip install imageio[ffmpeg]
# python playlist_mp3_downloader.py

#Playlist Linki:
playlist_url = "https://www.youtube.com/playlist?list=PLg5nNBQ--0yDRay0JbyRoXdaY_NR7aKAo"

# Kayıt klasörü
save_path = "YouTubeMP3"
os.makedirs(save_path, exist_ok=True)

print("Playlist indiriliyor...")

# yt-dlp (.webm)
ydl_opts = {
    "format": "bestaudio/best",
    "outtmpl": os.path.join(save_path, "%(title)s.%(ext)s"),
    "ignoreerrors": True,
    "quiet": False,
}

with YoutubeDL(ydl_opts) as ydl:
    ydl.download([playlist_url])

print("\nİndirme tamamlandı. MP3'e dönüştürülüyor...\n")

# .webm dosyalarını MP3'e dönüştürme
for file in os.listdir(save_path):
    if file.endswith(".webm") or file.endswith(".m4a"):
        webm_path = os.path.join(save_path, file)
        mp3_path = os.path.splitext(webm_path)[0] + ".mp3"

        try:
            print(f"Dönüştürülüyor: {file} -> {os.path.basename(mp3_path)}")
            clip = AudioFileClip(webm_path)
            clip.write_audiofile(mp3_path, logger=None)
            clip.close()
            os.remove(webm_path)
            print(f"{os.path.basename(mp3_path)} tamamlandı ✅\n")
        except Exception as e:
            print(f"Hata ({file}): {e}")

print("🎵 Tüm videolar MP3'e dönüştürüldü!")
