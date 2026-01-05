import heapq
import networkx as nx
import matplotlib.pyplot as plt
from collections import defaultdict


class Graph:
    def __init__(self):
        self.graph = defaultdict(list)
        self.vertices = set()
    
    def add_edge(self, u, v, weight):
        self.graph[u].append((v, weight))
        self.graph[v].append((u, weight))
        self.vertices.add(u)
        self.vertices.add(v)
    
    def dijkstra(self, start):
        distances = {vertex: float('inf') for vertex in self.vertices}
        distances[start] = 0
        
        predecessors = {vertex: None for vertex in self.vertices}
        
        heap = [(0, start)]
        visited = set()
        
        while heap:
            current_distance, current_vertex = heapq.heappop(heap)
            
            if current_vertex in visited:
                continue
            
            visited.add(current_vertex)
            
            for neighbor, weight in self.graph[current_vertex]:
                if neighbor in visited:
                    continue
                
                distance = current_distance + weight
                
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    predecessors[neighbor] = current_vertex
                    heapq.heappush(heap, (distance, neighbor))
        
        return distances, predecessors
    
    def get_path(self, predecessors, start, end):
        if predecessors[end] is None and end != start:
            return None
        
        path = []
        current = end
        
        while current is not None:
            path.append(current)
            current = predecessors[current]
        
        path.reverse()
        return path if path[0] == start else None


def visualize_graph_with_paths(graph, start, distances, paths_dict):
    G = nx.Graph()
    
    for u in graph.graph:
        for v, weight in graph.graph[u]:
            if u < v:
                G.add_edge(u, v, weight=weight)
    
    pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
    
    plt.figure(figsize=(14, 10))
    
    nx.draw_networkx_edges(G, pos, alpha=0.3, edge_color='gray', width=1)
    
    for end_vertex, path in paths_dict.items():
        if path and len(path) > 1:
            path_edges = [(path[i], path[i+1]) for i in range(len(path)-1)]
            nx.draw_networkx_edges(G, pos, edgelist=path_edges, 
                                  edge_color='red', width=3, alpha=0.7)
    
    node_colors = ['red' if v == start else 'lightblue' for v in G.nodes()]
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, 
                          node_size=1500, alpha=0.9)
    
    labels = {}
    for v in G.nodes():
        if v == start:
            labels[v] = f"{v}\n(початок)"
        else:
            dist = distances.get(v, float('inf'))
            if dist != float('inf'):
                labels[v] = f"{v}\n({dist})"
            else:
                labels[v] = str(v)
    
    nx.draw_networkx_labels(G, pos, labels, font_size=9, font_weight='bold')
    
    edge_labels = {(u, v): d['weight'] for u, v, d in G.edges(data=True)}
    nx.draw_networkx_edge_labels(G, pos, edge_labels, font_size=8)
    
    plt.title(f'Алгоритм Дейкстри: найкоротші шляхи від вершини "{start}"', 
              fontsize=16, fontweight='bold', pad=20)
    plt.axis('off')
    plt.tight_layout()
    plt.savefig(f'dijkstra_paths_from_{start}.png', dpi=300, bbox_inches='tight')
    print(f"Граф збережено у файл 'dijkstra_paths_from_{start}.png'")
    plt.show()


def main():
    print("=" * 80)
    print("Завдання 3: Алгоритм Дейкстри для знаходження найкоротших шляхів")
    print("=" * 80)
    
    g = Graph()
    
    edges = [
        ('A', 'B', 4),
        ('A', 'C', 2),
        ('B', 'C', 1),
        ('B', 'D', 5),
        ('C', 'D', 8),
        ('C', 'E', 10),
        ('D', 'E', 2),
        ('D', 'F', 6),
        ('E', 'F', 3),
    ]
    
    print("\nСтворення графа з наступними ребрами:")
    for u, v, w in edges:
        g.add_edge(u, v, w)
        print(f"  {u} -- {w} -- {v}")
    
    print(f"\nДоступні вершини: {sorted(g.vertices)}")
    start_vertex = input("Введіть початкову вершину (за замовчуванням 'A'): ").strip().upper()
    
    if start_vertex not in g.vertices:
        print(f"Вершина '{start_vertex}' не існує. Використовується 'A'.")
        start_vertex = 'A'
    
    print(f"\nЗапуск алгоритму Дейкстри від вершини '{start_vertex}'...")
    distances, predecessors = g.dijkstra(start_vertex)
    
    print("\n" + "-" * 80)
    print("Найкоротші відстані від вершини '{}':".format(start_vertex))
    print("-" * 80)
    
    sorted_vertices = sorted(distances.items(), key=lambda x: x[1])
    paths_dict = {}
    
    for vertex, distance in sorted_vertices:
        if vertex == start_vertex:
            print(f"  {vertex}: 0 (початкова вершина)")
            paths_dict[vertex] = [start_vertex]
        else:
            path = g.get_path(predecessors, start_vertex, vertex)
            paths_dict[vertex] = path
            if distance == float('inf'):
                print(f"  {vertex}: недосяжна")
            else:
                path_str = " -> ".join(path) if path else "немає шляху"
                print(f"  {vertex}: {distance} (шлях: {path_str})")
    
    print("\n" + "-" * 80)
    print("Візуалізація графа з найкоротшими шляхами...")
    visualize_graph_with_paths(g, start_vertex, distances, paths_dict)
    
    print("\n" + "-" * 80)
    print("Додатковий приклад: найкоротші шляхи від вершини 'D'")
    print("-" * 80)
    
    distances2, predecessors2 = g.dijkstra('D')
    for vertex in sorted(g.vertices):
        if vertex == 'D':
            print(f"  {vertex}: 0 (початкова вершина)")
        else:
            distance = distances2[vertex]
            path = g.get_path(predecessors2, 'D', vertex)
            if distance == float('inf'):
                print(f"  {vertex}: недосяжна")
            else:
                path_str = " -> ".join(path) if path else "немає шляху"
                print(f"  {vertex}: {distance} (шлях: {path_str})")
    
    print("\n" + "=" * 80)
    print("Алгоритм Дейкстри виконано успішно!")
    print("=" * 80)


if __name__ == "__main__":
    main()
