print("Welcome to calculator project")
print("1.Addition")
print("2.Substruction")
print("3.Multification")
print("4.Division")
option=int(input("Select an option for Basic calculator: "))
if option==1:
    n1=int(input("Enter 1st Number: "))
    n2=int(input("Enter 2nd Number: "))
    n3=n1+n2
    print("Addition is:" + str(n3))
elif option==2:
    n1=int(input("Enter 1st Number: "))
    n2=int(input("Enter 2nd Number: "))
    n3=n1-n2
    print("Substruction is:" + str(n3))
elif option==3:
    n1=int(input("Enter 1st Number: "))
    n2=int(input("Enter 2nd Number: "))
    n3=n1*n2
    print("Multification is:" + str(n3))
elif option==4:
    n1=int(input("Enter 1st Number: "))
    n2=int(input("Enter 2nd Number: "))
    n3=n1/n2
    print("Division is:" ,n3)
else:
    print("Invalid Input .... try again !!!")