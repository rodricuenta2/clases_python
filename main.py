
#clase persona tiene que ser en mayuscula y con palabra reservada class


class Persona:
        def __init__(self, nombre, edad, rut):
                self.nombre = nombre
                self.edad = edad
                self.rut = rut
        
        def saludar(self):
                print(f"hola mi nombre es {self.nombre} y tengo{self.edad}")
                
# instancia
juanito = Persona("juanito",34,111111)
carlos = Persona("carlos",32, 2020202)
print(juanito.saludar())

