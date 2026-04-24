from config.database import get_connection
from models.stake_transaction import StakeTransaction, TransactionType
from tracking_and_reports.stake_monitor import StakeMonitor

class StakeManagementService:
    def __init__(self):
        self.monitor = StakeMonitor()

    def record_transaction(self, gambler_id, session_id, transaction_type,
                       amount, balance_before, balance_after, transaction_ref=None, bet_id=None, game_id=None):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO STAKE_TRANSACTIONS
            (session_id, gambler_id, bet_id, game_id,transaction_type, amount, balance_before, balance_after, transaction_ref, created_at)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,NOW())
            """, (session_id, gambler_id, bet_id, game_id,
            transaction_type, amount, balance_before, balance_after, transaction_ref))
        conn.commit()
        cursor.close()
        conn.close()

    def initialize_stake(self, gambler_id, initial_stake, min_stake, max_stake):
        # Step 1: Validate boundaries
        if initial_stake < min_stake:
            return {"error": f"Initial stake {initial_stake} is below minimum {min_stake}"}
        if initial_stake > max_stake:
            return {"error": f"Initial stake {initial_stake} is above maximum {max_stake}"}
        # Step 2: Update GAMBLERS.current_stake
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE GAMBLERS SET current_stake=%s WHERE gambler_id=%s",
                   (initial_stake, gambler_id))
        conn.commit()
        cursor.close()
        conn.close()

        # Step 3: Prepare balances
        balance_before = 0
        balance_after = initial_stake

        # Step 4: Log into STAKE_TRANSACTIONS
        self.record_transaction(
            gambler_id=gambler_id,
            session_id=None,  # you can add session tracking later
            transaction_type="INITIAL_STAKE",
            amount=initial_stake,
            balance_before=balance_before,
            balance_after=balance_after,
            transaction_ref ="Start session")

    # Step 5: Return output
        return {"message": "Stake initialized", "balance": balance_after}
    
    def process_bet(self, gambler_id, outcome, amount):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT current_stake FROM GAMBLERS WHERE gambler_id=%s", (gambler_id,))
        row = cursor.fetchone()
        if not row:
            return {"error": "Gambler not found"}

        balance_before = float(row["current_stake"])
        if outcome == "WIN":
            balance_after = balance_before + amount
            tx_type = "BET_WIN"
        else:
            balance_after = balance_before - amount
            tx_type = "BET_LOSS"

        cursor = conn.cursor()
        cursor.execute("UPDATE GAMBLERS SET current_stake=%s WHERE gambler_id=%s",
                   (balance_after, gambler_id))
        conn.commit()
        cursor.close()
        conn.close()

    # 👇 Add this call to log into STAKE_TRANSACTIONS
        self.record_transaction(
            gambler_id=gambler_id,
            session_id=None,
        transaction_type=tx_type,
        amount=amount,
        balance_before=balance_before,
        balance_after=balance_after,
        transaction_ref="Bet outcome"
    )

        tx = StakeTransaction(gambler_id, tx_type, amount, balance_before, balance_after)
        self.monitor.record(balance_after)
        return tx.to_dict()


    def report(self, gambler_id):
        return {
            "peak": self.monitor.peak,
            "lowest": self.monitor.lowest,
            "volatility": self.monitor.volatility()
        }
