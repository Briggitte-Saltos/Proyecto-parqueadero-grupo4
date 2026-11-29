# Proyecto Final POO - Paralelo Vespertino (GIG-S-VE-3-5)
# Grupo 4 - Parqueadero / Estacionamiento
# Integrantes:
#   - Scarlett Melissa Jacome Molestina
#   - Emily Andreina Díaz Rivera
#   - Domenica Mayeisi Reyes Moran
#   - Briggitte Elizabeth Saltos Román


class Parqueadero:
    """Administra los vehículos estacionados y calcula los cobros de forma polimórfica."""

    def __init__(self, nombre, capacidad):
        self.__nombre = nombre
        self.__capacidad = capacidad
        self.__vehiculos = []

    @property
    def nombre(self):
        return self.__nombre

    @property
    def capacidad(self):
        return self.__capacidad

    @property
    def vehiculos(self):
        return list(self.__vehiculos)  # copia: protege la lista interna

    def ingresar_vehiculo(self, vehiculo):
        if len(self.__vehiculos) >= self.__capacidad:
            print(f"Parqueadero lleno. No se pudo ingresar {vehiculo.placa}.")
            return False
        self.__vehiculos.append(vehiculo)
        return True

    def mostrar_cobros(self):
        print(f"\n===== {self.nombre}: detalle de cobros =====")
        for v in self.__vehiculos:
            # Polimorfismo: cada subclase calcula su propia tarifa
            print(f"{v}  ->  Total: ${v.calcular_tarifa():.2f}")

    def total_recaudado(self):
        return round(sum(v.calcular_tarifa() for v in self.__vehiculos), 2)
