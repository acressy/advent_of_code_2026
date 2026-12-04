#!/usr/bin/env python3
# imports
import sys
from itertools import combinations
import pandas as pd

# inputs
input_file = sys.argv[1]

# read the file
with open(input_file, "r") as f:
    list_corners = []
    for line in f:
        line = list(line.strip())
        corners = []
        index = 0
        for char in line:
            if char == "#":
                corners.append(index)
            index += 1
        corner_combos = list(combinations(corners, 2))
        list_corners.append(corner_combos)

# For each corner combination, check to see if any matching pairs form squares
square_counter = 0
row = 0
for corner_combo in list_corners:
    for thing in corner_combo:
        second_row = row + 1
        for line in list_corners[row+1:]:
            if thing in line:
                difference = thing[1] - thing[0]
                row_difference = second_row - row
                if difference == row_difference:
                    square_counter += 1
            second_row += 1
    row += 1

print(f"Total squares: {square_counter}")
with open("Day03_pt1_output.txt", "w") as f:
    f.write(f"Total squares: \n{square_counter}")