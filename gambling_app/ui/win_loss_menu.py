# ui/win_loss_menu.py

from services.win_loss_calculator import WinLossCalculator, RandomOutcomeStrategy, WeightedProbabilityStrategy

def win_loss_menu():
    gambler_id = int(input("Enter gambler ID: "))
    session_id = int(input("Enter session ID (or 0 if none): "))
    if session_id == 0:
        session_id = None

    # Default calculator with random strategy
    calculator = WinLossCalculator(strategy=RandomOutcomeStrategy())

    while True:
        print("\n===== WIN/LOSS MENU  =====")
        print("1. Play Game (Random Strategy)")
        print("2. Play Game (Weighted Probability Strategy)")
        print("3. Show Statistics Summary")
        print("4. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            bet_amount = float(input("Enter bet amount: "))
            probability = float(input("Enter win probability (0-1): "))
            odds_type = input("Enter odds type (FIXED/DECIMAL/AMERICAN/PROBABILITY_BASED): ").upper()
            multiplier = float(input("Enter multiplier/odds value: "))

            result, summary = calculator.play_game(
                gambler_id, session_id, bet_amount, probability, odds_type, multiplier
            )
            print(f"Outcome: {result.outcome}, Winnings: {result.winnings}")
            print("Updated Stats:", summary)

        elif choice == "2":
            bet_amount = float(input("Enter bet amount: "))
            probability = float(input("Enter win probability (0-1): "))
            odds_type = input("Enter odds type (FIXED/DECIMAL/AMERICAN/PROBABILITY_BASED): ").upper()
            multiplier = float(input("Enter multiplier/odds value: "))

            # Switch to weighted strategy
            calculator.strategy = WeightedProbabilityStrategy(house_edge=0.05)
            result, summary = calculator.play_game(
                gambler_id, session_id, bet_amount, probability, odds_type, multiplier
            )
            print(f"Outcome: {result.outcome}, Winnings: {result.winnings}")
            print("Updated Stats:", summary)

        elif choice == "3":
            print("Current Statistics:", calculator.stats.summary())

        elif choice == "4":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice, try again.")
