import random


def inversa(tn, ns, p):
    x = 0
    for _ in range(ns):
        r = random.random()
        if r <= p:
            s = 1
            x += 1
        else:
            s = 0

        p = (tn * p - s) / (tn - 1.0)
        tn -= 1.0
    return x

