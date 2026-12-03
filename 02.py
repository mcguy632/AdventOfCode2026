with open("02-input.txt") as f:
    data = f.read()

MAP = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

counts = {
    'r': 0,
    'o': 0,
    'y': 0,
    'g': 0,
    'b': 0,
    'v': 0,
    'total': 0
}

def distance(a, b):
    d = MAP[b] - MAP[a]
    if d <= 0:
        d += 6
    return d

total_distance = distance('r', data[0]) #first jump is from r to the first letter - not captured in the loop
for i in range(len(data)-1):
    counts[data[i]] += 1
    counts['total'] += 1
    total_distance += distance(data[i], data[i+1])
counts[data[-1]] += 1
counts['total'] += 1

#assuming starting on r, you use all the r's, then move to v (5) and use all v's then move to b (5) then all b's then move to g(5) ... then to y (5) ... then to o(5)
order = ['r','v','b','g','y','o'] #priority for movement
optimal_distance = 6*counts['r'] #initial max distance by using up all 'r' waypoints
current_waypoint = 'r'
for waypoint in order[1:]: #all waypoints after red since it is assumed you will be on red at this point
    if counts[waypoint] != 0: #if there are waypoints left
        optimal_distance += distance(current_waypoint, waypoint) + 6*(counts[waypoint] - 1)
        current_waypoint = waypoint   

print(total_distance, optimal_distance)