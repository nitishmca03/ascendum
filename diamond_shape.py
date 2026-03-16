import string
n=int(input("Enter number:"))
for i in range(1,n+1):
    print(" " * (n-i),end="")
    for j in range(i):
        print(chr(65+j),end=" ")
    print()
for i in range(n-1,0,-1):
    print(" " * (n-i),end="")
    for j in range(i):
        print(chr(65+j),end=" ")
    print()
