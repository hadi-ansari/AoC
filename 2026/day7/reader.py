def read_problem(file_name):
    input_file = open(file_name)

    instructions = input_file.readlines()
    input_file.close()

    locations = {}

    for i in instructions:
        point = i.split()[0]
        if "from" in i:
            related_point = i.split()[-1]
            diff = i.split()[2].split(",")
            x = int(diff[0])
            y = int(diff[1])
            instruction = {"from": (related_point, (x,y))}
            if point not in locations:
                locations[point] =[instruction]
            else:
                temp = locations[point]
                temp.append(instruction)
                locations[point] = temp

        elif "between" in i:
            related_points = [i.split()[3], i.split()[-1]]
            diff = i.split()[2]
            instruction = {"between": related_points}
            if point not in locations:
                locations[point] = [instruction]
            else:
                temp = locations[point]
                temp.append(instruction)
                locations[point] = temp

        elif "at" in i:
            temp = i.split()[3].split(",")
            x = int(temp[0])
            y = int(temp[1])
            instruction = {"at": (x, y)}
            if point not in locations:
                locations[point] = [instruction]
            else:
                temp = locations[point]
                temp.append(instruction)
                locations[point] = temp

    return locations