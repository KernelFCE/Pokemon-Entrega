from abc import ABC,abstractmethod

class Pokemon(ABC):

    def __init__(self,name, typer):
        self.name =  name
        self.level =  5
        self.hp =  100
        self.typer =  typer
    
    # Subir de nivel
    def level_up(self):
        self.level += 1

    # atacar
    def attack(self):
        print(f"{self.name} hiso un ataque basico")

    # verifica si esta vivo    
    def is_life (self):
        return self.hp > 0

    # Metodo personalizado para el ataque especial 
    @abstractmethod
    def special_attack(self):
        pass

    # Visualizar los stats del pokemon
    def __str__ (self):
        return f"{self.name}\n level:{self.level}\n hp:{self.hp}\n tipo:{self.typer}"