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

# regular expression!

# 4D-array
# name,x,y,bIsKnown