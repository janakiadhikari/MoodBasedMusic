
# Personal Music Companion
# Play and recommend music using audio features

import os
import random
import csv

# Music folder and file settings
MUSIC_FOLDER = r"C:\music"

SOURCE_ANALYSIS_FILE = os.path.join(
    MUSIC_FOLDER, "music_analysis.csv"
)

ANALYSIS_FILE = os.path.join(
    MUSIC_FOLDER, "organized_music.csv"
)

SUPPORTED_FORMATS = (".mp3", ".m4a", ".mp4", ".wav", ".wma")

ENERGY_THRESHOLD = 0.15
TEMPO_THRESHOLD = 110

# Audio groups
AUDIO_GROUPS = {
    "High Energy and Fast Tempo": {
        "energy": "high",
        "tempo": "fast"
    },
    "High Energy and Slow Tempo": {
        "energy": "high",
        "tempo": "slow"
    },
    "Low Energy and Fast Tempo": {
        "energy": "low",
        "tempo": "fast"
    },
    "Low Energy and Slow Tempo": {
        "energy": "low",
        "tempo": "slow"
    }
}

# Mood choices and their suggested audio groups
MOOD_GROUPS = {
    "happy": [
        "High Energy and Fast Tempo",
        "Low Energy and Fast Tempo"
    ],
    "sad": [
        "Low Energy and Slow Tempo",
        "Low Energy and Fast Tempo"
    ],
    "angry": [
        "High Energy and Fast Tempo",
        "High Energy and Slow Tempo"
    ],
    "relaxed": [
        "Low Energy and Slow Tempo"
    ],
    "romantic": [
        "Low Energy and Slow Tempo",
        "High Energy and Slow Tempo"
    ],
    "motivated": [
        "High Energy and Fast Tempo"
    ],
    "energetic": [
        "High Energy and Fast Tempo",
        "High Energy and Slow Tempo"
    ],
    "nostalgic": [
        "Low Energy and Slow Tempo"
    ],
    "peaceful": [
        "Low Energy and Slow Tempo"
    ],
    "lonely": [
        "Low Energy and Slow Tempo"
    ],
    "confident": [
        "High Energy and Fast Tempo"
    ],
    "dreamy": [
        "Low Energy and Slow Tempo"
    ],
    "playful": [
        "High Energy and Fast Tempo"
    ],
    "focused": [
        "Low Energy and Fast Tempo",
        "Low Energy and Slow Tempo"
    ],
    "emotional": [
        "Low Energy and Slow Tempo",
        "High Energy and Slow Tempo"
    ]
}


# Load organized music data
def load_music():

    songs = []

    try:
        with open(
            ANALYSIS_FILE,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                song = {
                    "filename": row["Filename"],
                    "energy": float(row["Energy"]),
                    "tempo": float(row["Tempo"]),
                    "category": row["Category"]
                }

                songs.append(song)

    except FileNotFoundError:
        print("Organized music file not found!")
        print("Please run the music organization process first.")

    except (KeyError, ValueError, csv.Error) as error:
        print("Error reading music data:", error)

    return songs


# Automatically organize music using energy and tempo
def organize_music():

    if not os.path.exists(SOURCE_ANALYSIS_FILE):
        print("Music analysis file not found!")
        print("Please run analyze_song.py first.")
        return

    organized_songs = []

    try:
        with open(
            SOURCE_ANALYSIS_FILE,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                energy = float(row["Energy"])
                tempo = float(row["Tempo"])

                if energy >= ENERGY_THRESHOLD and tempo >= TEMPO_THRESHOLD:
                    category = "High Energy and Fast Tempo"

                elif energy >= ENERGY_THRESHOLD and tempo < TEMPO_THRESHOLD:
                    category = "High Energy and Slow Tempo"

                elif energy < ENERGY_THRESHOLD and tempo >= TEMPO_THRESHOLD:
                    category = "Low Energy and Fast Tempo"

                else:
                    category = "Low Energy and Slow Tempo"

                organized_songs.append({
                    "Filename": row["Filename"],
                    "Energy": energy,
                    "Tempo": tempo,
                    "Category": category
                })

        with open(
            ANALYSIS_FILE,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            fieldnames = [
                "Filename",
                "Energy",
                "Tempo",
                "Category"
            ]

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()
            writer.writerows(organized_songs)

        print("\nMusic organization successful!")
        print("Total analyzed songs:", len(organized_songs))

        print("\n===== ORGANIZATION SUMMARY =====")

        categories = {}

        for song in organized_songs:
            category = song["Category"]
            categories[category] = categories.get(category, 0) + 1

        for category, count in categories.items():
            print(f"{category}: {count} songs")

        print("\nSaved to:", ANALYSIS_FILE)

    except (KeyError, ValueError, csv.Error) as error:
        print("Error organizing music:", error)


# Get all music files
def get_music_files():

    files = []

    if not os.path.isdir(MUSIC_FOLDER):
        print("Music folder not found!")
        return files

    for filename in os.listdir(MUSIC_FOLDER):

        path = os.path.join(MUSIC_FOLDER, filename)

        if (
            os.path.isfile(path)
            and filename.lower().endswith(SUPPORTED_FORMATS)
        ):
            files.append(filename)

    return sorted(files)


# Choose songs based on mood
def choose_mood():

    songs = load_music()

    if not songs:
        return

    moods = list(MOOD_GROUPS.keys())

    while True:

        print("\n===== CHOOSE YOUR MOOD =====")

        for number, mood in enumerate(moods, start=1):
            print(f"{number}. {mood.capitalize()}")

        print("0. Return to main menu")

        choice = input("\nHow are you feeling? ").strip()

        if choice == "0":
            break

        if not choice.isdigit() or not (
            1 <= int(choice) <= len(moods)
        ):
            print("Invalid choice!")
            continue

        selected_mood = moods[int(choice) - 1]

        suggested_groups = MOOD_GROUPS[selected_mood]

        # Find songs belonging to the selected audio groups
        matching_songs = []
        seen_filenames = set()

        for song in songs:

            if song["category"] in suggested_groups:

                filename = song["filename"]

                # Avoid duplicate entries in one mood playlist
                if filename not in seen_filenames:

                    matching_songs.append(song)
                    seen_filenames.add(filename)

        if not matching_songs:
            print("No songs available for this recommendation.")
            continue

        print(f"\nSuggested music for {selected_mood.capitalize()}")
        print("Songs found:", len(matching_songs))

        play_playlist(matching_songs, show_details=True)


# Choose songs using audio groups
def choose_audio_group():

    songs = load_music()

    if not songs:
        print("No organized music available!")
        return

    categories = list(AUDIO_GROUPS.keys())

    while True:

        print("\n===== AUDIO-BASED MUSIC GROUPS =====")

        for number, category in enumerate(categories, start=1):
            print(f"{number}. {category}")

        print("0. Return to main menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "0":
            break

        if not choice.isdigit() or not (
            1 <= int(choice) <= len(categories)
        ):
            print("Invalid choice!")
            continue

        selected_category = categories[int(choice) - 1]

        matching_songs = [
            song for song in songs
            if song["category"] == selected_category
        ]

        print("\nSelected group:", selected_category)
        print("Total songs:", len(matching_songs))

        play_playlist(matching_songs, show_details=True)


# Play songs in random order
def play_playlist(songs, show_details=False):

    if not songs:
        print("No songs available!")
        return

    playlist = songs.copy()
    random.shuffle(playlist)

    print("\n===== YOUR PLAYLIST =====")
    print("Total songs:", len(playlist))

    for index, item in enumerate(playlist, start=1):

        # Support both analyzed song records and filenames
        if isinstance(item, dict):

            filename = item["filename"]

        else:

            filename = item
            item = None

        song_path = os.path.join(MUSIC_FOLDER, filename)

        if not os.path.exists(song_path):
            print(f"File not found: {filename}")
            continue

        print(f"\nNow playing ({index}/{len(playlist)}): {filename}")

        # Explain why an analyzed song was recommended
        if show_details and item is not None:

            print("\nRecommendation details:")
            print("Audio group:", item["category"])
            print(f"Energy: {item['energy']:.4f}")
            print(f"Tempo: {item['tempo']:.2f} BPM")

        os.startfile(song_path)

        choice = input(
            "\nPress Enter for next song or 0 to stop: "
        ).strip()

        if choice == "0":
            print("Playlist stopped.")
            break

    else:
        print("\nYou have listened to all songs!")


# Play mixed music
def play_mixed_music():

    songs = get_music_files()

    if not songs:
        print("No music files found!")
        return

    print("\n===== MIXED MUSIC PLAYLIST =====")

    play_playlist(songs)


# Main menu
def display_menu():

    print("\n===== MOOD MUSIC PLAYER =====")
    print("1. Choose your mood")
    print("2. Mixed music")
    print("3. Bhajan")
    print("4. My favourite playlist")
    print("5. Exit")
    print("6. Audio-based music groups")

    return input("Enter your choice: ").strip()


# Main program
def main():

    print("Welcome to your personal music companion!")

    while True:

        choice = display_menu()

        if choice == "1":
            choose_mood()

        elif choice == "2":
            play_mixed_music()

        elif choice == "3":
            print("Spiritual / Bhajan - coming soon!")

        elif choice == "4":
            print("My favourite playlist - coming soon!")

        elif choice == "5":
            print("Thank you for using your music companion!")
            break

        elif choice == "6":
            choose_audio_group()

        else:
            print("Invalid input!")


if __name__ == "__main__":
    main()
