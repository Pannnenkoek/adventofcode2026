# Started working on this early because I felt like it.
# We're hunting coordinates baby!

# The puzzle warns for a lot of unnesscary instructions. Since I'm stubborn as hell I'm going to try both.abs
# I can see two approaches:
# 1. Find where the word SHOVEL is mentioned and work back from there
# 2. Or a more bruteforce approach, just plot all the coordinates and figure it out from there, I guess

# Every line gives new information in three distinct ways
# something is between X and Y
# is at, an absolute position
# is betweem, a relative position

# Maybe sort the list and process the is at and relative positions first
# Maybe get all the distinct points and keep track is their position is known to form the grid?

##################################################################
# import exports pick em up set em down
##################################################################
import time                         # So I can track computational speed
from pathlib import Path            # Just for importing the puzzle file for now
from collections import Counter     # Yes
import math

##################################################################
# FANCY MICROWAVES FOR EVERYONE
##################################################################

# Start the performance counter
start = time.perf_counter()

# Get file path and open file
path = Path(__file__).parent / "inputd7_example.txt"
lines = path.read_text().splitlines()   # .splitlines() splits every new line so we get a "2D array"



#A is at 10606,13707
#B is +17,-161 from A
#C is -91,+60 from D
#E is at 10379,13888
#G is +0,-0 from H
#SHOVEL is between F and C
#F is at 9960,13817
#D is between E and B


# Process every line and get the names of the points (in this example A,B,C,etc)

# for every row in lines remove all spaces, commas, is at, is between, and all 

# A is between B and C
# A is at pos_x,pos_y#

# relative positions
#G is +0,-0 from H
#D is between E and B

# regular expressions to the rescue i guess
# three patterns
#Pattern 1: A is at x,y
#Pattern 2: A is between B and C
#Pattern 3: A is x,y from B

#P1: ([A-Z]+) is at (\d+),(\d+)
#P2: ([A-Z]+) is between ([A-Z]+) and ([A-Z]+)
#P3: ([A-Z]+) is (\d+),(\d+) from ([A-Z]+)
# parentheses create groups: .group(1), .group(2), .group(3)

# Look into re.compile(), re.match() and re.fullmatch()

import re # The regex pattern

# Define the patterns
pattern_at = re.compile(r"([A-Z]+) is at (-?\d+),(-?\d+)")
pattern_between = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")
pattern_from = re.compile(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)")

# Create an empty dictionary where we will store the coordinates
coordinates = {}
rules={} # Temporary storage of all the relative positions, that we still need to figure out

# Loop over the lines in the input
for line in lines:

    # maybe first sort it in a way (or write in a way) that the absolute coordinates are read first?

    # Check lines for match(es)
    line = line.strip()

    if m:= pattern_at.fullmatch(line):
    # Handle absolute coordinates
    # retrieve the letter and its coordinates and store everything
      name, x, y = m.groups()
      coordinates[name] = (int(x),int(y))

    elif m := pattern_between.fullmatch(line):
        name, a, b = m.groups()
        #rules.append(("between", name, a, b)) # for a list
        rules[name]=(("between", name, a, b))# for a dict

    elif m := pattern_from.fullmatch(line):
        name, dx, dy, ref = m.groups()
        #rules.append(("from", name, int(dx), int(dy), ref)) # for a list
        rules[name]=(("from", name, dx, dy, ref))# for a dict
        
    else:
      print("No match:", repr(line))  # catches regex surprises early


    
#print(coordinates)
#print(rules)

# Now we have to loop until 


# Fill in all the knowns (absolutes)
#

# only the dependancies?
# Look up shovel, it needs F and C
# check is F is already known, is C is already known
# For the unknown: look at what is needed
# in this case, C is knonw and is not
# look at line(s) where C is mentioned, in this case 'from', 'C', -91, 60, 'D'
# requires D. Is D known? D is between E and B. Is E known (yes) is B known? no.
# B is some distance from A. Is a known? yes. then we have everything.
# for bigger puzzles this will take some time
# a function known or a way to keep track if a waypoiny is known (both coordinates) are already computed
# F known
# C requires D
# D requires E and B
# E known
# B requires A
# A known
# solution complete (3 unknowns B D and C and 3 knowns)
# looks like a system of linear equations
# this can be done with numpy and linalg, but i'd rather use a standard package

# Loop over the thing backwards
# the thing backwards reverse some array
print(type(rules))

# some recursive function
def solve(letter):
   result=0
   # Relative coordinates are easy
   if letter in coordinates:
      return coordinates[letter]

   # And if it's now already known?
   rule = rules[letter]
   
   print(rule)
   # Either way, return the result
   coordinates[letter] = result

   # for the case "from"
   #something
   dx=rule[2]
   dy=rule[3]
   coordinates[letter]=solve(rule[4])[0]+dx
   coordinates[letter]=solve(rule[4])[1]+dy
   print(dx)
   print(dy)
   # For the case "between"
   #something

   return result

#print(rules[1])
#
print(solve("B"))



# ("A",Ax,Ay,IsKnown)
# from: B is dx,dy from A
# ("B",Bx,By)
# Bx=ax+dy  By=ay+dy
# between: B is between A and C
# Bx=0.5*(ax+cx) By=0.5(ay+cy)
#
###