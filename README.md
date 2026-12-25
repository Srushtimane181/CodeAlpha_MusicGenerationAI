
# 🎵 Melody AI Studio – AI Music Generation

## 📌 About the Project

Melody AI Studio is an AI-powered music generation application developed using Python and Deep Learning. It uses an LSTM (Long Short-Term Memory) neural network trained on classical MIDI music data to generate new musical sequences.

The application provides an interactive Streamlit interface where users can generate, listen to, and download AI-generated music.

## ✨ Features

- AI-based music generation using LSTM.
- Classical MIDI dataset preprocessing.
- Deep learning model training using TensorFlow.
- Automatic MIDI file generation.
- Audio playback using FluidSynth.
- Download generated music in MIDI format.
- Interactive and modern Streamlit frontend.

## 🛠️ Technologies Used

- Python
- TensorFlow
- NumPy
- Pretty MIDI
- Music21
- Streamlit
- FluidSynth
- SoundFile

## 📂 Project Structure

```text
CodeAlpha_MusicGenerationAI/
│
├── dataset/
│   └── midi_files/
│
├── generated_music/
│   └── AI_Generated_Music.mid
│
├── fluidsynth/
│   └── libfluidsynth-3.dll
│
├── preprocess.py
├── train.py
├── generate.py
├── app.py
├── notes.pkl
├── note_mapping.pkl
├── music_model.keras
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd CodeAlpha_MusicGenerationAI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment (Windows)

```powershell
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

## 🚀 How It Works

1. MIDI music files are collected as training data.
2. The preprocessing script extracts musical note pitches.
3. The LSTM model learns patterns from the extracted notes.
4. The trained model predicts new musical sequences.
5. The generated sequences are converted into MIDI files.
6. Users can listen to and download the generated music through the Streamlit application.

## 🧠 Model Information

- Model: LSTM Neural Network
- Framework: TensorFlow / Keras
- Training Data: Classical MIDI compositions
- Output: AI-generated MIDI music

## 👩‍💻 Developed By

**Srushti Mane**

AI Intern – CodeAlpha

## 🎯 Internship Project

This project was developed as part of the CodeAlpha Artificial Intelligence Internship.

---
⭐ If you like this project, consider giving it a star!
