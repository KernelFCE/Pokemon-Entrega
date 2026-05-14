# Aqui estara los entrenedadores
from . import Pokemon

class Trainer:
    def __init__(self, name: str, pokms: list[Pokemon]):
        self.name = name
        self.pokms = pokms
        # pokemon actual
        self.pokm = pokms[0]

    # Lanza un pokemon
    def go (self):
        # Verifica si tienes almenos un pokemon vivo
        if not self.is_team_life():
            print("ya no tienes integrantes")
            return None
        #hace que elijas a un pokemon
        for index, p in enumerate(self.pokms):
            # descarta al pokemon debilitado
            if not p.is_life():
                continue
            print(f"({index}){p.name}")
        while True:
            try:
                p1 = int(input("Elije tu pokemon"))
            except ValueError():
                print("Valor equivocado")
            else:
                self.pokm = self.pokms[p1]
                break

    # verifica si tiene al menos alguien vivo
    def is_team_life (self):
        for p in self.pokms:
            if p.is_life():
                return True
        else:
            return False
    
    def view_team (self):
        for index, p in enumerate(self.pokms):
            print(f"pokemon:{index} -> {p}")

    def action(self):
        while True:
            act = input("(n)normal||(s)special")
            if not act in ("n","s"):
                print("invalido")
                continue
            break
        if act == "n":
            self.pokm.attack()
        else:
            self.pokm.special_attack()
