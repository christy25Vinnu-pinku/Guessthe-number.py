number1=float(input("enter the frist number:"))
number2=float(input("enter the second number:"))
print("select the operation you want to perform:")
print("1.adddition")
print("2.subtraction")
print("3.multiplaction")
print("4.devision")
print("5.exit")
choice=input("enter your choice(1/2/3/4/):")
if choice=='1':
    print("result=",number1+number2)
elif choice=='2':
    print("result=",number1-number2)
elif choice=='3':
    print("result=",number1*number2)
elif choice=='4':
    if number2!=0:
        print("result=",number1/number2)
    else: 
        print("error:division by zero is not allowed.")
else:
    print("invalid choice")
    