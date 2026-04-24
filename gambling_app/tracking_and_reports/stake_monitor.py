class StakeMonitor:
    def __init__(self):
        self.history = []
        self.peak = None
        self.lowest = None

    def record(self, balance):
        self.history.append(balance)
        self.peak = max(self.history) if self.peak is None else max(self.peak, balance)
        self.lowest = min(self.history) if self.lowest is None else min(self.lowest, balance)

    def volatility(self):
        if not self.history:
            return 0
        return self.peak - self.lowest
