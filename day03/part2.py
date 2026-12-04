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
            for row2 in range(row, len(matrix)):
                for column2 in range(column + 1, len(matrix[row])):
                    if matrix[row2][column2] == "#":
                        row_distance = row2 - row
                        column_distance = column2 - column
                        distance = row_distance + column_distance

                        row3 = row2 + distance - row_distance
                        column3 = column2 + column_distance - distance
                        
                        if row3 < len(matrix) and column3 < len(matrix[0]) and matrix[row3][column3] == "#":
                            row_distance = row3 - row2
                            column_distance = column3 - column2
                            distance = row_distance - column_distance
                            
                            row4 = row3 + row_distance - distance
                            column4 = column3 + abs(column_distance) - distance

                            if row4 < len(matrix) and column4 >= 0 and matrix[row4][column4] == "#":
                                num_squares += 1

            matrix[row][column] = "."

print(num_squares)