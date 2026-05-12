import json

try:
    with open("notes.json", "r") as file:
        notes = json.load(file)
except:
    notes = []

print("added notes: ", notes)

while True:
    print("1: add note")
    print("2: view notes")
    print("3: remove note")
    print("4: update notes")
    print("5: clear all")
    print("6: exit")

    choice = input("enter your choice : ").strip()

    if choice == '1':
        add = input("enter your note to be added: ").strip()
        notes.append(add)
        print("done!")

        with open("notes.json", 'w') as file:
            json.dump(notes, file, indent=4)

    elif choice == '2':
        if len(notes) == 0:
            print("no notes yet...")
        else:
            for i, n in enumerate(notes, start=1):
                print(i, "-", n)

    elif choice == '3':
        remove = input("enter your note to be removed: ").strip()
        if remove in notes:
            notes.remove(remove)
            print("removed...")

            with open("notes.json", 'w') as file:
                json.dump(notes, file, indent=4)
        else:
            print("note not found")

    elif choice == '4':
        if len(notes) == 0:
            print("no notes to update...")

        else:
            for i, n in enumerate(notes, start=1):
                print(i, "-", n)

            update = int(input("enter a note number to be updated: "))

            if 1 <= update <= len(notes):
                new = input("enter a note to be updated: ").strip()

                notes[update - 1] = new

                with open("notes.json", "w") as file:
                    json.dump(notes, file, indent=4)

                    print("note saved...")

            else:
                print("invalid number")
                continue

    elif choice == '5':
        conf = input("are you sure that you clear all notes?(y/n): ")

        if conf == 'y':
            notes.clear()

            with open("notes.json", "w") as file:
                json.dump(notes, file, indent=4)

            print("cleared all notes")
        else:
            continue

    elif choice == '6':
        sure = input("are you sure? (y/n): ")

        if sure == 'y':

            with open ("notes.json", "w") as file:
                json.dump(notes, file, indent=4)

            print("saved changes, quitting....")
            break

        else:
            continue

    else:
        print("invalid choice")
