import json
import uuid
from pathlib import Path
from datetime import datetime

file_path = Path(__file__).with_name("ledgerflow.json")

def load_data():
    global namebal, transferledger, depositledger, withdrawledger
    if file_path.exists():
        with file_path.open("r") as file:
            data = json.load(file)

        namebal = data["accounts"]
        transferledger = data["transfers"]
        depositledger = data["deposits"]
        withdrawledger = data["withdrawals"]

    else:
        namebal = {}
        transferledger = []
        depositledger = []
        withdrawledger = []

def save_data():
    data = {
        "accounts": namebal,
        "transfers": transferledger,
        "deposits": depositledger,
        "withdrawals": withdrawledger
    }

    temp = file_path.with_suffix(".tmp")

    with temp.open("w") as file:
        json.dump(data, file, indent=4)

    temp.replace(file_path)

def accountcreation():
     
    name = input("Name: ")
    amount = int(input("Amount: ")) 
     
    if (len(name)< 5 ):
        print("Account Username too short ")
    elif (name in namebal):
        print ("Account already exists ")
    elif (amount < 0):
        print ("Starting amount Must be greater than 0 ")
    else:
        namebal[name] = amount
        save_data()
        print(f"Account created for {name} with a starting amount of {amount}")

def transfersystem(msender, mreceiver, mamount):
    if(msender not in namebal or mreceiver not in namebal):
        return (f"Sender Account: {msender} or Receiver Account: {mreceiver} could not be found ")
    elif (msender == mreceiver):
            return ("You cannot send money to yourself") 
    elif (mamount > namebal [msender]):
        return ("Balance too low")
    elif (mamount <= 0 ):
        return ("Case fails, amount needs to be greater than 0")
    else: 
        print("transfer successful")
        namebal [msender] -= mamount
        namebal [mreceiver] += mamount
        transferledger.append({
    "sender": msender,
    "receiver": mreceiver,
    "amount": mamount,
     "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
     "transaction_id": str(uuid.uuid4())
    
}) 
        save_data()
def withdrawmoney(accountwith, amount):
    if ( accountwith not in  namebal):
          return ("Account not found, please try again")
    elif (amount > namebal [accountwith]):
         return ("Withdraw amount exceeds total in bank account, please try with a lesser amount")
    elif (amount <= 0):
          return ("You cannot withdraw this amount, please select a positive number")
    else:
         namebal[accountwith] -= amount
         withdrawledger.append({
            "withdrawacc" : accountwith,
            "amount" : amount,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "transaction_id": str(uuid.uuid4()),
            })
         save_data()

def checkbalance():
     accountname = input("Enter the Name of the account: ")
     if(accountname in namebal):
        print(f"{accountname} has a balance of ${namebal[accountname]}")
     else:
       print("Account does not exist")         

def depositmoney(accountdep, amount):
    if (accountdep not in namebal):
                 return ("Account not found")
    elif (amount <= 0):
                 return ("You cannot deposit an amount less than 0, if you like to receive money then press 5 ")
            
    else:
        namebal[accountdep] += amount
        depositledger.append({
        "depositacc": accountdep,
        "amount": amount,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "transaction_id": str(uuid.uuid4()),
        }) 
        save_data()
        print(f"Successfully deposited ${amount} into {accountdep}")
        print(f"New balance: ${namebal[accountdep]}")


if __name__ == "__main__":
    while True:
        load_data()
        print("1: Account Creation")
        print("2: Transfer Money")
        print("3: Check Balance")
        print("4: View Transaction History")
        print("5: Deposit / Withdraw ")
        print("6: Exit")


        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
                print("Please enter a valid number.")
                continue
        if choice == 1:
            accountcreation()
        elif choice == 2:
            if len(namebal) < 2:
                print("You need 2 or more accounts to conduct a transaction")
            else:
                 msender = input("Sender Account Name: ")
                 mreceiver = input("Receiver Account Name: ")
                 mamount = int(input("Amount to be transferred: "))
                 error = transfersystem(msender, mreceiver, mamount)
                 if error:
                     print(error)
        elif choice == 3:
            checkbalance()
        elif choice == 4:
            for transfer in transferledger:
                print(f"{transfer['sender']} has been sent in {transfer['receiver']} ${transfer['amount']} at {transfer['timestamp']} Transaction id: {transfer.get('transaction_id', 'No ID')}")
        elif choice == 5:
            print("5.1 for Deposit and 5.2 for Withdraw")
            secondpickoption = float(input("5.1 or 5.2 ->"))
            if (secondpickoption == 5.1):
                    accountdep = input("Account to be deposited in: ")
                    amount = int(input("Amount to be deposited "))
                    error = depositmoney(accountdep, amount)
                    if error:
                        print(error)

            elif (secondpickoption == 5.2):
                    accountwith = input("Account to withdraw from: ")
                    amount = int(input("Amount to withdraw: "))
                    error = withdrawmoney(accountwith, amount)
                    if error:
                        print(error)
                    for withdrawal in withdrawledger:
                        print(f"{withdrawal['amount']} has been withdrawn from {withdrawal['withdrawacc']} at {withdrawal['timestamp']} Transaction id: {withdrawal['transaction_id']}")
            else:
                    print("That is not an option. Please pick between 5.1 and 5.2")
        elif choice == 6:
             break
