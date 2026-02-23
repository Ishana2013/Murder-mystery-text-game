# Advanced Murder Mystery Game
# Focus: conditionals, loops, logic, dialogue, investigation

print("🕵️ DETECTIVE FILE: MANSION MURDER")
print("A wealthy guest has been murdered during a dinner party.\n")

# Game data
suspects = ["Alex", "Blake", "Casey"]
murderer = "Casey"
clues_found = []

clues = {
    "Alex": "Alex claims to be in the library, but no one saw them there.",
    "Blake": "Blake has an alibi and was seen in the kitchen all night.",
    "Casey": "Casey has scratches on their arm and avoids eye contact."
}

dialogue = {
    "Alex": "I swear I was reading alone. I hate crowds.",
    "Blake": "I was cooking! Ask anyone — I never left the kitchen.",
    "Casey": "Those scratches? Just my cat… I don’t like questions."
}

# Main investigation loop
while True:
    print("\n📋 What would you like to do?")
    print("1. Investigate a suspect")
    print("2. View collected clues")
    print("3. Accuse a suspect")
    print("4. Quit game")

    choice = input("Choose an option (1-4): ").strip()

    # Investigate suspect
    if choice == "1":
        print("\nSuspects:")
        for s in suspects:
            print("-", s)

        name = input("\nWho do you want to investigate? ").strip()

        if name in suspects:
            print(f"\n🗣️ Interrogating {name}...")
            print("Dialogue:", dialogue[name])

            if name not in clues_found:
                print("🔍 Clue found!")
                print(clues[name])
                clues_found.append(name)
            else:
                print("You already collected this clue.")
        else:
            print("⚠️ Invalid suspect.")

    # View clues
    elif choice == "2":
        print("\n🧠 Collected Clues:")
        if not clues_found:
            print("No clues collected yet.")
        else:
            for c in clues_found:
                print("-", clues[c])

    # Accuse suspect
    elif choice == "3":
        print("\n🚨 FINAL ACCUSATION")
        accuse = input("Who is the murderer? ").strip()

        if accuse == murderer:
            print("\n🎉 CASE CLOSED!")
            print("Your evidence was correct. Casey is the murderer!")
            print("Justice has been served.")
            break
        elif accuse in suspects:
            print("\n❌ WRONG ACCUSATION.")
            print("An innocent person was accused. The real killer escaped.")
            break
        else:
            print("⚠️ Invalid choice.")

    # Quit game
    elif choice == "4":
        print("\nYou left the case unsolved.")
        break

    else:
        print("⚠️ Please select a valid option.")
