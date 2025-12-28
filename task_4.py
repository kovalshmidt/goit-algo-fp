import networkx as nx
import matplotlib.pyplot as plt
import heapq


class Node:
    _id_counter = 0

    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = Node._id_counter
        Node._id_counter += 1


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            lft = x - 1 / 2 ** layer
            pos[node.left.id] = (lft, y - 1)
            add_edges(graph, node.left, pos, x=lft, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            rght = x + 1 / 2 ** layer
            pos[node.right.id] = (rght, y - 1)
            add_edges(graph, node.right, pos, x=rght, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root, title="Binary Tree"):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    fig = plt.figure(figsize=(12, 6))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)

    try:
        fig.canvas.manager.set_window_title(title)
    except AttributeError:
        pass

    plt.show()


def array_to_heap_tree(arr):
    if not arr:
        return None

    heap = arr.copy()
    heapq.heapify(heap)

    def build_node(index):
        if index >= len(heap):
            return None
        node = Node(heap[index])
        node.left = build_node(2 * index + 1)
        node.right = build_node(2 * index + 2)
        return node

    return build_node(0)


# Test
arr = [10, 4, 5, 30, 3, 1, 8, 2, 6, 11, 54, 23, 21, 9, 7]
root = array_to_heap_tree(arr)
draw_tree(root)
