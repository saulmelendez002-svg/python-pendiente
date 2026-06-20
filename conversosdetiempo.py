# Conversor de tiempo

# Creamos la función
def segundosATiempo(segundos):

    horas = segundos // 3600
    minutos = (segundos % 3600) // 60
    segundosRestantes = segundos % 60

    return f"{horas} horas, {minutos} minutos y {segundosRestantes} segundos"


# Pedimos los datos
segundos = int(input("Digite los segundos: "))

# Mostramos el resultado
print(segundosATiempo(segundos))