# ui/validation_menu.py

from utils.input_validator import InputValidator
from utils.exceptions import ValidationException

def validation_menu():
    gambler_id = int(input("Enter gambler ID (for logging): "))
    session_id = int(input("Enter session ID (or 0 if none): "))
    if session_id == 0:
        session_id = None

    validator = InputValidator(gambler_id=gambler_id, session_id=session_id)

    while True:
        print("\n===== VALIDATION MENU =====")
        print("1. Validate Initial Stake")
        print("2. Validate Bet Amount")
        print("3. Validate Limits (upper/lower)")
        print("4. Validate Probability")
        print("5. Back to Main Menu")

        choice = input("Enter choice: ")

        try:
            if choice == "1":
                stake = float(input("Enter initial stake: "))
                validator.validate_initial_stake(stake)
                print("Stake validation passed.")

            elif choice == "2":
                bet = float(input("Enter bet amount: "))
                current_stake = float(input("Enter current stake: "))
                validator.validate_bet_amount(bet, current_stake)
                print("Bet validation passed.")

            elif choice == "3":
                upper = float(input("Enter upper limit: "))
                lower = float(input("Enter lower limit: "))
                validator.validate_limits(upper, lower)
                print("Limit validation passed.")

            elif choice == "4":
                prob = float(input("Enter probability (0-1): "))
                validator.validate_probability(prob)
                print("Probability validation passed.")

            elif choice == "5":
                print("Returning to Main Menu...")
                break

            else:
                print("Invalid choice, try again.")

        except ValidationException as e:
            print(f"Validation failed: {e.message} (Field: {e.field}, Value: {e.attempted_value}, Type: {e.error_type.value})")
            print("Error logged to VALIDATION_EVENTS table.")
