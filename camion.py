# Proyecto Final POO - Paralelo Vespertino (GIG-S-VE-3-5)
# Grupo 4 - Parqueadero / Estacionamiento
# Integrantes:
#   - Scarlett Melissa Jacome Molestina
#   - Emily Andreina Díaz Rivera
#   - Domenica Mayeisi Reyes Moran
#   - Briggitte Elizabeth Saltos Román

from vehiculo import Vehiculo


class Camion(Vehiculo):
    """Camión: $2.00 por hora + $0.50 por hora por cada tonelada de carga. Máximo diario $25.00."""

    TARIFA_HORA = 2.00
    RECARGO_TONELADA = 0.50
    TOPE_DIARIO = 25.00

    def __init__(self, placa, marca, horas_estacionado, toneladas):
        super().__init__(placa, marca, horas_estacionado)
        self.__toneladas = None
        self.toneladas = toneladas

    @property
    def toneladas(self):
        return self.__toneladas

    @toneladas.setter
    def toneladas(self, valor):
        if valor <= 0:
            raise ValueError("Las toneladas deben ser mayores a 0.")
        self.__toneladas = valor

    def tipo(self):
        return "Camión"

    def calcular_tarifa(self):  # override
        por_hora = self.TARIFA_HORA + self.toneladas * self.RECARGO_TONELADA
        dias, resto = divmod(self.horas_cobradas(), 24)
        total = dias * self.TOPE_DIARIO + min(resto * por_hora, self.TOPE_DIARIO)
        return round(total, 2)
