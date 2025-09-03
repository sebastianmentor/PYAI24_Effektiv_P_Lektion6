class Player:

    def __init__(self, jersy:int):
        self._jersy = jersy

    def setter(self, jersy:int):
        if jersy < 1:
            raise ValueError("Cant have negative jersy")

p1 = Player(45)
print(p1._jersy)
#p1.setter(-34)

####################3
class House:
	def __init__(self, price):
		self._price = price

	@property
	def price(self):
		return self._price
	
	@price.setter
	def price(self, new_price):
		if new_price > 0 and isinstance(new_price, float):
			self._price = new_price
		else:
			print("Please enter a valid price")
      
cottage = House(50000.0)
print(cottage.price)
cottage.price = 40000.0
print(cottage.price)
