
import os
import pickle
import pretty_midi

DATASET_PATH = "dataset/midi_files"

notes = []

print("Starting MIDI preprocessing...")

for root, dirs, files in os.walk(DATASET_PATH):
    for filename in files:

        if filename.lower().endswith((".mid", ".midi")):

            path = os.path.join(root, filename)

            try:
                print("Processing:", filename)

                midi = pretty_midi.PrettyMIDI(path)

                for instrument in midi.instruments:
                    for note in instrument.notes:
                        notes.append(note.pitch)

            except Exception as e:
                print("Skipped:", filename, e)

if notes:
    with open("notes.pkl", "wb") as f:
        pickle.dump(notes, f)

    print("\nPreprocessing completed!")
    print("Total notes:", len(notes))
    print("Saved as notes.pkl")

else:
    print("No notes found.")
