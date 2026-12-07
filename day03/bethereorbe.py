# Be there or be square!
# Looks for patterns of evenly spaced #'s that represent artificial trees. Yikes.
# Examples: https://adventofcode.com/2026/day/3
# They may overlap as well. Yikes.
# Determine the space to the next corner
# Spaceing can also be zero!


##################################################################
# LET'S BEGIN DAY 3 PART 1 - Find them trees
##################################################################

# Get modules
import time                 # So I can track computational speed
from pathlib import Path    # Just for importing the puzzle file for now

# Start the performance counter
start = time.perf_counter()

# Get file path and open file
path = Path(__file__).parent / "input/inputd3.txt"
grid = path.read_text().splitlines()   # .splitlines() splits every new line so we get a "2D array"

# Gridsize
height = len(grid)       # number of rows
width = len(grid[0])     # length of the first row

print("The gridsize is",height,"x",width,". That's a lot of wood.")
#print(grid)

# Enumerate tracks both the value and the index of something
#for i, v in enumerate(grid):
#    print(i,v)

# Let's get the location of every tree first
# a tree at the very first location would be (0,0)
trees= [] # Start empty

for r, row in enumerate(grid):
    for c, ch in enumerate(row):
        if ch == "#":
            trees.append((r, c))

#print(trees)

# Every tree co-ordinate is a tuple (0,2) for example
# let's call row x and column y

#for row,col in trees:
#    print("tree at row",row,"column ",col)

# added for performance 
tree_set = set(trees)

# double loop over all trees and their happy little friends
squares=0
for row1,col1 in trees:
    for row2,col2 in trees:
        #print("tree at row",row,"column ",col)
        # col1 and row1 belong to the tree we're looking at, col2 and row2 it's nearest (horizontal) neighbour
        # So this needs an if-statement to look at only the same row or I would comparing EVERY tree
        if row1==row2 and col2 > col1: # c2>c1 so we don't compare it with itself
            dx = col2 - col1 # horizontal distance
            #print("Tree at",(row1,col1),"has a neighbour at distances","dx",dx)
            # Let's look if a dy of that number exists
            # let's assume we look at tree (0,0) with a neighbour (0,2)
            # there's a square if two other trees exist: (2,0) and (2,2).
            #if grid[]][] == "#" and grid[][] == "#"
            # wait i can search for this in "trees"

            # trees is the list, and (2, 0) is a tuple inside it
            if (row1+dx,col1) in trees and (row1+dx,col2) in trees: # slower older version
            #if (row1 + dx, col1) in tree_set and (row1 + dx, col2) in tree_set: # I AM SPEED
            # this approach is a lot faster!
                #print("square found omg")
                squares=squares+1
print("There are",squares,"squares.")
# Finally, print the performance, because I'm a huge nerd and want to keep track of these things
print("Solution finished in:", time.perf_counter() - start,"seconds.")

# This can be made a lot faster by converting into a set
# I've timed both approaches
# tree_set = set(trees)
# (2, 0) in tree_set and (2, 2) in tree_set
#

# first computation on average 0.5 sec
# with suggested improvements 0.15 sec
# can be made even faster by not  comparing every tree, this is extra work
# By Claude:
# Right now the inner loop checks every tree and throws away the ones on other rows.
# You could group trees by row first, so you only ever compare trees that share a row.
# That's a good exercise in using a dict of lists, if you want one.

# This concludes day 3. Your patience in reading this will now be rewarded with a picture of a tree!
#├─ Archive/
#└─ Photos/
#   └─ Vacation/
#      └─ beach.jpg



##################################################################
# Part Deux: Omg it spins
##################################################################
#
# Same as before, but now things can rotate. Oh my god.
# Figure out the number of possible rotations
# convert those back to a normal grid
# for every grid work out the number of squares
# summarize the result
# or use this
# distance but a combination of dx and dy
# but how do i now define what neighboars are and not
# and the even worse part: everything can overlap

# Squares are still defined by their topleft tree and the length of a side
# A side used to have a length of dx. Now sides are a b
import math # OMG MATH
# or would power 0.5 also work?
#(1,4) and (3,4)
row1=1
col1=0
row2=3
col2=4
dx=col2-col1
dy=row2-row1
side_length = math.sqrt( (dx)**2 + (dy)**2 )
print(side_length)
# expected answer = 2√5 = 4.4721359549996
# deze side terug rekenen to co-ordinaten?

#(1,4) and (3,4) zou normaal geven als te zoeken punten
#x3= (1,6) want dx=2,dy=0 (row1+dx,col1)
#x4= (3,6) want dx=2,dy=0 (row1+dx,col2)
#if (row1+dx,col1) in trees and (row1+dx,col2) in trees: # slower older version
# de y-coordinaat van x3

# x3,x daar moet nog vanaf
# x3,y
# x4,x
# x4,y

# the two coordinates of the x3 and x4 points need to be worked back from this

# Maybe a really fancy solution with vector/matrix rotation is also possible?
#

# double loop over all trees and their happy little friends
squares=0
for row1,col1 in trees:
    for row2,col2 in trees:
        #print("tree at row",row,"column ",col)
        # col1 and row1 belong to the tree we're looking at, col2 and row2 it's nearest (horizontal) neighbour
        # So this needs an if-statement to look at only the same row or I would comparing EVERY tree
        #if row1==row2 and col2 > col1: # c2>c1 so we don't compare it with itself
            dx = col2 - col1    # horizontal distance
            dy = row2 - row1    # vertical distance

            #what are now neighbours? let's say that in the case of rotated grids the next tree
            # 1. is never on the same row, meaning dy > 0
            # 2. Pick one direction to look, let's say to the right (dx is positive) dx > 0
            # 3. Don't compare it with itself, dx and dy cannot be zero at the same time
            # 4. dx can be zero for cases where it's on the same row
            if dx>=0 and dy>0 : # c2>c1 so we don't compare it with itself
                # now i'm missing a lot of points. are unrotated squares also to be taken into account?
                # in that i would have to add row1==row2 and col2 > col1: # c2>c
            #print("Tree at",(row1,col1),"has a neighbour at distances","dx",dx)
            # Let's look if a dy of that number exists
            # let's assume we look at tree (0,0) with a neighbour (0,2)
            # there's a square if two other trees exist: (2,0) and (2,2).
            #if grid[]][] == "#" and grid[][] == "#"
            # wait i can search for this in "trees"

            #so the four corners are
            # x1 = row1, col1
            # x2 = row2, col2
            # x3 = row1-dx, col1+dy
            # x4 = row2-dx, col2+dy

            # now we can count with same logic, but the problem is different
            # what is now the definition of a neighbour? being on the same row no longer works
            # hmmmmmmmmmmm


                if (row1-dx,col1+dy) in tree_set and (row2-dx,col2+dy) in tree_set:
                    squares=squares+1
# Print the solution!
print("There are",squares,"squares.")
# Finally, print the performance, because I'm a huge nerd and want to keep track of these things
print("Solution finished in:", time.perf_counter() - start,"seconds.")