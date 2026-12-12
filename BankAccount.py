class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self.balance = balance

    @property
    def balance(self) -> float:
        return self._balance

    @balance.setter
    def balance(self, value: float):
        if value < 0:
            raise ValueError("Mojoodi nemitavanad manfi bashad")
        self._balance = value

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Mablagh-e variz bayad bishtar az sefr bashad")
        self.balance += amount

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Mablagh-e bardasht bayad mosbat bashad")
        if amount > self._balance:
            raise ValueError("Mojoodi kafi nist")
        self.balance -= amount
