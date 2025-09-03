class Temperatur:
    def __init__(self, celsius: float):
        self._celsius = float(celsius)

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, v: float) -> None:
        v = float(v)
        if v < -273.15:
            raise ValueError("Under absoluta nollpunkten")
        self._celsius = v

    @property
    def fahrenheit(self) -> float:
        # read-only vy
        return self._celsius * 9/5 + 32
    
    def get_farenheit(self) ->float:
        return self._celsius * 9/5 + 32
    
sensor_value = Temperatur(21.5)
print(sensor_value.celsius)
print(sensor_value.fahrenheit)
print(sensor_value.get_farenheit())
