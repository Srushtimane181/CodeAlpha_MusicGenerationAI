
import pickle
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense, Dropout
from tensorflow.keras.callbacks import EarlyStopping

print("Loading musical notes...")

with open("notes.pkl", "rb") as file:
    notes = pickle.load(file)

print("Total notes:", len(notes))

# Use a smaller portion to reduce memory usage
notes = notes[:30000]

unique_notes = sorted(set(notes))

note_to_int = {note: i for i, note in enumerate(unique_notes)}
int_to_note = {i: note for i, note in enumerate(unique_notes)}

sequence_length = 30

network_input = []
network_output = []

print("Preparing training sequences...")

for i in range(len(notes) - sequence_length):
    sequence = notes[i:i + sequence_length]

    network_input.append([note_to_int[n] for n in sequence])
    network_output.append(note_to_int[notes[i + sequence_length]])

# Use int32 to save memory
X = np.array(network_input, dtype=np.int32)
y = np.array(network_output, dtype=np.int32)

print("Training sequences:", len(X))
print("Unique pitches:", len(unique_notes))

# Build LSTM model
model = Sequential([
    Embedding(len(unique_notes), 32),
    LSTM(64, return_sequences=True),
    Dropout(0.2),
    LSTM(64),
    Dense(32, activation="relu"),
    Dense(len(unique_notes), activation="softmax")
])

model.compile(
    loss="sparse_categorical_crossentropy",
    optimizer="adam",
    metrics=["accuracy"]
)

model.summary()

early_stop = EarlyStopping(
    monitor="loss",
    patience=3,
    restore_best_weights=True
)

print("\nStarting LSTM training...")

model.fit(
    X,
    y,
    epochs=15,
    batch_size=32,
    callbacks=[early_stop],
    verbose=1
)

model.save("music_model.keras")

with open("note_mapping.pkl", "wb") as file:
    pickle.dump(
        {
            "note_to_int": note_to_int,
            "int_to_note": int_to_note
        },
        file
    )

print("\nTraining completed successfully!")
print("Model saved as music_model.keras")
