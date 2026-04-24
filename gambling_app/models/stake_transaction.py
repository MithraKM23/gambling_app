from datetime import datetime
from enum import Enum

class TransactionType(Enum):
    INITIAL_STAKE = "INITIAL_STAKE"
    BET_PLACED = "BET_PLACED"
    BET_WIN = "BET_WIN"
    BET_LOSS = "BET_LOSS"
    DEPOSIT = "DEPOSIT"
    WITHDRAWAL = "WITHDRAWAL"
    ADJUSTMENT = "ADJUSTMENT"
    RESET = "RESET"

class StakeTransaction:
    def __init__(self, gambler_id, transaction_type, amount,
                 balance_before, balance_after, bet_id=None, session_id=None):
        self.gambler_id = gambler_id
        self.transaction_type = transaction_type
        self.amount = amount
        self.balance_before = balance_before
        self.balance_after = balance_after
        self.bet_id = bet_id
        self.session_id = session_id
        self.created_at = datetime.now()

    def to_dict(self):
        return {
            "gambler_id": self.gambler_id,
            "transaction_type": self.transaction_type.value,
            "amount": self.amount,
            "balance_before": self.balance_before,
            "balance_after": self.balance_after,
            "bet_id": self.bet_id,
            "session_id": self.session_id,
            "created_at": self.created_at
        }
