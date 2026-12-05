
# Analyze music features and save organized music groups

import csv
import os

music_folder = r"C:\music"

input_file = os.path.join(music_folder, "music_analysis.csv")
output_file = os.path.join(music_folder, "organized_music.csv")

with open(input_file, "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    organized_songs = []

    for row in reader:

        filename = row["Filename"]

        energy = float(row["Energy"])
        tempo = float(row["Tempo"])

        if energy > 0.15 and tempo > 110:
            category = "High Energy and Fast Tempo"

        elif energy > 0.15 and tempo <= 110:
            category = "High Energy and Slow Tempo"

        elif energy <= 0.15 and tempo > 110:
            category = "Low Energy and Fast Tempo"

        else:
            category = "Low Energy and Slow Tempo"

        organized_songs.append({
            "Filename": filename,
            "Energy": energy,
            "Tempo": tempo,
            "Category": category
        })

        print("Filename:", filename)
        print("Energy:", energy)
        print("Tempo:", tempo)
        print("Category:", category)
        print("-----------------------------")


# Save organized music into a new CSV file

with open(output_file, "w", newline="", encoding="utf-8") as file:

    fieldnames = ["Filename", "Energy", "Tempo", "Category"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(organized_songs)

print("\nMusic organization completed!")
print("Total songs organized:", len(organized_songs))
print("Saved file:", output_file)
