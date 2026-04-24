class MartingaleStrategy:
    def __init__(self, base_amount):
        self.base_amount = base_amount
        self.last_bet = base_amount
        self.last_outcome = None

    def get_bet_amount(self, current_stake):
        if self.last_outcome == "LOSS":
            self.last_bet *= 2
        else:
            self.last_bet = self.base_amount
        return min(self.last_bet, current_stake)

    def update_outcome(self, outcome):
        self.last_outcome = outcome
