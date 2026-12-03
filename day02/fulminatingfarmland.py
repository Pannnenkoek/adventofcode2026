
##################################################################
# Ramblings and shards of random thoughts, ignore this please =)
##################################################################
# 
# # These are the colours
# red (r)
#orange (o)
#yellow (y)
#green (g)
#blue (b)
#violet (v)
# The order is roygbv
# 0 1 2 3 4 5
#dict? tuple?
# compute distances, or look up from some dataset?
# so from r to o is distance 1. from g to v is distance 2, from v to r is 

# Initialize a 2d matrix with distances?
#0,1,2,3,4,5 with corresponding values

#set? tuple?
# look into a "zip" function?

##################################################################
# LET'S BEGIN DAY 2 PART 1 OMG
##################################################################

# Get modules
from pathlib import Path #just for importing the puzzle file for now
import time # to test the computational speed for several solutions, out of curiousity
from collections import Counter # Added for part 2

## Get file path and open file
path = Path(__file__).parent / "input/inputd2.txt"
program = path.read_text().strip()   # .strip() removes the trailing newline
#program = "roygbv"

# Set the colours
colours = "roygbv" # Since a string is just a bunch of letters in a row, you can use a number to get a colour as string value.
# At least I think it works that way.
# Anyway, colours[0] should be "r"

# Print some debug shite
print("The first colour is ", colours[0])
print("The second colour is ", colours[1])
print("The third colour is ", colours[2])
print("The fourth colour is ", colours[3])
print("The fifth colour is ", colours[4])
print("The fifth colour is ", colours[5])
print("Your mother was a hamster!")
# And your father smelled of elderberries

# Create a dictionary
position = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

# Distance is then calculated with a function

def distance(a, b):
    steps = (position[b] - position[a]) % 6 # modulo division to handle the wrapping around
    if steps == 0:      # same colour: go all the way round
        steps = 6       # or in a generic case, the length of the position dictionary
    return steps

# quick checks against the example
#print(distance("r", "y"))  # 2
#print(distance("o", "b"))  # 3
#print(distance("b", "b"))  # 6
#print(distance("v", "b"))  # 5

# Two approaches: either initialize a matrix to look up each step, or compute every time without "caching the result"
# Going to try both, out of curiousity, to see which is faster

# Approach 1: build a 2d-matrix with every distance calculated once
# # r o y g b v
# r 6 1 2 3 4 5
# o 1 6 3 4 5 6
# y 
# g
# b
# v

arr = [] 
for x in colours:
   fleh = [] 
   for y in colours:
     fleh.append(distance(x,y))
   arr.append(fleh)
print(arr)

# Convert to a dictionary since it's easier to lookup letters
table = {}
for x in colours:
    for y in colours:
        table[(x, y)] = distance(x, y)

# Wait is this double-up? (dubbelop. You know what i mean.)

print(table[("r", "r")])   # 6

# Now use the puzzle input to actually calculate a total distance.
# Define the starting point
start = "r"
path = start + program
totaldistance = 0

for k in range(len(path) - 1):
    totaldistance += table[(path[k], path[k + 1])]

print("Part 1:", totaldistance)

# 3527 is not correct
# sanity check
#A robot with program roygbv would travel a total distance of 11.
#A robot with program vbgyor would travel a total distance of 30.
#A robot with program vvvvvv would travel a total distance of 35.

#

#for every k in input
#    solution[k]=distance(input(k),input(k+1))
#    total += lookup(current, k)
#    current = k
#
# 
#     # do something cool
#distance
#number of colours
#n=6 $#read from length or initial variable
#index is o 
# # r o y g b v
# r 6 1 2 3 4
# o 1 2 3 4 5
# y
# g
# b
# v


# Read input into array

# Determine start position (here, first occurance of "r")

#That's the right answer! You are one gold star closer to collecting the present supplies. [Continue to Part Two]

# Day 2: every (next) waypoint can be used once, and we should always pick the one with 

# Determine where we are (for example r)
# Determine what options are left
# for r, look up in the giant-ass table what the biggest distance is for the remaining options
# go that option and remove it from the avaiable waypoints
# repeat until done
# for example, start at r

current = "r"                   # Start at r
counts = Counter(program)
total = 0                       # Init a total distance

while sum(counts.values()) > 0:          # while anything is left
    best = None
    for c in counts:
        if counts[c] > 0:
            if best is None or table[(current, c)] > table[(current, best)]:
                best = c
    total += table[(current, best)]
    counts[best] -= 1
    current = best

print(total)


# IDEA
# The best option is always travelling to the same letter/position (in this case distance 6)
# so get the program, rearrange it
# so get the program, count each each occurance
# if we start from r with program rybryb
# the occurances are
# r: 2
# y: 2
# b: 2
# so 6 times the number of occurances of r
# then figure out what the next best move is (make a function for that)
# the same logic again
# repeat until exhausted (no more options)

# I could even re-use some code from day 01 to count the number of occurances? neat.
# oh and build a computational timer i guess.

#best distance
# row corresponding with r rybryb
# get max distance
# wait, we know what the score of each thing is
# meh i'll finish this later
# it's like a reversed nearest neighbour search :P
