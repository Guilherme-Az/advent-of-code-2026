matrix = []
with open("input.txt", "r", encoding = "utf-8") as file:
    for row in file:
        chars = list(row.strip())
        if chars:
            matrix.append(chars)

num_squares = 0

for row in range(len(matrix)):
    for column in range(len(matrix[0])):
        if matrix[row][column] == "#":
            for char in range(column + 1, len(matrix[row])):
                if matrix[row][char] == "#":
                    distance = char - column
                    if row + distance < len(matrix[row]) and matrix[row + distance][column] == "#" and matrix[row + distance][char] == "#":
                        num_squares += 1

            matrix[row][column] = "."

print(num_squares)