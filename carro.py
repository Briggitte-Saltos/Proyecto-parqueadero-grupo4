# Proyecto Final POO - Paralelo Vespertino (GIG-S-VE-3-5)
# Grupo 4 - Parqueadero / Estacionamiento
# Integrantes:
#   - Scarlett Melissa Jacome Molestina
#   - Emily Andreina Díaz Rivera
#   - Domenica Mayeisi Reyes Moran
#   - Briggitte Elizabeth Saltos Román

from vehiculo import Vehiculo


class Carro(Vehiculo):
    """Carro: $1.00 por hora, máximo diario $8.00. 10% de descuento a clientes frecuentes."""

    TARIFA_HORA = 1.00
    TOPE_DIARIO = 8.00
    DESCUENTO_FRECUENTE = 0.10

    def __init__(self, placa, marca, horas_estacionado, cliente_frecuente=False):
        super().__init__(placa, marca, horas_estacionado)
        self.__cliente_frecuente = bool(cliente_frecuente)

    @property
    def cliente_frecuente(self):
        return self.__cliente_frecuente

    @cliente_frecuente.setter
    def cliente_frecuente(self, valor):
        self.__cliente_frecuente = bool(valor)

    def tipo(self):
        return "Carro"

    def calcular_tarifa(self):  # override
        dias, resto = divmod(self.horas_cobradas(), 24)
        total = dias * self.TOPE_DIARIO + min(resto * self.TARIFA_HORA, self.TOPE_DIARIO)
        if self.cliente_frecuente:
            total *= (1 - self.DESCUENTO_FRECUENTE)
        return round(total, 2)
