from modelo_usuario import Usuario
from modelo_Texto import Saludo
from modelo_jornada import Jornada

obj_usuario = Usuario("Meilin", "Administradora")
obj_jornada = Jornada()
obj_saludo = Saludo()

obj_jornada.capturar_hora(10)


obj_saludo.construir_mensaje(obj_jornada, obj_usuario)
obj_saludo.mostrar_info()