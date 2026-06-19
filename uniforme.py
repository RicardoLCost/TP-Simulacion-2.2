import random
import math

def generador_uniforme():
    return random.random()

def inversa(a, b):
    u = generador_uniforme()
    return a + (b - a) * u

def rechazo(a, b):
    maximo = 1/(b-a)
    while True: 
        #Generamos una coordenada al azar en el eje x para la altura del rectangulo
        u1 = generador_uniforme()
        x_candidato = a + (b-a) * u1
        #Generamos una coordenada al azar en el eje y para la altura del rectangulo
        u2 = generador_uniforme()
        y_altura = maximo * u2
        #Evaluamos la funcion de densidad en el punto candidato, al ser unifrome la funcion de densidad es constante, por lo que se puede comparar directamente con la altura del rectangulo
        if y_altura <= maximo:
            return x_candidato
        
def testeo_uniforme(a, b):
    CANT_MUESTRAS = 10000
    #Buscaremos asegurarnos de que la media muestral tienda al valor que de esperaria al cabo de 10000 muestras
    media_esperada = (a+b)/2

    muestras_inversa = [inversa(a, b) for _ in range(CANT_MUESTRAS)]
    media_inversa = sum(muestras_inversa) / CANT_MUESTRAS

    muestras_rechazo = [rechazo(a, b) for _ in range(CANT_MUESTRAS)]
    media_rechazo = sum(muestras_rechazo) / CANT_MUESTRAS

    print(f"--- TESTEO DISTRIBUCIÓN UNIFORME CONTINUA U({a}, {b}) ---")
    print(f"Media Teórica Esperada: {media_esperada:.4f}\n")
    print(f"Resultados con {CANT_MUESTRAS} muestras:")
    print(f"  > Media Muestral (T. Inversa): {media_inversa:.4f} (Error: {abs(media_inversa - media_esperada):.4f})")
    print(f"  > Media Muestral (M. Rechazo):  {media_rechazo:.4f} (Error: {abs(media_rechazo - media_esperada):.4f})")

    