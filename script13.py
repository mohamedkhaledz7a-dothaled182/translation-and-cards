import json

try:
    with open("flashcards.json", "r", encoding="utf-8") as f:
        flashcards = json.load(f)
except FileNotFoundError:
    flashcards = {}

while True:
    print("\nOptions: 1) Add word  2) Review flashcards  3) Exit")
    choice = input("Choose a number: ")

    if choice == "1":
        word = input("Enter German word with der/die/das: ").strip()
        if word in flashcards:
            print(f"Word already exists: {word} → {flashcards[word]}")
        else:
            translation = input(f"Enter translation for {word}: ").strip()
            flashcards[word] = translation
            with open("flashcards.json", "w", encoding="utf-8") as f:
                json.dump(flashcards, f, ensure_ascii=False, indent=4)
            print(f"Saved flashcard: {word} → {translation}")

    elif choice == "2":
        if not flashcards:
            print("No flashcards saved.")
        else:
            for german, arabic in flashcards.items():
                input(f"{german} → Press Enter to see translation...")
                print(f"Translation: {arabic}\n")
    elif choice == "3":
        print("Bye 👋")
        break
    else:
        print("Invalid choice!")