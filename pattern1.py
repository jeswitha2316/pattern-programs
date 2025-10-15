num = 5
# Using for loop
for val in range(1, num+1):
    for cal in range(1, num+1):
        print('*', end=' ')
    print()

print("\nUsing while loop:")
# Using while loop
num = 5
row = 1
while row != num+1: 
    col = 1
    while col != num+1:
        print('*', end=' ')
        col += 1
    print()
    row += 1