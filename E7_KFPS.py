# --- KFPS ---

# EJERCICIO #7
print("--- DECLARACIÓN DE LA RENTA ---")
renta = float(input("Ingrese su renta anual: "))
if renta <= 10000:
    tipo = 5
elif renta <= 20000:
    tipo = 15
elif renta <= 35000:
    tipo = 20
elif renta <= 60000:
    tipo = 30
elif renta > 60000:
    tipo = 45

print("Tienes que pagar: ", renta * tipo / 100, sep='')

