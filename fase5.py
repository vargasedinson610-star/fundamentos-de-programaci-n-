#matriz_de_datos
sesiones = [
    (101, 200, 10),
    (102, 50, 2),
    (103, 120, 5),
    (104, 300, 12),
    (105, 70, 1),]

def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "alto"
    elif duracion < 60 or clics < 3:
        return "bajo"
    else:
        return "medio"

print("informe_compromiso")
for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]
    clasificacion = clasificar_compromiso(duracion, clics)
    print("cliente:", id_cliente)
    print("clasificacion:", clasificacion)
    print("-----")
