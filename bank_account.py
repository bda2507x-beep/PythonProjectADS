class BankAccount:
    def __init__(self, account_number, username, balance):
        self.account_number = account_number
        self.username = username
        self.balance = balance

    def __str__(self):
        return f"{self.username} -- Balance: {self.balance}"