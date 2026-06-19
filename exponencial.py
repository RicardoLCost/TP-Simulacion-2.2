import random
import math
import uniforme

def inversa(lambda_param):
    u = uniforme.generador_uniforme()
    # Evitamos logaritmo de 0 en el caso extremo de que u sea exactamente 0
    if u == 0: 
        u = 1e-9
    return - (1 / lambda_param) * math.log(u)

def rechazo(lambda_param):
    # El valor máximo de la f.d.p. ocurre en x=0, f(0) = lambda
    maximo = lambda_param
    # Truncamos el eje X a 6 veces la media para cubrir el 99.75% de la distribución
    x_max = 6 / lambda_param 
    
    while True:
        u1 = uniforme.generador_uniforme()
        x_candidato = x_max * u1  # Base del rectángulo [0, x_max]
        
        u2 = uniforme.generador_uniforme()
        y_altura = maximo * u2    # Altura del rectángulo [0, maximo]
        
        # Evaluamos la f.d.p. real en el punto candidato
        f_x = lambda_param * math.exp(-lambda_param * x_candidato)
        
        # Criterio de aceptación
        if y_altura <= f_x:
            return x_candidato
        
def testeo(lambda_param):
    CANT_MUESTRAS = 10000
    # La media teórica de una exponencial es 1 / lambda
    media_esperada = 1 / lambda_param

    muestras_inversa = [inversa(lambda_param) for _ in range(CANT_MUESTRAS)]
    media_inversa = sum(muestras_inversa) / CANT_MUESTRAS

    muestras_rechazo = [rechazo(lambda_param) for _ in range(CANT_MUESTRAS)]
    media_rechazo = sum(muestras_rechazo) / CANT_MUESTRAS

    print(f"\n--- TESTEO DISTRIBUCIÓN EXPONENCIAL (Lambda: {lambda_param}) ---")
    print(f"Media Teórica Esperada (1/Lambda): {media_esperada:.4f}\n")
    print(f"Resultados con {CANT_MUESTRAS} muestras:")
    print(f"  > Media Muestral (T. Inversa): {media_inversa:.4f} (Error: {abs(media_inversa - media_esperada):.4f})")
    print(f"  > Media Muestral (M. Rechazo):  {media_rechazo:.4f} (Error: {abs(media_rechazo - media_esperada):.4f})")

