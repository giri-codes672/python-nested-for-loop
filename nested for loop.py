# Program to print a 5x5 checkerboard pattern
# using nested for loops.

# Outer loop controls the rows
for row in range(5):

    # Inner loop controls the columns
    for col in range(5):

        # If the sum of row and column is even,
        # print an asterisk (*)
        if (row + col) % 2 == 0:
            print("*", end=" ")

        # Otherwise, print a dot (.)
        else:
            print(".", end=" ")

    # Move to the next line after each row
    print()
