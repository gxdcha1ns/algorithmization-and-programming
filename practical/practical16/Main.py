from heapq import heappop, heappush


def dijkstra(graph, start, target):
    distances = {vertex: float("inf") for vertex in graph}
    distances[start] = 0
    previous = {start: None}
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

    if target not in previous:
        return [], float("inf")

    path = []
    vertex = target
    while vertex is not None:
        path.append(vertex)
        vertex = previous[vertex]

    path.reverse()
    return path, distances[target]


if __name__ == "__main__":
    graph = {
        "Склад": [("Ринок", 3), ("Парк", 7), ("Магазин", 12)],
        "Ринок": [("Склад", 3), ("Парк", 2)],
        "Парк": [("Склад", 7), ("Ринок", 2), ("Магазин", 4)],
        "Магазин": [("Склад", 12), ("Парк", 4)],
    }

    path, distance = dijkstra(graph, "Склад", "Магазин")

    if path:
        print("Найкоротший маршрут доставки:", " → ".join(path))
        print(f"Відстань: {distance} км")
    else:
        print("Маршрут доставки не знайдено.")