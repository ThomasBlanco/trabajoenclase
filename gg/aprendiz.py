class Aprendiz:
    def __init__(self, nombre, edad, id):
        self.nombre_aprendiz = nombre
        self.edad = edad
        self.id_aprendiz = id

    def set_id_aprendiz(self, nuevo_id):
        self.id_aprendiz = nuevo_id

    def get_id_aprendiz(self):
        return self.id_aprendiz

    def cumplir_horario(self, hora_llegada):
        return hora_llegada
    
    def imprimir_info(self):
        info = f"id aprendiz: {self.id_aprendiz} Nombre aprendiz: {self.nombre_aprendiz}" 
        return info
    def entregar_trabajo(self, fecha_entrega, obj_actividad):
        return fecha_entrega, obj_actividad
        print(obj_actividad.get_fecha())

    def portar_unirforme(self,obj_unirforme):
        return obj_unirforme
    