from Vista.interfaz_es import InterfazES
from Modelo.vivienda import Vivienda
from Modelo.piso import Piso
from Modelo.unifamiliar import Unifamiliar

class Controlador:
    @staticmethod
    def start():
        interfaz = InterfazES()
        vivienda_obj = None
        piso_obj = None
        uni_obj = None

        while True:
            interfaz.mostrar("\n--- MENÚ ---")
            interfaz.mostrar("1. Crear Vivienda")
            interfaz.mostrar("2. Mostrar Vivienda")
            interfaz.mostrar("3. Crear Piso")
            interfaz.mostrar("4. Mostrar Piso")
            interfaz.mostrar("5. Crear Unifamiliar")
            interfaz.mostrar("6. Mostrar Unifamiliar")
            interfaz.mostrar("7. Salir")
            opcion = interfaz.leer_texto("Elige opción (1-7): ")

            if opcion == "1":
                d = interfaz.leer_texto("Dirección: ")
                m2 = interfaz.leer_float("m2: ")
                vivienda_obj = Vivienda(d, m2)
                interfaz.mostrar("Vivienda creada.")
            elif opcion == "2":
                if vivienda_obj:
                    interfaz.mostrar(f"Dirección: {vivienda_obj.get_direccion()} - m2: {vivienda_obj.get_m2()}")
                else:
                    interfaz.mostrar("No hay Vivienda creada.")
            elif opcion == "3":
                d = interfaz.leer_texto("Dirección: ")
                m2 = interfaz.leer_float("m2: ")
                asc = interfaz.leer_bool("Tiene ascensor?")
                piso_obj = Piso(d, m2, asc)
                interfaz.mostrar("Piso creado.")
            elif opcion == "4":
                if piso_obj:
                    interfaz.mostrar(f"Dirección: {piso_obj.get_direccion()} - m2: {piso_obj.get_m2()} - Ascensor: {piso_obj.get_ascensor()}")
                else:
                    interfaz.mostrar("No hay Piso creado.")
            elif opcion == "5":
                d = interfaz.leer_texto("Dirección: ")
                m2 = interfaz.leer_float("m2: ")
                m2patio = interfaz.leer_float("m2 patio: ")
                uni_obj = Unifamiliar(d, m2, m2patio)
                interfaz.mostrar("Unifamiliar creada.")
            elif opcion == "6":
                if uni_obj:
                    interfaz.mostrar(f"Dirección: {uni_obj.get_direccion()} - m2: {uni_obj.get_m2()} - m2 patio: {uni_obj.get_m2patio()}")
                else:
                    interfaz.mostrar("No hay Unifamiliar creada.")
            elif opcion == "7":
                interfaz.mostrar("Saliendo.")
                break
            else:
                interfaz.mostrar("Opción no válida.")
