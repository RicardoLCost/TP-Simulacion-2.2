import uniforme
from matplotlib import collections
from scipy import stats


def inversa(valores, probabilidades):
  """
    Genera una variable aleatoria Empírica Discreta mediante el método 
    de la Transformada Inversa Discreta por intervalos de probabilidad acumulada.
    
    Parámetros:
    - valores: Lista con los valores numéricos posibles.
    - probabilidades: Lista con las probabilidades individuales asociadas (deben sumar 1.0).
    """
  u = uniforme.generador_uniforme()
    
  acumulada = 0.0
    # Recorremos en paralelo cada valor con su probabilidad
  for i in range(len(valores)):
        acumulada += probabilidades[i]
        if u < acumulada:
            return valores[i]
            
    # Salvaguarda por si u da un valor marginalmente cercano a 1.0 debido a redondeos
  return valores[-1]

def testeo(valores, probabilidades): 
    """
    Realiza exclusivamente el testeo estadístico formal (sin gráficos)
    para el generador Empírico Discreto usando Chi-Cuadrado.
    """
    n_muestras = 10000
    alpha = 0.05
    print(f"--- Iniciando Testeo Estadístico para Empírica Discreta ({len(valores)} categorías) ---")
    
    # 1. Muestreo simulado
    muestras = [inversa(valores, probabilidades) for _ in range(n_muestras)]
    
    # 2. Conteo de frecuencias observadas
    frec_observadas_dict = collections.Counter(muestras)
    
    f_obs = []
    f_esp = []
    
    # Emparejamos cada valor teórico para comparar su frecuencia observada vs esperada
    for i, v in enumerate(valores):
        f_obs.append(frec_observadas_dict[v])
        
        # Frecuencia esperada = probabilidad por n_muestras
        f_esp.append(probabilidades[i] * n_muestras)
        
    # 3. Agrupamiento de casilleros si alguna frecuencia esperada fuese < 5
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
    if acum_esp > 0 and len(f_obs_filtrada) > 0:
        f_obs_filtrada[-1] += acum_obs
        f_esp_filtrada[-1] += acum_esp

    # 4. Ejecución del test estadístico
    resultado_chi2 = stats.chisquare(f_obs_filtrada, f_exp=f_esp_filtrada)
    
    # 5. Salida de datos para tu informe
    print("\n[Resultados del Test de Chi-Cuadrado]")
    print(f"p-value obtenido: {resultado_chi2.pvalue:.4f}")
    
    if resultado_chi2.pvalue > alpha:
        print(f"  > Conclusión: p-value > {alpha}. NO se rechaza H0. El generador empírico es válido.")
    else:
        print(f"  > Conclusión: p-value <= {alpha}. Se RECHAZA H0. Hay discrepancia con las probabilidades dadas.")