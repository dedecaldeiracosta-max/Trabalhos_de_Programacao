
def raiz_quadrada(a):
    x = a
    for i in range(10):
        x = (x + a / x) / 2
    return x


def sin(x, N):
    resultado = 0
    for i in range(N):
        termo = x ** (2 * i + 1)
        denominador = 1

        for j in range(1, 2 * i + 2):
            denominador = denominador * j

        if i % 2 == 0:
            resultado = resultado + termo / denominador
        else:
            resultado = resultado - termo / denominador

    return resultado


def cos(x, N):
    resultado = 0
    for i in range(N):
        termo = x ** (2 * i)
        denominador = 1

        for j in range(1, 2 * i + 1):
            denominador = denominador * j

        if i % 2 == 0:
            resultado = resultado + termo / denominador
        else:
            resultado = resultado - termo / denominador

    return resultado


def tan(x, N):
    seno = sin(x, N)
    cosseno = cos(x, N)
    return seno / cosseno


def cot(x, N):
    tangente = tan(x, N)
    return 1 / tangente


def exp(x, N):
    resultado = 0

    for i in range(N):
        termo = x ** i
        denominador = 1

        for j in range(1, i + 1):
            denominador = denominador * j

        resultado = resultado + termo / denominador

    return resultado
