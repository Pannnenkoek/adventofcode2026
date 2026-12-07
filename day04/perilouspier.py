##################################################################
# Day Four, Part Juan: Perilous Pier
##################################################################
# Hmmmmyes alliteration
# The same colours as in day 2 now represent a barcode
# red (r)
# orange (o)
# yellow (y)
# green (g)
# blue (b)
# violet (v)
# Each line is a barcode and the input look like this, where ? is a missing colour
# rgbrgbrgbr
# ?rv
# o??v???y
# ??bg?v??
# ??b?????
# ???
# Printers are paid for per instructions, but their length is irrelevant
# So redyce the number of instructions

# Be there or be square!
# Looks for patterns of evenly spaced #'s that represent artificial trees. Yikes.
# Examples: https://adventofcode.com/2026/day/3
# They may overlap as well. Yikes.
# Determine the space to the next corner
# Spaceing can also be zero!


##################################################################
# LET'S BEGIN 
##################################################################

# Get modules
import time                         # So I can track computational speed
from pathlib import Path            # Just for importing the puzzle file for now
from collections import Counter     # Yes

# Start the performance counter
start = time.perf_counter()

# Get file path and open file
path = Path(__file__).parent / "input/inputd4.txt"
barcodes = path.read_text().splitlines()   # .splitlines() splits every new line so we get a "2D array"

# Cost is determined by the number of instructions. Worst case is that is the same as the barcode length.
# So write some loop that starts at instruction length 1 and grows by 1 until it fits
# problem how do you determine when the instruction works or not

# example: ??bg?v??
# has 3 colours and the ? can be anything
# colours at index (positions) 2,3,5 and k=3 unique colours

# get the string and remove all the question maarlks
s = "??bg?v??"

known = []
for i, ch in enumerate(s):
    if ch != "?":
        known.append((i, ch))

print(known)    # [(2, 'b'), (3, 'g'), (5, 'v')]

# a set only keeps UNIQUE values so a solution works if the set for a position has length ONE
k=1 # the instruction length 

groups={} # initiate an empty set

for i,ch in known:
  pos = i % k
  if pos not in groups: # if the modulo remainder does not exist (yet), add it
    groups[pos]= set()
  groups[pos].add(ch)  

print(groups) # for the exampke this prints {2: {'b', 'v'}, 0: {'g'}} which is a non-working solution


def is_valid_solution(barcode, k):
    """True if k instructions can print this barcode."""
    # Keep only the known colours, but remember their positions
    known = [(i, ch) for i, ch in enumerate(barcode) if ch != "?"]

    groups = {}     # instruction number -> set of colours that land on it
    for i, ch in known:
        pos = i % k
        if pos not in groups:   # first colour for this instruction: make an empty set
            groups[pos] = set()
        groups[pos].add(ch)

    # Works only if every instruction got exactly one colour
    return all(len(colours) == 1 for colours in groups.values())


def fewest_instructions(barcode):
    """Try k = 1, 2, 3... and return the first k that works."""
    for k in range(1, len(barcode) + 1):
        if is_valid_solution(barcode, k):
            return k


# get the string and remove all the question maarlks
s = "??bg?v??"

known = []
for i, ch in enumerate(s):
    if ch != "?":
        known.append((i, ch))

is_valid_solution(known,4)


def fewest_instructions(barcode):
    """Try k = 1, 2, 3... and return the first k that works."""
    for k in range(1, len(barcode) + 1):
        if is_valid_solution(barcode, k):
            return k




# The real deal
print("Part 1:", sum(fewest_instructions(b) for b in barcodes))


# a instruction is considered working when these numbers (here 2,0,2) are not overlapping.
# so the result is something unique
# how do we count that? the length is 3 colours and the list of modulos must only have unique values



#mods=[2,0,2]
#a=Counter(mods).keys()
#b=Counter(mods).values()
#print(a)
#rint(b)

#the list of modulus is unique when only contains 1's
#or keys contains k items where k is the number of unique colours




# or some for-loop

#get string of the first line
# find (first) position of "?"
# if the string starts with ?, use strip, otherwise strip the rest


# get the first barcode
# determine it's length
# numbers of ? squares
#distance between

# modulo
# 10 % 4 = 2 (the number four fits twice in 10. the remainder is 2.

# for the score: the length of the instruction is free, the number of instructions is not
# so longer instructions are favourable. 




#count = s.count('?') # count number of
# count first to get the "distance"



# Build a list of instructions

# for every line
# do fancy shit