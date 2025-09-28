# YouTube Caption Extractor

A simple web application to extract closed captions from YouTube videos and save them as text files.

## Features

- 🎬 Extract captions from any YouTube video
- 📁 Automatically saves captions to `CC/` folder
- 📝 Clean, readable text format with timestamps
- 🌐 Beautiful, responsive web interface
- ⚡ Fast and easy to use

## Installation

1. **Clone or download this repository**

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Open your browser and go to:**
   ```
   http://localhost:5000
   ```

## Usage

1. Open the web interface in your browser
2. Paste a YouTube video URL in the input field
3. Click "Extract Captions"
4. The captions will be saved to the `CC/` folder with the video name
5. You can download the file directly from the interface

## Supported URL Formats

- `https://www.youtube.com/watch?v=VIDEO_ID`
- `https://youtu.be/VIDEO_ID`
- `https://youtube.com/embed/VIDEO_ID`

## File Structure

```
Extract_CC_FromYT/
├── app.py                 # Flask application
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Web interface
├── CC/                   # Caption files folder (created automatically)
└── README.md             # This file
```

## How It Works

1. The application extracts the video ID from the YouTube URL
2. Uses the `youtube-transcript-api` library to fetch captions
3. Formats the captions with timestamps
4. Saves the result as a `.txt` file in the `CC/` folder
5. Provides a download link for immediate access

## Requirements

- Python 3.7+
- Internet connection
- YouTube video must have captions available

## Notes

- Some videos may not have captions available
- The application will show an error if captions cannot be extracted
- Caption files are saved with the format: `[timestamp] caption text`
