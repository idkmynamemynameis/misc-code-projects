
size=int(input("size of square: "))
char=input("enter char: ")
square=[[char for i in range(size)] for i in range(size)]
exit_square=""
for row in square:
    for item in row:
        exit_square=exit_square+item
    exit_square=exit_square+"\n"

print(exit_square)
    
