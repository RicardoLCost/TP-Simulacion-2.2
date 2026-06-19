import uniforme
import scipy.stats as stats
import collections

def inversa(n, p):
    """
    Genera una variable aleatoria con distribución Binomial(n, p)
    utilizando el método de la Transformada Inversa Discreta por recursión.
    
    Parámetros:
    - n: Número total de ensayos (entero positivo).
    - p: Probabilidad de éxito (0 < p < 1).
    """
    u = uniforme.generador_uniforme()
    
    # Inicialización para k = 0
    k = 0
    prob_puntual = (1 - p) ** n
    prob_acumulada = prob_puntual
    
    # Factor constante para la recursión
    factor_p = p / (1 - p)
    
    # Bucle de búsqueda por escalones (Transformada Inversa Discreta)
    while u > prob_acumulada:
        # Calculamos la probabilidad del siguiente escalón por recurrencia
        prob_puntual *= ((n - k) / (k + 1)) * factor_p
        prob_acumulada += prob_puntual
        k += 1
        
        # Salvaguarda teórica por redondeo flotante
        if k >= n:
            return n
            
    return k

def testeo(n, p):
    cantidad_muestras = 10000
    print(f"--- Iniciando Testeo Estadístico para Binomial(n={n}, p={p}) ---")
    
    # 1. Generamos la muestra con tu función
    muestras = [inversa(n, p) for _ in range(cantidad_muestras)]
    
    # 2. Contamos frecuencias observadas
    frec_observadas_dict = collections.Counter(muestras)
    
    f_obs = []
    f_esp = []
    
    # Evaluamos todos los posibles éxitos desde 0 hasta n
    for k in range(n + 1):
        f_obs.append(frec_observadas_dict[k])
        
        # Probabilidad teórica exacta de la binomial
        prob_teorica = stats.binom.pmf(k, n, p)
        f_esp.append(prob_teorica * cantidad_muestras)
        
    # Agrupamos categorías con frecuencias esperadas bajas (< 5)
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

    # 3. Ejecutar el test
    resultado_chi2 = stats.chisquare(f_obs_filtrada, f_exp=f_esp_filtrada)
    
    # 4. Mostrar conclusiones
    alpha = 0.05
    print("\n[Resultados del Test de Chi-Cuadrado]")
    print(f"p-value obtenido: {resultado_chi2.pvalue:.4f}")
    
    if resultado_chi2.pvalue > alpha:
        print(f"  > Conclusión: p-value > {alpha}. NO se rechaza H0. El generador es válido.")
    else:
        print(f"  > Conclusión: p-value <= {alpha}. Se RECHAZA H0. El generador tiene desvíos.")
