class BankAccount:
    def __init__(self,account_no,owner,balance):
        self.account_no=account_no
        self.owner=owner
        self.balance=balance
    def deposit(self,amount):
        if amount >0:
            self.balance+=amount
            return True
        return False
    def withdraw(self,amount):
        if amount>self.balance:
            print("you dont have enough money")
            return False
        elif amount == self.balance:
            print("you take all of your money")
            self.balamce = 0
            return True
        else:
            self.balance = self.balance-amount
            print(f"you take this much{amount} and your total balance is {self.balance}")
            return True
    def __str__(self):
        return f" {self.account_no} - {self.owner}: {self.balance:.2f}"
    def transfer(self,target,amount):
        if self.balance>=amount:
            self.balance = self.balance-amount
            target.balance += amount
            return True
        return False



accounts = {
    "TR01" : BankAccount("TR01","TAHA",2000),
    "TR02" : BankAccount("TR02","İsmail", 3000)
}

sender_no = input("enter your id:").strip().upper()
recevier_id=input("enter your recevier id: ").strip().upper()
amount = float(input("enter your amount: "))

gonderen = accounts[sender_no]
alan = accounts[recevier_id]
if sender_no not in accounts or recevier_id not in accounts:
    print("hesap bulunumadı")


else:
    gonderen = accounts[sender_no]
    alan= accounts[recevier_id]

    if gonderen.transfer(alan,amount) == True:
        print("transfer basarili")
    else:
        print("yetersiz bakiye")


for a in accounts.values():
    print(a)