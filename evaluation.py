
FILENAME = "data.txt"

def show_menu():
    """Display the main menu"""
    print("\nPlease select the process you wish to perform")
    print("1: Enter evaluation points and comments")
    print("2: Check the results so far.")
    print("3: Terminate")

def input_rating_and_comment():
    """Handle input of point (1-5) and comment"""
    while True:
        print("Please enter a rating on a scale of 1 to 5")
        point = input("> ").strip()

        if point.isdecimal() and 1 <= int(point) <= 5:
            point = int(point)
            print("Enter your comments")
            comment = input("> ")
            
            post = f"point: {point} comment: {comment}"
            with open(FILENAME, "a", encoding="utf-8") as f:
                f.write(post + "\n")
            print("→ Saved successfully!\n")
            break
        else:
            print("Please enter a value between 1 and 5")

def show_results():
    """Display all saved evaluations"""
    print("\n=== Results to date ===")
    try:
        with open(FILENAME, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if content:
                print(content)
            else:
                print("No evaluations yet.")
    except FileNotFoundError:
        print("No data available yet.")
    print("=" * 30)

def main():
    """Main loop - split process as required"""
    while True:
        show_menu()
        choice = input("> ").strip()

        if choice == "1":
            input_rating_and_comment()

        elif choice == "2":
            show_results()

        elif choice == "3":
            print("Termination.")
            break

        else:
            print("Please enter 1 to 3")

# Starting the program
if __name__ == "__main__":
    main()