# services/game_session_manager.py

import datetime
from config.database import get_connection
from models.session_models import SessionStatus, SessionEndReason, GameRecord, PauseRecord

class GamingSession:
    def __init__(self, session_id, gambler_id, parameters):
        self.session_id = session_id
        self.gambler_id = gambler_id
        self.parameters = parameters
        self.status = SessionStatus.INITIALIZED
        self.start_time = datetime.datetime.now()
        self.end_time = None
        self.games = []
        self.pauses = []
        self.active_duration = 0
        self.pause_duration = 0

    def start(self):
        self.status = SessionStatus.ACTIVE

    def play_game(self, bet_result):
        if self.status != SessionStatus.ACTIVE:
            return {"error": "Session not active"}

        duration = 1  # placeholder for game duration
        record = GameRecord(
            bet_id=bet_result["bet_id"],
            amount=bet_result["stake_after"] - bet_result["stake_before"],
            outcome=bet_result["outcome"],
            stake_before=bet_result["stake_before"],
            stake_after=bet_result["stake_after"],
            duration=duration
        )
        self.games.append(record)
        self.active_duration += duration

        # Boundary checks
        if bet_result["stake_after"] >= self.parameters.upper_limit:
            self.end(SessionEndReason.UPPER_LIMIT)
        elif bet_result["stake_after"] <= self.parameters.lower_limit:
            self.end(SessionEndReason.LOWER_LIMIT)

    def pause(self, reason="USER"):
        if self.status == SessionStatus.ACTIVE:
            self.status = SessionStatus.PAUSED
            pause = PauseRecord(reason)
            self.pauses.append(pause)

            # Persist pause start
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO PAUSE_RECORDS (session_id, pause_start, reason)
                VALUES (%s, NOW(), %s)
            """, (self.session_id, reason))
            conn.commit()
            cursor.close()
            conn.close()

    def resume(self):
        if self.status == SessionStatus.PAUSED:
            pause = self.pauses[-1]
            self.pause_duration += pause.end_pause()
            self.status = SessionStatus.ACTIVE

            # Persist pause end
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE PAUSE_RECORDS
                SET pause_end = NOW()
                WHERE session_id=%s AND pause_end IS NULL
            """, (self.session_id,))
            conn.commit()
            cursor.close()
            conn.close()

    def end(self, reason=SessionEndReason.MANUAL):
        if reason == SessionEndReason.UPPER_LIMIT:
            self.status = SessionStatus.ENDED_WIN
        elif reason == SessionEndReason.LOWER_LIMIT:
            self.status = SessionStatus.ENDED_LOSS
        else:
            self.status = SessionStatus.ENDED_MANUAL

        self.end_time = datetime.datetime.now()

        # Persist end
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE SESSIONS
            SET end_time=%s
            WHERE session_id=%s
        """, (self.end_time, self.session_id))
        conn.commit()
        cursor.close()
        conn.close()

    def summary(self):
        return {
            "session_id": self.session_id,
            "status": self.status.value,
            "games_played": len(self.games),
            "active_duration": self.active_duration,
            "pause_duration": self.pause_duration,
            "end_reason": self.status.value if self.end_time else None
        }


class GameSessionManager:
    def __init__(self):
        self.sessions = {}

    def start_new_session(self, gambler_id, parameters):
        # Prevent duplicate active sessions
        if gambler_id in self.sessions and self.sessions[gambler_id].status == SessionStatus.ACTIVE:
            return {"error": "Session already active"}

        # Persist new session
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO SESSIONS (gambler_id, start_time)
            VALUES (%s, NOW())
        """, (gambler_id,))
        session_id = cursor.lastrowid

        cursor.execute("""
            INSERT INTO SESSION_PARAMETERS (session_id, upper_limit, lower_limit, max_games, max_duration, default_probability)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (session_id, parameters.upper_limit, parameters.lower_limit,
              parameters.max_games, parameters.max_duration_minutes, parameters.default_probability))

        conn.commit()
        cursor.close()
        conn.close()

        # Create in-memory session object
        session = GamingSession(session_id, gambler_id, parameters)
        session.start()
        self.sessions[gambler_id] = session

        return {"message": "Session started", "status": session.status.value, "session_id": session_id}

    def get_session(self, gambler_id):
        return self.sessions.get(gambler_id)

    def end_session(self, gambler_id, reason=SessionEndReason.MANUAL):
        session = self.sessions.get(gambler_id)
        if session:
            session.end(reason)
            return session.summary()
        return {"error": "No session found"}
