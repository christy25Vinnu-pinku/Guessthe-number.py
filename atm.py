databsepin=1624
pin=int(input("Hey Hi! please enter your pin..."))
if pin==databsepin:
    balance=20000
    print("###ATM Menu###")
    print("1.check balance")
    print("2.Deposit Amount")
    print("3.Withdraw Amount")
    print("4.exit")
    choice=int(input("Enter your choice please..."))
    if choice==1:
        print("your Account Balance is:",balance)
    elif choice==2:
        amount=int(input("please enter amount that you want to Deposit..."))
        balance=balance+amount
        print("your Deposit is successful...")
    elif choice==3:
        amount=int(input("please enter amount that you want to withdraw"))
        if amount>balance:
            print("Insufficent balance...sorryyyyy....")
        else:
            balance=balance-amount
            print("Withdraw is successful...")
    elif choice==4:
        print("Transction is completed...")
    else:
        print("you have selected invalid option please check it once again...Thank you..")
else:
    print("you have entered incorrect pin..please check it once again....Thank you..")