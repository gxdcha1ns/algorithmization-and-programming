from collections import deque
from heapq import heappop, heappush


def bfs(graph, start):
    queue = deque([start])
    visited = {start}
    order = []

    while queue:
        vertex = queue.popleft()
        order.append(vertex)
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


def dfs(graph, start):
    stack = [start]
    visited = set()
    order = []

    while stack:
        vertex = stack.pop()
        if vertex in visited:
            continue
        visited.add(vertex)
        order.append(vertex)
        stack.extend(reversed(graph[vertex]))

    return order


def dijkstra(graph, start, target):
    distances = [float("inf")] * len(graph)
    distances[start] = 0
    previous = [None] * len(graph)
    queue = [(0, start)]

    while queue:
        distance, vertex = heappop(queue)
        if distance > distances[vertex]:
            continue
        if vertex == target:
            break

        for neighbor, weight in graph[vertex]:
            new_distance = distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = vertex
                heappush(queue, (new_distance, neighbor))

    if distances[target] == float("inf"):
        return [], distances[target]

    path = []
    vertex = target
    while vertex is not None:
        path.append(vertex)
        vertex = previous[vertex]

    return path[::-1], distances[target]


if __name__ == "__main__":
    graph = [[1, 2], [3, 4], [5], [], [5], []]
    start = 0

    for vertex in bfs(graph, start):
        print("BFS відвідано:", vertex)

    for vertex in dfs(graph, start):
        print("DFS відвідано:", vertex)

    weighted_graph = [
        [(1, 2), (2, 8)],
        [(3, 3), (4, 2)],
        [(5, 1)],
        [],
        [(5, 3)],
        [],
    ]
    path, distance = dijkstra(weighted_graph, start, 5)
    print("Найкоротший маршрут:", " -> ".join(map(str, path)))
    print("Довжина маршруту:", distance)