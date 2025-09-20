class Empleado:
    def __init__(self, nombre, edad, anios_trabajando, puesto, sueldo):
        self.nombre = nombre
        self.edad = edad
        self.anios_trabajando = anios_trabajando
        self.puesto = puesto
        self.sueldo = sueldo

    def calcular_impuestos(self):
        #Si el sueldo es mayor a 3000 paga 10% de impuestos
        if self.sueldo > 3000:
            impuesto = self.sueldo * 0.10
            print(f"{self.nombre} debe pagar ${impuesto:.2f} de impuestos.")
        else:
            print(f"{self.nombre} no paga impuestos.")

    def actualizar_sueldo(self, nuevo_sueldo):
        self.sueldo = nuevo_sueldo
        print(f"Sueldo de {self.nombre} actualizado a ${self.sueldo:.2f}.")

    def mostrar_informacion_completa(self):
        print("\n--- Información del Empleado ---")
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")
        print(f"Años trabajando: {self.anios_trabajando}")
        print(f"Puesto: {self.puesto}")
        print(f"Sueldo: ${self.sueldo:.2f}")
        print("--------------------------------")

empleados = []


def registrar_empleado():
    print("\n=== Registrar Empleado ===")
    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    anios_trabajando = int(input("Años trabajando: "))
    puesto = input("Puesto: ")
    sueldo = float(input("Sueldo: "))
    empleado = Empleado(nombre, edad, anios_trabajando, puesto, sueldo)
    empleados.append(empleado)
    print(f"Empleado {nombre} registrado correctamente.")


def buscar_empleado():
    nombre = input("\nIngresa el nombre del empleado a buscar: ")
    for e in empleados:
        if e.nombre.lower() == nombre.lower():
            return e
    print("Empleado no encontrado.")
    return None


def menu():
    while True:
        print("\nMENU PRINCIPAL")
        print("1. Registrar empleado")
        print("2. Calcular impuestos de un empleado")
        print("3. Actualizar sueldo de un empleado")
        print("4. Mostrar información completa de un empleado")
        print("5. Salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            registrar_empleado()

        elif opcion == "2":
            empleado = buscar_empleado()
            if empleado:
                empleado.calcular_impuestos()

        elif opcion == "3":
            empleado = buscar_empleado()
            if empleado:
                nuevo_sueldo = float(input("Nuevo sueldo: "))
                empleado.actualizar_sueldo(nuevo_sueldo)

        elif opcion == "4":
            empleado = buscar_empleado()
            if empleado:
                empleado.mostrar_informacion_completa()

        elif opcion == "5":
            print("Saliendo del programa. ¡Hasta luego!")
            break

        else:
            print("Opción no válida, intenta de nuevo.")

menu()