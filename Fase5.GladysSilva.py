#Gladys Natalia Silva Preciado  
#grupo: 1053
#programa: ingeniería en inteligencia artificial y ciencia de datos 
SESIONES_CLIENTES = [
   [1, 59, 4],
   [2, 190, 8],
   [3, 240, 12],
   [4, 90, 4],
   [5, 50, 1],
   [6, 180, 10]
 ]
def validar_sesion(sesion):
    if len(sesion) != 3:
        return False, "debe tener exactamente 3 datos"
    
    id_cliente, duracion, clics = sesion

    try:
        if duracion < 0 or clics < 0:
         return False, "duración y clics no pueden ser negativos"
    except TypeError:
          return False, "duración y clics deben ser números"

    return True, ""
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

informe = []
errores = []

for sesion in SESIONES_CLIENTES:
        es_valida, motivo = validar_sesion(sesion)

        if not es_valida:
            errores.append((sesion, motivo))
            continue

        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)
        informe.append([id_cliente, nivel])

print("Informe de compromiso por cliente")
for registro in informe:
        print(f"ID_Cliente: {registro[0]} Compromiso: {registro[1]}")

if errores:
        print("\nSesiones omitidas por datos no válidos:")
for sesion, motivo in errores:
            print(f"  {sesion} {motivo}")