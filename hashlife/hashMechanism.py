from constantes import *
from quadTree import *

class hashMechanism:
    def __init__(self, rules):
        self.hash = {}
        self.id = 0
        self.resultats = {}
        self.rules = rules

    def add_hash(self, qt_id):
        if qt_id in self.hash: return
        self.hash[qt_id] = self.id
        self.hash[self.id] = qt_id
        self.id += 1

    def add_resultats(self, qt_id, res_id):
        if qt_id in self.resultats: return
        self.resultats[qt_id] = res_id

    def init2x2x2(self):
        # calcule de la prochaine generation pour tous les quadrants de taille 1
        for n in range(257):
            quadrants = [1 if n&(1<<i) else 0 for i in range(8)]
            qt_id = (1, *quadrants)
            self.add_hash(qt_id)

            qt = self.hash[qt_id]
            res = self.conway2x2x2(qt)
            res_id = self.hash[res]
            res_taille = res_id[0]
            res_quadrants = res_id[1:]

            self.add_resultats(qt, res)


    def conway2x2x2(self, qt):
        EL, EU, FL, FU = self.rules
        qt_id = self.hash[qt]
        qt_taille = qt_id[0]
        qt_quadrants = qt_id[1:]
        quadrants = []
        for quadrant in qt_quadrants:
            # compte le nombre de voisins
            total = sum(qt_quadrants)

            # mort
            if quadrant==0:
                if FL<=total<=FU: quadrants.append(1)
                else: quadrants.append(0)

            # en vie
            elif quadrant==1:
                total -= 1
                if EL<=total<=EU: quadrants.append(1)
                else: quadrants.append(0)

        res_id = (1, *quadrants)
        self.add_hash(res_id)
        return self.hash[res_id]


