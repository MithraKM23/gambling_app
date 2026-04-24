class FixedAmountStrategy:
    def __init__(self, amount):
        self.amount = amount

    def get_bet_amount(self, current_stake):
        return self.amount
