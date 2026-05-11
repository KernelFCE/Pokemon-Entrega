from abc import ABC,abstractmethod

class Pokemon(ABC):

    def __init__(self,name, typer):
        self.name =  name
        self.level =  5
        self.hp =  100
        self.typer =  Pokemon.elements[typer]
    
    def level_up(self):
        self.level += 1

    def attack(self):
        print(f"{self.name} hiso un ataque basico")
        
    def is_life (self):
        return self.hp > 0
        
    @abstractmethod
    def special_attack(self):
        pass

    def view (self):
        print(f"{self.name}\n level:{self.level}\n hp:{self.hp}\n tipo:{self.element}")