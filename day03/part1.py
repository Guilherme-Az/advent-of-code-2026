matrix = []
with open("input.txt", "r", encoding = "utf-8") as file:
    for linha in file:
        chars = list(linha.strip())
        if chars:
            matrix.append(chars)

num_squares = 0

for line in range(len(matrix)):
    for column in range(len(matrix[0])):
        if matrix[line][column] == "#":
            for char in range(column + 1, len(matrix[line])):
                if matrix[line][char] == "#":
                    distance = char - column
                    if line + distance < len(matrix[line]) and matrix[line + distance][column] == "#" and matrix[line + distance][char] == "#":
                        num_squares += 1
                    if line - distance >= 0 and matrix[line - distance][column] == "#" and matrix[line - distance][char] == "#":
                        num_squares += 1

        matrix[line][column] = "."

print(num_squares)