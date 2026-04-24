# ui/session_menu.py

from services.game_session_manager import GameSessionManager
from models.session_models import SessionParameters, SessionEndReason

session_manager = GameSessionManager()

def session_menu():
    gambler_id = int(input("Enter gambler ID: "))

    while True:
        print("\n===== SESSION MENU =====")
        print("1. Start New Session")
        print("2. Continue Session (play a game)")
        print("3. Pause Session")
        print("4. Resume Session")
        print("5. End Session")
        print("6. Show Session Summary")
        print("7. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            upper = float(input("Enter upper limit: "))
            lower = float(input("Enter lower limit: "))
            max_games = int(input("Enter max games: "))
            max_duration = int(input("Enter max duration (minutes): "))
            prob = float(input("Enter default win probability (0-1): "))

            params = SessionParameters(upper, lower, max_games, max_duration, prob)
            result = session_manager.start_new_session(gambler_id, params)
            print("Result:", result)

        elif choice == "2":
            session = session_manager.get_session(gambler_id)
            if not session or session.status.name not in ["ACTIVE"]:
                print("No active session found.")
            else:
                # Here you’d integrate with BettingService to place a bet
                # For demo, we simulate a bet result dictionary
                fake_result = {
                    "bet_id": 1,
                    "outcome": "WIN",
                    "stake_before": 100,
                    "stake_after": 110,
                    "potential_win": 10
                }
                session.play_game(fake_result)
                print("Game played. Current status:", session.status.value)

        elif choice == "3":
            session = session_manager.get_session(gambler_id)
            if session:
                session.pause("USER")
                print("Session paused.")
            else:
                print("No session found.")

        elif choice == "4":
            session = session_manager.get_session(gambler_id)
            if session:
                session.resume()
                print("Session resumed.")
            else:
                print("No session found.")

        elif choice == "5":
            result = session_manager.end_session(gambler_id, SessionEndReason.MANUAL)
            print("Session ended:", result)

        elif choice == "6":
            session = session_manager.get_session(gambler_id)
            if session:
                print("Summary:", session.summary())
            else:
                print("No session found.")

        elif choice == "7":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice, try again.")
