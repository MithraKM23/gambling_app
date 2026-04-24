# ui/betting_menu.py

from services.betting_service import BettingService
from strategies.fixed import FixedAmountStrategy
from strategies.martingale import MartingaleStrategy
from strategies.percentage import PercentageStrategy

def betting_menu():
    betting_service = BettingService()

    gambler_id = int(input("Enter gambler ID: "))
    session_id = int(input("Enter session ID (or 0 if none): "))
    if session_id == 0:
        session_id = None   # 👈 this is the key change


    while True:
        print("\n===== BETTING MENU =====")
        print("1. Place Single Bet")
        print("2. Place Bet with Fixed Strategy")
        print("3. Place Bet with Martingale Strategy")
        print("4. Place Bet with Percentage Strategy")
        print("5. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            amount = float(input("Enter bet amount: "))
            prob = float(input("Enter win probability (0-1): "))
            result = betting_service.place_bet(gambler_id, amount, prob, "MANUAL", session_id)
            print("Result:", result)

        elif choice == "2":
            amount = float(input("Enter fixed bet amount: "))
            prob = float(input("Enter win probability (0-1): "))
            strategy = FixedAmountStrategy(amount)
            result = betting_service.place_bet_with_strategy(gambler_id, strategy, prob, session_id)
            print("Result:", result)

        elif choice == "3":
            base = float(input("Enter base bet amount: "))
            prob = float(input("Enter win probability (0-1): "))
            strategy = MartingaleStrategy(base)
            result = betting_service.place_bet_with_strategy(gambler_id, strategy, prob, session_id)
            print("Result:", result)

        elif choice == "4":
            perc = float(input("Enter percentage (e.g. 0.05 for 5%): "))
            prob = float(input("Enter win probability (0-1): "))
            strategy = PercentageStrategy(perc)
            result = betting_service.place_bet_with_strategy(gambler_id, strategy, prob, session_id)
            print("Result:", result)

        elif choice == "5":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice, try again.")
