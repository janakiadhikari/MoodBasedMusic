
import random
def main():
    print("Welcome to your personal music companion!")
    print("Let's find some music for your mood today....")

    moodsongs={
        "happy": ["song1","song2","song3"],
        "sad": ["song4","song5","song6"],
        "angry": ["song7","song8","song9"],
        "relaxed": ["song10","song11","song12"]
    }

   

    while True:
        choice = input("what mood are you in today? ").lower()
        if choice in moodsongs:
            print(f"Your {choice} mood song is: {random.choice(moodsongs[choice])}")
        else:
            print("Sorry, I don't have songs for that mood. \nPlease try again with happy, sad, angry, or relaxed.")
            

        next_choice = input("Would you like another song recommendation? (yes/no)").lower()
        if next_choice == "no":
            print("Thank you for using your personal musice companion! ")
            break
        elif next_choice== "yes":
            continue
                
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")
if __name__ == "__main__":
    main()

