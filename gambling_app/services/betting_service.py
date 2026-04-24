import random
from config.database import get_connection
from services.stake_management_service import StakeManagementService

class BettingService:
    def __init__(self):
        self.stake_service = StakeManagementService()

    def place_bet(self, gambler_id, bet_amount, probability, strategy="FIXED", session_id=None):
        # Step 1: Validate stake availability
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT current_stake FROM GAMBLERS WHERE gambler_id=%s", (gambler_id,))
        row = cursor.fetchone()
        if not row:
            cursor.close()
            conn.close()
            return {"error": "Gambler not found"}

        current_stake = float(row["current_stake"])
        if bet_amount > current_stake:
            cursor.close()
            conn.close()
            return {"error": "Bet exceeds current stake"}

        stake_before = current_stake

        # Step 2: Determine outcome
        roll = random.random()
        outcome = "WIN" if roll <= probability else "LOSS"

        if outcome == "WIN":
            stake_after = stake_before + bet_amount
            potential_win = bet_amount
        else:
            stake_after = stake_before - bet_amount
            potential_win = 0

        # Step 3: Update GAMBLERS stake
        cursor = conn.cursor()
        cursor.execute("UPDATE GAMBLERS SET current_stake=%s WHERE gambler_id=%s",
                       (stake_after, gambler_id))
        conn.commit()

        # Step 4: Insert into BETS
        cursor.execute("""
            INSERT INTO BETS (gambler_id, session_id, strategy, bet_amount, potential_win,
                              outcome, stake_before, stake_after, probability)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """, (gambler_id, session_id, strategy, bet_amount, potential_win,
              outcome, stake_before, stake_after, probability))
        bet_id = cursor.lastrowid

        # Step 5: Insert into GAME_RECORDS
        cursor.execute("""
            INSERT INTO GAME_RECORDS (bet_id, gambler_id, outcome, payout)
            VALUES (%s,%s,%s,%s)
        """, (bet_id, gambler_id, outcome, potential_win))
        game_id = cursor.lastrowid

        conn.commit()
        cursor.close()
        conn.close()

        # Step 6: Log into STAKE_TRANSACTIONS
        self.stake_service.record_transaction(
            gambler_id=gambler_id,
            session_id=session_id,
            transaction_type=f"BET_{outcome}",
            amount=bet_amount,
            balance_before=stake_before,
            balance_after=stake_after,
            transaction_ref=f"Bet {bet_id}",
            bet_id=bet_id,
            game_id=game_id
        )

        return {
            "bet_id": bet_id,
            "outcome": outcome,
            "stake_before": stake_before,
            "stake_after": stake_after,
            "potential_win": potential_win
        }

    def place_bet_with_strategy(self, gambler_id, strategy_obj, probability, session_id=None):
        """
        Place a bet using a strategy object (FixedAmountStrategy, MartingaleStrategy, PercentageStrategy).
        """
        # Get current stake
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT current_stake FROM GAMBLERS WHERE gambler_id=%s", (gambler_id,))
        row = cursor.fetchone()
        cursor.close()
        conn.close()

        if not row:
            return {"error": "Gambler not found"}

        current_stake = float(row["current_stake"])

        # Decide bet amount using strategy
        bet_amount = strategy_obj.get_bet_amount(current_stake)

        # Place bet
        result = self.place_bet(gambler_id, bet_amount, probability,
                                strategy_obj.__class__.__name__, session_id)

        # Update strategy state with outcome
        if hasattr(strategy_obj, "update_outcome"):
            strategy_obj.update_outcome(result["outcome"])

        return result
