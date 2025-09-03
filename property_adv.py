class Person:
    def __init__(self, name, age):
        self._name = name          # "backing field"
        self._age = None
        self.age = age             # går via settern nedan

    @property
    def age(self) -> int:
        """Ålder i hela år."""
        return self._age

    @age.setter
    def age(self, value: int) -> None:
        if not isinstance(value, int):
            raise TypeError("age måste vara int")
        if value < 0:
            raise ValueError("age kan inte vara negativ")
        self._age = value

    @age.deleter
    def age(self) -> None:
        # Exempel: sätt till okänt läge i stället för att ta bort fältet
        self._age = None

p1 = Person("Sebbe", 10)
p1.age = 23
print(p1.age)