
import pickle
import numpy as np
import pretty_midi
import tensorflow as tf
import os

print("Loading trained music model...")

# Load model
model = tf.keras.models.load_model("music_model.keras")

# Load note mappings
with open("note_mapping.pkl", "rb") as file:
    mapping = pickle.load(file)

note_to_int = mapping["note_to_int"]
int_to_note = mapping["int_to_note"]

# Load original notes for starting sequence
with open("notes.pkl", "rb") as file:
    notes = pickle.load(file)

# Use the same notes as the training program
notes = notes[:30000]

sequence_length = 30

# Select starting sequence
start = np.random.randint(0, len(notes) - sequence_length)

pattern = [
    note_to_int[n]
    for n in notes[start:start + sequence_length]
]

generated_notes = []

print("Generating new music...")

# Generate 200 new notes
for i in range(200):

    input_sequence = np.array([pattern], dtype=np.int32)

    prediction = model.predict(input_sequence, verbose=0)[0]

    # Select a note using prediction probabilities
    prediction = np.asarray(prediction, dtype=np.float64)
    prediction = prediction / prediction.sum()

    next_note = np.random.choice(
        len(prediction),
        p=prediction
    )

    generated_notes.append(int_to_note[next_note])

    # Update sequence
    pattern.append(next_note)
    pattern = pattern[1:]

# Create MIDI music
midi = pretty_midi.PrettyMIDI()

piano = pretty_midi.Instrument(
    program=pretty_midi.instrument_name_to_program("Acoustic Grand Piano")
)

current_time = 0.0

for pitch in generated_notes:

    note = pretty_midi.Note(
        velocity=90,
        pitch=int(pitch),
        start=current_time,
        end=current_time + 0.4
    )

    piano.notes.append(note)
    current_time += 0.4

midi.instruments.append(piano)

# Save generated music
os.makedirs("generated_music", exist_ok=True)

midi.write("generated_music/AI_Generated_Music.mid")

print("\nMusic generated successfully!")
print("Saved at: generated_music/AI_Generated_Music.mid")
