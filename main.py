import pygame
from btp import *
from entity import *
from mapgen import Map
import random as rd

TILE_SIZE = 4
MAP_W, MAP_H = 480, 270  # en cases -> 1920 x 1080 pixels
REPOS = 60*5

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((1280, 720), pygame.RESIZABLE)
        pygame.display.set_caption("Gugus Epidemie")
        self.clock = pygame.time.Clock()
        self.generer()

    def generer(self):
        self.map = Map(MAP_W, MAP_H, TILE_SIZE)
        self.jour = False
        self.batiments = []
        self.batiments += generer_batiments(self.map, 30, "maison", 20, 20)
        self.batiments += generer_batiments(self.map, 5, "CC", 20, 20, 20) # les CC sont plus espacés des maisons et entre eux & les 2 premiers 20 permettent de faire aller les Gugus au milieu (je ne sais pas pourquoi, c'est ton truc de ciblage Théo qui doit être faire les choses d'une certaine manière).

        self.entity = []
        self.entity += generer_entity(self.batiments, 1)

    def draw(self):
        monde = self.map.image.copy()
        
        for b in self.batiments:
            monde.blit(b.sprite, (b.rect_px(TILE_SIZE))) 

        for c in self.entity:
            monde.blit(c.sprite, (c.x * TILE_SIZE, c.y * TILE_SIZE, 5, 5)) # On évite de toucher aux 5 ici, je ne sais pas à quoi il correspond, je crois que ça aura une influence sur les collisions après, mais pas sûr.
        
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
            #print(self.jour)
            self.draw()
            pygame.display.flip()
            self.clock.tick(60)


if __name__ == "__main__":
    pygame.init()
    Game().run()
    pygame.quit()
