from BankAccount import BankAccount

try:
    owner_name = input("Name saheb hesab ra vared konid: ")
    initial_balance = float(input("Mojoodi avalie ra vared konid: "))
    account = BankAccount(owner_name, initial_balance)

    print(f"Mojoodi feli: {account.balance}")

    deposit_amount = float(input("\nMablagh baraye variz ra vared konid: "))
    account.deposit(deposit_amount)
    print(f"Mojoodi bad az variz: {account.balance}")

    withdraw_amount = float(input("\nMablagh baraye bardasht ra vared konid: "))
    account.withdraw(withdraw_amount)
    print(f"Mojoodi bad az bardasht: {account.balance}")


except ValueError as e:
    print(f"Khata daryaft shod: {e}")
