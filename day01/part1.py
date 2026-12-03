counter = {}
most_used_nums = []
with open("input.txt", "r", encoding = "utf-8") as input_file:
    for linha in input_file:
        current_number = int(linha.strip())
        counter[current_number] = counter.get(current_number, 0) + 1

        if current_number in most_used_nums:
            most_used_nums.sort(key = counter.get)
            continue
        
        if (len(most_used_nums) < 3):
            most_used_nums.append(current_number)

        else:
            if counter.get(current_number) > counter.get(most_used_nums[0]):
                most_used_nums[0] = current_number

        most_used_nums.sort(key = counter.get)

    print(most_used_nums[0] * most_used_nums[1] * most_used_nums[2])