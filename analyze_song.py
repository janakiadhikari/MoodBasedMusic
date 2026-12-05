
import librosa
import subprocess
import imageio_ffmpeg
import os
import csv

music_folder = r"C:\music"

ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()

csv_path = os.path.join(music_folder, "music_analysis.csv")

with open(csv_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow([
        "Filename",
        "Duration",
        "Tempo",
        "Energy",
        "Spectral Centroid",
        "Zero Crossing Rate"
    ])

for filename in os.listdir(music_folder):

    if not filename.lower().endswith((".mp3", ".mp4", ".m4a", ".wav")):
        continue

    if filename == "temp_audio.wav":
        continue

    print("\nAnalyzing:", filename)

    input_path = os.path.join(music_folder, filename)
    output_path = os.path.join(music_folder, "temp_audio.wav")

    try:
        subprocess.run([
            ffmpeg,
            "-y",
            "-i", input_path,
            "-vn",
            "-ac", "1",
            "-ar", "22050",
            output_path
        ], check=True, capture_output=True)

        y, sr = librosa.load(output_path, sr=22050)

        tempo = librosa.feature.tempo(y=y, sr=sr)[0]
        energy = librosa.feature.rms(y=y).mean()
        centroid = librosa.feature.spectral_centroid(y=y, sr=sr).mean()
        zcr = librosa.feature.zero_crossing_rate(y).mean()
        with open(csv_path, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow([
                filename,
                round(len(y) / sr, 2),
                round(float(tempo), 2),
                round(float(energy), 4),
                round(float(centroid), 2),
                round(float(zcr), 4)
            ])

        print("Duration:", round(len(y) / sr, 2), "seconds")
        print("Estimated tempo:", round(float(tempo), 2), "BPM")
        print("Estimated energy:", round(float(energy), 4))
        print("Spectral centroid:", round(float(centroid), 2), "Hz")
        print("Zero-crossing rate:", round(float(zcr), 4))

    except Exception as e:
        print("Could not analyze:", e)
