from math import cos, sin, tan, radians

a = float(input('digite um ângulo: '))

radianos=radians(a)

cos=cos(radianos)
sin=sin(radianos)
tan=tan(radianos)

print(f"O cosseno de {a}° : {cos:.2f}")
print(f"O seno de {a}° : {sin:.2f}")
print(f"A tangente de {a}° : {tan:.2f}")