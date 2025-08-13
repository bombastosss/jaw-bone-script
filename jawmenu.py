import webbrowser

def main_menu():
    print("""
    ===============================
             █████   █████
             ██   ██ ██   ██
             █████   █████
             ██   ██ ██   ██
             ██   ██ ██   ██
    ===============================
               JAW MENU
    ===============================
    1. Open YouTube
    2. Open JAWBONEFXRY Channel
    3. Quit
    """)

while True:
    main_menu()
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        print("Opening YouTube...")
        webbrowser.open("https://www.youtube.com")
    elif choice == "2":
        print("Opening JAWBONEFXRY channel...")
        webbrowser.open("https://www.youtube.com/@JAWBONEFXRY")
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Try again.")
