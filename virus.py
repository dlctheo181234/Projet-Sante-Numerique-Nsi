from __future__ import annotations
import random as rd
from typing import TYPE_CHECKING

from entity import SAIN

# Ces imports ne servent qu'aux annotations de type : ils ne sont pas exécutés,
# ce qui évite l'import circulaire main -> virus -> main.
if TYPE_CHECKING:
    from entity import Entity
    from main import Game

REPOS = 300
#Taux de transmission, [rajouter des params. après]
BACTERIE0 = [0.1]

class Virus:
    def __init__(self, contamination_probability=0.5, type="base", host=None):
        self.C_proba = contamination_probability #Taux de transmission 
        self.host = host
        self.type = type
        match type:
            case "Base":
                self.life_time=4*REPOS


    def infect(self, new_host: Entity, game: Game) -> bool:
        """Infecte new_host s'il est sain. Renvoie True si l'infection a eu lieu."""
        if new_host.state != SAIN:
            return False
        new_host.infect(self)
        game.number_infected += 1
        return True


def infection(L_entity, Game):
    """Vérifie l'ensemble des virus effectifs et simule les contaminations."""
    for i in L_entity :
        if i.virus != None: #Si déjà infecté par un virus.
            bat = i.currentloc
            for j in bat.workers: #Regarde tout ceux ce trouvant dans le même bâtiment, pour éventuellement les infecter.
                print(j)
                if j is i :
                    print("je suis moi")
                    continue
                elif rd.randint(0, 100)/100 <= i.virus.C_proba: #Je ne sais pas pourquoi, mais rd.random(1) ne marchait pas.
                    i.virus.infect(j, Game)
