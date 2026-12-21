from __future__ import annotations

from typing import TYPE_CHECKING

from entity import SAIN

# Ces imports ne servent qu'aux annotations de type : ils ne sont pas exécutés,
# ce qui évite l'import circulaire main -> virus -> main.
if TYPE_CHECKING:
    from entity import Entity
    from main import Game

REPOS = 300

class Virus:
    def __init__(self, contamination_multiplier=1, contamination_probability=0.5, type="base", host=None):
        self.cont_mult = contamination_multiplier #how many people in each contamination cycle will be infected.
        self.cont_prob = contamination_probability #how likely the cotamination cycle will be triggered.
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


def infection(L_entity):
 return    