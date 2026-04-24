from enum import Enum
import datetime

class SessionStatus(Enum):
    INITIALIZED = "INITIALIZED"
    ACTIVE = "ACTIVE"
    PAUSED = "PAUSED"
    ENDED_WIN = "ENDED_WIN"
    ENDED_LOSS = "ENDED_LOSS"
    ENDED_MANUAL = "ENDED_MANUAL"

class SessionEndReason(Enum):
    UPPER_LIMIT = "UPPER_LIMIT"
    LOWER_LIMIT = "LOWER_LIMIT"
    MANUAL = "MANUAL"
    TIMEOUT = "TIMEOUT"

class GameRecord:
    def __init__(self, bet_id, amount, outcome, stake_before, stake_after, duration):
        self.bet_id = bet_id
        self.amount = amount
        self.outcome = outcome
        self.stake_before = stake_before
        self.stake_after = stake_after
        self.duration = duration

class SessionParameters:
    def __init__(self, upper_limit, lower_limit, max_games, max_duration_minutes, default_probability):
        self.upper_limit = upper_limit
        self.lower_limit = lower_limit
        self.max_games = max_games
        self.max_duration_minutes = max_duration_minutes
        self.default_probability = default_probability

class PauseRecord:
    def __init__(self, reason):
        self.reason = reason
        self.start_time = datetime.datetime.now()
        self.end_time = None

    def end_pause(self):
        self.end_time = datetime.datetime.now()
        return (self.end_time - self.start_time).total_seconds()
