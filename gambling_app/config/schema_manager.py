# gambling_app/config/schema_manager.py

from config.database import get_connection
from rich.console import Console

console = Console()

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # 1. GAMBLERS
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS GAMBLERS (
            gambler_id BIGINT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(255) UNIQUE NOT NULL,
            full_name VARCHAR(255),
            email VARCHAR(255) UNIQUE,
            is_active BOOLEAN DEFAULT TRUE,
            initial_stake DECIMAL(10,2) NOT NULL,
            current_stake DECIMAL(10,2) NOT NULL,
            win_threshold DECIMAL(10,2),
            loss_threshold DECIMAL(10,2),
            min_required_stake DECIMAL(10,2),
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
        )
    """)

    # 2. BETTING_PREFERENCES (one-to-one with gambler)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS BETTING_PREFERENCES (
            preference_id BIGINT AUTO_INCREMENT PRIMARY KEY,
            gambler_id BIGINT UNIQUE,
            min_bet DECIMAL(10,2) NOT NULL,
            max_bet DECIMAL(10,2) NOT NULL,
            preferred_game_type VARCHAR(255),
            auto_play_enabled BOOLEAN DEFAULT FALSE,
            auto_play_max_games INT,
            session_loss_limit DECIMAL(10,2),
            session_win_target DECIMAL(10,2),
            updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            FOREIGN KEY (gambler_id) REFERENCES GAMBLERS(gambler_id)
        )
    """)

    # 3. STAKE_TRANSACTIONS (audit trail)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS STAKE_TRANSACTIONS (
            transaction_id BIGINT AUTO_INCREMENT PRIMARY KEY,
            session_id BIGINT,
            gambler_id BIGINT,
            bet_id BIGINT,
            game_id BIGINT,
            transaction_type VARCHAR(50),
            amount DECIMAL(10,2),
            balance_before DECIMAL(10,2),
            balance_after DECIMAL(10,2),
            transaction_ref VARCHAR(255),
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (gambler_id) REFERENCES GAMBLERS(gambler_id)
        )
    """)

    # 4. SESSIONS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS SESSIONS (
    session_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    gambler_id BIGINT,
    start_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    end_time DATETIME,
    FOREIGN KEY (gambler_id) REFERENCES GAMBLERS(gambler_id)
)
     """)
    
    # 5. RUNNING_TOTALS_SNAPSHOTS
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS RUNNING_TOTALS_SNAPSHOTS (
    snapshot_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    session_id BIGINT,
    gambler_id BIGINT,
    balance DECIMAL(10,2),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (gambler_id) REFERENCES GAMBLERS(gambler_id),
    FOREIGN KEY (session_id) REFERENCES SESSIONS(session_id)
)
    """)

    # 6. BETS
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS BETS (
    bet_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    gambler_id BIGINT,
    session_id BIGINT,
    strategy VARCHAR(50),
    bet_amount DECIMAL(10,2),
    potential_win DECIMAL(10,2),
    outcome VARCHAR(10), -- WIN / LOSS
    stake_before DECIMAL(10,2),
    stake_after DECIMAL(10,2),
    probability DECIMAL(5,2),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (gambler_id) REFERENCES GAMBLERS(gambler_id),
    FOREIGN KEY (session_id) REFERENCES SESSIONS(session_id)
)
    """)

    # 8. GAME_RECORDS
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS GAME_RECORDS (
    game_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    bet_id BIGINT,
    gambler_id BIGINT,
    outcome VARCHAR(10),
    payout DECIMAL(10,2),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (bet_id) REFERENCES BETS(bet_id),
    FOREIGN KEY (gambler_id) REFERENCES GAMBLERS(gambler_id)
)
    """)

    # 9. SESSION_PARAMETERS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS SESSION_PARAMETERS (
        param_id BIGINT AUTO_INCREMENT PRIMARY KEY,
        session_id BIGINT,
        upper_limit DECIMAL(10,2),
        lower_limit DECIMAL(10,2),
        max_games INT,
        max_duration INT, -- minutes
        default_probability DECIMAL(5,2),
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (session_id) REFERENCES SESSIONS(session_id)
    )
""")
    
    # 9. ODDS_CONFIGURATIONS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ODDS_CONFIGURATIONS (
        odds_id BIGINT AUTO_INCREMENT PRIMARY KEY,
        odds_type VARCHAR(50),   -- FIXED, PROBABILITY_BASED, AMERICAN, DECIMAL
        multiplier DECIMAL(10,2), -- for FIXED/DECIMAL
        american_odds INT,        -- for AMERICAN format
        probability DECIMAL(5,2), -- for probability-based
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
""")

# 10. WIN_LOSS_STATISTICS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS WIN_LOSS_STATISTICS (
        stat_id BIGINT AUTO_INCREMENT PRIMARY KEY,
        session_id BIGINT,
        gambler_id BIGINT,
        total_wins INT DEFAULT 0,
        total_losses INT DEFAULT 0,
        total_winnings DECIMAL(10,2) DEFAULT 0,
        total_losses_amount DECIMAL(10,2) DEFAULT 0,
        longest_win_streak INT DEFAULT 0,
        longest_loss_streak INT DEFAULT 0,
        current_win_streak INT DEFAULT 0,
        current_loss_streak INT DEFAULT 0,
        roi DECIMAL(10,2),
        profit_factor DECIMAL(10,2),
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (session_id) REFERENCES SESSIONS(session_id),
        FOREIGN KEY (gambler_id) REFERENCES GAMBLERS(gambler_id)
    )
""")
    # 11. VALIDATION_EVENTS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS VALIDATION_EVENTS (
        event_id BIGINT AUTO_INCREMENT PRIMARY KEY,
        gambler_id BIGINT,
        session_id BIGINT,
        field_name VARCHAR(100),
        attempted_value VARCHAR(255),
        error_type VARCHAR(50),
        message TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (gambler_id) REFERENCES GAMBLERS(gambler_id),
        FOREIGN KEY (session_id) REFERENCES SESSIONS(session_id)
    )
""")


    conn.commit()
    cursor.close()
    conn.close()
    console.print("Schema creation complete!")
