   
from utils.exceptions import *
from config.database import get_connection

class ValidationResult:
    def __init__(self):
        self.errors = []
        self.warnings = []

    def add_error(self, exc: ValidationException):
        self.errors.append(exc)

    def add_warning(self, exc: ValidationException):
        self.warnings.append(exc)

    def is_valid(self):
        return len(self.errors) == 0

class ValidationConfig:
    MIN_STAKE = 1.0
    MAX_STAKE = 100000.0
    MIN_BET = 1.0
    MAX_BET = 10000.0
    MIN_PROB = 0.0
    MAX_PROB = 1.0

class InputValidator:
    def __init__(self, gambler_id=None, session_id=None):
        self.gambler_id = gambler_id
        self.session_id = session_id

    def log_event(self, exc: ValidationException):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO VALIDATION_EVENTS (gambler_id, session_id, field_name, attempted_value, error_type, message)
            VALUES (%s,%s,%s,%s,%s,%s)
        """, (self.gambler_id, self.session_id, exc.field, str(exc.attempted_value), exc.error_type.value, exc.message))
        conn.commit()
        cursor.close()
        conn.close()

    def validate_initial_stake(self, stake):
        if stake is None or stake < ValidationConfig.MIN_STAKE:
            exc = StakeValidationException(ValidationErrorType.STAKE_ERROR, "initial_stake", stake, "Stake must be positive and >= 1")
            self.log_event(exc)
            raise exc
        if stake > ValidationConfig.MAX_STAKE:
            exc = StakeValidationException(ValidationErrorType.RANGE_ERROR, "initial_stake", stake, "Stake exceeds maximum allowed")
            self.log_event(exc)
            raise exc
        return True

    def validate_bet_amount(self, bet, current_stake):
        if bet > current_stake:
            exc = BetValidationException(ValidationErrorType.BET_ERROR, "bet_amount", bet, "Bet exceeds current stake")
            self.log_event(exc)
            raise exc
        if bet < ValidationConfig.MIN_BET:
            exc = BetValidationException(ValidationErrorType.RANGE_ERROR, "bet_amount", bet, "Bet below minimum")
            self.log_event(exc)
            raise exc
        return True

    def validate_limits(self, upper, lower):
        if upper <= lower:
            exc = LimitValidationException(ValidationErrorType.LIMIT_ERROR, "limits", f"{upper}/{lower}", "Upper limit must be greater than lower limit")
            self.log_event(exc)
            raise exc
        return True

    def validate_probability(self, prob):
        if prob < ValidationConfig.MIN_PROB or prob > ValidationConfig.MAX_PROB:
            exc = ProbabilityValidationException(ValidationErrorType.PROBABILITY_ERROR, "probability", prob, "Probability must be between 0 and 1")
            self.log_event(exc)
            raise exc
        return True
    
def validate_stake(value):
    if value <= 0:
        raise ValueError ("Stake must be greater than 0")

def validate_thresholds(initial,win,loss):
    if win <= initial:
        raise ValueError("Win threshold must be greater than initial stake")
    if loss >= initial:
        raise ValueError("Loss threshold must be less than initial stake")
