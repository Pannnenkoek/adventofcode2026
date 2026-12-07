##################################################################
# Day five, parto uno: a rithmic arithmic rhythmic factory 
##################################################################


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
#path = Path(__file__).parent / "input/inputd5.txt"
#barcodes = path.read_text().splitlines()   # .splitlines() splits every new line so we get a "2D array"

# These are the unusual buttons
# Note that A and B are placeholders for numebers
# A
# *A
# /A
# A->B  
# oct   convert to octal representation
# bksp  Backspace

# list of button presses

# time to write functions, I guess
# [9] [*9] [/2] [1->9]

def append_A(disp,A):
    print("Added",A)  
    return int( str(disp) + str(A) )


def multiply_A(disp,A):
    print("Multiplied by", A)
    return (disp*A)

def divide_A(disp,A):
    print("Divided by A")
    return (disp/A)

def replace_A_B(disp,A,B):
    n=str(disp)
    print("Changed",A,"into",B)
    return( int(n.replace(str(A),str(B))) )

def squidward(disp): # Because it changes into base 8. Octo. OCTO. From Spongebob. Get it.
    return int(format(disp,"o")) 

def bkspc(disp): # append_A function in reverse!
    n=str(disp)
    return int(n[:-1]) # since [:-1] is a shortcut for removing the last character


# three button presses and 6 different buttons
# permutations and combinations omg
# so let's say we have the buttons A,B,C,D,E,F
# What are the combinations of presses?
# AAA
# AAB
# ABB etc etc etc
# 6*6*6=216 combinations
# and we also need to take into acocunt the instances that one or two buttons are pressed
from itertools import product,permutations

buttons = ["A", "B", "C", "D", "E", "F"]
combos={} # new empty set

for perm1 in product(buttons,repeat=3):

  print(perm1)

  # product is better here it has no duplicates and allow repetition, whereas permutation doesn't

# A function that starts with a display, gets an input of 1,2, or 3 buttons to push
# where each button calls some function

# for this I will change the functions to accept a button and parse the input
buttons = {
  "A": append_A,
  "B": multiply_A,
  "C": divide_A,
  "D": replace_A_B,
  "E": squidward,
  "F": bkspc
}

def push_button(input):
     buttons[input]()

disp=0
A: [9]
B: [*9]
C: [/2]
D: [1->9]

def GetValue(disp):
  case A:
   disp)
  # do cool shit
  return disp


# create a set with the numbers we can obtain 

#itertools or by hand
# PERMUTATIONS

# itertools is easy but what about doing it by hand


                   
# Initial display. Assuming the display has four digtis
disp = 0
numpresses=3
numbuttons=6



