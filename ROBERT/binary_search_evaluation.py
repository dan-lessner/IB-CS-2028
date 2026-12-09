# Is it better to use a two-way or three-way search? This is a simple test to compare the two methods.

def SearchThreeway (Co, Kde) :
    Count = 0
    R = len(Kde) - 1
    L = 0
    while L<=R:
        Count += 1
        M = (R + L) // 2
        print(M)
        Pokus = Kde[M]
        if Pokus == Co:
            break
        elif Pokus > Co:
            R = M-1
        elif Pokus < Co:
            L = M+1
        elif Kde[L] == Co:
            break
        elif Kde[R] == Co:
            break
    return Count

# implement this function to perform a two-way search, similar to the three-way search above
def SearchTwoway (Co, Kde) :
    return 0

# testing data
Boxes = [145, 687, 58, 68, 278, 149, 296, 382, 398, 426, 827, 654, 257, 12, 16, 8, 147, 1028, 283, 647, 2, 48, 12]
Boxes.sort()  # sort the boxes for binary search

# uncomment when you want to run more boxes:
# MaxSize = 10000000
# Boxes = list(range(MaxSize))


# test all boxes, provide average count
# Total = 0
# Size = len(Boxes)
# for Trial in Boxes[:Size] :
    # Total += SearchThreeway(Trial,Boxes[:Size])

# print(Size, Total/Size)



# [2, 8, 12 - 3, 12, 16, 48 - 2, 58, 68, 145, 147 -1, 149, 257, 278, 283, 296, 382, 398, 426, 647, 654, 687, 827, 1028]
# print(Boxes)
print(len(Boxes))
print(f"search: {SearchThreeway(1028,Boxes)}")
