

def main():
    print("Welcome to your personal music companion!")
   

    while True:
        choice = display_menu()

        if choice == "1":
            choose_mood()

        elif choice == "2":
            print("Mixed music selected")

        elif choice == "3":
            print("Spiritual / Bhajan")

        elif choice == "4":
            print("My favourite playlist")

        elif choice == "5":
            print("Thank you for using your music companion!")
            break
        else :
            print("Invalid input ")

def display_menu():
    print("\n===== MOOD MUSIC PLAYER =====")
    print("1. Choose your mood")
    print("2. Mixed music")
    print("3. Bhajan")
    print("4. My favourite playlist")
    print("5. Exit")
    select = input("Enter your choice: ")
    return select

def display_moods(moodsongs):
    print("\nAvailable moods:")

    for mood in moodsongs:
        print("-", mood)



def choose_mood():
   
    moodsongs = {
        "happy": [
            {"title": "Perfect", "artist": "Ed Sheeran", "language": "English"},
            {"title": "Song B", "artist": "Artist B", "language": "Hindi"},
            {"title": "Song C", "artist": "Artist C", "language": "Nepali"}
        ],

        "sad": [
            {"title": "Song D", "artist": "Artist D", "language": "Hindi"},
            {"title": "Song E", "artist": "Artist E", "language": "English"},
            {"title": "Song F", "artist": "Artist F", "language": "Nepali"}
        ],

        "angry": [
            {"title": "Song G", "artist": "Artist G", "language": "English"},
            {"title": "Song H", "artist": "Artist H", "language": "Hindi"},
            {"title": "Song I", "artist": "Artist I", "language": "Nepali"}
        ],

        "relaxed": [
            {"title": "Song J", "artist": "Artist J", "language": "Nepali"},
            {"title": "Song K", "artist": "Artist K", "language": "Hindi"},
            {"title": "Song L", "artist": "Artist L", "language": "English"}
        ],

        "romantic": [
            {"title": "Song M", "artist": "Artist M", "language": "Hindi"},
            {"title": "Song N", "artist": "Artist N", "language": "English"},
            {"title": "Song O", "artist": "Artist O", "language": "Nepali"}
        ],

        "motivated": [
            {"title": "Song P", "artist": "Artist P", "language": "English"},
            {"title": "Song Q", "artist": "Artist Q", "language": "Hindi"},
            {"title": "Song R", "artist": "Artist R", "language": "Nepali"}
        ],

        "energetic": [
            {"title": "Song S", "artist": "Artist S", "language": "Hindi"},
            {"title": "Song T", "artist": "Artist T", "language": "English"},
            {"title": "Song U", "artist": "Artist U", "language": "Nepali"}
        ],

        "nostalgic": [
            {"title": "Song V", "artist": "Artist V", "language": "Hindi"},
            {"title": "Song W", "artist": "Artist W", "language": "Nepali"},
            {"title": "Song X", "artist": "Artist X", "language": "English"}
        ],

        "peaceful": [
            {"title": "Song Y", "artist": "Artist Y", "language": "Nepali"},
            {"title": "Song Z", "artist": "Artist Z", "language": "English"},
            {"title": "Song AA", "artist": "Artist AA", "language": "Hindi"}
        ],

        "lonely": [
            {"title": "Song AB", "artist": "Artist AB", "language": "English"},
            {"title": "Song AC", "artist": "Artist AC", "language": "Hindi"},
            {"title": "Song AD", "artist": "Artist AD", "language": "Nepali"}
        ],

        "confident": [
            {"title": "Song AE", "artist": "Artist AE", "language": "English"},
            {"title": "Song AF", "artist": "Artist AF", "language": "Hindi"},
            {"title": "Song AG", "artist": "Artist AG", "language": "Nepali"}
        ],

        "dreamy": [
            {"title": "Song AH", "artist": "Artist AH", "language": "Hindi"},
            {"title": "Song AI", "artist": "Artist AI", "language": "English"},
            {"title": "Song AJ", "artist": "Artist AJ", "language": "Nepali"}
        ],

        "playful": [
            {"title": "Song AK", "artist": "Artist AK", "language": "Hindi"},
            {"title": "Song AL", "artist": "Artist AL", "language": "Nepali"},
            {"title": "Song AM", "artist": "Artist AM", "language": "English"}
        ],

        "focused": [
            {"title": "Song AN", "artist": "Artist AN", "language": "English"},
            {"title": "Song AO", "artist": "Artist AO", "language": "Hindi"},
            {"title": "Song AP", "artist": "Artist AP", "language": "Nepali"}
        ],

        "emotional": [
            {"title": "Song AQ", "artist": "Artist AQ", "language": "Hindi"},
            {"title": "Song AR", "artist": "Artist AR", "language": "English"},
            {"title": "Song AS", "artist": "Artist AS", "language": "Nepali"}
        ]
    }

    while True:
        print("\n1. Choose your moodtype to listen music")
        print("2. See available moods ")
    
        option = input("Enter your choice: ")
        if option == "1":
            mood = input("What mood are you in today? ").strip().lower()
            if mood in moodsongs:
                print(f"Here are your {mood} songs:")

                for song in moodsongs[mood]:
                    print(f"{song['title']} - {song['artist']} ({song['language']})")
            else:
                print("Mood not found. Please check the available moods.")
    
        
        elif option == "2":
            display_moods(moodsongs)

        else:
            print("Invalid choice!")

        exit_mood=False
        while True:
            again = input("Do you want to choose another mood? (yes/no): ").strip().lower()
        
            if again == "yes":
               
                break
            elif again == "no":
                exit_mood=True
                break
           
            else:
                print("Please enter yes or no.")
                   
        if exit_mood:
            break
if __name__ == "__main__":
    main()

