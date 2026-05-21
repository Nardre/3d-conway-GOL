from z3 import *

# Dimensions du cube
X, Y, Z = 8, 8, 8 

# Grille 3D
grid = [[[Bool(f"cell_{x}_{y}_{z}") for z in range(Z)] for y in range(Y)] for x in range(X)]

# Cellules forcées vivantes (à modifier par toi)

forced_alive = []

# Fonction pour trouver les voisins
def get_neighbors(x, y, z):
    neighbors = []
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            for dz in [-1, 0, 1]:
                if dx == dy == dz == 0:
                    continue
                nx, ny, nz = x + dx, y + dy, z + dz
                if 0 <= nx < X and 0 <= ny < Y and 0 <= nz < Z:
                    neighbors.append(grid[nx][ny][nz])
    return neighbors

# Solveur Z3
s = Solver()

for x in range(X):
    for y in range(Y):
        for z in range(Z):
            cell = grid[x][y][z]
            neighbors = get_neighbors(x, y, z)
            num_alive_neighbors = Sum([If(n, 1, 0) for n in neighbors])

            if (x, y, z) in forced_alive:
                s.add(cell == True)
                s.add(Or(num_alive_neighbors == 5, num_alive_neighbors == 6, num_alive_neighbors == 7))
            else:
                # Cellule non forcée
                if (x==0 or x==X-1 or y==0 or y==Y-1 or z==0 or z==Z-1):
                    s.add(cell == False)
                    s.add(num_alive_neighbors != 6)
                elif False and (x==3 or x==6):
                    s.add(cell == False)
                    s.add(num_alive_neighbors>6)

                elif False and ((x==4 or x==5) and y<Y-4 and y>3 and z<Z-4 and z>3):
                    s.add(cell == False)
                    s.add(num_alive_neighbors==0)
                else:
                    # Cellule libre : morte et le reste, ou vivante et stable
                    s.add(
                        Or(
                            And(cell == False, num_alive_neighbors != 6),
                            And(cell == True, Or(num_alive_neighbors == 5, num_alive_neighbors == 6, num_alive_neighbors == 7))
                        )
                    )

num_solutions = 0
max_solutions = 100000  # Pour éviter des milliards de solutions (tu peux augmenter)

solutions = [[]]
while s.check() == sat and num_solutions < max_solutions:
    m = s.model()

    for z in range(Z):
        for y in range(Y):
            for x in range(X):
                val = m.evaluate(grid[x][y][z])
                if is_true(val):
                    solutions[-1].append((x, y, z))

    print(f"found {num_solutions+1}")
    with open("resultat202020.txt", "a+") as f:
        ch = ""
        for x, y, z in solutions[-1]:
            ch += f"({x},{y},{z}) "
        f.write(ch+'\n')
        f.close()

    solutions.append([])

    # Exclusion de la solution actuelle
    block = []
    for x in range(X):
        for y in range(Y):
            for z in range(Z):
                c = grid[x][y][z]
                val = is_true(m.evaluate(c))
                block.append(c != val)
    s.add(Or(block))
    num_solutions += 1

print(f"Nombre total de solutions trouvées : {num_solutions}")

