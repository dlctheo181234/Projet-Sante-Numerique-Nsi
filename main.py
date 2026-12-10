import pygame

from btp import generer_batiments
from entity import Entity, generer_entity
from mapgen import Map

TILE_SIZE = 4
MAP_W, MAP_H = 480, 270
REPOS = 60 * 5


class Game:
    def __init__(self):
        logo = pygame.image.load("Assets/Gugus_sains.png")
        self.screen = pygame.display.set_mode(
            (1280, 720),
            pygame.RESIZABLE,
        )
        pygame.display.set_icon(logo)
        pygame.display.set_caption("Gugus Epidemie")
        self.clock = pygame.time.Clock()
        self.jour_compteur = 0
        self.number_infected = 0
        self.generer()

    def generer(self):
        self.map = Map(MAP_W, MAP_H, TILE_SIZE)
        self.jour = False
        self.attente = 0
        self.batiments = []
        self.batiments += generer_batiments(self.map, 30, "maison", 20, 20)
        self.batiments += generer_batiments(
            self.map, 5, "CC", 20, 20, 20
        )  # les CC sont plus espacés des maisons et entre eux & les 2 premiers 20 permettent de faire aller les Gugus au milieu (je ne sais pas pourquoi, c'est ton truc de ciblage Théo qui doit être faire les choses d'une certaine manière).

        self.entity = []
        self.entity += generer_entity(self.batiments, 2)
        self.entity[0].state = 1

    def draw(self):
        monde = self.map.image.copy()
        # Met à jour l'état des entités (et donc leur sprite) :
        for a in self.entity :
            a._update_state()

        # Chaque sprite est centré sur sa position : le centre du bâtiment pour les bâtiments,
        # et (x, y) pour les Gugus, qui visent justement le centre des bâtiments.
        for b in self.batiments:
            zone = pygame.Rect(b.rect_px(TILE_SIZE))
            monde.blit(b.sprite, b.sprite.get_rect(center=zone.center))

        for c in self.entity:
            centre = (round(c.x * TILE_SIZE), round(c.y * TILE_SIZE))
            monde.blit(c.sprite, c.sprite.get_rect(center=centre))

        for a in self.entity:
            Entity.move(a, self.batiments, self.jour)

        police = pygame.font.SysFont("arial", 36)
        texte_surface = police.render("Jour : " + str(self.jour_compteur), True, (255, 255, 255))

        monde.blit(texte_surface, (20, 20))
        pygame.display.flip()

        self.screen.blit(pygame.transform.scale(monde, self.screen.get_size()), (0, 0))

    def change_daycycle(self):
        loc = self.check_currentloc()
        if (loc == "maison" and not self.jour) or (loc == "CC" and self.jour):
            self.attente += 1
            if self.attente == REPOS // 2 and not self.jour:
                self.jour_compteur += 1
            if self.attente >= REPOS:
                self.jour = not self.jour
                self.attente = 0
        else:
            self.attente = 0

    def check_currentloc(self):
        if all(e.currentloc is e.property for e in self.entity):
            return "maison"
        if all(e.currentloc is not None and e.currentloc.type == "CC" for e in self.entity):
            return "CC"
        return None

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    self.generer()
            self.change_daycycle()
            self.draw()
            pygame.display.flip()
            self.clock.tick(60)


if __name__ == "__main__":
    pygame.init()
    Game().run()
    pygame.quit()
