class Usuario:
    def __init__(self, rol, nombre):
        self.rol = rol
        self.nombre = nombre

    def get_nombre(self):
        return self.nombre
    
    def set_nombre(self, nombre):
        self.nombre = nombre
        
    def get_rol(self):
        return self.rol
    
    def set_rol(self, rol):
        self.rol = rol
    
    def mostrar_info(self):
        print(f"El rol del usuario es: {self.rol}")
        print(f"El nombre del usuario es: {self.nombre}")