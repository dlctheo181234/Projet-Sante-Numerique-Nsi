from __future__ import annotations

from typing import TYPE_CHECKING

from entity import SAIN

# Ces imports ne servent qu'aux annotations de type : ils ne sont pas exécutés,
# ce qui évite l'import circulaire main -> virus -> main.
if TYPE_CHECKING:
    from entity import Entity
    from main import Game


class Virus:
    def __init__(self, host=None):
        self.host = host
        self.type = "VIRUS"

    def infect(self, new_host: Entity, game: Game) -> bool:
        """Infecte new_host s'il est sain. Renvoie True si l'infection a eu lieu."""
        if new_host.state != SAIN:
            return False
        new_host.infect(self)
        game.number_infected += 1
        return True
