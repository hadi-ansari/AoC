def read_problem(file_name):
    input_file = open(file_name)

    lines = input_file.readlines()
    

    for l in lines:
        buttons = l.split()
    input_file.close()

    return buttons