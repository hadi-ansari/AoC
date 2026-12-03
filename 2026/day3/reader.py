def read_problem(file_name):
    input_file = open(file_name)

    lines = input_file.readlines()
    
    
    for i in range(len(lines)):
        lines[i] = list(lines[i].strip())
    input_file.close()

    return lines