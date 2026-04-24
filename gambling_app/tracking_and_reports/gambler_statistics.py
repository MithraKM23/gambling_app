class GamblerStatistics:
    @staticmethod
    def calculate_basic_stats(gambler_row):
        return{
            "gambler_id":gambler_row["gambler_id"],
            "username":gambler_row["username"],
            "current_stake":float(gambler_row["current_stake"]),
            "win_threshold":float(gambler_row["loss_threshold"]),
            "status":"WIN" if gambler_row["current_stake"] >= gambler_row["win_threshold"]
            else "LOSS" if gambler_row["current_stake"] <= gambler_row["loss_threshold"]
            else "ACTIVE"
        }