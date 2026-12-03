
# Personal Music Companion
# Version 2 - Automatic Music Organization and Recommendations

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

FAVORITES_FILE = os.path.join(
    MUSIC_FOLDER, "favorites.csv"
)

SUPPORTED_FORMATS = (
    ".mp3", ".m4a", ".mp4", ".wav", ".wma"
)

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


# Mood choices and suggested audio groups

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


# Automatically organize music using audio features

def organize_music():

    if not os.path.exists(SOURCE_ANALYSIS_FILE):
        print("\nMusic analysis file not found!")
        print("Please run analyze_song.py first.")
        return False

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

        return True

    except (KeyError, ValueError, csv.Error, OSError) as error:
        print("Error organizing music:", error)
        return False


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

                filename = row["Filename"]

                song_path = os.path.join(
                    MUSIC_FOLDER,
                    filename
                )

                # Load only existing music files

                if not os.path.isfile(song_path):
                    continue

                song = {
                    "filename": filename,
                    "energy": float(row["Energy"]),
                    "tempo": float(row["Tempo"]),
                    "category": row["Category"]
                }

                songs.append(song)

    except FileNotFoundError:
        print("Organized music file not found!")

    except (KeyError, ValueError, csv.Error, OSError) as error:
        print("Error reading music data:", error)

    return songs


# Get music files from a folder

def get_music_files(folder=MUSIC_FOLDER):

    files = []

    if not os.path.isdir(folder):
        return files

    for root, directories, filenames in os.walk(folder):

        for filename in filenames:

            if filename.lower().endswith(SUPPORTED_FORMATS):

                full_path = os.path.join(root, filename)

                relative_path = os.path.relpath(
                    full_path,
                    MUSIC_FOLDER
                )

                files.append(relative_path)

    return sorted(files)


# Load favourite songs

def load_favorites():

    favorites = []

    try:
        with open(
            FAVORITES_FILE,
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                filename = row["Filename"]

                song_path = os.path.join(
                    MUSIC_FOLDER,
                    filename
                )

                if os.path.isfile(song_path):
                    favorites.append(filename)

    except FileNotFoundError:
        pass

    except (KeyError, csv.Error, OSError) as error:
        print("Error loading favourites:", error)

    return list(dict.fromkeys(favorites))


# Save a song to favourites

def add_favorite(filename):

    favorites = load_favorites()

    if filename in favorites:
        print("This song is already in your favourites!")
        return

    try:
        file_exists = os.path.exists(FAVORITES_FILE)

        with open(
            FAVORITES_FILE,
            "a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            if not file_exists:
                writer.writerow(["Filename"])

            writer.writerow([filename])

        print("Added to your favourite playlist!")

    except OSError as error:
        print("Error saving favourite:", error)


# Play songs in random order


# Play songs in random order

def play_playlist(songs):

    if not songs:
        print("No songs available!")
        return

    playlist = songs.copy()
    random.shuffle(playlist)

    print("\n===== YOUR PLAYLIST =====")
    print("Total songs:", len(playlist))

    for index, item in enumerate(playlist, start=1):

        if isinstance(item, dict):
            filename = item["filename"]
        else:
            filename = item

        song_path = os.path.join(MUSIC_FOLDER, filename)

        if not os.path.isfile(song_path):
            print("File not found:", filename)
            continue

        print(f"\nNow playing ({index}/{len(playlist)}): {filename}")

        try:
            os.startfile(song_path)

        except OSError as error:
            print("Unable to play this song:", error)
            continue

        while True:

            choice = input(
                "\n1 = Next song | F = Favourite | 0 = Stop: "
            ).strip().lower()

            if choice == "1":
                break

            elif choice == "f":
                add_favorite(filename)

            elif choice == "0":
                print("Playlist stopped.")
                return

            else:
                print("Please enter 1, F or 0.")

    print("\nYou have listened to all songs!")

# Choose songs based on mood

def choose_mood():

    songs = load_music()

    if not songs:
        print("No analyzed music available!")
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

        matching_songs = [
            song for song in songs
            if song["category"] in suggested_groups
        ]

        if not matching_songs:
            print("No songs available for this mood.")
            continue

        print(
            f"\nSuggested music for {selected_mood.capitalize()}"
        )

        print("Songs found:", len(matching_songs))

        play_playlist(matching_songs)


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

        play_playlist(matching_songs)


# Play mixed music

def play_mixed_music():

    songs = get_music_files()

    if not songs:
        print("No music files found!")
        return

    print("\n===== MIXED MUSIC PLAYLIST =====")

    play_playlist(songs)


# Play favourite music

def play_favorites():

    songs = load_favorites()

    if not songs:
        print("\nYour favourite playlist is empty!")
        print("Press F while playing a song to add it.")
        return

    print("\n===== MY FAVOURITE PLAYLIST =====")
    print("Total favourite songs:", len(songs))

    play_playlist(songs)


# Main menu

def display_menu():

    print("\n===== MOOD MUSIC PLAYER =====")
    print("1. Choose your mood")
    print("2. Mixed music")
    print("3. My favourite playlist")
    print("4. Exit")
    print("5. Audio-based music groups")

    return input("\nEnter your choice: ").strip()


# Main program

def main():

    print("Welcome to your personal music companion!")

    print("\nPreparing your music library...")

    organize_music()

    while True:

        choice = display_menu()

        if choice == "1":
            choose_mood()

        elif choice == "2":
            play_mixed_music()

        elif choice == "3":
            play_favorites()

        elif choice == "4":
            print("\nThank you for using your music companion!")
            print("Keep enjoying your music!")
            break

        elif choice == "5":
            choose_audio_group()

        else:
            print("Invalid input! Please try again.")


if __name__ == "__main__":
    main()
