import pygame
import random as rd
from entity import *
from main import *

class Virus:
    def __init__(self, host=None):
        self.host = host
        self.type = "VIRUS"

    def infect(self, new_host):
        new_host.state = 1