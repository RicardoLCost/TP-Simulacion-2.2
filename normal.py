import uniforme
import math
import scipy.stats as stats

def inversa(m, d):
  return m + d * math.sqrt(-2*math.log(uniforme.generador_uniforme())) * math.cos(2*math.pi*uniforme.generador_uniforme())

def rechazo(m, d):
  while True:
        u1 = uniforme.generador_uniforme()
        if u1 == 0: u1 = 1e-9
        y_candidato = -math.log(u1)  # Exponencial con lambda = 1
      
        u2 = uniforme.generador_uniforme()
        
        if u2 <= math.exp(-0.5 * (y_candidato - 1)**2):
            signo = 1 if uniforme.generador_uniforme() < 0.5 else -1
            z_normal_estandar = y_candidato * signo
            return m + z_normal_estandar * d
        
def testeo(m, d):
    """
    Realiza exclusivamente el testeo estadístico formal (sin gráficos)
    para los generadores de la distribución Normal(m, d).
    """
    n = 10000  # Cantidad de muestras para la prueba
    print(f"--- Iniciando Testeo Estadístico para Normal(media={m}, desv_est={d}) ---")
    
    # 1. Generamos las listas de muestras usando tus funciones externas
    muestras_inversa = [inversa(m, d) for _ in range(n)]
    muestras_rechazo = [rechazo(m, d) for _ in range(n)]
    
    # 2. Ejecución del Test de Kolmogorov-Smirnov (KS)
    # Compara cada muestra contra la función de distribución acumulada teórica
    res_inversa = stats.kstest(muestras_inversa, 'norm', args=(m, d))
    res_rechazo = stats.kstest(muestras_rechazo, 'norm', args=(m, d))
    
    # 3. Presentación de conclusiones por consola
    alpha = 0.05
    print("\n[Resultados del Test KS (Nivel de significación alpha = 0.05)]")
    
    print(f"Método Inversa (Box-Muller) -> p-value: {res_inversa.pvalue:.4f}")
    if res_inversa.pvalue > alpha:
        print("  > Conclusión: El p-value es mayor que alpha. NO se rechaza H0.")
        print("                La muestra sigue una distribución Normal de manera válida.")
    else:
        print("  > Conclusión: El p-value es menor o igual que alpha. Se RECHAZA H0.")
        print("                El generador por INVERSA presenta anomalías estocásticas.")
        
    print(f"\nMétodo Rechazo              -> p-value: {res_rechazo.pvalue:.4f}")
    if res_rechazo.pvalue > alpha:
        print("  > Conclusión: El p-value es mayor que alpha. NO se rechaza H0.")
        print("                La muestra sigue una distribución Normal de manera válida.")
    else:
        print("  > Conclusión: El p-value es menor o igual que alpha. Se RECHAZA H0.")
        print("                El generador por RECHAZO presenta anomalías estocásticas.")