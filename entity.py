import pygame
import numpy
import random as rd
import math
import main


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
        self.is_at_work=False

        image_spr = pygame.image.load("Assets/Gugus_sains.png").convert_alpha()
        image_spr = pygame.transform.scale(image_spr, (20, 20)) #On modifie la taille des Gugus ici.
        self.sprite = image_spr

    def __str__(self):
        return f"{self.x}, {self.y}, {self.target}, {self.property}, {self.currentloc}"

    def move(self, batiments, daycycle):
        if daycycle and self.target is None:
            self.target = batiments[rd.randint(0, len(batiments)-1)]
            if self.is_at_work:
                while self.target.type=="CC":
                    self.target = batiments[rd.randint(0, len(batiments)-1)]
            else:
                while self.target.type=="maison":
                    self.target = batiments[rd.randint(0, len(batiments)-1)]
                
        if self.target is not None:
            self.currentloc = None
            dx = (self.target.x + self.target.w/2) - self.x
            dy = (self.target.y + self.target.h/2) - self.y
            distance = math.hypot(dx, dy)
            if distance > self.speed:
                self.x += (dx / distance) * self.speed
                self.y += (dy / distance) * self.speed
            else:
                # Arrivé à destination
                self.x = float(self.target.x + self.target.w/2)
                self.y = float(self.target.y + self.target.h/2)
                self.currentloc = self.target
                self.target = None
                


def generer_entity(Plu, densite = 1): # Pour générer les entités.
    entity_list = []
    for i in range (len(Plu)):
        if Plu[i].type == "maison" :
            for _ in range(0,densite):        
                x = Plu[i].x + Plu[i].w/2
                y = Plu[i].y + Plu[i].h/2

                a = Entity(x, y, Plu[i])
                entity_list.append(a)
    return entity_list