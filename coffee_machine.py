from menu import MENU
from resources import RESOURCES
from payment import Payment

class CoffeeMachine:
    def __init__(self):
        self.resources = RESOURCES
        self.payment = Payment()
        self.money = 0

    def report(self):
        print("\n----REPORT----")
        print(f"Water : {self.resources['water']} ml")
        print(f"Milk : {self.resources['milk']} ml")
        print(f"Coffee : {self.resources['coffee']} g")
        print(f"Money : Rs.{self.money}")

    def check_resources(self, drink):
        item = MENU[drink]

        if self.resources['water'] < item['water']:
            print("Not enough water.")
            return False
        
        if self.resources['milk'] < item['milk']:
            print("Not enough milk.")
            return False
        
        if self.resources['coffee'] < item['coffee']:
            print("Not enough coffee.")
            return False
        
        return True

    def make_coffee(self, drink):
        item = MENU[drink]

        self.resources['water'] -=item['water']
        self.resources['milk'] -= item['milk']
        self.resources['coffee'] -= item['coffee']
        
        self.money += item['price']

    def start(self):
        while True:
            
       
            print("\n==== Coffee Machine ====")
            print("1. Espresso")
            print("2. Latte")
            print("3. Cappuccino")
            print("4. Report")
            print("5. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                drink = "espresso"
            elif choice =="2":
                drink = "latte"
            elif choice == "3":
                drink = "cappuccino"
            elif choice == "4":
                self.report()
                continue
            elif choice == "5":
                print("Machine Off")
                break
            else:
                print("Invalid choice")
                continue

            if self.check_resources(drink):
                if self.payment.process(MENU[drink]["price"]):
                    self.make_coffee(drink)