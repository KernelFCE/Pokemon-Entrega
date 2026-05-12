# Aqui estara los entrenedadores
try:
    from pokemon import Pokemon
except ModuleNotFoundError:
    from src.pokemon import Pokemon

class Trainer:
    def __init__(self, name: str, pokms: list[Pokemon]):
        self.name = name
        self.pokms = pokms