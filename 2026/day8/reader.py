def read_problem(file_name):
    input_file = open(file_name)

    inputs = input_file.readlines()
    input_file.close()

    seed = inputs[0].split()[-1]
    password_start_index = inputs[1].split()[-1]
    password_lenght = inputs[2].split()[-1]

    return seed, int(password_start_index), int(password_lenght)