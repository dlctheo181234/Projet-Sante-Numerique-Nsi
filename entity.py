import pygame
import numpy
import random as rd

class Entity: # J'ai commenté tout ce qui suit parceque je ne savais à quoi ça servait.
    #id: str
    #type: str
    #effects: list
    #currentage: int
    #maxage: int
    def __init__(self, x, y):
        self.x = x 
        self.y = y
        self.couleur = (100, 150, 200)
        self.clock = rd.randint(1,60)

    def move(self, batiments):
        self.clock -= 1
        if self.clock == 0:
            bat = batiments[rd.randint(0, len(batiments))]  
            self.x, self.y = bat.x, bat.y
            self.clock = rd.randint(1,60)


def generer_entity(Plu, densite = 1): # Pour générer les entités.
    entity_list = []
    for i in range (len(Plu)):
        if Plu[i].type == "maison" :
            for _ in range(0,densite):        
                x = Plu[i].x + Plu[i].w/2
                y = Plu[i].y + Plu[i].h/2

                a = Entity(x, y)
                entity_list.append(a)
    return entity_list

