import pygame
import numpy
import random as rd
import math

TILE_SIZE = 4  # même valeur que dans main.py
ESPACE = 5     # écart entre deux Gugus, en cases (5 cases = 20 px = taille d'un Gugus)

#State of infection in Gugus :
SAIN = 0
INFECTED = 1 
MORT = 2
GUERIR = 3

def position_place(batiment, place):
    """Position (en cases) de la place n° `place` : on remplit le bâtiment ligne par ligne,
    de gauche à droite, en partant du coin haut-gauche de son sprite."""
    larg = batiment.sprite.get_width() / TILE_SIZE
    haut = batiment.sprite.get_height() / TILE_SIZE
    par_ligne = max(1, int(larg // ESPACE))
    col, ligne = place % par_ligne, place // par_ligne
    x0 = batiment.x + batiment.w/2 - larg/2 + ESPACE/2
    y0 = batiment.y + batiment.h/2 - haut/2 + ESPACE/2
    return x0 + col*ESPACE, y0 + ligne*ESPACE


class Entity:
    def __init__(self, x, y, property):
        self.x = x 
        self.y = y
        #self.couleur = (100, 150, 200)
        self.clock = 60
        self.target = None
        self.speed = 2
        self.currentloc = property
        self.property = property
        self.state = SAIN
        self.place = 0  # numéro de sa place quand il est dans un bâtiment

        image_spr = pygame.image.load("Assets/Gugus_sains.png").convert_alpha()
        image_spr = pygame.transform.scale(image_spr, (25, 25)) #On modifie la taille des Gugus ici.
        self.sprite = image_spr

    def __str__(self):
        return f"{self.x}, {self.y}, {self.target}, {self.property}, {self.currentloc}"

    def move(self, batiments, daycycle):
        if self.target is None:
            if daycycle and (self.currentloc is None or self.currentloc.type != "CC"):
                cc = [b for b in batiments if b.type == "CC"]
                if cc:
                    self.target = rd.choice(cc)
            elif not daycycle and self.currentloc is not self.property:
                self.target = self.property

        if self.target is not None:
            if self.currentloc is not None and self in self.currentloc.workers:
                self.currentloc.workers.remove(self)  # on libère sa place
            self.currentloc = None
            dx = (self.target.x + self.target.w/2) - self.x
            dy = (self.target.y + self.target.h/2) - self.y
            distance = math.hypot(dx, dy)
            if distance > self.speed:
                self.x += (dx / distance) * self.speed
                self.y += (dy / distance) * self.speed
            else:
                prises = {g.place for g in self.target.workers}
                self.place = 0
                while self.place in prises:
                    self.place += 1
                self.x, self.y = position_place(self.target, self.place)
                self.target.workers.append(self)
                self.currentloc = self.target
                self.target = None
                


def generer_entity(Plu, densite = 1): # Pour générer les entités.
    entity_list = []
    for i in range (len(Plu)): # PLU = plan local d'urbanisme
        if Plu[i].type == "maison" :
            for _ in range(0,densite):        
                x = Plu[i].x + Plu[i].w/2
                y = Plu[i].y + Plu[i].h/2

                a = Entity(x, y, Plu[i])
                entity_list.append(a)
    return entity_list