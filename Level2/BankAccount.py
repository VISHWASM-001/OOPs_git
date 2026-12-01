class BankAccount:
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True
        else:
            return False

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            return True
        else:
            return False

    def display_balance(self):
        return self.balance

A1 = BankAccount()
A1.balance = 5000  # Initial balance          
print(A1.display_balance())      
A1.withdraw(1000)  # Withdraw 1000
print(A1.display_balance())