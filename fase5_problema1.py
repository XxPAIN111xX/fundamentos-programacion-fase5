#Fase5_Problema1
#Grupo 1211 - Fundamentos de Programación
#Ingeniería Electrónica - UNAD
#Diego Andrés Prieto Muñoz


def input_users():
    users = 0
    id = 0
    while users < 5:
        try:
            users = int(input("Ingrese la cantidad de usuarios a evaluar(minimo 5): "))
        except ValueError:
            print("Por favor, ingrese un número válido.")

        if users < 5:
            print("La cantidad de usuarios debe ser mayor o igual a cinco.")

    data = [[0, 0, 0] for _ in range(users)]
    for i in range(users):
        while True:
            try:
                id = int(input(f"Ingrese el ID del usuario {i+1}: "))
                if id <= 0:
                    print("El ID debe ser un número positivo.")
                    continue
                elif any(id == data[j][0] for j in range(i)):
                    print("El ID ya ha sido ingresado. Por favor, ingrese un ID único.")
                    continue

                data[i][0] = id
                break
            except ValueError:
                print("Por favor, ingrese un número válido.") 


    print("\nEl nivel de compromiso de los usuarios se evaluará bajo la siguiente lógica:")
    print(" - Alto: Duración > 180 segundos y Clicks > 8")
    print(" - Bajo: Duración < 60 segundos y Clicks < 3")
    print(" - Medio: Otros casos\n")

    return users,data

def input_duration(data, users):
    for i in range(users):
        while True:
            try:
                duration = int(input(f"Ingrese la duración de la sesión para el ID {i+1} (en segundos): "))
                print()
                if duration <= 0:
                    print("La duración debe ser un número positivo.")
                    continue

                data[i][1] = duration
                break
            except ValueError:
                print("Por favor, ingrese un número válido.")

    return data

def input_clicks(data, users):
    for i in range(users):
        while True:
            try:
                clicks = int(input(f"Ingrese la cantidad de clicks para el ID {i+1}: "))
                print()
                if clicks < 0:
                    print("La cantidad de clicks no puede ser negativa.")
                    continue

                data[i][2] = clicks
                break
            except ValueError:
                print("Por favor, ingrese un número válido.")

    return data

def classify_users(data, users):
    print("\nClasificación de usuarios según su nivel de compromiso:")

    
    for i in range(users):
        duration = data[i][1]
        clicks = data[i][2]

        if duration > 180 and clicks > 8:
            classification = "Alto"
        elif duration < 60 or clicks < 3:
            classification = "Bajo"
        else:
            classification = "Medio"

        print(f"\nID {data[i][0]}: {classification}")

users,data = input_users()  
data = input_duration(data, users)
data = input_clicks(data, users)

classify_users(data, users)