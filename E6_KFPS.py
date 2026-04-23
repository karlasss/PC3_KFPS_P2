# --- KFPS ---

# EJERCICIO #6

print("--- GRUPOS A Y B ---")
nombre = input("Ingresa tu nombre: ")
género = input("Ingresa tu género (M o H):")
if (género == "M" and nombre.lower() < 'm') or (género == "H" and nombre.lower() > 'n'):
    grupo = "A"
else:
    grupo = "B"
print("Tu grupo es: " + grupo)




