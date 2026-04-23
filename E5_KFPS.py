# --- KFPS ---

# EJERCICIO #5

print("--- TRIBUTAR IMPUESTOS ---")
edad = int(input("Ingrese su edad: "))
ingresos = int(input("Ingrese sus ingresos mensuales: "))

if edad > 16 and ingresos >= 1000:
    print("Ya puede tributar impuestos!")
else:
    print("No puede tributar impuestos.")

    