# Advent of Code - 2015
## Day 20 - Part 1

def day20(part2=False):
    number_of_houses=1000000 # increased tenfold until enough houses were entered
    number_of_packages=36000000
    number_of_packages_left=10
    if part2:
        number_of_packages_left=11
    houses=[0 for i in range(number_of_houses)]
    for elf in range(1, number_of_houses+1):
        count = 0
        for house in range(elf,number_of_houses+1,elf):
            if part2: count+=1
            houses[house-1]+=number_of_packages_left * elf
            if part2 and count==50: # only enter 50 houses
                break

    for index, house in enumerate(houses):
        if house >= number_of_packages:
            return index+1

print("Part 1 - Result:", day20(False))
print("Part 2 - Result:", day20(True))