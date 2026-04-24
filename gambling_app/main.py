from ui.profile_menu import profile_menu
from ui.stake_menu import stake_menu
from ui.betting_menu import betting_menu
from ui.session_menu import session_menu
from ui.win_loss_menu import win_loss_menu
from ui.validation_menu import validation_menu
from ui.interactive_menu import interactive_menu   # 👈 UC‑07

def main_menu():
    while True:
        print("\n===== MAIN MENU =====")
        print("1. Gambler Profile Management ")
        print("2. Stake Management Operations ")
        print("3. Betting Mechanism ")
        print("4. Game Session Management ")
        print("5. Win/Loss Calculation ")
        print("6. Input Validation & Error Handling ")
        print("7. User Interaction ")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            profile_menu()
        elif choice == "2":
            stake_menu()
        elif choice == "3":
            betting_menu()
        elif choice == "4":
            session_menu()
        elif choice == "5":
            win_loss_menu()
        elif choice == "6":
            validation_menu()
        elif choice == "7":
            interactive_menu()
        elif choice == "8":
            print("Exiting system...")
            break
        else:
            print("Invalid choice, try again.")


if __name__=="__main__":
    main_menu()
