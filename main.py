class ActivoTecnologico:
    def __init__(self, cod_id, alias, funcion_tecnica):
        self.cod_id = cod_id
        self.alias = alias
        self.funcion_tecnica = funcion_tecnica
        self.en_linea = False

    def desplegar_recurso(self):
        self.en_linea = True
        print(f"ALERTA DE SISTEMA: El {self.alias} ha sido desplegado exitosamente.")

    def reporte_de_mando(self):
        estado = "ACTIVO / OPERATIVO" if self.en_linea else "INACTIVO / STANDBY"
        return f"RECURSO: [{self.cod_id}] | ALIAS: {self.alias} | STATUS: {estado}"

# Inicialización de Servidores NINJA
servidor_ninja = ActivoTecnologico("SRV-NINJA-01", "SERVIDOR NINJA CORE", "Base de Datos Central")
nodo_perimetral = ActivoTecnologico("NOD-TAC-05", "NODO TÁCTICO WIFI", "Enlace de Red")

print(servidor_ninja.reporte_de_mando())
servidor_ninja.desplegar_recurso()
print(servidor_ninja.reporte_de_mando())
