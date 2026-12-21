import math
import typing
import pygame
import random as rd

TILE_SIZE = 4  # même valeur que dans main.py
ESPACE = 5  # écart entre deux Gugus, en cases (5 cases = 20 px = taille d'un Gugus)

# State of infection in Gugus :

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
    x0 = batiment.x + batiment.w / 2 - larg / 2 + ESPACE / 2
    y0 = batiment.y + batiment.h / 2 - haut / 2 + ESPACE / 2
    return x0 + col * ESPACE, y0 + ligne * ESPACE


class Entity:
    instances: typing.ClassVar[list] = []

    def __init__(self, x, y, property):
        Entity.instances.append(self)
        self.x = x
        self.y = y
        # self.couleur = (100, 150, 200)
        self.clock = 60
        self.target = None
        self.speed = 2
        self.currentloc = property
        self.property = property
        self.state = SAIN
        self.place = 0  # numéro de sa place quand il est dans un bâtiment

        # Pour les sprites :
        self.spr_sain = pygame.image.load("Assets/Gugus_sains.png").convert_alpha()
        self.spr_sain = pygame.transform.scale(self.spr_sain, (25, 25))  # On modifie la taille des Gugus ici.
        self.spr_infected = pygame.image.load("Assets/Gugus_infected.png").convert_alpha()
        self.spr_infected = pygame.transform.scale(self.spr_infected, (25, 25))  # On modifie la taille des Gugus ici.

        self.L_spr = [
            self.spr_sain,
            self.spr_infected,
        ]  # L'index des var. correspond au numéro de la macro dont l'état est associé au sprite.L'index des var. correspond au numéro de la macro dont l'état est associé au sprite.

        self.sprite = self.L_spr[0]

    def __str__(self):
        return f"{self.x}, {self.y}, {self.target}, {self.property}, {self.currentloc}"

    def infect(self, virus=None):
        self.state = INFECTED
        self.virus = virus  # l'objet Virus qui l'a infecté (None pour le patient zéro) 

    def move(self, batiments, daycycle):
        if self.target is None:
            self.target = self._choisir_cible(batiments, daycycle)
        if self.target is None:
            return  # déjà au bon endroit (ou aucun CC disponible)

        self._quitter_lieu()
        if self._goto(self.target):
            self._entrer(self.target)

    def _choisir_cible(self, batiments, daycycle):
        """Renvoie le batiment à rejoindre, ou None si le GUGUS est déjà au bon endroit"""
        if daycycle:
            if getattr(self.currentloc, "type", None) == "CC":
                return None
            cc = [b for b in batiments if b.type == "CC"]
            return rd.choice(cc) if cc else None
        return None if self.currentloc is self.property else self.property

    def _quitter_lieu(self):
        lieu = self.currentloc
        if lieu is not None and self in lieu.workers:
            lieu.workers.remove(self)  # on libère sa place
        self.currentloc = None

    def _goto(self, batiment):
        dx = batiment.x + batiment.w / 2 - self.x
        dy = batiment.y + batiment.h / 2 - self.y
        distance = math.hypot(dx, dy)
        if distance <= self.speed:
            return True
        self.x += dx / distance * self.speed
        self.y += dy / distance * self.speed
        return False

    def _entrer(self, batiment):
        prises = {g.place for g in batiment.workers}
        self.place = min(
            set(range(len(prises) + 1)) - prises
        )  # plus petit indice libre set() ensemble pad repetition pas d'ordre
        self.x, self.y = position_place(batiment, self.place)
        batiment.workers.append(self)
        self.currentloc = batiment
        self.target = None

    def update_state(self):
        self.sprite = self.L_spr[self.state]

    @classmethod
    def get_attribute_of_all_instances(cls, attribute: str) -> list[int | str | object]:
        if not isinstance(attribute, str) or not attribute:
            raise ValueError("Attribute Name must not be an empty string")
        if attribute.startswith("_"):
            raise PermissionError(f"Acces to private attribute in not allowed : {attribute}")
        return [getattr(instance, attribute) for instance in cls.instances if hasattr(instance, attribute)]


def generer_entity(plu, densite=1) -> None:
    for maison in plu:
        if maison.type == "maison":
            for _ in range(densite):
                gugus = Entity(maison.x, maison.y, maison)
                gugus._entrer(maison)  # lui donne une place libre + l'inscrit dans maison.workers
