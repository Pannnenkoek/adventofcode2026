def works(barcode, k):
    """Can an instruction list of length k print this barcode?"""
    slots = {}                          # instruction number -> required colour
    for i, ch in enumerate(barcode):
        if ch == "?":
            continue                    # a ? fits anything, skip it
        slot = ________                 # which instruction prints position i?
        if slot in slots and slots[slot] != ch:
            return False                # this instruction would need two colours
        slots[slot] = ch                # remember the colour
    return True                         # no conflicts found

works("abcdef",1)