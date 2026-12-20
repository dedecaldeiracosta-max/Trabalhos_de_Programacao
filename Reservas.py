def letras_colunas(num_cadeiras):
    letras = []
    for i in range(num_cadeiras):
        letras.append(chr(ord("A") + i))
    return letras

def encontrar_lugares_disponiveis(matriz_sala, n):
    lugares = []
    num_filas = len(matriz_sala)
    num_cadeiras = len(matriz_sala[0])
    for i in range(num_filas):
        for j in range(num_cadeiras):
            if matriz_sala[i][j] == 0:
                lugares.append((i, j))
                if len(lugares) == n:
                    return lugares
    return None

def realizar_reserva(matriz_sala, n):
    num_filas = len(matriz_sala)
    num_cadeiras = len(matriz_sala[0])
    total_lugares = num_filas * num_cadeiras
    if n < 1 or n > total_lugares:
        print("Números de lugares Inválido")
        return False
    lugares_disponiveis = encontrar_lugares_disponiveis(
        matriz_sala, n
    )
    if lugares_disponiveis is None:
        print("Não existem lugares suficientes disponíveis.")
        return False
    lugares = []
    letras = letras_colunas(num_cadeiras)
    for fila, coluna in lugares_disponiveis:
        matriz_sala[fila][coluna] = 1
        lugares.append(str(fila + 1) + letras[coluna])
    print("Reserva realizada com sucesso")
    print("Lugares:", ",".join(lugares))
    return True

def mostrar_ocupacao_texto(matriz_sala):
    num_filas = len(matriz_sala)
    num_cadeiras = len(matriz_sala[0])
    letras = letras_colunas(num_cadeiras)
    print("    ", " ".join(letras))
    for i in range(num_filas):
        linha = []
        for j in range(num_cadeiras):
            if matriz_sala[i][j] == 0:
                linha.append(".")
            else:
                linha.append("X")
        print("Fila", i + 1, " ".join(linha))

def calcular_estatisticas(matriz_sala, preco):
    total_lugares = len(matriz_sala) * len(matriz_sala[0])
    ocupados = 0
    for fila in matriz_sala:
        ocupados += sum(fila)
    taxa_ocupacao = (ocupados / total_lugares) * 100
    receita = ocupados * preco
    return ocupados, total_lugares, taxa_ocupacao, receita
