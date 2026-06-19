
import math
from random import random

from matplotlib import collections
from scipy import stats


def inversa(p_lambda):
  x = 0
  b = math.exp(-p_lambda)
  tr = 1.0
  while True:
        tr *= random.random()
        if tr < b:
            break
        x += 1
  return x


def testeo(p_lambda):
    n_muestras = 10000
    alpha = 0.05
    print(f"--- Iniciando Testeo Estadístico para Poisson(lambda={p_lambda}) ---")
    
    # 1. Generamos la muestra usando tu función de Poisson
    muestras = [inversa(p_lambda) for _ in range(n_muestras)]
    
    # 2. Conteo de frecuencias observadas en la simulación
    frec_observadas_dict = collections.Counter(muestras)
    
    f_obs = []
    f_esp = []
    
    # Evaluamos el rango completo de valores enteros que aparecieron
    rango_max = max(muestras)
    for k in range(rango_max + 1):
        f_obs.append(frec_observadas_dict[k])
        
        # Probabilidad teórica exacta según la fórmula de Poisson
        prob_teorica = stats.poisson.pmf(k, p_lambda)
        f_esp.append(prob_teorica * n_muestras)
        
    # 3. Agrupamiento de casilleros con frecuencias esperadas bajas (< 5)
    f_obs_filtrada = []
    f_esp_filtrada = []
    acum_obs = 0
    acum_esp = 0
    
    for o, e in zip(f_obs, f_esp):
        acum_obs += o
        acum_esp += e
        if acum_esp >= 5:
            f_obs_filtrada.append(acum_obs)
            f_esp_filtrada.append(acum_esp)
            acum_obs = 0
            acum_esp = 0
            
    # Si quedó un remanente al final, lo sumamos al último grupo válido
    if acum_esp > 0 and len(f_obs_filtrada) > 0:
        f_obs_filtrada[-1] += acum_obs
        f_esp_filtrada[-1] += acum_esp

    # 4. Ejecución del Test Estadístico de Chi-Cuadrado
    resultado_chi2 = stats.chisquare(f_obs_filtrada, f_exp=f_esp_filtrada)
    
    # 5. Diagnóstico final por consola para tu informe
    print("\n[Resultados del Test de Chi-Cuadrado]")
    print(f"p-value obtenido: {resultado_chi2.pvalue:.4f}")
    
    if resultado_chi2.pvalue > alpha:
        print(f"  > Conclusión: p-value > {alpha}. NO se rechaza H0.")
        print("                El generador de Poisson es estadísticamente válido.")
    else:
        print(f"  > Conclusión: p-value <= {alpha}. Se RECHAZA H0.")
        print("                El generador presenta desvíos en la aleatoriedad.")