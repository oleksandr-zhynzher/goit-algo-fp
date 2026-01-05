import uuid
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, 
            node_size=2500, node_color=colors, with_labels=True)
    plt.show()


class MinHeap:
    def __init__(self):
        self.heap = []
    
    def parent(self, i):
        return (i - 1) // 2
    
    def left_child(self, i):
        return 2 * i + 1
    
    def right_child(self, i):
        return 2 * i + 2
    
    def insert(self, key):
        self.heap.append(key)
        self._heapify_up(len(self.heap) - 1)
    
    def _heapify_up(self, i):
        while i > 0 and self.heap[self.parent(i)] > self.heap[i]:
            self.heap[self.parent(i)], self.heap[i] = self.heap[i], self.heap[self.parent(i)]
            i = self.parent(i)
    
    def build_heap(self, arr):
        self.heap = arr[:]
        n = len(self.heap)
        for i in range(n // 2 - 1, -1, -1):
            self._heapify_down(i)
    
    def _heapify_down(self, i):
        n = len(self.heap)
        smallest = i
        
        left = self.left_child(i)
        right = self.right_child(i)
        
        if left < n and self.heap[left] < self.heap[smallest]:
            smallest = left
        
        if right < n and self.heap[right] < self.heap[smallest]:
            smallest = right
        
        if smallest != i:
            self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
            self._heapify_down(smallest)
    
    def to_tree(self):
        if not self.heap:
            return None
        
        nodes = [Node(val) for val in self.heap]
        
        n = len(nodes)
        for i in range(n):
            left_idx = self.left_child(i)
            right_idx = self.right_child(i)
            
            if left_idx < n:
                nodes[i].left = nodes[left_idx]
            if right_idx < n:
                nodes[i].right = nodes[right_idx]
        
        return nodes[0] if nodes else None


def visualize_heap(heap_array, title="Бінарна купа (піраміда)"):
    heap = MinHeap()
    heap.build_heap(heap_array)
    
    root = heap.to_tree()
    
    if root is None:
        print("Купа порожня!")
        return
    
    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    tree = add_edges(tree, root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(12, 8))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, 
            node_size=3000, node_color=colors, with_labels=True,
            font_size=12, font_weight='bold')
    plt.title(title, fontsize=16, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('binary_heap_visualization.png', dpi=300, bbox_inches='tight')
    print(f"Візуалізація збережена у файл 'binary_heap_visualization.png'")
    plt.show()


def main():
    print("=" * 80)
    print("Завдання 4: Візуалізація бінарної купи (піраміди)")
    print("=" * 80)
    
    print("\n1. Створення бінарної купи з масиву [0, 4, 1, 5, 10, 3]")
    print("-" * 80)
    
    array1 = [0, 4, 1, 5, 10, 3]
    print(f"Початковий масив: {array1}")
    
    heap1 = MinHeap()
    heap1.build_heap(array1)
    print(f"Купа (масив): {heap1.heap}")
    
    visualize_heap(array1, "Бінарна купа (мінімальна)")
    
    print("\n2. Створення бінарної купи з масиву [9, 5, 7, 2, 8, 1, 6, 3, 4]")
    print("-" * 80)
    
    array2 = [9, 5, 7, 2, 8, 1, 6, 3, 4]
    print(f"Початковий масив: {array2}")
    
    heap2 = MinHeap()
    heap2.build_heap(array2)
    print(f"Купа (масив): {heap2.heap}")
    
    visualize_heap(array2, "Бінарна купа з 9 елементів")
    
    print("\n3. Послідовне додавання елементів у купу")
    print("-" * 80)
    
    heap3 = MinHeap()
    values = [15, 10, 20, 5, 12, 8, 25]
    print(f"Додаємо елементи: {values}")
    
    for val in values:
        heap3.insert(val)
        print(f"  Після додавання {val}: {heap3.heap}")
    
    visualize_heap(heap3.heap, "Купа після послідовного додавання")
    
    print("\n" + "=" * 80)
    print("Візуалізація купи виконана успішно!")
    print("=" * 80)


if __name__ == "__main__":
    main()
