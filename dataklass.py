class Customer:
    def __init__(self, namn:str, personnummer: str):
        self.Namn = namn
        self.Personnummer = personnummer

    def __eq__(self, value):
        if not isinstance(value, Customer):
            raise ValueError("Not a customer")
        
        return self.Namn == value.Namn and self.Personnummer == value.Personnummer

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
