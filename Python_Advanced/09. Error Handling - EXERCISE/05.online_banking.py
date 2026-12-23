class MoneyNotEnoughError(Exception):
    pass

class PINCodeError(Exception):
    pass

class UnderageTransactionError(Exception):
    pass

class MoneyIsNegativeError(Exception):
    pass

bank_account = input().split(", ")
pin = bank_account[0]
balance = float(bank_account[1])
age = int(bank_account[2])

command = input()
while command != "End":
    command = command.split("#")
    if command[0] == "Send Money":
        if float(command[1]) > balance:
            raise MoneyNotEnoughError("Insufficient funds for the requested transaction")
        if command[2] != pin:
            raise PINCodeError("Invalid PIN code")
        if age < 18:
            raise UnderageTransactionError("You must be 18 years or older to perform online transactions")

        balance -= float(command[1])

        print(f"Successfully sent {float(command[1]):.2f} money to a friend")
        print(f"There is {balance:.2f} money left in the bank account")

    elif command[0] == "Receive Money":
        if float(command[1]) < 0:
            raise MoneyIsNegativeError("The amount of money cannot be a negative number")

        balance += float(command[1]) / 2

        print(f"{(float(command[1]) / 2):.2f} money went straight into the bank account")

    command = input()