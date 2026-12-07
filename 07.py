with open("07-input.txt") as f:
    data = f.read().splitlines()

#recursive solve
#create dict structure {node: ['root],[x, y]]} or {node: ['between',[subnode1, subnode2]]} or {node: ['offset', [dx,dy,subnode1]]}
#has structure {node: [relation, package]}
#def find(node)
#if dict['node'] == root return x,y
#elif dict['node'] == between return (find(subnode1) + find(subnode2)) / 2
#elif dict['node'] == offset return find(subnode) + offset

node_map = {}

for line in data:
    node, relation = line.split('is')
    node = node.strip()
    if 'at' in relation:
        _, coords = relation.split('at')
        coords = coords.strip()
        x, y = coords.split(',')
        x, y = int(x), int(y)
        if node in node_map:
            node_map[node].append(['root', [x,y]])
        else:
            node_map[node] = [['root', [x,y]]]

    if 'between' in relation:
        _, nodes = relation.split('between')
        nodeA, nodeB = nodes.split('and')
        nodeA = nodeA.strip()
        nodeB = nodeB.strip()
        if node in node_map:
            node_map[node].append(['between', [nodeA, nodeB]])
        else:
            node_map[node] = [['between', [nodeA, nodeB]]]


    if 'from' in relation:
        coords, nodeA = relation.split('from')
        nodeA = nodeA.strip()
        dx, dy = coords.split(',')
        dx, dy = int(dx), int(dy)
        if node in node_map:
            node_map[node].append(['offset', [dx, dy, nodeA]])
        else:
            node_map[node] = [['offset', [dx, dy, nodeA]]]

def find(node):
    #deprecated for part 2, works for part 1
    if node in node_map:
        package = node_map[node]
        if package[0] == 'root':
            return package[1] #return [x,y]
        elif package[0] == 'offset':
            subnode = package[1][2]
            x, y = find(subnode)
            dx, dy = package[1][0], package[1][1]
            return [x+dx, y+dy]
        elif package[0] == 'between':
            subnodeA, subnodeB = package[1]
            x1, y1 = find(subnodeA)
            x2, y2 = find(subnodeB)
            return [(x1+x2)/2, (y1+y2)/2]
        
#recursion is way too slow to be able to effectively sift through all information in the tree to find X
#need a different approach
#tried propagating forwards but some nodes are unreachable
#needed an AI hint - gaussian elimination via numpy

#Solving Ax = B
#A is a matrix of coefficients determined by the relations given
#B is the vector solutions to those equations (the numbers in the packages)
#x is the vector of unknown positions
#Ax = B -> equations(positions) = solutions

import numpy as np
names = sorted(set(node_map) | {p for ps in node_map.values() for _, pk in ps for p in pk if isinstance(p, str)}) #every key in node map and every node in every package all in a sorted set
col = {name: i for i, name in enumerate(names)} #map onto numbers

n_eq = sum(len(ps) for ps in node_map.values()) #number of equations given determined by counting number of packages
A = np.zeros((n_eq, len(names))) #coefficients
B = np.zeros((n_eq, 2)) #right-hand sides, x and y columns

row = 0
for node, packages in node_map.items():
    for relation, package in packages:
        if relation == 'root': #node = (x, y)
            A[row, col[node]] = 1
            B[row] = package
        elif relation == 'offset': #node - other = (dx, dy)
            dx, dy, other = package
            A[row, col[node]] = 1
            A[row, col[other]] = -1
            B[row] = [dx, dy]
        else: #2*node - p - q = 0
            p, q = package
            A[row, col[node]] += 2
            A[row, col[p]] -= 1
            A[row, col[q]] -= 1
        row += 1

P, _, rank, _ = np.linalg.lstsq(A, B, rcond=None) #P=x
print(P[col['SHOVEL']], P[col['X']])
    