# Joris Janssen
# Advent of code, day 1
# 2026-12-01

# Get modules
from pathlib import Path
import numpy as np

# Get file path and open file
path = Path(__file__).parent / "input/inputd1.txt"
arr = np.loadtxt(path, dtype=int)          

# Count the number of  occurances for every unique value
unique, counts = np.unique(arr, return_counts=True)

# sort high to low along the column with counts
ordered = np.argsort(counts)[::-1]
#print(ordered)

# the top3 are the ID's that occur the most
top3 = unique[ordered[:3]]

# Multiply and display the solution
print('The three IDs that occur the most are: ', top3)
print('Their number of occurrences is, respectively: ', counts[ordered[:3]])
print('Their product is: ', np.prod(top3))

# For part two we repeat the exercise but aim for the three least common ID's
# Start by sorting the other way around
reverse_ordered = np.argsort(counts)

# Get the three least common
flop3 = unique[reverse_ordered[:3]]

# Multiply and display the solution
print('The three IDs that occur the most are: ', flop3)
print('Their number of occurrences is, respectively: ', counts[reverse_ordered[:3]])
print('Their product is: ', np.prod(flop3))

# This concludes day one! Here's a potato for your trouble.
# ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠿⠿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
# ⣿⣿⣿⣿⣿⡿⢙⠿⣿⣿⠟⣉⣤⣶⣶⣶⣶⣦⣉⠻⣿⣿⣿⣿⣿⣿⣿⣿
# ⣿⣿⣿⣿⠀⣤⣍⡓⠈⢁⠚⠿⠿⠿⠿⠿⠿⠿⠟⠃⠘⣿⣿⣿⣿⣿⣿⣿
# ⣿⣧⡉⠛⢶⣶⣶⣶⠂⣦⣤⣭⣭⣙⣛⣛⣛⣭⣭⣤⣦⢹⣿⣿⢛⡉⣰⣿
# ⣯⣍⠡⣼⣰⡿⣿⡟⣸⣿⣿⠋⢱⣼⡿⠿⣿⣔⠉⣿⣿⠈⡿⣿⣹⡄⢠⣼
# ⣿⣁⣤⣭⣿⣧⣉⠀⣿⣿⣿⣿⣿⣿⣷⣿⣿⣿⣿⣿⣿⠀⣃⣿⣿⣭⣤⣼
# ⣿⣿⣿⣿⣿⣿⡿⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡆⢿⣿⣿⣿⣿⣿
# ⣿⣿⣿⣿⣿⣿⡇⣼⣿⣯⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⢸⣿⣿⣿⣿⣿
# ⣿⣿⣿⣿⣿⣿⡇⢧⣼⣿⣹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⢸⣿⣿⣿⣿⣿
# ⣿⣿⣿⣿⣿⣿⣷⠸⣇⣭⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⢀⣿⣿⣿⣿⣿⣿
# ⣿⣿⣿⣿⣿⣿⣿⣧⡘⠻⣿⣿⣻⣿⣿⣿⣿⣿⣿⠟⣡⣿⣿⣿⣿⣿⣿⣿
# ⣿⣿⣿⣿⣿⣿⣟⣯⣽⣷⣤⣍⡛⠛⠛⠛⢛⣡⣤⣿⣭⢿⣿⣿⣿⣿⣿⣿