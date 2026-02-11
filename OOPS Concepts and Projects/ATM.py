# ATM Mini PRojects:

class ATM:
    
    def __init__(self):
                
            self.pin=""
            self.balance=0
            self.menu()
                
    def menu(self):
             
        user_input=input("""
  HELLO ,How Would Like To proceed
                            1.Enter to Create pin
                            2.Enter to Deposite
                            3.Enter to Withdraw
                            4.Enter to Check Balance
                            5.Enter to Exit
                           
        Enter Your Choice : """)
                
        if  user_input =="1":
            print("Create pin")
        elif user_input=="2":
            print("Deposite")
        elif user_input=="3":
            print("Withdraw")
        elif user_input=="4":
            print("Check the Balance")
        elif user_input=="5":
            print("Exit")
        else:
            print("Invalid Choice")
        
atm=ATM()

        
    