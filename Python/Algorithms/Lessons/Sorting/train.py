N = 12
freeSits = [5,6,3,4,8,7,51,9,10,54,49,52]
cupe = [0]*9

for sit in freeSits:
    if sit > 37:
        cupe[9-((sit-37)//2)] += 1
    else:    
        cupe[((sit-1)//4)+1] += 1

for i in range(9):
    if cupe[i] == 6:
        print(i)

        