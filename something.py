matrix=[]
for hi in range(3):
    ex=[]
    for no in range(3):
        val=int(input("The Number: "))
        ex.append(val)
    matrix.append(ex)
for i in range(3):
    for j in range(3):
        print(matrix[i][j],end="")
    print("\n")