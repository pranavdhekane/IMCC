class BankAccount:
    bank_name = "IMCC Bank"

    def __init__(self, holder_name, balance):
        self.holder_name = holder_name
        self.__balance = balance

    def show_info(self):
        print(f"Holder name : {self.holder_name}")
        print(f"Balance : {self.__balance}")

acc = BankAccount("praanav", 21342134)
acc.show_info()
print(acc.bank_name)
print(BankAccount.bank_name)
print(acc.__balance)
print(acc.balance)