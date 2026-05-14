from abc import ABC,abstractmethod
from random import randint
from .element import is_Efective as is_eft

class Pokemon(ABC):

    def __init__(self,name, typer):
        self.name =  name
        self.level =  randint(1,10)
        self.hp =  randint(80,120)
        self.power = self.level * 5 + randint(5,15)
        self.typer =  typer
    
    # Subir de nivel
    def level_up(self):
        self.level += 1
        self.power += 5

    # atacar: lanza un ataque y luego lo resive otro
    def attack(self, other):
        print(f"{self.name} hiso un ataque basico")
        damage = 1
        if not is_eft(self.typer,other.typer) == 0:
            damage = 1.5 if is_eft(self.typer,other.typer) == 1 else 0.5
        other.recibe(self.power * damage)

        if not other.is_life():
            self.level_up()
    
    # Rescibe el ataque
    def recibe (self, power):
        self.hp -= power
        if not self.is_life():
            print("pokemon debilitado")

    # verifica si esta vivo    
    def is_life (self):
        return self.hp > 0

    # Metodo personalizado para el ataque especial 
    @abstractmethod
    def special_attack(self,energy):
        pass

    # Visualizar los stats del pokemon
    def __str__ (self):
        return f"{self.name}\n level:{self.level}\n hp:{self.hp}\n Ataque:{self.power}\n tipo:{self.typer}"