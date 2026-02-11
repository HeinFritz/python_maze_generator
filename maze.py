import random
import turtle

screen = turtle.Screen()
screen.setup(width=600, height=600)

t = turtle.Turtle()
t.speed()
t.hideturtle()
t.penup()

class Cell:
    def __init__(self):
        self.walls  = {
            "top": True,
            "right": True,
            "bottom": True,
            "left": True
        }
        self.visited = False

rows = 10
cols = 10

grid = [[Cell() for _ in range(cols)] for _ in range(rows)]

def get_unvisited_neighbors(row, col):
    neighbors = []

    directions = [
        ("top",row - 1, col),
        ("right", row, col + 1),
        ("bottom", row + 1, col),
        ("left", row, col - 1)
    ]

    for directions, r, c in directions:
        if 0 <= r < rows and 0 <= c < cols:
            if not grid[r][c].visited:
                neighbors.append((direction,r,c))

    return neighbors

def remove_walls(current_row, current_col, next_row, next_col, direction):
    if direction == "top":
        grid[current_row][current_col].walls["top"] = False
        grid[next_row][next_col].walls["bottom"] = False

    elif direction == "right":
        grid[current_row][current_col].walls["right"] = False
        grid[next_row][next_col].walls["left"] = False

    elif direction == "bottom":
        grid[current_row][current_col].walls["bottom"] = False
        grid[next_row][next_col].walls["top"] = False

    elif direction == "left":
        grid[current_row][current_col].walls["left"] = False
        grid[next_row][next_col].walls["right"] = False

def generate_maze():
    stack = []
    current_row, current_col = 0, 0
    grid[current_row][current_col].visited = True

    while True:
        neighbors = get_unvisited_neighbors(current_row, current_col)

        if neighbors:
            direction, next_row, next_col = random.choice(neighbors)

            stack.append((current_row, current_col))
            remove_walls(current_row, current_col, next_row, next_col, direction)

            current_row, current_col = next_row, next_col
            grid[current_row][current_col].visited = True

        elif stack:
            current_row, current_col = stack.pop()

        else:
            break

print("Maze Genereated")
