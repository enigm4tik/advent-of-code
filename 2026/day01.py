## Advent of Code 2026 - Day 01

import math
with open('input', 'r') as file:
    lines = file.readlines()
    lines = [int(line.rstrip()) for line in lines]

def part1(numbers,part2=False):
    """
    Finds the 3 most common or least common integers in a list
    Multiplies the 3 numbers up and returns the product
    :param numbers: list of integers
    :part2: boolean, switching to part 2
    """
    list_of_items=[]
    for i in range(3):
        if part2:
            chosen_item=min(numbers,key=numbers.count)
        else:
            chosen_item=max(numbers,key=numbers.count)
        list_of_items.append(chosen_item)
        numbers=[item for item in numbers if item not in list_of_items]

    result = math.prod(list_of_items)
    return result

print("Part 1: ", part1(lines))
print("Part 2: ", part1(lines,True))