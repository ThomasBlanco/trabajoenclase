class Jornada:
    def __init__(self):
        self.tipo_jornada = None
        self.id_jornada = None

    def get_tipo_jornada(self):
        return self.tipo_jornada
    def get_id_jornada(self):
        return self.id_jornada

    def set_tipo_jornada(self, tipo_jornada):
        self.tipo_jornada = tipo_jornada

    def set_id_jornada(self, id_jornada):
        self.id_jornada = id_jornada

    def mostrar_info(self):
        print(f"El tipo de jornada es: {self.tipo_jornada}")
        print(f"El ID de la jornada es: {self.id_jornada}")

    def calcular_jornada(self, dato_hora):
        if dato_hora > 3 and dato_hora <= 12:
            self.tipo_jornada = f"Buenos días"
        elif dato_hora >= 12 and dato_hora <= 18:
            self.tipo_jornada = f"Buenas tardes"
        elif dato_hora > 18 and dato_hora <= 24:
            self.tipo_jornada = f"Buenas noches"
        else:
            self.tipo_jornada = f"Error de jornada"

    def capturar_hora(self, dato_hora):
        self.calcular_jornada(dato_hora)
        