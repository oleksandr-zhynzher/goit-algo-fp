import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque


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


def rgb_to_hex(r, g, b):
    return f"#{r:02X}{g:02X}{b:02X}"


def generate_color_gradient(n, start_color=(18, 150, 240), end_color=(200, 230, 255)):
    colors = []
    for i in range(n):
        r = int(start_color[0] + (end_color[0] - start_color[0]) * i / max(1, n - 1))
        g = int(start_color[1] + (end_color[1] - start_color[1]) * i / max(1, n - 1))
        b = int(start_color[2] + (end_color[2] - start_color[2]) * i / max(1, n - 1))
        colors.append(rgb_to_hex(r, g, b))
    return colors


def dfs_traversal(root):
    if root is None:
        return []
    
    visited = []
    stack = [root]
    
    while stack:
        node = stack.pop()
        visited.append(node)
        
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    
    return visited


def bfs_traversal(root):
    if root is None:
        return []
    
    visited = []
    queue = deque([root])
    
    while queue:
        node = queue.popleft()
        visited.append(node)
        
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    
    return visited


def visualize_traversal(root, traversal_func, traversal_name):
    visited_nodes = traversal_func(root)
    
    colors = generate_color_gradient(len(visited_nodes))
    
    node_colors = {}
    for i, node in enumerate(visited_nodes):
        node_colors[node.id] = colors[i]
    
    def update_colors(node):
        if node is not None:
            if node.id in node_colors:
                node.color = node_colors[node.id]
            update_colors(node.left)
            update_colors(node.right)
    
    update_colors(root)
    
    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    tree = add_edges(tree, root, pos)

    colors_list = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(14, 10))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, 
            node_size=3500, node_color=colors_list, with_labels=True,
            font_size=11, font_weight='bold')
    
    order_text = " -> ".join([str(node.val) for node in visited_nodes])
    plt.title(f'{traversal_name} обхід дерева\nПорядок: {order_text}', 
              fontsize=14, fontweight='bold', pad=20)
    plt.tight_layout()
    
    filename = f'tree_traversal_{traversal_name.lower()}.png'
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    print(f"Візуалізація збережена у файл '{filename}'")
    plt.show()
    
    print(f"\nПорядок обходу ({traversal_name}):")
    print(" -> ".join([str(node.val) for node in visited_nodes]))


def create_sample_tree():
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)
    root.right.right = Node(7)
    return root


def main():
    print("=" * 80)
    print("Завдання 5: Візуалізація обходу бінарного дерева (DFS та BFS)")
    print("=" * 80)
    
    print("\nСтворення бінарного дерева...")
    root = create_sample_tree()
    
    print("\nСтруктура дерева:")
    print("        0")
    print("       / \\")
    print("      4   1")
    print("     / \\ / \\")
    print("    5 10 3  7")
    
    print("\n" + "-" * 80)
    print("1. Обхід у глибину (DFS - Depth-First Search)")
    print("-" * 80)
    print("Використовує стек для обходу дерева.")
    visualize_traversal(root, dfs_traversal, "DFS")
    
    root2 = create_sample_tree()
    
    print("\n" + "-" * 80)
    print("2. Обхід у ширину (BFS - Breadth-First Search)")
    print("-" * 80)
    print("Використовує чергу для обходу дерева.")
    visualize_traversal(root2, bfs_traversal, "BFS")
    
    print("\n" + "-" * 80)
    print("Порівняння обходів:")
    print("-" * 80)
    
    root3 = create_sample_tree()
    root4 = create_sample_tree()
    
    dfs_order = [node.val for node in dfs_traversal(root3)]
    bfs_order = [node.val for node in bfs_traversal(root4)]
    
    print(f"DFS порядок: {' -> '.join(map(str, dfs_order))}")
    print(f"BFS порядок: {' -> '.join(map(str, bfs_order))}")
    
    print("\n" + "=" * 80)
    print("Візуалізація обходів виконана успішно!")
    print("=" * 80)


if __name__ == "__main__":
    main()
