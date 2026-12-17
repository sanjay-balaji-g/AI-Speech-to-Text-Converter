# AI Speech-to-Text Converter

An audio transcription web app built with **Python**, **Streamlit**, and **Faster-Whisper**. Upload a recording and convert spoken words into a text transcript with optional timestamps and downloadable subtitles.

## Features

- Upload WAV, MP3, M4A, FLAC, OGG, and WEBM recordings
- Automatic language detection or manual language selection
- Supports English, Tamil, Hindi, Telugu, Malayalam, Kannada, French, German, Spanish, Japanese, and Chinese
- CPU processing with optional NVIDIA CUDA support
- Download transcripts as TXT or SRT subtitles
- View timestamped transcript segments
- Select Faster-Whisper model size (tiny, base, small, medium)

## Project structure

```text
AI-Speech-to-Text-Converter/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Requirements

- Python 3.10 or newer (Python 3.11 is recommended)
- FFmpeg installed and available on your system PATH
- Internet access for the first model download
- Optional: supported NVIDIA GPU and CUDA environment for GPU processing

## Setup on Windows

1. Clone the repository:

   ```powershell
   git clone https://github.com/sanjay-balaji-g/AI-Speech-to-Text-Converter.git
   cd AI-Speech-to-Text-Converter
   ```

2. Create and activate a virtual environment:

   ```powershell
   py -3.11 -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run this in the current terminal session, then activate again:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\venv\Scripts\Activate.ps1
   ```

3. Install Python dependencies:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Install FFmpeg and add its `bin` directory to PATH. Open a new terminal and verify:

   ```powershell
   ffmpeg -version
   ```

5. Start the app:

   ```powershell
   streamlit run app.py
   ```

6. Open the local Streamlit URL shown in your terminal (usually http://localhost:8501).

## Usage

1. Select a model size in the sidebar.
2. Choose **Auto detect** or a specific spoken language.
3. Choose CPU, or CUDA if your GPU environment is configured.
4. Upload an audio recording.
5. Click **Convert Speech to Text**.
6. Review the transcript and download TXT or SRT files.

## Model selection

| Model | Guidance |
|---|---|
| tiny | Fastest; useful for initial testing |
| base | Good starting point |
| small | Often more accurate, with higher resource use |
| medium | Higher resource and processing-time requirements |

Speed and accuracy depend on the audio quality, language, background noise, and hardware. The selected model is downloaded on first use.

## Troubleshooting

- **requirements.txt not found:** Run the install command from the folder containing `requirements.txt`.
- **FFmpeg not found:** Install FFmpeg, add its `bin` folder to PATH, then reopen PowerShell.
- **CUDA error:** Select CPU in the sidebar.
- **Slow first run:** Faster-Whisper downloads the model the first time it is selected.
- **Poor transcript quality:** Use a clearer recording and select the correct language.

## Future enhancements

- Live microphone transcription
- Speaker identification (diarization)
- Translation and transcript summarization
- Transcript history and search
- PDF and DOCX export
- Cloud deployment

## Technologies

Python · Streamlit · Faster-Whisper · CTranslate2 · FFmpeg

## Disclaimer

This is an educational project. Review generated transcripts before using them for official or high-stakes purposes.
