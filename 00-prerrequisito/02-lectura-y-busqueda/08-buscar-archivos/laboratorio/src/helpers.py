# Funciones auxiliares del sistema
def validar_email(email):
    return "@" in email and "." in email

def formatear_fecha(fecha):
    return fecha.strftime("%d/%m/%Y")
