from .. import Pokemon

class Pikachu(Pokemon):
    def __init__(self, name):
        super().__init__(name, "electric")
        self.energy = 50

    def special_attack(self):
        return super().special_attack(normal, special, energy, miner)
    
    def impactTrueno (self):
        if self.energy >= 20:
            print(f"Se uso ImpactTrueno")
            self.energy -= 20
    
    def level_up(self):
        super().level_up()
        self.energy = 50