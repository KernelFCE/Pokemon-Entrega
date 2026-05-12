# Aqui se Tendra la logica del campo

from .. import Pokemon, Trainer

class Campo:
    def __init__(self, duel: tuple[Trainer,Trainer], fighters: list[Pokemon,Pokemon]):
        self.duel = duel
        self.fighters = fighters

    def action(self):
        print(f"{self.duel[0].name} vs {self.duel[1].name}")