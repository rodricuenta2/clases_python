
#pilares de la POO

#Encapsulacion

class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo
        self.__saldo = saldo

# esto cambie el nombre del  objeto :  __main__.CuentaBancaria object at 0x7ded6bfd2720
# a esto : esto es el objeto : juanito y tiene un saldo de : 10
    def __str__(self):
        return f"esto es el objeto : {self.titular} y tiene un saldo de : {self.saldo}"

    def Depositar(self,monto):
        pass

    def retirar():
        pass

cuenta1 = CuentaBancaria("juanito",10)
cuenta2 = CuentaBancaria("marcela",100)


# esto es el objeto  __main__.CuentaBancaria object at 0x7ded6bfd2720
print(cuenta1.saldo)

# Herencia
class Vehiculo :
    def __init__(self, marca):
        self.marca = marca

    def moverse(self):
        print("auto se movio!!")

class Auto(Vehiculo):
    def moverse(self):
        print("auto moviendose")

class Moto(Vehiculo):
    def moverse(self):
        print("moto moviendose")


Auto.moverse()
Moto.moverse()


    