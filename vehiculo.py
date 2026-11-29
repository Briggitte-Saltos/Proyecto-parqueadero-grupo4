# Proyecto Final POO - Paralelo Vespertino (GIG-S-VE-3-5)
# Grupo 4 - Parqueadero / Estacionamiento
# Integrantes:
#   - Scarlett Melissa Jacome Molestina
#   - Emily Andreina Díaz Rivera
#   - Domenica Mayeisi Reyes Moran
#   - Briggitte Elizabeth Saltos Román

import math


class Vehiculo:
    """Clase base: representa cualquier vehículo que ingresa al parqueadero."""

    TARIFA_BASE_HORA = 1.00  # USD por hora (tarifa genérica)

    def __init__(self, placa, marca, horas_estacionado):
        self.__placa = None
        self.__marca = None
        self.__horas_estacionado = None
        self.placa = placa
        self.marca = marca
        self.horas_estacionado = horas_estacionado

    # ---------- Encapsulamiento ----------
    @property
    def placa(self):
        return self.__placa

    @placa.setter
    def placa(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("La placa no puede estar vacía.")
        self.__placa = str(valor).strip().upper()

    @property
    def marca(self):
        return self.__marca

    @marca.setter
    def marca(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("La marca no puede estar vacía.")
        self.__marca = str(valor).strip().title()

    @property
    def horas_estacionado(self):
        return self.__horas_estacionado

    @horas_estacionado.setter
    def horas_estacionado(self, valor):
        if valor <= 0:
            raise ValueError("El tiempo estacionado debe ser mayor a 0.")
        self.__horas_estacionado = valor

    # ---------- Métodos ----------
    def horas_cobradas(self):
        """Se cobra por hora o fracción (mínimo 1 hora)."""
        return max(1, math.ceil(self.horas_estacionado))

    def tipo(self):
        return "Vehículo"

    def calcular_tarifa(self):
        """Método que será sobrescrito (override) en cada subclase."""
        return self.horas_cobradas() * self.TARIFA_BASE_HORA

    def __str__(self):
        return (f"{self.tipo():<7} | Placa: {self.placa:<8} | Marca: {self.marca:<10} | "
                f"Tiempo: {self.horas_estacionado} h")
