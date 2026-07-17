class Payment:

    def process(self, price):
        amount = int(input(f"Enter Rs.{price}: "))

        if amount < price:
            print("Payment Failed")
            return False
        
        print(f"Change = Rs. {amount-price}")
        return True
    