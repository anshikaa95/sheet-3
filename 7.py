a=int(input("enter value"))
for i in range(1, a+1):
        for j in range(a-i):
            print("_", end="")
        for j in range(i):
            print("* ", end="")
        print()