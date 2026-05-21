#!/bin/python3

name = "sat6.txt"
li1 = []
li2 = []
espace = 50
nombre = 3
total = 0

with open(name, "r") as file0:
    file = list(file0)
    for pos in file[0].strip().split():
        pos = list(map(int, pos[1:-1].split(',')))
        x, y, z = pos
        li1.append(f"({x+3},{y-2},{z-2})")
        total += 1

    for pos in file[1].strip().split():
        pos = list(map(int, pos[1:-1].split(',')))
        x, y, z = pos
        li2.append(f"({x},{y},{z})")

    file0.close()

print(*li1)
print(*li2)
