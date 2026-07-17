# Tree Printer
# Use a for loop to print a triangular pine tree of a size the user asks for. The tree branches should be printed as
# a number of rows of ^ characters, while the trunk should always be two # characters. For example, if the user enters
# 5 for the size, the program should print this:

# Enter the tree size: 5
#     ^
#    ^^^
#   ^^^^^
#  ^^^^^^^
# ^^^^^^^^^
#     #
#     #

size = int(input("Enter size of tree: "))

for row_num in range(1, size + 1):
    space = size - row_num
    print(space * ' ', end='')
    char = row_num * 2 - 1
    print(char * "^")

if size:
    for t in range(2):
        trunk = (size - 1) * ' '
        print(trunk + "#")
