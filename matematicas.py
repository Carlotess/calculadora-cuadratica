import math

def resolver_cuadratica(a, b, c):
    """Resuelve ecuaciones cuadráticas ax² + bx + c = 0"""
    
    # Validar que sea una ecuación cuadrática válida
    if a == 0:
        if b == 0:
            return {"error": "No es una ecuación válida (a=0, b=0)"}
        else:
            # Es una ecuación lineal
            x = -c / b
            return {
                "tipo": "Ecuación lineal (a=0)",
                "R1": x,
                "R2": x
            }
    
    # Calcular discriminante
    discriminante = b**2 - 4*a*c
    
    if discriminante > 0:
        # Raíces reales y distintas
        r1 = (-b + math.sqrt(discriminante)) / (2*a)
        r2 = (-b - math.sqrt(discriminante)) / (2*a)
        return {
            "tipo": "Dos raíces reales distintas",
            "R1": r1,
            "R2": r2
        }
    elif discriminante == 0:
        # Raíz real doble
        r = -b / (2*a)
        return {
            "tipo": "Una raíz real doble",
            "R1": r,
            "R2": r
        }
    else:
        # Raíces complejas
        real = -b / (2*a)
        imaginario = math.sqrt(abs(discriminante)) / (2*a)
        return {
            "tipo": "Dos raíces complejas conjugadas",
            "R1": complex(real, imaginario),
            "R2": complex(real, -imaginario)
        }