# Aqui estara los entrenedadores
from . import Pokemon

class Trainer:
    def __init__(self, name: str, pokms: list[Pokemon]):
        self.name = name
        self.pokms = pokms