from services.gambler_profile_service import GamblerProfileService

service=GamblerProfileService()

def profile_menu():
    while True:
        print("\n===== GAMBLER PROFILE MENU =====")
        print("1. Create Gambler")
        print("2. View Gambler")
        print("3. Update Gambler")
        print("4. Validate Gambler")
        print("5. Reset Gambler")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            data={
                "username":input("Username: "),
                "full_name": input("Full Name: "),
                "email": input("Email: "),
                "initial_stake": float(input("Initial stake: ")),
                "win_threshold": float(input("Win Threshold: ")),
                "loss_threshold": float(input("Loss Threshold: "))
            }
            print(service.create_gambler(data))

        elif choice=="2":
            gid=int(input("Gambler ID: "))
            print(service.get_gambler(gid))

        elif choice == "3":
            gid=int(input("Gambler ID: "))
            field=input("Filed to update (full_name/email): ")
            value = input ("New value: ")
            print(service.update_gambler(gid,field,value))
        elif choice== "4":
            gid=int(input("Gambler ID: "))
            print(service.validate_gambler(gid))
        elif choice=="5":
            gid=int(input("Gambler ID: "))
            print(service.reset_gambler(gid))
        elif choice=="6":
            break
