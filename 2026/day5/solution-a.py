from reader import read_problem
from itertools import product

MOST_BUTTON_PRESSES = 3

def calculate_oct(current_number):
    return str(oct(int(current_number)))[2:]

def calculate_mult(current_number, val):
    return str(int(current_number) * val)

def calculate_div(current_number, val):
    return str(int(current_number) // val)

def calculate_replace(current_number, val_1, val_2):
    return current_number.replace(val_1, val_2)

def calculate_bksp(current_number):
    if len(current_number) <= 1:
        return "0"
    return current_number[:-1]

def calculate_append(current_number, val):
    return current_number + val

def calculate(current_number, button):
    if "oct" in button:
        return calculate_oct(current_number)
    if "*" in button:
        return calculate_mult(current_number, int(button[2:3]))
    if "/" in button:
        return calculate_div(current_number, int(button[2:3]))
    if "->" in button:
        return calculate_replace(current_number, button[1:2], button[4:5])
    if "bksp" in button:
        return calculate_bksp(current_number)
    
    return calculate_append(current_number, button[1:2])

    
def solve(buttons):
    current_number = 0
    for b in buttons:
        current_number = int(calculate(str(current_number), b))

    return current_number

def possible(number, buttons):
    for i in range(MOST_BUTTON_PRESSES + 1):

        button_product = product(buttons, repeat=i)

        for p in button_product:
            if solve(p) == number:
                return True
    return False

def main():
    result = 0
        
    buttons = read_problem("input.txt")

    biggest_number = 999

    current_number = 0
    while current_number <= biggest_number:
        if possible(current_number, buttons):
            result += current_number
        current_number += 1

    print("Result: ", result)
    
main()