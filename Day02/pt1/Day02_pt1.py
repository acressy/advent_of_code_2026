#!/usr/bin/env python3

# imports
import sys

# inputs
input_file = sys.argv[1]

# read the file
with open(input_file, "r") as f:
    for line in f:
        code = line.strip()

# setup
repeat = ["r","o","y","g","b","v"]
total_distance = 0
index=0
for letter in code:
    if letter in repeat[index+1:]:
        new_index = repeat.index(letter)
        distance = (new_index - index)
        total_distance += (new_index - index)
        index = new_index

    else:
        new_index = repeat.index(letter)
        distance = new_index + (6 - index)
        total_distance += ((6 - index)+ new_index)
        index = new_index

print ("Starting at a red waypoint, what distance would the program cause the robot to travel?" + "\n" + str(total_distance))
with open("Day02_pt1_output.txt", "w") as out:
    out.write("Starting at a red waypoint, what distance would the program cause the robot to travel?" + "\n" + str(total_distance))
