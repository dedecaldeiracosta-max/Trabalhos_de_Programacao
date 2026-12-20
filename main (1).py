import MyMath
import math

x = 1
N = 10

print("Raiz Quadrada com MyMath:", MyMath.raiz_quadrada(25))
print("Raiz Quadrada com math:", math.sqrt(25))

print("Seno com MyMath:", MyMath.sin(x, N))
print("Seno com math:", math.sin(x))

print("Cosseno com MyMath:", MyMath.cos(x, N))
print("Cosseno com math:", math.cos(x))

print("Tangente com MyMath:", MyMath.tan(x, N))
print("Tangente com math:", math.tan(x))

print("Cotangente com MyMath:", MyMath.cot(x, N))
print("Cotangente com math:", 1 / math.tan(x))

print("Exponencial com MyMath:", MyMath.exp(x, N))
print("Exponencial com math:", math.exp(x))
