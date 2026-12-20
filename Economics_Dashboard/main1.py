import matplotlib.pyplot as plt
from Cinema import horarios, salas, criar_centro_comercial
from Reservas import(
    realizar_reserva,
    mostrar_ocupacao_texto,
    calcular_estatisticas
)

def escolher_sala():
    print("Salas de Cinema")
    for nome_sala in  salas:
        print(nome_sala)
    escolha = input("Escolha uma Sala: ").strip()
    if escolha.isdigit():
        escolha = "Sala" + escolha
    if escolha in salas:
        return escolha
    print("Escolha Inválida")
    return None

def escolher_horario():
    print("Horários")
    for horario in horarios:
        print(horario)
    escolha = input("Escolha um horário: ").strip()
    if escolha in horarios:
        return escolha
    print("Horário Inválido")
    return None

def mostrar_grafico(matriz_sala, nome_sala, horario):
    plt.imshow(matriz_sala, cmap = "hot", interpolation = "nearest")
    num_filas = len(matriz_sala)
    num_cadeiras = len(matriz_sala[0])
    plt.xticks(range(num_cadeiras), range(1, num_cadeiras + 1))
    plt.yticks(range(num_filas), range(1, num_filas + 1))
    plt.title("Ocupação da " + nome_sala + " - " + horario)
    plt.xlabel("Cadeiras")
    plt.ylabel("Filas")
    plt.colorbar(label = "Ocupação(0 = Livres, 1 = Ocupados)")
    plt.show()

def gerir_reservas(centro):
    nome_sala = escolher_sala()
    if nome_sala is None:
        return
    horario = escolher_horario()
    if horario is None:
        return
    matriz_sala = centro[nome_sala][horario]
    preco = salas[nome_sala]["Preco"]
    while True:
        print("Gestão de Reservas")
        print("Sala:", nome_sala)
        print("Horário:", horario)
        print("1. Mostrar Ocupação")
        print("2. Realizar Reserva")
        print("3. Mostrar estatisticas")
        print("4. Mostrar Gráfico")
        print("5. Voltar ao Menu Principal")
        opcao = input("Escolha uma Opção: ")
        if opcao == "1":
            mostrar_ocupacao_texto(matriz_sala)
        elif opcao == "2":
            try:
                n = int(input("Quantos lugares pretende reservar?: "))
                realizar_reserva(matriz_sala, n)
            except ValueError:
                print("Introduza um número válido")
        elif opcao == "3":
            ocupados, total, taxa, receita = calcular_estatisticas(
                matriz_sala, preco
            )
            print("Estatísticas")
            print("Lugares Ocupados:", ocupados)
            print("Lotação total:", total)
            print("Taxa de Ocupação:", round(taxa, 2), "%")
            print("Receita:", round(receita, 2), "€" )
        elif opcao == "4":
            mostrar_grafico(matriz_sala, nome_sala, horario)
        elif opcao == "5":
            break
        else:
            print("Opção Invalida")

def mostrar_total_centro(centro):
    receita_total = 0
    print("Receita do Centro Comercial")
    for nome_sala in salas:
        receita_sala = 0
        preco = salas[nome_sala]["Preco"]
        print("\n" + nome_sala)
        for horario in horarios:
            matriz_sala = centro[nome_sala][horario]
            ocupados, total, taxa, receita = calcular_estatisticas(
                matriz_sala, preco
            )
            receita_sala += receita
            print(
                horario,
                "-",
                round(receita, 2),
                "€"
            )
        receita_total += receita_sala
        print("Total da Sala:", round(receita_sala, 2), "€")
    print("Receita total:", round(receita_total, 2), "€")

def menu_principal():
    centro = criar_centro_comercial()
    while True:
        print("Gestão de Salas de Cinema")
        print("1. Gerir Reserva")
        print("2. Consultar Receita do centro comercial")
        print("3. Sair")
        opcao =input("Escolha uma Opção: ")
        if opcao == "1":
            gerir_reservas(centro)
        elif opcao == "2":
            mostrar_total_centro(centro)
        elif opcao == "3":
            print("Programa Finalizado")
            break
        else:
            print("Opção Inválida")
if __name__ == "__main__":
    menu_principal()



