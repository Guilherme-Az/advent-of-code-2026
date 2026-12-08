def parse(filename):
    input = []
    with open(filename, "r", encoding = "utf-8") as file:
        for line in file:
            data = line.strip().split(":")
            input.append(data[1].strip())
        return input


def getPassword(seed, password_start, password_length):
    min_str_length = password_start + password_length - 1

    step_number = 1
    while len(seed) < min_str_length:
        str_to_add = ""
        for i in range(step_number):
            str_to_add = seed[step_number + i - 1] + str_to_add
        
        seed += str_to_add
        step_number += 1

    return seed[password_start - 1: password_start + password_length - 1]

if __name__ == "__main__":
    input = parse("input.txt")
    seed, password_start, password_length = input[0], int(input[1]), int(input[2])
    print(getPassword(seed, password_start, password_length))