rows=int(input("How many rows do you want? " ))
col=int(input("How many columns? "))

array=[]
for i in range(rows):
    tee=[]
    for j in range(col):
        x=int(input("Enter the value: "))
        tee.append(x)
    array.append(tee)
for erc in range(rows):
    for j in range(col):
        print(array[erc][j],end=" ")
    print("\n")