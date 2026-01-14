import random

mat = [[-1, -1, -1],
       [-1, -1, -1],
       [-1, -1, -1]]

print("I will be taking 1 and you will be taking 0\nLet's begin...")

count = 0

def Comp_inp():
    while True:
        row = random.randint(0, 2)
        col = random.randint(0, 2)
        if mat[row][col] == -1:
            mat[row][col] = 1
            print(f"i gave in mat[{row}][{col}]")
            return

def check_wining_move():
    # Computer win
    if ((mat[0][0]==1 and mat[0][1]==1 and mat[0][2]==1) or
        (mat[1][0]==1 and mat[1][1]==1 and mat[1][2]==1) or
        (mat[2][0]==1 and mat[2][1]==1 and mat[2][2]==1) or
        (mat[0][0]==1 and mat[1][0]==1 and mat[2][0]==1) or
        (mat[0][1]==1 and mat[1][1]==1 and mat[2][1]==1) or
        (mat[0][2]==1 and mat[1][2]==1 and mat[2][2]==1) or
        (mat[0][0]==1 and mat[1][1]==1 and mat[2][2]==1) or
        (mat[0][2]==1 and mat[1][1]==1 and mat[2][0]==1)):
        print("Computer Win!")
        return 1

    # Player win
    if ((mat[0][0]==0 and mat[0][1]==0 and mat[0][2]==0) or
        (mat[1][0]==0 and mat[1][1]==0 and mat[1][2]==0) or
        (mat[2][0]==0 and mat[2][1]==0 and mat[2][2]==0) or
        (mat[0][0]==0 and mat[1][0]==0 and mat[2][0]==0) or
        (mat[0][1]==0 and mat[1][1]==0 and mat[2][1]==0) or
        (mat[0][2]==0 and mat[1][2]==0 and mat[2][2]==0) or
        (mat[0][0]==0 and mat[1][1]==0 and mat[2][2]==0) or
        (mat[0][2]==0 and mat[1][1]==0 and mat[2][0]==0)):
        print("You win!")
        return 2

    return 0  # no result yet

while count < 9:
    print("\nYour turn:")
    row = int(input("enter row: "))
    col = int(input("enter column: "))

    if mat[row][col] != -1:
        print("Cell already occupied. Try again.")
        continue

    mat[row][col] = 0
    print(f"You gave in mat[{row}][{col}]")
    count += 1

    if count >= 5:
        res = check_wining_move()
        if res:
            break

    if count == 9:
        break

    print("\nMy turn:")
    Comp_inp()
    count += 1

    if count >= 5:
        res = check_wining_move()
        if res:
            break

else:
    print("It's a Draw!")
