# Aqui estara los entrenedadores
from . import Pokemon

class Trainer:
    def __init__(self, name: str, pokms: list[Pokemon]):
        self.name = name
        self.pokms = pokms

    # Lanza un pokemon
    def go (self):
        # Verifica si tienes almenos un pokemon vivo
        for p in self.pokms:
            if p.is_life():
                break
        else:
            return None
        
        #hace que elijas a un pokemon
        for index, p in enumerate(self.pokms):
            print(f"({index}){p.name}")
        while True:
            try:
                p1 = int(input("Elije tu pokemon"))
            except ValueError():
                print("Valor equivocado")
            else:
                return self.pokms[p1]