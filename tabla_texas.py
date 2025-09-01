import math

# --- Base de datos de sustancias (A, B, C, Tn en °C) ---
datos = {
    "Acetona": {"A": 14.3145, "B": 2756.22, "C": 228.600, "Tn": 56.2},
    "Ácido acético": {"A": 15.8777, "B": 3101.54, "C": 204.690, "Tn": 118.0},
    "Acetonitrilo": {"A": 14.8590, "B": 3134.13, "C": 230.000, "Tn": 81.6},
    "Benceno": {"A": 13.7819, "B": 2726.81, "C": 217.572, "Tn": 80.1},
    "n-Butano": {"A": 13.6608, "B": 2154.00, "C": 238.789, "Tn": -0.5},
    "i-Butano": {"A": 13.6182, "B": 2321.46, "C": 217.762, "Tn": -11.7},
    "1-Butanol": {"A": 15.6782, "B": 2975.95, "C": 173.629, "Tn": 117.7},
    "2-Butanol": {"A": 15.1608, "B": 2996.59, "C": 199.560, "Tn": 99.5},
    "iso-Butanol": {"A": 14.6474, "B": 2740.05, "C": 212.430, "Tn": 108.0},
    "tert-Butanol": {"A": 14.1950, "B": 2725.00, "C": 220.510, "Tn": 82.2},
    "Cloroformo": {"A": 13.6681, "B": 2477.07, "C": 222.000, "Tn": 61.2},
    "Ciclohexano": {"A": 13.6633, "B": 2766.63, "C": 217.570, "Tn": 80.7},
    "Etilbenceno": {"A": 13.8692, "B": 3225.70, "C": 217.000, "Tn": 136.2},
    "Etanol": {"A": 16.8958, "B": 3795.17, "C": 230.918, "Tn": 78.4},
    "Etileno": {"A": 13.6375, "B": 1764.74, "C": 234.500, "Tn": -103.7},
    "n-Hexano": {"A": 13.8193, "B": 2696.06, "C": 224.317, "Tn": 69.0},
    "n-Heptano": {"A": 13.8622, "B": 2910.46, "C": 216.632, "Tn": 98.4},
    "Metano": {"A": 13.6573, "B": 1670.40, "C": 237.700, "Tn": -161.5},
    "Metanol": {"A": 16.5785, "B": 3626.55, "C": 239.000, "Tn": 64.7},
    "Acetato de metilo": {"A": 14.7811, "B": 2935.53, "C": 219.850, "Tn": 57.8},
    "Metil etil cetona": {"A": 14.8770, "B": 3170.28, "C": 212.000, "Tn": 79.6},
    "n-Octano": {"A": 13.9069, "B": 3102.60, "C": 217.790, "Tn": 125.6},
    "n-Pentano": {"A": 13.8183, "B": 2477.07, "C": 232.000, "Tn": 36.1},
    "iso-Octano": {"A": 13.7166, "B": 2855.50, "C": 219.560, "Tn": 99.2},
    "Fenol": {"A": 14.3647, "B": 3808.92, "C": 211.200, "Tn": 182.0},
    "n-Propano": {"A": 13.6759, "B": 1878.42, "C": 232.000, "Tn": -42.1},
    "2-Propanol": {"A": 15.7568, "B": 3199.90, "C": 202.000, "Tn": 82.5},
    "Tolueno": {"A": 13.9320, "B": 3056.96, "C": 217.625, "Tn": 110.6},
    "o-Xileno": {"A": 14.0098, "B": 3251.76, "C": 218.000, "Tn": 144.4},
    "m-Xileno": {"A": 14.0407, "B": 3331.41, "C": 216.565, "Tn": 139.1},
    "p-Xileno": {"A": 14.0579, "B": 3311.26, "C": 217.000, "Tn": 138.4}
}

# --- Ecuación de Antoine (T en °C, P en kPa) ---
def presion_saturacion(sust, T):
    A = sust["A"]
    B = sust["B"]
    C = sust["C"]
    return math.exp(A - (B / (T + C)))

# --- Ecuación de Raoult ---
def funcion_raoult(T, xA, sustA, sustB, PT):
    PA = presion_saturacion(sustA, T)
    PB = presion_saturacion(sustB, T)
    return xA * PA + (1 - xA) * PB - PT

# --- Método de bisección ---
def encontrar_temperatura(xA, sustA, sustB, PT):
    Tmin = min(sustA["Tn"], sustB["Tn"])
    Tmax = max(sustA["Tn"], sustB["Tn"])
    fmin = funcion_raoult(Tmin, xA, sustA, sustB, PT)
    fmax = funcion_raoult(Tmax, xA, sustA, sustB, PT)

    if fmin * fmax > 0:
        return None

    for i in range(100):
        Tmid = 0.5 * (Tmin + Tmax)
        fmid = funcion_raoult(Tmid, xA, sustA, sustB, PT)
        if abs(fmid) < 1e-5:
            return Tmid
        if fmin * fmid < 0:
            Tmax = Tmid
            fmax = fmid
        else:
            Tmin = Tmid
            fmin = fmid
    return Tmid

# --- Sistema de búsqueda ---
def buscar_sustancia(query):
    query = query.lower()
    resultados = []
    for nombre in datos.keys():
        if query in nombre.lower():
            resultados.append(nombre)
    return resultados

def seleccionar_sustancia():
    query = input("Escribe parte o todo el nombre de la sustancia: ")
    coincidencias = buscar_sustancia(query)

    if not coincidencias:
        print("No se encontraron coincidencias.")
        return seleccionar_sustancia()

    print("Opciones encontradas:")
    for i in range(len(coincidencias)):
        print(str(i+1) + ". " + coincidencias[i])

    while True:
        try:
            idx = int(input("Elige el numero de la sustancia: ")) - 1
            if 0 <= idx < len(coincidencias):
                return coincidencias[idx]
        except:
            pass
        print("Entrada invalida, intenta de nuevo.")

# --- Programa principal ---
print("=== SISTEMA DE MEZCLAS BINARIAS ===")
print("Selecciona la sustancia A")
A = seleccionar_sustancia()
print("Selecciona la sustancia B")
B = seleccionar_sustancia()

PT = float(input("Ingresa la presion total PT en kPa: "))

sustA = datos[A]
sustB = datos[B]

print("\nT [°C]\tP°A [kPa]\tP°B [kPa]\txA\tyA")
for i in range(11):
    xA = i / 10.0
    T = encontrar_temperatura(xA, sustA, sustB, PT)
    if T is None:
        continue
    PA = presion_saturacion(sustA, T)
    PB = presion_saturacion(sustB, T)
    yA = (xA * PA) / PT
    print("{:.2f}\t{:.2f}\t\t{:.2f}\t\t{:.1f}\t{:.2f}".format(T, PA, PB, xA, yA))

