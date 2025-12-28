import matplotlib.pyplot as plt
import math


def pythagoras_tree(x, y, length, angle, depth):
    if depth == 0:
        return

    x_end = x + length * math.cos(angle)
    y_end = y + length * math.sin(angle)

    plt.plot([x, x_end], [y, y_end], color="brown", linewidth=1)

    new_length = length * 0.7
    pythagoras_tree(x_end, y_end, new_length, angle + math.pi / 4, depth - 1)
    pythagoras_tree(x_end, y_end, new_length, angle - math.pi / 4, depth - 1)


def main():
    depth = int(input("Enter depth: "))

    plt.figure(figsize=(8, 8))
    plt.axis("equal")
    plt.axis("off")

    pythagoras_tree(0, 0, 1, math.pi / 2, depth)

    plt.title(f"Pythagoras Tree (depth = {depth})")
    plt.show()


if __name__ == "__main__":
    main()
