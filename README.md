# 🎵 YouTube Playlist MP3 Downloader

Bu Python aracı, **YouTube oynatma listelerindeki tüm videoları indirip MP3 formatına dönüştürür.**  
`yt-dlp` ile en kaliteli ses akışını indirir, ardından `moviepy` ile `.mp3` haline getirir.

---

## 🚀 Özellikler
- YouTube oynatma listesindeki tüm videoları indirir  
- Sadece ses dosyasını (`bestaudio`) çeker  
- Otomatik olarak `.mp3` dosyalarına dönüştürür  
- Boş klasör veya eksik formatları otomatik atlar  
- Başarısız indirmelerde işlemi devam ettirir  

---

## 🧰 Gereksinimler
- **Python 3.10+ (önerilen: 3.12 veya 3.11)**  
- `ffmpeg` sistemde kurulu olmalı (moviepy ses dönüşümü için)  
- Aşağıdaki Python kütüphaneleri yüklü olmalı:

pip install yt-dlp moviepy
pip install imageio[ffmpeg]
python playlist_mp3_downloader.py

## Kalan .webm Dosyalarını MP3’e Dönüştürme
```bash
from moviepy.editor import AudioFileClip
import os

save_path = "YouTubeMP3"

for file in os.listdir(save_path):
    if file.endswith(".webm"):
        webm_path = os.path.join(save_path, file)
        mp3_path = os.path.splitext(webm_path)[0] + ".mp3"
        try:
            print(f"Dönüştürülüyor: {file}")
            clip = AudioFileClip(webm_path)
            clip.write_audiofile(mp3_path, logger=None)
            clip.close()
            os.remove(webm_path)
            print(f"{mp3_path} tamamlandı ✅\n")
        except Exception as e:
            print(f"Hata ({file}): {e}")
