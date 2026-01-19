from dotenv import load_dotenv
import os
import google.generativeai as genai
import yt_dlp

load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY")

if not gemini_api_key:
    print("ERROR: Couldn't find the API key!")
else:
    print(f"API Key found! {gemini_api_key[:5]}*********")

genai.configure(api_key=gemini_api_key)

def audio_download(video_url):
    print("Download starting:")
    ydl_options = {
        'format': 'bestaudio/best',
        'outtmpl': 'audio_file',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'quiet': True,
        'no_warnings': True
    }
    try:
        with yt_dlp.YoutubeDL(ydl_options) as ydl:
            ydl.download([video_url])
            print("Succesfull!")
            return "audio_file.mp3"
    except Exception as e:
        print(f"Error:{e}")
        return None
def analyze_audio(file_path):
    try:
        audio_file = genai.upload_file(file_path)
        print("Uploaded!")
        model = genai.GenerativeModel("gemini-flash-latest")
        prompt = "Listen to this audio.Summarize the topics.Don't miss the main ideas!"
        response = model.generate_content([prompt,audio_file])
        print("\n" + "=" * 30)
        print("📝 Summary")
        print("=" * 30)
        print(response.text)
        if os.path.exists(file_path):
            os.remove(file_path)
    except Exception as e:
        print(e)

if __name__ == "__main__":
    while True:
        print("Paste the youtube video's link:(or 'q' to exit)")
        video_link = input().strip()
        if video_link.lower() == 'q':
            exit()
        if not video_link:
            print("Link cannot be empty!")
            continue
        elif "https://www.youtube.com/" not in video_link and "youtu.be" not in video_link:
            print("Invalid link! Please enter a YouTube URL.")
            continue
        else:
            break

    file_mp3 = audio_download(video_link)

    if file_mp3:
        analyze_audio(file_mp3)


