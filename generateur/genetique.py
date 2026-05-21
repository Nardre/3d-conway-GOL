from cellule import *
from constante import *
from fonctionnement import *
from conway import *
from carte import *

def meilleur(population):
    compare = lambda carte: len(carte.cellules)
    population.sort(key=compare, reverse=True)

def mutation_ajoute(carte):
    taille = len(carte.voisins)
    choix = randint(0, taille-1)
    pos = list(carte.voisins.keys())[choix]
    carte.ajoute_cellule(*pos)

def mutation_supprime(carte):
    taille = len(carte.cellules)
    choix = randint(0, taille-1)
    pos = list(carte.cellules.keys())[choix]
    carte.supprime_cellule(*pos)


def mutation(carte, operations):
    if len(carte.cellules)==0: carte.ajoute_cellule(0, 0, 0)
    for _ in range(operations):
        choix = randint(1, 100)
        if choix>10 or len(carte.cellules)==1:
            mutation_ajoute(carte)
        else:
            mutation_supprime(carte)

def reproduction(population, k):
    taille = len(population)
    start = taille//k
    for i in range(start, taille):
        population[i].reset()
        #population[i].cellules = population[i-start].cellules.copy()
        #population[i].voisins = population[i-start].voisins.copy()

    taille = len(population)
    for carte in population[taille//k:]:
        mutation(carte, operations)

    for carte in population[taille//k:]:
        continuer = True
        visited = set()
        total = 0
        while continuer:
            total += 1
            changements, score = conway2(carte)
            if changements==0: continuer = False
            elif score in visited: continuer=False
            if total>=100: continuer=False
            #visited.add(score)

    meilleur(population)
    reproduction(population, k)

    
if __name__ == "__main__":
    n = 33
    k = 3
    operations = 100
    population = [Carte() for _ in range(n)]
    for _ in range(10000):
        genetique(population, operations, k)
        print(len(population[0].cellules), list(population[0].cellules.keys()))



