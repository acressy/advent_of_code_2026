#!/usr/bin/env python3

# imports
import sys
import heapq

# inputs
input_file = sys.argv[1]

counts = {}
with open(input_file, "r") as f:
    for line in f:
        value = str(line.strip())
        if value in counts:
            counts[value] += 1
        else:
            counts[value] = 1

top_3_IDs = heapq.nlargest(3, counts, key=counts.get)

final_value = 1
for item in top_3_IDs:
    final_value = final_value * int(item)

print("What do you get if you multiply together the three IDs which appear most often?" + "\n" + str(final_value))
with open("Day01_pt1_output.txt", "w") as out:
    out.write("What do you get if you multiply together the three IDs which appear most often?" + "\n" + str(final_value))

        