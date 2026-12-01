def read_problem(file_name):
    input_file = open(file_name)

    ids = input_file.readlines()
    
    
    for i in range(len(ids)):
        ids[i] = ids[i].strip()
    input_file.close()

    return ids