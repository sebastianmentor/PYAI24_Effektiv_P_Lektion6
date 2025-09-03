from dataclasses import dataclass

@dataclass
class Customer:
    Namn :str
    Personnummer: str

    # def get_age(self) -> int:
    #     # beräknar ålder
    #     return 23


def getCustomer(id:int):
    if id == 1:
        return Customer("Stefan", "19720803-1111")        
    if id == 2:
        return Customer("Stefan", "19550111-1111")        
    if id == 3:
        return Customer("Nisse", "19560111-1111")        


#Från
c = getCustomer(1)
#Till
c2 = getCustomer(1)

if c == c2:
    print("Samma ju")

# print(c.get_age())
print(c)
