from collections import deque
import math

with open("06-input.txt") as f:
    data = f.read().splitlines()

neighbours = {} #create graph structure (nodes as keys, connected nodes as values. Assign in both directions)
for line in data:
    light, others = line.split('-')
    for other in others.split(','):
        neighbours.setdefault(light,set()).add(other) #if not in the graph create default entry with empty set, then add 'other' to returned set
        neighbours.setdefault(other, set()).add(light)

#Initialise queue by starting at edge of grid
dist = {} #distance from edge
queue = deque() #list of nodes to check
for light, ns in neighbours.items():
    if len(ns) < 4: #on edge of graph if less than 4 neighbours
        dist[light] = 0
        queue.append(light)

while queue: #while things in queue
    light = queue.popleft() #get first light in queue
    for n in neighbours[light]: #for the lights neighbours
        if n not in dist: #if we haven't determined its distance from the edge
            dist[n] = dist[light] + 1 #its distance is the current distance + 1
            queue.append(n) #add it to the queue (so we can check its neighbours)

print(max(dist, key=dist.get)) #entry furthest from the edge

n = math.isqrt(len(neighbours)) #side length
corner = next(l for l,ns in neighbours.items() if len(ns) == 2)

placed = {corner} #tracks nodes placed currently
top = [corner] #tracks top edge
##note: the nxt line technically has two options for forming the top row. Since you go through every rotation/flip combination it doesnt matter which one it picks as the 'top' row
while len(top) < n:
    nxt = next(x for x in neighbours[top[-1]] if len(neighbours[x]) < 4 and x not in placed) #look at the neighbours of the last light added (top[-1]), nxt is the first element which is a neighbour of that light and has less than 4 neighbours (on an edge)
    top.append(nxt) #add the above light to the top edge tracker
    placed.add(nxt) #add light to set of placed nodes

grid = [top] #list of rows starting with top. each light in the top row only has 1 unplaced neighbour
for r in range(1,n): #grid size is nxn
    row = []
    for above in grid[-1]: #above as we are looking at the row above the current row
        (below,) = neighbours[above] - placed #set subtraction, brackets and comma remove the set notation
        row.append(below) #add light to row
        placed.add(below) #add light to placed lights
    grid.append(row) #add row to grid and repeat with the new row becoming the "above"

rotate = lambda g: [list(r) for r in zip(*g[::-1])] #found online when searching for 'how to rotate 2d array in python'
flip   = lambda g: [row[::-1] for row in g]

targets = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}

orientations = [] #list of all orientations of grids
for _ in range(4): 
    orientations += [grid, flip(grid)] #add all grid and its flip
    grid = rotate(grid) #rotate grid, repeat for 4 rotations

for g in orientations: # for grid in orientations
    pos = {light: (c,r) for r, row in enumerate(g) for c, light in enumerate(row)} #dict of light: x,y
    dx = targets['1'][0] - pos['1'][0] #calculate deltas as (0,0) in the matrix (top left) might not actually align with the true grid coordinate system
    dy = targets['1'][1] - pos['1'][1]
    if all((pos[k][0]+dx, pos[k][1]+dy) == t for k,t in targets.items()):
        print(pos['2026'][0] + dx, pos['2026'][1] + dy)