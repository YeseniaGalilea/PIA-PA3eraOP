class Calificaciones:
    def __init__(self):
        self.nombre_alumno = ""
        self.lista_calificaciones = []
        self.promedio_final = 0.0

    def registrar_alumno(self):
        self.nombre_alumno = input("Ingrese el nombre del alumno: ").strip()
        print(f"Alumno '{self.nombre_alumno}' registrado.\n")

    def agregar_calificaciones(self):
        if not self.nombre_alumno:
            print("Primero debe registrar el nombre del alumno.\n")
            return
        self.lista_calificaciones = []  
        print("Ingrese 5 calificaciones (0 - 100):")
        while len(self.lista_calificaciones) < 5:
            try:
                cal = float(input(f"Calificación {len(self.lista_calificaciones)+1}: "))
                if 0 <= cal <= 100:
                    self.lista_calificaciones.append(cal)
                else:
                    print("La calificación debe estar entre 0 y 100.")
            except ValueError:
                print("Ingrese un número válido.")
        print("Calificaciones registradas correctamente.\n")

    def calcular_promedio(self):
        if not self.lista_calificaciones:
            print("No hay calificaciones registradas.\n")
            return
        self.promedio_final = sum(self.lista_calificaciones) / len(self.lista_calificaciones)
        print(f"Promedio calculado: {self.promedio_final:.2f}\n")

    def mostrar_informacion(self):
        if not self.nombre_alumno:
            print("No hay alumno registrado.\n")
            return
        print("\n------ INFORMACIÓN DEL ALUMNO ------")
        print(f"Nombre: {self.nombre_alumno}")
        if self.lista_calificaciones:
            print(f"Calificaciones: {self.lista_calificaciones}")
            print(f"Promedio: {self.promedio_final:.2f}")
        else:
            print("Calificaciones: Ninguna registrada")
            print("Promedio: No calculado")
        print("------------------------------------\n")

    def menu(self):
        
        while True:
            print("MENÚ DE CALIFICACIONES")
            print("1. Registrar alumno")
            print("2. Agregar 5 calificaciones")
            print("3. Calcular promedio")
            print("4. Mostrar información completa")
            print("5. Salir")
            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                self.registrar_alumno()
            elif opcion == "2":
                self.agregar_calificaciones()
            elif opcion == "3":
                self.calcular_promedio()
            elif opcion == "4":
                self.mostrar_informacion()
            elif opcion == "5":
                print("Programa finalizado.")
                break
            else:
                print("Opción inválida. Intente de nuevo.\n")

if __name__ == "__main__":
    sistema = Calificaciones()
    sistema.menu()