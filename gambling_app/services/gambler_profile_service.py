# gambling_app/services/gambler_profile_service.py

from config.database import get_connection
from utils.input_validator import validate_stake,validate_thresholds
from tracking_and_reports.gambler_statistics import GamblerStatistics

class GamblerProfileService:
    def create_gambler(self, data):
        validate_stake(data["initial_stake"])
        validate_thresholds(data["initial_stake"], data["win_threshold"], data["loss_threshold"])
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        query = """
                INSERT INTO gamblers (username,full_name,email,is_active,initial_stake,current_stake,win_threshold,loss_threshold,created_at, updated_at)
                VALUES (%s,%s,%s,TRUE,%s,%s,%s,%s,NOW(),NOW())
            """
        cursor.execute(query,(
            data["username"],
            data["full_name"],
            data["email"],
            data["initial_stake"],
            data["initial_stake"],
            data["win_threshold"],
            data["loss_threshold"]
        ))

        conn.commit()
        return {"message":"Gambler created successfully"}
    def get_gambler(self,gambler_id):
        conn = get_connection()
        cursor=conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM gamblers WHERE gambler_id=%s", (gambler_id,))
        row=cursor.fetchone()

        if not row:
            return {"error": "Gambler not found"}
        return GamblerStatistics.calculate_basic_stats(row)
    def update_gambler(self,gambler_id,field,value):
        conn=get_connection()
        cursor=conn.cursor()

        query = f"UPDATE gamblers SET {field}=%s, updated_at=NOW() WHERE gambler_id=%s"
        cursor.execute(query,(value,gambler_id))
        conn.commit()

        return {"message": "Updated successfully"}
    
    def validate_gambler(self,gambler_id):
        conn=get_connection()
        cursor=conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM gamblers WHERE gambler_id=%s", (gambler_id,))
        row=cursor.fetchone()

        if not row:
            return {"eligible": False,"reason":"Not found"}
        
        if row ["current_stake"] <= 0:
            return {"eligible": False,"reason":"No balance"}
        
        if not row ["is_active"]:
            return {"eligible": False,"reason":"Account inactive"}
        
        return {"eligible" : True}
    
    def reset_gambler(self,gambler_id):
        conn=get_connection()
        cursor=conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM gamblers WHERE gambler_id=%s", (gambler_id,))
        row=cursor.fetchone()

        if not row:
            return {"error":"Not found"}
        
        initial = float(row["initial_stake"])

        cursor.execute("""
                    UPDATE gamblers
                       SET current_stake=%s,
                       win_threshold=%s,
                       loss_threshold=%s,
                       updated_at=NOW()
                    WHERE gambler_id=%s
                       """,(
                           initial,
                           initial*2,
                           initial*0.5,
                           gambler_id
                       ))
        conn.commit()
        return {"message":"Profile reset successfully"}
