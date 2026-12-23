import random as rd

import pygame

from btp import generer_batiments
from entity import Entity, generer_entity
from mapgen import Map
from virus import *
from graphe_evo import graphe_evolution_draw


TILE_SIZE = 4
MAP_W, MAP_H = 480, 270
REPOS = 60 * 1 #Diminué pour que la simulation aille plus vite.

class Game:
    def __init__(self):
        logo = pygame.image.load("Assets/Gugus_sains.png")
        self.screen = pygame.display.set_mode((1280, 720), pygame.RESIZABLE,)
        pygame.display.set_icon(logo)
        pygame.display.set_caption("Gugus Epidemie")
        self.clock = pygame.time.Clock()
        self.police = pygame.font.SysFont("arial", 36)
        self.jour_compteur = 0
        self.number_infected = 0
        self.evolution_L = []
        self.page = False # False = simulation / True = graphe.
        self.generer()

        #Initialise les virus :
        self.virus0 = Virus(BACTERIE0[0])

        #Pour le bouton :
        self.texte_evol = self.police.render("Voir l'évolution", True, (20, 220, 20))
        self.rect_evol = self.texte_evol.get_rect(bottomright=(self.screen.width - 10, self.screen.height - 5))
                        
    def generer(self):
        self.number_infected, self.jour_compteur = 0, 0
        Entity.instances.clear()
        self.map = Map(MAP_W, MAP_H, TILE_SIZE)
        self.jour = False
        self.attente = 0
        self.batiments = []
        self.batiments += generer_batiments(self.map, 30, "maison", 20, 20)
        self.batiments += generer_batiments(self.map, 5, "CC", 20, 20, 20)  # les CC sont plus espacés des maisons et entre eux & les 2 premiers 20 permettent de faire aller les Gugus au milieu (je ne sais pas pourquoi, c'est ton truc de ciblage Théo qui doit être faire les choses d'une certaine manière).

        generer_entity(self.batiments, 2)
        self.entity = Entity.instances
        self.total = len(self.entity)

    def update(self):
        """Logique du jeu : cycle jour/nuit, déplacements et état des Gugus."""
        self.change_daycycle()
        for a in self.entity:
            a.move(self.batiments, self.jour)
            a.update_state()  # met à jour le sprite selon l'état d'infection

    def draw(self):
        """Affichage uniquement : ne modifie rien dans la simulation."""
        monde = self.map.image.copy()
        if not self.page:
            # Chaque sprite est centré sur sa position : le centre du bâtiment pour les bâtiments,
            # et (x, y) pour les Gugus, qui visent justement le centre des bâtiments.
            for b in self.batiments:
                zone = pygame.Rect(b.rect_px(TILE_SIZE))
                monde.blit(b.sprite, b.sprite.get_rect(center=zone.center))

            for c in self.entity:
                centre = (round(c.x * TILE_SIZE), round(c.y * TILE_SIZE))
                monde.blit(c.sprite, c.sprite.get_rect(center=centre))
        else :
            graphe_evolution_draw(monde, self.total, self.evolution_L)

        texte_surface = self.police.render("Jour : " + str(self.jour_compteur), True, (255, 255, 255))
        monde.blit(texte_surface, (20, 20))
        self.screen.blit(pygame.transform.scale(monde, self.screen.get_size()), (0, 0))
        
        self.screen.blit(self.texte_evol, self.rect_evol)

    def change_daycycle(self):
        loc = self.check_allloc()
        if (loc == "maison" and not self.jour) or (loc == "CC" and self.jour):
            self.attente += 1
            if self.attente == REPOS // 2 :
                if self.jour_compteur == 1 and not self.jour: # C'est le premier jour, au crépuscule, donc on infecte.
                    self.virus0.infect(rd.choice(self.entity), self)
                else :
                    infection(self.entity, self)
                if not self.jour :
                    self.jour_compteur += 1
                
            if self.attente >= REPOS:
                self.evolution()
                self.jour = not self.jour

                self.attente = 0
        else:
            self.attente = 0

    def check_allloc(self):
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

                #Ces 2 parties sont ensembles, mettre les autres elifs avant ce message.
                elif self.rect_evol.collidepoint(pygame.mouse.get_pos()):
                        self.texte_evol = self.police.render("Voir l'évolution", True, (30, 255, 30))
                        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                            self.page = not self.page
                else: 
                    self.texte_evol = self.police.render("Voir l'évolution", True, (20, 220, 20))
                self.rect_evol = self.texte_evol.get_rect(bottomright=(self.screen.width - 10, self.screen.height - 5)) #Je le remet ici pour qu'il s'adapte à la position de l'écran.
                        
            self.update()
            self.draw()
            pygame.display.flip()
            self.clock.tick(60)

    def evolution(self):
        if(self.jour):
            self.evolution_L.append([self.jour_compteur+0.5, self.number_infected])
        else :
            self.evolution_L.append([self.jour_compteur, self.number_infected])


if __name__ == "__main__":
    pygame.init()
    Game().run()
    pygame.quit()
