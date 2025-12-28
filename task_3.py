import heapq


class Graph:
    def __init__(self):
        self.edges = {}

    def add_vertex(self, vertex):
        if vertex not in self.edges:
            self.edges[vertex] = {}

    def add_edge(self, u, v, weight):
        self.add_vertex(u)
        self.add_vertex(v)
        self.edges[u][v] = weight
        self.edges[v][u] = weight


def dijkstra(graph: Graph, start):
    distances = {vertex: float('infinity') for vertex in graph.edges}
    distances[start] = 0
    visited = set()

    heap = [(0, start)]

    while heap:
        current_dist, u = heapq.heappop(heap)
        if u in visited:
            continue
        visited.add(u)

        for v, weight in graph.edges[u].items():
            if v not in visited:
                new_dist = current_dist + weight
                if new_dist < distances[v]:
                    distances[v] = new_dist
                    heapq.heappush(heap, (new_dist, v))

    return distances


# Test
g = Graph()
edges = [
    ('A', 'B', 4), ('A', 'C', 2), ('B', 'C', 1), ('B', 'D', 5),
    ('C', 'D', 8), ('C', 'E', 10), ('D', 'E', 2), ('D', 'F', 6),
    ('E', 'F', 3), ('E', 'G', 1), ('F', 'G', 1)
]

for u, v, w in edges:
    g.add_edge(u, v, w)

start_vertex = 'A'
shortest_paths = dijkstra(g, start_vertex)

print(f"Shortest distances from vertex {start_vertex}:")
for vertex, dist in shortest_paths.items():
    print(f"{vertex}: {dist}")
