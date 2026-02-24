#--------------------------------------------------------------- Implementing class and objects
class Order:
    def __init__(self, order_id, item_name):
        self.order_id = order_id
        self.item_name = item_name
        self._status = "Placed"
    
    def update_status(self, new_status):
        self._status = new_status
    

order1 = Order("123", "Pizza")
order2 = Order("456", "Burger")

#-------------------------------------------------------------------- Encapsulation and Abstraction

class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance
    
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
        else:
            print("Invalid amount")

account1 = BankAccount("XYZ", 1000)
print(account1._BankAccount__balance)
