class Saludo:
    def __init__(self):
        self.saludo = ""

    def get_saludo(self):
        return self.saludo
    
    def set_saludo(self, dato_nuevo_saludo):
        self.saludo = dato_nuevo_saludo
        
    def construir_mensaje(self, objeto_jornada, objeto_usuario):
        self.saludo = f"{objeto_jornada.get_tipo_jornada()} {objeto_usuario.get_rol()}"
        return self.saludo
    
    def mostrar_info(self):
        print(f"{self.saludo}")
    