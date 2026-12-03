from collections import Counter
import math

with open('input.txt', 'r') as file:
    puzzle_input = [int(line) for line in file.readlines()]

sorted_puzzle = []
for items, c in Counter(puzzle_input).most_common():
    sorted_puzzle.extend([items])

solution_A = math.prod(sorted_puzzle[:3])

print(f"solution A: {solution_A}")
