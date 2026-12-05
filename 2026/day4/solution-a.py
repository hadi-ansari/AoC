from reader import read_problem
from itertools import product


def minimum_instructions(barcode):
    removed_questions = [v for v in barcode if v != "?"]
    removed_questions = "".join(removed_questions)

    if len(removed_questions) == 0:
        return 1

    for i in range(len(barcode)):
        perms = product(removed_questions, repeat = i + 1)

        for j in perms:
            p = "".join(j)
            current_sequence = p

            while True:
                if len(current_sequence) < len(barcode):
                    current_sequence += current_sequence
                    continue
                found = True
                for k in range(len(barcode)):
                    if barcode[k] != current_sequence[k] and barcode[k] != "?":
                        found = False
                        break

                if found:
                    return i + 1
                else:
                    break

def main():
    result = 0
        
    barcodes = read_problem("input.txt")

    for barcode in barcodes:
        result += minimum_instructions(barcode)

    print("Result: ", result)
    
main()