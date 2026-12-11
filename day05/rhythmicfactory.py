##################################################################
# Day five, parto uno: a rithmic arithmic rhythmic factory 
##################################################################


##################################################################
# import exports pick em up set em down
##################################################################
import time                                 # So I can track computational speed
from pathlib import Path                    # Just for importing the puzzle file for now
from collections import Counter             # One, one module, ah ah ah
import math                                 # omgmath
from itertools import product,permutations  # product is better here it has no duplicates and allow repetition, whereas permutation doesn't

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

def replace_A_B(disp,AB):
    n=str(disp)
    a,b=AB
    print("Changed",a,"into",b)
    return( int(n.replace(str(a),str(b))) )

def squidward(disp,_): # Because it changes into base 8. Octo. OCTO. From Spongebob. Get it.
    return int(format(disp,"o")) 

def bkspc(disp,_): # append_A function in reverse!
    n=str(disp)
    return int(n[:-1]) # since [:-1] is a shortcut for removing the last character




# A function that starts with a display, gets an input of 1,2, or 3 buttons to push
# where each button calls some function

# for this I will change the functions to accept a button and parse the input
def parse(label):
    if label == "oct":
        return (squidward, None)
    if label == "bksp":
        return (bkspc, None)
    if label.startswith("*"):
        return (multiply_A, int(label[1:]))     # "*9"[1:] → "9"
    if label.startswith("/"):
        return (divide_A, int(label[1:]))
    if "->" in label:
        return (replace_A_B, label.split("->")) # "1->9" → ["1", "9"]
    return (append_A, label)       

labels = "[9] [*9] [/2] [1->9] [oct] [bksp]".replace("[", "").replace("]", "").split()
buttons = [parse(label) for label in labels]

print(buttons[1])

# number from button

print(labels[1])

number={}


# three button presses and 6 different buttons
# permutations and combinations omg
# so let's say we have the buttons A,B,C,D,E,F
# What are the combinations of presses?
# AAA
# AAB
# ABB etc etc etc
# 6*6*6=216 combinations
# and we also need to take into acocunt the instances that one or two buttons are pressed



# create a set with the numbers we can obtain 

#itertools or by hand
# PERMUTATIONS

# itertools is easy but what about doing it by hand


                   
# Initial display. Assuming the display has four digtis
disp = 0



