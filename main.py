from dataclasses import dataclass

@dataclass
class Player:
    Name:str
    Goals: int
    Assists: int
    

lista = [Player("Stefan",12,22), 
         Player("Mats",11,99), 
         Player("Foppa",11,77),
         Player("Stefan",12,22)]

def sortFunc(p:Player):
    return p.Goals + p.Assists

p1 = lista[0]
p2 = lista[-1]

print(f"{p1 is p2 =}")

print(f"{lista[0]==lista[-1]}, {id(lista[0])}, {id(lista[-1])}")

lista.sort(key=sortFunc, reverse=True)
print(lista)
