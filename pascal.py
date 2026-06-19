import math
import uniforme

def inversa(k,p):
    q = 1 - p
    tr = 1.0
    qr = math.log(q)
    
    for _ in range(k):
        u = uniforme.generador_uniforme()
        if u == 0: u = 1e-9  # Salvaguarda matemática
        tr *= u
        
    nx = math.log(tr) / qr
    return int(nx)

