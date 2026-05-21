from z3 import *
from collections import deque

# Dimensions du cube
X, Y, Z = 10, 20, 20

# Grille 3D
grid = [[[Bool(f"cell_{x}_{y}_{z}") for z in range(Z)] for y in range(Y)] for x in range(X)]

# Cellules imposées vivantes (tu peux modifier)
forced_alive = []

# Fonctions de voisinage
def get_neighbors(x, y, z):
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            for dz in [-1, 0, 1]:
                if dx == dy == dz == 0:
                    continue
                nx, ny, nz = x + dx, y + dy, z + dz
                if 0 <= nx < X and 0 <= ny < Y and 0 <= nz < Z:
                    yield (nx, ny, nz)

# BFS pour composantes connexes
def extract_components(live_cells):
    visited = set()
    components = []
    for cell in live_cells:
        if cell in visited:
            continue
        queue = deque([cell])
        component = set()
        while queue:
            current = queue.popleft()
            if current in visited:
                continue
            visited.add(current)
            component.add(current)
            for neighbor in get_neighbors(*current):
                if neighbor in live_cells and neighbor not in visited:
                    queue.append(neighbor)
        components.append(component)
    return components

# Translation à l'origine
def normalize_component(component):
    xs, ys, zs = zip(*component)
    min_x, min_y, min_z = min(xs), min(ys), min(zs)
    return frozenset((x - min_x, y - min_y, z - min_z) for (x, y, z) in component)

# Evaluer les cellules vivantes
def get_live_cells(model):
    return {
        (x, y, z)
        for x in range(X)
        for y in range(Y)
        for z in range(Z)
        if is_true(model.evaluate(grid[x][y][z]))
    }

# Initialisation du solveur
s = Solver()

for x in range(X):
    for y in range(Y):
        for z in range(Z):
            cell = grid[x][y][z]
            neighbors = [grid[nx][ny][nz] for (nx, ny, nz) in get_neighbors(x, y, z)]
            alive_neighbors = Sum([If(n, 1, 0) for n in neighbors])

            if (x, y, z) in forced_alive:
                continue
                # s.add(cell == True)
                # s.add(Or(alive_neighbors == 5, alive_neighbors == 6, alive_neighbors == 7))
            else:
                if x==0 or x==X-1 or y==0 or y==y-1 or z==0 or z==Z-1:
                    s.add(cell == False)
                    s.add(alive_neighbors != 6)
                elif x==3 or x==6 :
                    s.add(cell == False)
                    s.add(alive_neighbors > 6)
                else:
                    s.add(
                        Or(
                            And(cell == False, alive_neighbors != 6),
                            And(cell == True, Or(alive_neighbors == 5, alive_neighbors == 6, alive_neighbors == 7))
                        )
                    )
        
for x in range(X):
    for y in range(Y):
        for z in range(Z):
            cell = grid[x][y][z]
            neighbors = [grid[nx][ny][nz] for (nx, ny, nz) in get_neighbors(x, y, z)]
            alive_neighbors = Sum([If(n, 1, 0) for n in neighbors])

            if x==0 or x==X-1 or y==0 or y==y-1 or z==0 or z==Z-1:
                s.add(cell == False)
                s.add(alive_neighbors != 6)
            else:
                s.add(
                    Or(And(cell == False, alive_neighbors != 6),
                       And(cell == True, Or(alive_neighbors == 5, \
                                            alive_neighbors == 6, alive_neighbors == 7))))
 
# Recherche des solutions uniques par translation
unique_shapes = set()
max_solutions = 1000000
num_found = 0

while s.check() == sat and num_found < max_solutions:
    m = s.model()
    live_cells = get_live_cells(m)
    components = extract_components(live_cells)

    found_new = False
    for component in components:
        shape = normalize_component(component)
        if shape not in unique_shapes:
            unique_shapes.add(shape)
            found_new = True
            print(f"Structure #{len(unique_shapes)} ({len(component)} cellules) :")

            with open("spaceBarrier.txt", "a+") as f:
                ch = ""
                for x, y, z in shape:
                    ch += f"({x},{y},{z}) "
                f.write(ch+'\n')
                f.close()


    # Exclure solution actuelle
    s.add(Or([
        grid[x][y][z] != is_true(m.evaluate(grid[x][y][z]))
        for x in range(X) for y in range(Y) for z in range(Z)
    ]))
    num_found += 1

print(f"Nombre de structures uniques trouvées : {len(unique_shapes)}")

"""
with open("resultat444.txt", "w+") as f:
    for se in unique_shapes:
        ch = ""
        for x, y, z in se:
            ch += f"({x},{y},{z}) "
        f.write(ch+'\n')
    f.close()

