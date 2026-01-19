# 🎥 AI YouTube Video Summarizer

This tool downloads audio from YouTube videos and uses **Google Gemini AI** to generate concise summaries or extract specific information.

## ✨ Features
* **Fast & Efficient:** Uses `yt-dlp` for audio extraction and Gemini 1.5 Flash for analysis.
* **Clean:** Automatically cleans up temporary MP3 files.
* **Flexible:** You can modify the prompt to ask specific questions about the video.

## ⚙️ Setup

1.  **Install Requirements:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Configure API Key:**
    Create a `.env` file in the project folder and add your key:
    ```
    GEMINI_API_KEY=your_api_key_here
    ```

## 🚀 Usage

Run the script and paste a YouTube link when prompted:

```bash
python main.py
```

## 💡 **Tip: Customize the AI**
**You can change the `prompt` variable inside `main.py` to make the AI do different tasks.**
* *Example:* "List all the dates mentioned in this video."
* *Example:* "What is the sentiment of the speaker?"
