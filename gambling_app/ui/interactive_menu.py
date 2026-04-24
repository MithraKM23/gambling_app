# ui/interactive_menu.py

from ui.game_status_display import GameStatusDisplay
from ui.session_summary import SessionSummary
from services.win_loss_calculator import WinLossCalculator
from services.game_session_manager import GameSessionManager
from models.session_models import SessionParameters

def interactive_menu():
    gambler_id = int(input("Enter gambler ID: "))
    session_manager = GameSessionManager()

    # Start a new session with simple parameters
    params = SessionParameters(upper_limit=1000, lower_limit=100, max_games=10, max_duration_minutes=60, default_probability=0.5)
    session_info = session_manager.start_new_session(gambler_id, params)
    session = session_manager.get_session(gambler_id)

    calculator = WinLossCalculator()

    while True:
        print("\n===== INTERACTIVE MENU =====")
        print("1. Display Current Status")
        print("2. Play Game")
        print("3. Show Session Summary")
        print("4. End Session")
        print("5. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            GameStatusDisplay.display_current_status(gambler_id, session.games[-1].stake_after if session.games else params.lower_limit, session.status.value)

        elif choice == "2":
            bet_amount = float(input("Enter bet amount: "))
            probability = float(input("Enter win probability (0-1): "))
            result, summary = calculator.play_game(gambler_id, session.session_id, bet_amount, probability)
            session.play_game({
                "bet_id": None,
                "outcome": result.outcome,
                "stake_before": summary['total_winnings'] - summary['total_losses'],
                "stake_after": summary['total_winnings'] - summary['total_losses'] + result.winnings,
                "potential_win": result.winnings
            })
            GameStatusDisplay.display_game_outcome(result.outcome, summary['total_winnings'] - summary['total_losses'], summary['total_winnings'] - summary['total_losses'] + result.winnings, result.winnings)

        elif choice == "3":
            SessionSummary.display_summary(session, calculator.stats)

        elif choice == "4":
            session_manager.end_session(gambler_id)
            print("Session ended.")
            break

        elif choice == "5":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice, try again.")
