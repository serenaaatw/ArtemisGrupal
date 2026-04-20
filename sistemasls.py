class Sistema_SLS:
    def __init__(self, ubicacion, estado, tipo, contraseña):
        self.__estado= estado
        self.ubicacion= ubicacion
        self.tipo= tipo
        self.__contraseña= contraseña
    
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
    def estado(self):
        return self.__estado
    
    @estado.setter
    def VerEstado(self, contraseña):
        if contraseña== self.__contraseña:
            return self.__estado 
        else: 
            print("Contraseña Incorrecta.")



    