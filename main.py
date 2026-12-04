import pygame
from btp import generer_batiments
from entity import *
from mapgen import Map

TILE_SIZE = 4
MAP_W, MAP_H = 480, 270  # en cases -> 1920 x 1080 pixels
REPOS = 60*5

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((1280, 720), pygame.RESIZABLE)
        pygame.display.set_caption("TEST EPIDEMIE")
        self.clock = pygame.time.Clock()
        self.generer()

    def generer(self):
        self.map = Map(MAP_W, MAP_H, TILE_SIZE)
        self.jour = False
        self.batiments = []
        self.batiments += generer_batiments(self.map, 30, "maison", 8, 6)
        self.batiments += generer_batiments(self.map, 5, "CC", 20, 14, 20) # les CC sont plus espacés des maisons et entre eux.

        self.entity = []
        self.entity += generer_entity(self.batiments, 1)

    def draw(self):
        monde = self.map.image.copy()
        
        for b in self.batiments:
            pygame.draw.rect(monde, b.couleur, b.rect_px(TILE_SIZE))
        for c in self.entity:
            pygame.draw.circle(monde, c.couleur, (c.x*TILE_SIZE, c.y*TILE_SIZE), 6) # 6 c'est le rayon des entités Théo, hein.
        
        self.screen.blit(pygame.transform.scale(monde, self.screen.get_size()), (0, 0))
        for a in self.entity:
            Entity.move(a, self.batiments, self.jour)

    def change_daycycle(self):
        if self.check_currentloc()==0:
            return False
        elif self.check_currentloc()==1:
            self.jour=True
        elif self.check_currentloc()==2:
            self.jour=False

    def check_currentloc(self):
        allhome=False
        allwork=False
        for i in self.entity:
            if i.currentloc is None:
                return 0
            else:
                if i.currentloc.type == "maison":
                    allhome=True
                else:
                    allhome=False
        if allhome:
            return 1
        else:
            return 2
    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    self.generer()
            self.change_daycycle()
            print(self.jour)
            self.draw()
            pygame.display.flip()
            self.clock.tick(60)


if __name__ == "__main__":
    pygame.init()
    Game().run()
    pygame.quit()
