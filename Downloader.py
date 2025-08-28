import os
import yt_dlp

def download_youtube_mp3(url):
    folder = "mp3"
    os.makedirs(folder, exist_ok=True)

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': f'{folder}/%(title)s.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Téléchargement du MP3 depuis : {url}")
            ydl.download([url])
            print(f"Téléchargement terminé -> dossier '{folder}' !")
    except Exception as e:
        print(f"Échec lors du téléchargement : {e}")

if __name__ == "__main__":
    url = input("Entre le lien YouTube: ").strip()
    download_youtube_mp3(url)
