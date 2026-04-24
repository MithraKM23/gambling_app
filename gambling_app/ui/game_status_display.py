# ui/game_status_display.py

class GameStatusDisplay:
    @staticmethod
    def display_current_status(gambler, stake, session_status):
        print("\n===== CURRENT STATUS =====")
        print(f"Gambler: {gambler}")
        print(f"Current Stake: {stake}")
        print(f"Session Status: {session_status}")

    @staticmethod
    def display_game_outcome(outcome, stake_before, stake_after, winnings):
        print("\n===== GAME OUTCOME =====")
        print(f"Outcome: {outcome}")
        print(f"Stake Before: {stake_before}")
        print(f"Stake After: {stake_after}")
        print(f"Winnings/Loss: {winnings}")
