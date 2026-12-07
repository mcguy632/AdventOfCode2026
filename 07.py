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
        node_map[node] = ['root', [x,y]]

    if 'between' in relation:
        _, nodes = relation.split('between')
        nodeA, nodeB = nodes.split('and')
        nodeA = nodeA.strip()
        nodeB = nodeB.strip()
        node_map[node] = ['between', [nodeA, nodeB]]

    if 'from' in relation:
        coords, nodeA = relation.split('from')
        nodeA = nodeA.strip()
        dx, dy = coords.split(',')
        dx, dy = int(dx), int(dy)
        node_map[node] = ['offset', [dx, dy, nodeA]]

def find(node):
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
    else:
        #part 2 soln here
        return

print(find("SHOVEL"))


    