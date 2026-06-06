class Estudiante:

    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)
        print("Carrera:", self.carrera)

    def estudiar(self):
        print(self.nombre, "está estudiando.")


estudiante1 = Estudiante("Karen", 18, "TIC")
estudiante2 = Estudiante("Mateo", 21, "Derecho")

estudiante1.mostrar_datos()
estudiante1.estudiar()

print()

estudiante2.mostrar_datos()
estudiante2.estudiar()

    
           


























 