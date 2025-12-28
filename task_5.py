from task_4 import draw_tree, array_to_heap_tree
from collections import deque


def generate_colors(n):
    colors = []
    for i in range(n):
        intensity = int(50 + 205 * i / max(1, n-1))  # avoid 0
        hex_color = f"#{intensity:02X}{intensity:02X}{255:02X}"
        colors.append(hex_color)
    return colors


def dfs_visual(root):
    stack = [root]
    visited_order = []

    while stack:
        node = stack.pop()
        visited_order.append(node)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    colors = generate_colors(len(visited_order))
    for i, node in enumerate(visited_order):
        node.color = colors[i]

    draw_tree(root, title="DFS")


def bfs_visual(root):
    queue = deque([root])
    visited_order = []

    while queue:
        node = queue.popleft()
        visited_order.append(node)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    colors = generate_colors(len(visited_order))
    for i, node in enumerate(visited_order):
        node.color = colors[i]

    draw_tree(root, title="BFS")


# Test
arr = [10, 4, 5, 30, 3, 1, 8, 2, 6, 11, 54, 23, 21, 9, 7]
root = array_to_heap_tree(arr)

print("DFS Traversal Visual")
dfs_visual(root)

print("BFS Traversal Visual")
bfs_visual(root)
