with open("input.txt", "r", encoding = "utf-8") as file:
    num_instructions = 0
    for line in file:
        line = line.strip()
        known_indexes = []
        colors = []
        
        for index in range(len(line)):
            if line[index] != "?":
                known_indexes.append(index)
                if line[index] not in colors:
                    colors.append(line[index])

        min_size_pattern = len(colors)

        if min_size_pattern < 2:
            num_instructions += 1
            continue

        while True:
            finished = True
            pattern_colors = {}
            for index in known_indexes:
                if index % min_size_pattern not in pattern_colors:
                    pattern_colors[index % min_size_pattern] = line[index]

                elif pattern_colors[index % min_size_pattern] != line[index]:
                        finished = False
                        break

            if finished:
                break

            min_size_pattern += 1

        num_instructions += min_size_pattern

    print(num_instructions)