import tkinter as tk

# Pontuação
vitorias_X = 0
vitorias_O = 0
empates = 0

jogador = "X"
tabuleiro = [" "] * 9
fim_jogo = False
modo_jogo = "humano"


def verificar_vitoria(tabuleiro):
    combinacoes = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for c in combinacoes:
        if (tabuleiro[c[0]] == tabuleiro[c[1]] == tabuleiro[c[2]]
                and tabuleiro[c[0]] != " "):
            return True

    return False


def posicoes_livres(tabuleiro):
    livres = []
    for i in range(9):
        if tabuleiro[i] == " ":
            livres.append(i)
    return livres


def identificar_vencedor(tabuleiro):
    if verificar_vitoria(tabuleiro):
        for jogador in ["X", "O"]:
            for c in [
                [0, 1, 2], [3, 4, 5], [6, 7, 8],
                [0, 3, 6], [1, 4, 7], [2, 5, 8],
                [0, 4, 8], [2, 4, 6]
            ]:
                if (tabuleiro[c[0]] == tabuleiro[c[1]] == tabuleiro[c[2]] == jogador):
                    return jogador
    return None


def copiar_tabuleiro(tabuleiro):
    novo_tabuleiro = []
    for posicao in tabuleiro:
        novo_tabuleiro.append(posicao)
    return novo_tabuleiro


def avaliar_tabuleiro(tabuleiro):
    vencedor = identificar_vencedor(tabuleiro)
    if vencedor == "X":
        return 1
    elif vencedor == "O":
        return -1
    elif len(posicoes_livres(tabuleiro)) == 0:
        return 0
    else:
        return None


def procurar_melhor_resultado(tabuleiro, jogador_atual):
    resultado = avaliar_tabuleiro(tabuleiro)
    if resultado is not None:
        return resultado
    resultados = []
    for posicao in posicoes_livres(tabuleiro):
        novo_tabuleiro = copiar_tabuleiro(tabuleiro)
        novo_tabuleiro[posicao] = jogador_atual
        if jogador_atual == "X":
            proximo_jogador = "O"
        else:
            proximo_jogador = "X"
        resultado = procurar_melhor_resultado(
            novo_tabuleiro, proximo_jogador
        )
        resultados.append(resultado)
    if jogador_atual == "X":
        return max(resultados)
    else:
        return min(resultados)


def escolher_melhor_jogada(tabuleiro, jogador):
    melhor_resultado = None
    melhor_posicao = None
    for posicao in posicoes_livres(tabuleiro):
        novo_tabuleiro = copiar_tabuleiro(tabuleiro)
        novo_tabuleiro[posicao] = jogador
        if jogador == "X":
            proximo_jogador = "O"
        else:
            proximo_jogador = "X"
        resultado = procurar_melhor_resultado(
            novo_tabuleiro, proximo_jogador
        )
        if melhor_resultado is None:
            melhor_resultado = resultado
            melhor_posicao = posicao
        elif jogador == "X" and resultado > melhor_resultado:
            melhor_resultado = resultado
            melhor_posicao = posicao
        elif jogador == "O" and resultado < melhor_resultado:
            melhor_resultado = resultado
            melhor_posicao = posicao
    return melhor_posicao





def jogar(posicao):
    global jogador, fim_jogo
    global vitorias_X, vitorias_O, empates

    if tabuleiro[posicao] != " " or fim_jogo:
        return

    tabuleiro[posicao] = "O"
    botoes[posicao]["text"] = "O"

    if verificar_vitoria(tabuleiro):
        mensagem["text"] = "O jogador (O) venceu!"
        vitorias_O += 1
        fim_jogo = True

    elif " " not in tabuleiro:
        mensagem["text"] = "Empate!"
        empates += 1
        fim_jogo = True

    else:
        melhor_posicao = escolher_melhor_jogada(tabuleiro, "X")
        tabuleiro[melhor_posicao] = "X"
        botoes[melhor_posicao]["text"] = "X"
        if verificar_vitoria(tabuleiro):
            mensagem["text"] = "O jogador (X) venceu!"
            vitorias_X += 1
            fim_jogo = True
        elif " " not in tabuleiro:
            mensagem["text"] = "Empate!"
            empates += 1
            fim_jogo = True
        else:
            mensagem["text"] = "É a tua vez (O)."
    score["text"] = ("X: " + str(vitorias_X) +
                     " | O: " + str(vitorias_O) +
                     " | Empates: " + str(empates))


def jogada_computador():
    global jogador, fim_jogo
    global vitorias_X, vitorias_O, empates
    melhor_posicao = escolher_melhor_jogada(tabuleiro, jogador)
    tabuleiro[melhor_posicao] = jogador
    botoes[melhor_posicao]["text"] = jogador
    if verificar_vitoria(tabuleiro):
        mensagem["text"] = "O computador " + jogador + " venceu!"

        if jogador == "X":
            vitorias_X += 1
        else:
            vitorias_O += 1
        fim_jogo = True
    elif " " not in tabuleiro:
        mensagem["text"] = "Empate!"
        empates += 1
        fim_jogo = True
    else:
        if jogador == "X":
            jogador = "O"
        else:
            jogador = "X"
    score["text"] = ("X: " + str(vitorias_X) +
                     " | O: " + str(vitorias_O) +
                     " | Empates: " + str(empates))
    if not fim_jogo and modo_jogo == "Computador":
        janela.after(700, jogada_computador)

def novo_jogo():
    global jogador, tabuleiro, fim_jogo

    jogador = "X"
    tabuleiro = [" "] * 9
    fim_jogo = False

    for botao in botoes:
        botao["text"] = " "

    if modo_jogo == "Humano":
       melhor_posicao = escolher_melhor_jogada(tabuleiro, "X")
       tabuleiro[melhor_posicao] = "X"
       botoes[melhor_posicao]["text"] = "X"
       mensagem["text"] = "É a vez do jogador X"
    else:
        mensagem["text"] = "Computador X a jogar..."
        janela.after(700, jogada_computador)


# Criar janela
janela = tk.Tk()
janela.title("Jogo do Galo")
janela.geometry("450x500")

mensagem = tk.Label(janela, text="É a vez do jogador X",
                    font=("Arial", 14))
mensagem.pack(pady=10)


def selecionar_modo(modo):
    global modo_jogo
    modo_jogo = modo
    novo_jogo()

botao_humano = tk.Button(
    janela,
    text="Humano vs Computador",
    command = lambda: selecionar_modo("Humano")
)
botao_humano.place(x = 20, y = 400)
botao_computador = tk.Button(
    janela,
    text="Computador vs Computador",
    command = lambda: selecionar_modo("Computador")
)
botao_computador.place(x = 180, y = 400)


# Criar os 9 botões
botoes = []

for i in range(9):
    botao = tk.Button(
        janela,
        text=" ",
        font=("Arial", 25),
        width=5,
        height=2,
        command=lambda i=i: jogar(i)
    )

    botao.place(x=35 + (i % 3) * 100,
                y=65 + (i // 3) * 85)

    botoes.append(botao)

score = tk.Label(janela, text="X: 0 | O: 0 | Empates: 0",
                 font=("Arial", 12))
score.place(x=65, y=330)

botao_novo = tk.Button(janela, text="Novo jogo",
                       command=novo_jogo)
botao_novo.place(x=135, y=370)

janela.mainloop()
