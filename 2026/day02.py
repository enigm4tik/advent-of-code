## Advent of Code 2026 - Day 02

with open('input', 'r') as file:
    path = file.readline().strip()

positions={
    "r":0,
    "o":1,
    "y":2,
    "g":3,
    "b":4,
    "v":5
    }


def part1(path):
    start=positions["r"]
    distance=0
    for character in path:
        end=positions[character]
        if start<end:
            distance+=end-start
        if start==end:
            distance+=6
        if end<start:
            distance+=6-(start-end)
        start=end
    return(distance)

print("Part 1:", part1(path))

## Part 2
correct_order="rvbgyo"
best_order=""
for i in correct_order:
    count=path.count(i)
    best_order+=i*count
print("Part 2:", part1(best_order))