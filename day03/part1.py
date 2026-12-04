matrix = []
with open("input.txt", "r", encoding = "utf-8") as file:
    for line in file:
        chars = list(line.strip())
        if chars:
            matrix.append(chars)

num_squares = 0

for row in range(len(matrix)):
    for column in range(len(matrix[0])):
        if matrix[row][column] == "#":
            for column2 in range(column + 1, len(matrix[row])):
                if matrix[row][column2] == "#":
                    distance = column2 - column
                    if row + distance < len(matrix) and matrix[row + distance][column] == "#" and matrix[row + distance][column2] == "#":
                        num_squares += 1

            matrix[row][column] = "."

print(num_squares)