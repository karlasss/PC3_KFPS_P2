# --- KFPS ---

# EJERCICIO #9

print("--- PRECIO PARA SALAS DE JUEGOS ---")

edad = int(input("Ingrese su edad: "))

if edad < 4:
    print("Usted entra GRATIIIS!!")
elif edad <= 18:
    print("Debe pagar 5€.")
else:
    print("Debe pagar 10€.")


