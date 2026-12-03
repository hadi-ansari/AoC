def read_problem(file_name):
    input_file = open(file_name)

    program = list(input_file.readlines()[0])

    return program