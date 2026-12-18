from datetime import date, datetime
index = 0
accnos = [0]
names = ["Dummy"]
bals = [0]
pins = [0000]
statement = []
today = date.today()
print(today)

while True:
    option = int(input("\n1. Create Account\n2. Deposit\n3. Withdraw\n4. Pin Change\n5. Statement\n6. Display Details\n7. Display All Accounts\n9. Exit\nEnter your option: "))
    
    if option==1:
        index+=1
        accnos.append(index)
        names.append(input("Enter account holder name: "))
        bals.append(float(input("Enter amount to be deposited: ")))
        while bals[index]<500:
            bals[index]=float(input("Min. Balance is Rs. 500/-. Enter amount to be deposited: "))
        pins.append(int(input("Enter your pin: ")))
        print("Account has been created successfully.....")
        l = [accnos[index],date.today(),bals[index]]
        statement.append(l)

    elif option==2:
        ano = int(input("Enter account number: "))
        if ano<=0 or ano>index:
            print("Invalid Account Number.")
        else:
            amt = float(input("Enter amount to be deposited: "))
            bals[ano] += amt
            l = [ano,date.today(),amt]
            statement.append(l)
            print(amt,"has been deposited successfully.")
            print("Your account details are: ",ano,names[ano],bals[ano],pins[ano])

    elif option==3:
        ano = int(input("Enter account number: "))
        if ano<=0 or ano>index:
            print("Invalid Account Number.")
        else:
            amt = float(input("Enter amount to be withdraw: "))
            bals[ano] -=amt
            print(amt,"has been withdrawn successfully.")
            print("Your account details are: ",ano,names[ano],bals[ano],pins[ano])
            l = [ano,date.today(),-amt]
            statement.append(l)

    elif option==4:
        ano = int(input("Enter account number: "))
        if ano<=0 or ano>index:
            print("Invalid Account Number.")
        else:
            oldpin = int(input("Enter your existing pin: "))
            if oldpin == pins[ano]:
                pins[ano] = int(input("Enter your new pin: "))
                print("pin updated successfully.")
                print("Your account details are: ",ano,names[ano],bals[ano],pins[ano])
            else:
                print("Please enter correct pin.")

    elif option==5:
        ano = int(input("Enter account number: "))
        if ano<=0 or ano>index:
            print("Invalid Account Number.")
        else:
            print("Statement of ",ano,":")
            for transaction in statement:
                if transaction[0]==ano:
                    print(transaction[1], transaction[2])

    elif option==6:
        ano = int(input("Enter account number: "))
        if ano<=0 or ano>index:
            print("Invalid Account Number.")
        else:
            print("Your account details are: ",ano,names[ano],bals[ano],pins[ano])

    elif option==7: 
        for ano in accnos:
            print(ano,names[ano],bals[ano],pins[ano])

    elif option==8: print("Not yet defined.")

    elif option==9:
        break
    else:
        print("Please choose correct option.")
print("Thank you. Come again.")