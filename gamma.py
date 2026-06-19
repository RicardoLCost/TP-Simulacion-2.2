import math
import uniforme

def inversa(k, a):
  return -1/a*math.log(math.prod([uniforme.generador_uniforme() for _ in range(k)]))

