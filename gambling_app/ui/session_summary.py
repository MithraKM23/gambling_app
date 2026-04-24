# ui/session_summary.py

class SessionSummary:
    @staticmethod
    def display_summary(session, stats):
        print("\n===== SESSION SUMMARY =====")
        print(f"Session ID: {session.session_id}")
        print(f"Status: {session.status.value}")
        print(f"Games Played: {len(session.games)}")
        print(f"Active Duration: {session.active_duration}")
        print(f"Pause Duration: {session.pause_duration}")
        print(f"Longest Win Streak: {stats.longest_win_streak}")
        print(f"Longest Loss Streak: {stats.longest_loss_streak}")
        print(f"Total Winnings: {stats.total_winnings}")
        print(f"Total Losses: {stats.total_losses_amount}")
        print(f"ROI: {stats.summary()['roi']}")
        print(f"Profit Factor: {stats.summary()['profit_factor']}")
