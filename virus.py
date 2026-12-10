from entity import Entity
from main import Game


class Virus:
    def __init__(self, host=None):
        self.host = host
        self.type = "VIRUS"

    def infect(self, new_host: Entity, game: Game):
        new_host.infect(self.type)
        game.number_infected += 1
