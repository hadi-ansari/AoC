def read_problem(file_name):
    input_file = open(file_name)

    barcodes = input_file.readlines()
    
    
    for i in range(len(barcodes)):
        barcodes[i] = barcodes[i].strip()
    input_file.close()

    return barcodes