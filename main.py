# Proyecto Final POO - Paralelo Vespertino (GIG-S-VE-3-5)
# Grupo 4 - Parqueadero / Estacionamiento
# Integrantes:
#   - Scarlett Melissa Jacome Molestina
#   - Emily Andreina Díaz Rivera
#   - Domenica Mayeisi Reyes Moran
#   - Briggitte Elizabeth Saltos Román

from carro import Carro
from moto import Moto
from camion import Camion
from parqueadero import Parqueadero


def main():
    parqueadero = Parqueadero("Parqueadero Central", capacidad=5)

    # Creación de objetos de distintas subclases
    parqueadero.ingresar_vehiculo(Carro("GBA-1234", "toyota", 3, cliente_frecuente=True))
    parqueadero.ingresar_vehiculo(Carro("GSD-5678", "chevrolet", 30))
    parqueadero.ingresar_vehiculo(Moto("GM-123A", "yamaha", 2.5, usa_casillero=True))
    parqueadero.ingresar_vehiculo(Camion("PBC-9012", "hino", 6, toneladas=4))
    parqueadero.ingresar_vehiculo(Camion("PDE-3456", "volvo", 26, toneladas=8))
    # Este ya no cabe (capacidad = 5)
    parqueadero.ingresar_vehiculo(Moto("GM-999Z", "honda", 1))

    # Interacción polimórfica
    parqueadero.mostrar_cobros()
    print(f"\nTotal recaudado: ${parqueadero.total_recaudado():.2f}")

    # Demostración de encapsulamiento
    print("\n--- Encapsulamiento ---")
    carro = parqueadero.vehiculos[0]
    print("Placa vía @property:", carro.placa)
    try:
        carro.horas_estacionado = -5
    except ValueError as e:
        print("Validación del setter:", e)


if __name__ == "__main__":
    main()
