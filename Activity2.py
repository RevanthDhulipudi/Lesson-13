rows = int(input("Enter a Number : "))
n = 1
print("The Floyd's Triangle")
for i in range(1,rows+1):
    for j in range(1,i+1):
        print(n,end='')
        n = n+1
    print()
