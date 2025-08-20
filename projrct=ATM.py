print("=-=-=-=-=-=-=-=-=🏧🏧=-=--=-=-=-=-==")
cname=input("Enter name:-  ")
balance=0
def admin():
    global balance
    print("\n customer name: ", cname)
    print("customer balance:  ₹",balance)


def user():
    global balance
    while True:
        print("\n =-=-=-=-=-= MAIN MENU =-=-=-=-=-=-=")
        print(" 1) check balance ✅")
        print(" 2) withdraw amount")
        print("3) deposit amount")
        print(" 4) exit main menu ❌ ")

        menu_choice=input("ENter your choice:  ")
        if menu_choice=="1":
            print("current balance  ₹",balance)

        elif menu_choice=="2":
            withdraw=float(input("enter your withdraw amount: ₹"))
            print("withdraw amount:  ₹",withdraw)
            if balance >= withdraw:

                balance -= withdraw 
                print("withdraw amount is successful ,new balance:  ₹",balance )
            else: 
                print("insufficient  balance")

        elif menu_choice=="3":
            deposit =float(input("ENter your deposit amount:  ₹"))
            balance += deposit 
            print("Amount is successful deposit, new balance:  ₹", balance)    
        
        elif menu_choice=="4":
            print("Go to choices ")
            break

        else:
            print("invalid choice ❌ ")
# user()


def main_menu():
    while True:
        print("\n ======= =>wlecome<= =======")
        print("== =>Enter the choice<==")
        print("1) User👤")
        print("2) Admin")
        print("3) Exit ❌")
        choice=input("enter the choice=>")
        if choice=="1":
            print(">>>>>>>>>>>> Welcome user 👤 <<<<<<<<<<<<<<<<")
            user()
        elif choice=="2":
            print(">>>>>>>>>>>> Welcome Admin 👤 <<<<<<<<<<<<<<<<")
            print("")
            admin()
        elif choice=="3":
            print("Exit program!")
            print("        See you next time! ")
            break

        else:
            print("invaild choice ❌")


print("==============================\n")






main_menu()


print("            THANK YOU FOR USING OUR PROGRAM!")

