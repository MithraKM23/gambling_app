import random
from models.session_models import SessionEndReason
from config.database import get_connection

class RandomOutcomeStrategy:
    def determine_outcome(self, probability):
        return "WIN" if random.random() <= probability else "LOSS"

class WeightedProbabilityStrategy:
    def __init__(self, house_edge=0.05):
        self.house_edge = house_edge

    def determine_outcome(self, probability):
        adjusted = probability - self.house_edge
        return "WIN" if random.random() <= max(adjusted, 0) else "LOSS"

class GameResult:
    def __init__(self, bet_amount, outcome, odds_type="FIXED", multiplier=2.0):
        self.bet_amount = bet_amount
        self.outcome = outcome
        self.odds_type = odds_type
        self.multiplier = multiplier
        self.winnings = self.calculate_winnings()

        # Persist odds configuration
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO ODDS_CONFIGURATIONS (odds_type, multiplier, created_at)
            VALUES (%s, %s, NOW())
        """, (self.odds_type, self.multiplier))
        conn.commit()
        cursor.close()
        conn.close()


    def calculate_winnings(self):
        if self.outcome == "LOSS":
            return -self.bet_amount
        if self.odds_type == "FIXED":
            return self.bet_amount * (self.multiplier - 1)
        elif self.odds_type == "DECIMAL":
            return self.bet_amount * (self.multiplier - 1)
        elif self.odds_type == "AMERICAN":
            if self.multiplier > 0:
                return (self.bet_amount * self.multiplier) / 100
            else:
                return (self.bet_amount * 100) / abs(self.multiplier)
        elif self.odds_type == "PROBABILITY_BASED":
            return self.bet_amount * (1 / self.multiplier)
        return 0

class WinLossStatistics:
    def __init__(self):
        self.total_wins = 0
        self.total_losses = 0
        self.total_winnings = 0
        self.total_losses_amount = 0
        self.current_win_streak = 0
        self.current_loss_streak = 0
        self.longest_win_streak = 0
        self.longest_loss_streak = 0

    def update(self, result: GameResult):
        if result.outcome == "WIN":
            self.total_wins += 1
            self.total_winnings += result.winnings
            self.current_win_streak += 1
            self.current_loss_streak = 0
            self.longest_win_streak = max(self.longest_win_streak, self.current_win_streak)
        else:
            self.total_losses += 1
            self.total_losses_amount += abs(result.winnings)
            self.current_loss_streak += 1
            self.current_win_streak = 0
            self.longest_loss_streak = max(self.longest_loss_streak, self.current_loss_streak)

    def summary(self):
        roi = (self.total_winnings - self.total_losses_amount)
        profit_factor = (self.total_winnings / self.total_losses_amount) if self.total_losses_amount > 0 else None
        return {
            "wins": self.total_wins,
            "losses": self.total_losses,
            "total_winnings": self.total_winnings,
            "total_losses": self.total_losses_amount,
            "roi": roi,
            "profit_factor": profit_factor,
            "longest_win_streak": self.longest_win_streak,
            "longest_loss_streak": self.longest_loss_streak
        }

class WinLossCalculator:
    def __init__(self, strategy=None):
        self.strategy = strategy or RandomOutcomeStrategy()
        self.stats = WinLossStatistics()

    def play_game(self, gambler_id, session_id, bet_amount, probability, odds_type="FIXED", multiplier=2.0):
        outcome = self.strategy.determine_outcome(probability)
        result = GameResult(bet_amount, outcome, odds_type, multiplier)
        self.stats.update(result)

        # Persist to GAME_RECORDS and RUNNING_TOTALS_SNAPSHOTS
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO GAME_RECORDS (bet_id, gambler_id, outcome, payout)
            VALUES (%s, %s, %s, %s)
        """, (None, gambler_id, outcome, result.winnings))
        game_id = cursor.lastrowid

        cursor.execute("""
            INSERT INTO RUNNING_TOTALS_SNAPSHOTS (session_id, gambler_id, balance)
            VALUES (%s, %s, %s)
        """, (session_id, gambler_id, self.stats.total_winnings - self.stats.total_losses_amount))

        cursor.execute("""
    INSERT INTO WIN_LOSS_STATISTICS (
        session_id, gambler_id, total_wins, total_losses,
        total_winnings, total_losses_amount,
        longest_win_streak, longest_loss_streak,
        roi, profit_factor, created_at
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,NOW())
""", (
    session_id,
    gambler_id,
    self.stats.total_wins,
    self.stats.total_losses,
    self.stats.total_winnings,
    self.stats.total_losses_amount,
    self.stats.longest_win_streak,
    self.stats.longest_loss_streak,
    self.stats.summary()["roi"],
    self.stats.summary()["profit_factor"]
))


        conn.commit()
        cursor.close()
        conn.close()

        return result, self.stats.summary()
