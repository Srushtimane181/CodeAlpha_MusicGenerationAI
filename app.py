
import sys
import streamlit as st
import subprocess
import os
import pretty_midi
import io
import soundfile as sf

st.set_page_config(
    page_title="Melody AI | Music Generator",
    page_icon="🎵",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #100c20, #21143b, #101020);
    color: white;
}

header {
    background: transparent !important;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1100px;
}

.hero {
    background: linear-gradient(120deg, #6d28d9, #9333ea, #c026d3);
    padding: 45px 30px;
    border-radius: 22px;
    text-align: center;
    margin-bottom: 30px;
    box-shadow: 0 10px 35px rgba(147, 51, 234, 0.25);
}

.hero h1 {
    color: white;
    font-size: 45px;
    font-weight: 800;
    margin-bottom: 10px;
}

.hero p {
    color: #f3e8ff;
    font-size: 17px;
}

.section-title {
    font-size: 25px;
    font-weight: 700;
    color: #e9d5ff;
    margin-top: 25px;
    margin-bottom: 15px;
}

.feature-card {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(216,180,254,0.2);
    padding: 22px;
    border-radius: 16px;
    text-align: center;
    min-height: 145px;
}

.feature-card h3 {
    color: #e9d5ff;
    font-size: 19px;
}

.feature-card p {
    color: #c4b5fd;
    font-size: 14px;
}

.music-card {
    background: rgba(255,255,255,0.07);
    border: 1px solid #7e22ce;
    border-radius: 18px;
    padding: 25px;
    margin-top: 15px;
}

.stButton > button {
    background: linear-gradient(90deg, #9333ea, #c026d3);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 15px;
    font-size: 17px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #a855f7, #e879f9);
    color: white;
    border: none;
    transform: scale(1.02);
}

.stDownloadButton > button {
    background: #7e22ce;
    color: white;
    border-radius: 12px;
    border: none;
    font-weight: bold;
}

.stDownloadButton > button:hover {
    background: #9333ea;
    color: white;
}

div[data-testid="stAudio"] {
    width: 100%;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HERO SECTION ----------------

st.markdown("""
<div class="hero">
    <h1>🎵 Melody AI Studio</h1>
    <p>Turn Artificial Intelligence into Beautiful Music</p>
    <p>✨ Create • Generate • Listen • Download ✨</p>
</div>
""", unsafe_allow_html=True)


# ---------------- INTRODUCTION ----------------

st.markdown("""
<div style="text-align:center; padding: 5px 20px 25px 20px;">
    <h2 style="color:#e9d5ff;">Welcome to Your AI Music Studio</h2>
    <p style="color:#c4b5fd; font-size:16px;">
        Generate original musical sequences using a deep learning
        LSTM model trained on classical MIDI compositions.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------- FEATURES ----------------

st.markdown('<div class="section-title">✨ Studio Features</div>',
            unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <h3>🤖 AI Powered</h3>
        <p>Music generation using an LSTM deep learning model.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <h3>🎼 Unique Melodies</h3>
        <p>Generate new musical sequences from MIDI training data.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <h3>🎧 Instant Playback</h3>
        <p>Listen to your AI-generated music directly in the app.</p>
    </div>
    """, unsafe_allow_html=True)


# ---------------- GENERATION SECTION ----------------

st.markdown('<div class="section-title">🎹 Create Your Music</div>',
            unsafe_allow_html=True)

st.markdown("""
<div class="music-card">
    <h3 style="color:#e9d5ff;">Ready to compose something new?</h3>
    <p style="color:#c4b5fd;">
        Click the button below and let AI create a new musical composition.
    </p>
</div>
""", unsafe_allow_html=True)

music_path = os.path.join(
    "generated_music",
    "AI_Generated_Music.mid"
)

if st.button("🎵 Generate New Music", use_container_width=True):

    with st.spinner("🤖 AI is composing your music..."):

        try:
            result = subprocess.run(
                [sys.executable, "generate.py"],
                capture_output=True,
                text=True
            )

            if result.returncode == 0:
                st.success("🎉 Your music has been generated successfully!")

                if result.stdout:
                    st.code(result.stdout)

            else:
                st.error("Music generation failed.")
                st.code(result.stderr)

        except Exception as e:
            st.error("An unexpected error occurred.")
            st.exception(e)


# ---------------- MUSIC PLAYER ----------------

if os.path.exists(music_path):

    st.markdown('<div class="section-title">🎧 Your Generated Music</div>',
                unsafe_allow_html=True)

    st.markdown("""
    <div class="music-card">
        <h3 style="color:#e9d5ff;">🎼 AI Generated Composition</h3>
        <p style="color:#c4b5fd;">
            Your composition is ready! Listen to it or download the MIDI file.
        </p>
    </div>
    """, unsafe_allow_html=True)

    try:
        midi = pretty_midi.PrettyMIDI(music_path)
        audio = midi.fluidsynth()

        audio_buffer = io.BytesIO()

        sf.write(
            audio_buffer,
            audio,
            44100,
            format="WAV"
        )

        audio_buffer.seek(0)

        st.audio(
            audio_buffer.getvalue(),
            format="audio/wav"
        )

    except Exception as e:
        st.warning("Audio playback is currently unavailable.")
        st.caption(str(e))

    st.write("")

    with open(music_path, "rb") as file:

        st.download_button(
            label="⬇️ Download Your MIDI Music",
            data=file,
            file_name="AI_Generated_Music.mid",
            mime="audio/midi",
            use_container_width=True
        )


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("## 🎵 Melody AI Studio")

    st.markdown("---")

    st.markdown("### 🤖 About the Project")

    st.write(
        "An AI-powered music generation application "
        "developed using Python and deep learning."
    )

    st.markdown("### 🛠️ Technologies")

    st.write("""
    - Python
    - TensorFlow
    - LSTM Neural Network
    - Pretty MIDI
    - Streamlit
    - FluidSynth
    """)

    st.markdown("---")

    st.markdown("### 💡 How to Use")

    st.write("""
    1. Click Generate New Music.
    2. Wait for AI to compose.
    3. Listen to your composition.
    4. Download the MIDI file.
    """)

    st.markdown("---")

    st.caption("Developed for CodeAlpha AI Internship")


# ---------------- FOOTER ----------------

st.markdown("""
<div style="text-align:center; padding:35px 10px 5px 10px;">
    <p style="color:#c4b5fd;">
        🎵 Melody AI Studio | Powered by Artificial Intelligence
    </p>
    <p style="color:#8b5cf6; font-size:13px;">
        Created with Python, TensorFlow & Streamlit
    </p>
</div>
""", unsafe_allow_html=True)
