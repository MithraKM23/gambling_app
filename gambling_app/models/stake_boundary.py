class StakeBoundary:
    def __init__(self, min_stake, max_stake):
        self.min_stake = min_stake
        self.max_stake = max_stake

    def validate(self, current_stake):
        if current_stake < self.min_stake:
            return {"valid": False, "warning": "Stake below minimum limit"}
        if current_stake > self.max_stake:
            return {"valid": False, "warning": "Stake above maximum limit"}
        if current_stake <= self.min_stake * 1.2:
            return {"valid": True, "warning": "Approaching minimum limit"}
        if current_stake >= self.max_stake * 0.8:
            return {"valid": True, "warning": "Approaching maximum limit"}
        return {"valid": True, "warning": None}
