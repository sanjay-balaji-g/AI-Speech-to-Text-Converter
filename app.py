import streamlit as st
from faster_whisper import WhisperModel
from pathlib import Path
import tempfile
import os

st.set_page_config(
    page_title="AI Speech-to-Text Converter",
    page_icon="🎙️",
    layout="wide"
)

st.title("🎙️ AI Speech-to-Text Converter")
st.caption("Convert audio into accurate text using Faster-Whisper AI.")

@st.cache_resource(show_spinner="Loading speech recognition model...")
def load_model(model_size: str, device: str, compute_type: str):
    return WhisperModel(model_size, device=device, compute_type=compute_type)

def format_timestamp(seconds: float) -> str:
    milliseconds = int(round(seconds * 1000))
    hours = milliseconds // 3_600_000
    minutes = (milliseconds % 3_600_000) // 60_000
    secs = (milliseconds % 60_000) // 1000
    millis = milliseconds % 1000
    return f"{hours:02}:{minutes:02}:{secs:02},{millis:03}"

def make_srt(segments) -> str:
    lines = []
    for index, segment in enumerate(segments, start=1):
        lines.extend([
            str(index),
            f"{format_timestamp(segment.start)} --> {format_timestamp(segment.end)}",
            segment.text.strip(),
            ""
        ])
    return "\n".join(lines)

with st.sidebar:
    st.header("⚙️ Settings")
    model_size = st.selectbox(
        "AI model size", ["tiny", "base", "small", "medium"], index=1,
        help="Tiny/base are faster. Small/medium may be more accurate but need more resources."
    )
    language_choice = st.selectbox(
        "Audio language",
        ["Auto detect", "English", "Tamil", "Hindi", "Telugu", "Malayalam",
         "Kannada", "French", "German", "Spanish", "Japanese", "Chinese"]
    )
    device_choice = st.selectbox("Processing device", ["CPU", "CUDA (NVIDIA GPU)"])
    st.caption("The first run downloads the selected AI model.")

language_codes = {
    "English": "en", "Tamil": "ta", "Hindi": "hi", "Telugu": "te",
    "Malayalam": "ml", "Kannada": "kn", "French": "fr", "German": "de",
    "Spanish": "es", "Japanese": "ja", "Chinese": "zh"
}

uploaded_file = st.file_uploader(
    "Upload an audio file",
    type=["wav", "mp3", "m4a", "flac", "ogg", "webm"]
)

if uploaded_file:
    st.audio(uploaded_file)

    if st.button("✨ Convert Speech to Text", type="primary", use_container_width=True):
        suffix = Path(uploaded_file.name).suffix or ".audio"
        temp_path = None

        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
                temp_file.write(uploaded_file.getbuffer())
                temp_path = temp_file.name

            device = "cuda" if device_choice.startswith("CUDA") else "cpu"
            compute_type = "float16" if device == "cuda" else "int8"
            model = load_model(model_size, device, compute_type)
            selected_language = language_codes.get(language_choice)

            with st.spinner("Listening to your audio and generating the transcript..."):
                segments_generator, info = model.transcribe(
                    temp_path, language=selected_language, beam_size=5, vad_filter=True
                )
                segments = list(segments_generator)

            transcript = " ".join(segment.text.strip() for segment in segments).strip()

            if not transcript:
                st.warning("No speech was detected. Try a clearer audio recording.")
            else:
                st.success("Transcription completed!")
                col1, col2, col3 = st.columns(3)
                col1.metric("Detected language", info.language.upper())
                col2.metric("Language probability", f"{info.language_probability:.1%}")
                col3.metric("Segments", len(segments))

                st.subheader("📝 Transcript")
                st.text_area("Recognized text", transcript, height=250)

                col_a, col_b = st.columns(2)
                with col_a:
                    st.download_button(
                        "⬇️ Download TXT", data=transcript.encode("utf-8"),
                        file_name="transcription.txt", mime="text/plain",
                        use_container_width=True
                    )
                with col_b:
                    st.download_button(
                        "⬇️ Download SRT subtitles", data=make_srt(segments).encode("utf-8"),
                        file_name="transcription.srt", mime="application/x-subrip",
                        use_container_width=True
                    )

                with st.expander("View timestamped segments"):
                    for segment in segments:
                        st.write(
                            f"`{format_timestamp(segment.start)} – "
                            f"{format_timestamp(segment.end)}`  {segment.text.strip()}"
                        )

        except Exception as error:
            st.error(f"Could not process this audio file: {error}")
            st.info("Check that FFmpeg is installed and that the selected device is supported. If you selected CUDA, try CPU.")
        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)
else:
    st.info("Upload an audio file to begin. Supported formats: WAV, MP3, M4A, FLAC, OGG and WEBM.")

st.divider()
st.caption("Built with Python, Streamlit and Faster-Whisper.")
