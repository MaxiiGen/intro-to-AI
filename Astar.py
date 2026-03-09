import heapq

def astar(graph, heuristic, start, goal):
    open_list = [(0, start)]
    cost = {start: 0}
    parent = {start: None}

    while open_list:
        _, current = heapq.heappop(open_list)
        if current == goal:
            path = []
            while current:
                path.append(current)
                current = parent[current]
            return path[::-1], cost[goal]

        for neighbor, weight in graph.get(current, []):
            new_cost = cost[current] + weight
            if neighbor not in cost or new_cost < cost[neighbor]:
                cost[neighbor] = new_cost
                heapq.heappush(open_list, (new_cost + heuristic[neighbor], neighbor))
                parent[neighbor] = current
    return None, 0

print("A* PATHFINDING ALGORITHM: FRUIT LOGISTICS")
print("=" * 45)

# Example 1
graph1 = {
    "Guimaras Farm": [("Iloilo Port", 5), ("Local Market", 2)],
    "Local Market": [("Iloilo Port", 6)],
    "Iloilo Port": [("Manila Hub", 10)],
    "Manila Hub": []
}
h1 = {"Guimaras Farm": 15, "Local Market": 14, "Iloilo Port": 10, "Manila Hub": 0}

path1, dist1 = astar(graph1, h1, "Guimaras Farm", "Manila Hub")
print(f"\nExample 1: Mango shipment from Guimaras to Manila")
print(f"Start: Guimaras Farm | Goal: Manila Hub")
print(f"Best Route: {' → '.join(path1)}")
print(f"Total Distance: {dist1} units")

# Example 2
graph2 = {
    "Davao Orchard": [("Processing Plant", 4), ("Davao Airport", 12)],
    "Processing Plant": [("Davao Airport", 7)],
    "Davao Airport": []
}
h2 = {"Davao Orchard": 10, "Processing Plant": 6, "Davao Airport": 0}

path2, dist2 = astar(graph2, h2, "Davao Orchard", "Davao Airport")
print(f"\nExample 2: Durian delivery to Davao Airport")
print(f"Start: Davao Orchard | Goal: Davao Airport")
print(f"Best Route: {' → '.join(path2)}")
print(f"Total Distance: {dist2} units")