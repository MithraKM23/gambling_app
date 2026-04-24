from services.stake_management_service import StakeManagementService

service = StakeManagementService()

def stake_menu():
    while True:
        print("\n===== STAKE MANAGEMENT MENU =====")
        print("1. Initialize Stake")
        print("2. Process Bet")
        print("3. Show Report")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            gid = int(input("Gambler ID: "))
            initial = float(input("Initial Stake: "))
            min_stake = float(input("Minimum Stake: "))
            max_stake = float(input("Maximum Stake: "))
            print(service.initialize_stake(gid, initial, min_stake, max_stake))

        elif choice == "2":
            gid = int(input("Gambler ID: "))
            outcome = input("Outcome (WIN/LOSS): ").upper()
            amount = float(input("Bet Amount: "))
            print(service.process_bet(gid, outcome, amount))

        elif choice == "3":
            gid = int(input("Gambler ID: "))
            print(service.report(gid))

        elif choice == "4":
            break
