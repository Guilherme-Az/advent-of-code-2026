counter = {} # key = number, value = number of times it appears
numbers_by_frequency = {} # key = number of times it appears, value = list of the numbers that appear that number of times 

with open("input.txt", "r", encoding = "utf-8") as input_file:
    for linha in input_file:
        current_number = int(linha.strip())

        if current_number not in counter:
            counter[current_number] = 1
            if 1 in numbers_by_frequency:
                numbers_by_frequency[1].append(current_number)
            else:
                numbers_by_frequency[1] = [current_number]

        else: 
            counter[current_number] += 1
            number_frequency = counter[current_number]
            numbers_by_frequency[number_frequency - 1].remove(current_number)
            if len(numbers_by_frequency[number_frequency - 1]) == 0:
                numbers_by_frequency.pop(number_frequency - 1)

            if number_frequency in numbers_by_frequency:
                numbers_by_frequency[number_frequency].append(current_number)
            else:
                numbers_by_frequency[number_frequency] = [current_number]

    least_used_number = []
    while len(least_used_number) != 3:
        min_frequency = min(numbers_by_frequency)
        least_used_number.append(numbers_by_frequency[min_frequency][0])
        numbers_by_frequency[min_frequency].pop(0)
        
        if len(numbers_by_frequency[min_frequency]) == 0:
            numbers_by_frequency.pop(min_frequency)
        
    print(least_used_number[0] * least_used_number[1] * least_used_number[2])