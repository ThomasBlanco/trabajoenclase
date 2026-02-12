from aprendiz import Aprendiz
from taller import Taller
#codigo principal

obj_aprendiz = Aprendiz("willia","20","1")
obj_taller = Taller ("21/02/2026","6pm","sergio")
#llamar metodo
obj_aprendiz.cumplir_horario("6pm")
obj_aprendiz.entregar_trabajo("06/05/2026","")
obj_aprendiz.portar_unirforme("obj_uniforme")

print(obj_aprendiz)