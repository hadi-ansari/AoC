from reader import read_problem

not_patters = set()


def is_ok(barcode, candidate):
    for i in range(len(candidate)):
        if barcode[i] != candidate[i] and barcode[i] != "?":
            return False

def can_repeat(barcode, pattern):
    for i in range(len(barcode)):
        if barcode[i] == "?":
            continue

        if pattern[i % len(pattern)] == "?" and barcode[i] != "?":
            continue

        if barcode[i] != pattern[i % len(pattern)]:
            return False

    return True
        

def minimum_instructions(barcode):
    initial = 5
    pattern = barcode[:initial]
    for i in range(initial, len(barcode)):

        if can_repeat(barcode, pattern):
            return i
        else:
            pattern = barcode[0:i +1]

def main():
    result = 0
        
    barcodes = read_problem("input.txt")

    final_barcode =  "".join(barcodes)
    print(final_barcode)

    result = minimum_instructions(final_barcode)

    print("Result: ", result)
    
main()