print("The Right Angle Triangle Pattern")
n = int(input("Enter a number : "))
for i in range(n+1):
    for j in range(i+1):
        print("*",end="")
    print()    
