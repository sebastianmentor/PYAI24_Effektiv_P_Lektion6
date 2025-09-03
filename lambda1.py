from dataclasses import dataclass

@dataclass
class Player:
    Name:str
    Goals: int
    Assists: int

lista = [Player("Stefan",12,22), Player("Mats",11,99), Player("Foppa",11,77)]

lista.sort(key=lambda p: p.Goals + p.Assists, reverse=True)

print(lista)

add = lambda x,y: x + y

print(add(4, 6))