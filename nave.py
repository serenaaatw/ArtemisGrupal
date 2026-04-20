class Nave:
    def __init__(self, nombre, tipo, capacidad, contraseña):
        self.__tipo=tipo
        self.nombre=nombre
        self.capacidad=capacidad
        self.__contraseña=contraseña

    @property
    def contraseña(self):
        return self.__contraseña
    
    @contraseña.setter
    def CambiarContraseña(self, contraseña):
        if contraseña== self.__contraseña:
            self.__contraseña= input("Ingrese la nueva contaseña: ")
        else:
            print("Contraseña incorrecta. ")
    @property
    def tipo(self):
        return self.__tipo
    @tipo.setter
    def VerTipo(self, contraseña):
        if contraseña== self.__contraseña:
            return self.__tipo
        else: 
            print("Contraseña Incorrecta.")
    
    
class Cohete(Nave):
    def __init__(self, nombre, potencia,tipo):
        super.__init__(tipo, nombre)
        self.potencia=potencia
    def despegar(self):
        print(f"El cohete {self.nombre} está despegado.")
    def IniciarOperacion(self):
        print(f"""
              Cápsula asegurada al cohete, sistemas de soporte vital activos, chequeo de cabina completo,
              tripulación lista, separación confirmada, navegación en órbita estable, preparando reingreso 
              con escudo térmico operativo
              """)
    def TerminarOperacion(self):
        print(f"""
              Cohete completando misión, separación de etapas finalizada, combustible agotado,
              trayectoria cumplida, sistema fuera de operación.
              """)

class Capsula(Nave):
    def __init__(self, nombre, modelo, tipo):
        super().__init__(nombre, tipo)
        self.modelo= modelo
    def acoplar(self):
        print(f"{self.nombre} está acoplando...")
    def desacoplar(self):
        print(f"{self.nombre} está desacoplando...")
    def navegar(self):
        print(f"{self.nombre} inicinado navegación...")
    def aterrizar(self):
        print(f"{self.nombre} aterrizando...")
    def IniciarOperacion(self):
        print(f"""
              Preparando cohete {self.nombre} para iniciar despegue, 
              sistemas en verificación, presurización de tanques completa, motores en secuencia de 
              encendido, ignición confirmada, empuje máximo alcanzado, despegue en curso.""")
    def FinalizarOperacion(self):
        print(f"""
             Cápsula iniciando reingreso, escudo térmico activo, descenso controlado,
             paracaídas desplegados, aterrizaje confirmado, misión finalizada con éxito""")       