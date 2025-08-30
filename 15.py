rows = int(input("enter value"))
for i in range(1, rows + 1):
    print('*' * i)
for i in range(rows - 1, 0, -1):
    print('*' * i)
