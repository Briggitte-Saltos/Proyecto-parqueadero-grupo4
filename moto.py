# Proyecto Final POO - Paralelo Vespertino (GIG-S-VE-3-5)
# Grupo 4 - Parqueadero / Estacionamiento
# Integrantes:
#   - Scarlett Melissa Jacome Molestina
#   - Emily Andreina Díaz Rivera
#   - Domenica Mayeisi Reyes Moran
#   - Briggitte Elizabeth Saltos Román

from vehiculo import Vehiculo


class Moto(Vehiculo):
    """Moto: $0.50 por hora, máximo diario $4.00. Casillero para casco: +$0.25 fijo."""

    TARIFA_HORA = 0.50
    TOPE_DIARIO = 4.00
    COSTO_CASILLERO = 0.25

    def __init__(self, placa, marca, horas_estacionado, usa_casillero=False):
        super().__init__(placa, marca, horas_estacionado)
        self.__usa_casillero = bool(usa_casillero)

    @property
    def usa_casillero(self):
        return self.__usa_casillero

    @usa_casillero.setter
    def usa_casillero(self, valor):
        self.__usa_casillero = bool(valor)

    def tipo(self):
        return "Moto"

    def calcular_tarifa(self):  # override
        dias, resto = divmod(self.horas_cobradas(), 24)
        total = dias * self.TOPE_DIARIO + min(resto * self.TARIFA_HORA, self.TOPE_DIARIO)
        if self.usa_casillero:
            total += self.COSTO_CASILLERO
        return round(total, 2)
