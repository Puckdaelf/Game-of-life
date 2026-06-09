import random, time, copy


WIDTH = 60
HEIGHT = 20
DELAY = 1

#create a list for the cells

nextCells =[]
def creategrid():
    for x in range(WIDTH):
        column =[] #create a new column
        for y in range (HEIGHT):
            if random.randint(0,1)==0:
                column.append('#')
            else:
                column.append(' ')
        nextCells.append(column)  #list of column lists


def displaygrid(currentCells):
    print('\n\n\n\n\n') #separate each step w new lines

    #display currentcells on the screen

    for y in range(HEIGHT):
        for x in range(WIDTH):
            print (currentCells[x][y], end='')
        print()

def upgradegrid(currentCells):
    for x in range (WIDTH):
        for y in range(HEIGHT):
            #get neighboring coords
            #%width makes sure that left coords is always betn 0 and WIDTH - 1

            leftCoord = (x-1) % WIDTH
            rightCoord = (x+1) % WIDTH
            aboveCoord = (y-1) % HEIGHT
            belowCoord = (y+1) % HEIGHT

            #count number of alive neighbors:

            numNeighbors = 0
            if currentCells[leftCoord][aboveCoord] == '#':
                numNeighbors += 1 
            if currentCells[x][aboveCoord] == '#':
                numNeighbors += 1
            if currentCells[rightCoord][aboveCoord] == '#':
                numNeighbors += 1
            if currentCells[leftCoord][y] == '#':
                numNeighbors += 1
            if currentCells[rightCoord][y] == '#':
                numNeighbors += 1
            if currentCells[leftCoord][belowCoord] == '#':
                numNeighbors += 1
            if currentCells[x][belowCoord] == '#':
                numNeighbors += 1
            if currentCells[rightCoord][belowCoord] == '#':
                numNeighbors += 1

            if currentCells[x][y] == '#' and (numNeighbors == 2 
                                        or numNeighbors ==3): 
                nextCells[x][y]='#'
            elif currentCells [x][y] == ' ' and numNeighbors == 3:
                nextCells[x][y] = '#'
            else:
                nextCells[x][y] = ' '

creategrid();
while True:
    currentCells = copy.deepcopy(nextCells)
    displaygrid(currentCells);
    upgradegrid(currentCells);
            
    time.sleep(DELAY)