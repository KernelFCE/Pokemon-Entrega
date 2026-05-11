from pokemon import Pokemon

class Pikachu(Pokemon):
    def __init__(self, name):
        super().__init__(name, "electric")
        self.energy = 50