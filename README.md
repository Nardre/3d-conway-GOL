# 3D Conway's Game of Life

Interactive simulation of Conway's Game of Life in **3 dimensions**, with real-time 3D rendering and tools for finding stable structures using a SAT solver.

**[Presentation here](https://nardre.com/Tipe/Conway-Game-of-life-in-3D)**

![Python](https://img.shields.io/badge/Python-3.12-blue) ![Raylib](https://img.shields.io/badge/Raylib-5.5-green)

## How it works

The classic Game of Life is extended to 3D with a neighborhood of 26 cells (3×3×3 cube minus the center). The rules are configurable as **(EL, EU, FL, FU)** :

| Parameter | Meaning |
|---|---|
| `EL` / `EU` | Neighbor count bounds for a cell to **survive** |
| `FL` / `FU` | Neighbor count bounds for a dead cell to **be born** |

Default rule: `(5, 7, 6, 6)`.

### Optimization
The simulation only iterates over cells **modified since the last generation** (`updates_cellules`, `updates_voisins`), allowing thousands of cells to be simulated in real time.

## Installation

```bash
# Dependencies
pip install raylib

# Optional — for structure search with Z3
pip install z3-solver
```

## Usage

```bash
python3 main.py
```

## Controls

| Key | Action |
|---|---|
| `W` `A` `S` `D` | Move |
| `Space` / `Ctrl` | Move up / down |
| `Shift` | Sprint |
| `Left click` | Add a cell |
| `Right click` | Remove a cell |
| `B` / `N` | Next generation (once / continuously) |
| `R` | Reset |
| `V` | Spawn a random primordial soup |
| `C` | Spawn a space barrier |
| `U` | Create a wall (enter coordinates in terminal) |
| `Y` | Mark/unmark a forbidden cell |
| `I` | Developer mode (shows neighbors and states) |
| `H` | Save current state to a preset file |
| `K` / `L` | Capture / release cursor |

## Structure

| File | Role |
|---|---|
| `main.py` | Entry point, main loop |
| `carte.py` | 3D grid, cell addition/removal |
| `conway.py` | Generation logic |
| `cellule.py` | Cell class |
| `fonctionnement.py` | 3D rendering, presets, editing tools |
| `joueur.py` | Camera movement |
| `constante.py` | Physics and camera constants |
| `door.py` | Stable structure search via Z3 SAT solver |
| `calcul.py` | Simulation performance benchmark |

## Structure search (Z3)

`door.py` uses the **Z3** SAT solver to automatically find stable configurations based on the survival/birth rules. Results are exported to `.txt` files and can be loaded into the simulation via `Z3_displayer`.

