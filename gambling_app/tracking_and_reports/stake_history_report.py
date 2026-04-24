class StakeHistoryReport:
    @staticmethod
    def generate(transactions):
        total_profit_loss = sum(
            t["amount"] if t["transaction_type"] in ["BET_WIN", "DEPOSIT"] else -t["amount"]
            for t in transactions
        )
        return {
            "transactions": len(transactions),
            "net_profit_loss": total_profit_loss,
            "details": transactions
        }
