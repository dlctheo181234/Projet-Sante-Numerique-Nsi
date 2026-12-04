import pygame
import numpy
import random as rd
import math



class Entity: # J'ai commenté tout ce qui suit parceque je ne savais à quoi ça servait.
    #id: str
    #type: str
    #effects: list
    #currentage: int
    #maxage: int
    def __init__(self, x, y, property):
        self.x = x 
        self.y = y
        self.couleur = (100, 150, 200)
        self.clock = 60
        self.target = None
        self.speed = 2
        self.clock_interval = (60, 600)
        self.currentloc = None
        self.property = property

    def __str__(self):
        return f"{self.x}, {self.y}, {self.target}, {self.property}"

    def reset_clock(self):
        self.clock = rd.randint(*self.clock_interval)

    def move(self, batiments):
        self.clock -= 1
        if self.clock == 0:
            self.target = batiments[rd.randint(0, len(batiments)-1)]
            self.clock = rd.randint(*self.clock_interval)
        if self.target is not None:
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