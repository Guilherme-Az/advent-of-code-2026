import math

PASSWORD_START_OFFSET = 100000000000000

def parse(filename):
    input = []
    with open(filename, "r", encoding = "utf-8") as file:
        for line in file:
            data = line.strip().split(":")
            input.append(data[1].strip())
        return input


def getFinalStep(min_seed_length, initial_seed_length):
    chars_added = min_seed_length - initial_seed_length
    k = (-1 + math.isqrt(1 + 8 * chars_added)) // 2

    if k * (k + 1) // 2 < chars_added:
        k += 1
    return k


def getPasswordIndexes(password_start, password_length):
    indexes = []
    for index in range(password_start - 1, password_start + password_length - 1):
        indexes.append(index)
    return indexes


def getLastIndex(initial_seed_length, current_step, index):
    seed_length = initial_seed_length + (current_step * (current_step + 1)) // 2
    chars_to_skip = seed_length - 1 - index
    last_index = current_step - 1 + chars_to_skip
    return last_index


def getPassword(seed, password_start, password_length):
    password = ""
    password_start += PASSWORD_START_OFFSET
    for index in getPasswordIndexes(password_start, password_length):
        current_index = index
        
        while current_index >= len(seed):
            current_step = getFinalStep(current_index + 1, len(seed))
            current_index = getLastIndex(len(seed), current_step, current_index)
        
        password += seed[current_index]

    return password
    
if __name__ == "__main__":
    input = parse("input.txt")
    seed, password_start, password_length = input[0], int(input[1]), int(input[2])
    print(getPassword(seed, password_start, password_length))