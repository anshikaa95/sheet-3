a=int(input("enter value"))
for i in range(a+1,0,-1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()