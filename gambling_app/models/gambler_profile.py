# gambling_app/models/gambler_profile.py
from datetime import datetime

class GamblerProfile:
    def __init__(self,
                 gambler_id,
                 username,
                 full_name,
                 email,
                 is_active,
                 initial_stake,
                 current_stake,
                 win_threshold,
                 loss_threshold,
                 created_at,
                 updated_at):
        self.gambler_id = gambler_id
        self.username = username
        self.full_name = full_name
        self.email = email
        self.is_active = is_active
        self.initial_stake = initial_stake
        self.current_stake = current_stake
        self.win_threshold = win_threshold
        self.loss_threshold = loss_threshold
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()

    def to_dict(self):
        return{
            "gambler_id":self.gambler_id,
            "username":self.username,
            "full_name":self.full_name,
            "email":self.email,
            "is_active":self.is_active,
            "initial_stake":self.initial_stake,
            "current_stake":self.current_stake,
            "win_threshold":self.win_threshold,
            "loss_threshold":self.loss_threshold,
            "created_at":self.created_at,
            "updated_at":self.updated_at

        }
