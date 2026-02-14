class account:
    def __init__(self,owner,dep):
        self.owner = owner
        self.balance = dep
    def deposit(self, money):
        self.balance += money
    def withdraw(self, money):
        if money > self.balance:
            print("You dont have enough money")
        else:
            self.balance -= money
    def __str__(self):
        return(f"Owner : {self.owner} \nBalance : {self.balance}")

acc = account("kana", 20000)
print(acc)
acc.deposit(300)
print(acc)

acc.withdraw(500)
print(acc)