horarios = ["15:00", "18:00", "21:00"]
salas = {
    "Sala 1": {
        "Fila": 15,
        "Cadeiras": 10,
        "Preco": 6.50
    },
    "Sala 2": {
        "Fila": 20,
        "Cadeiras": 15,
        "Preco": 8.00
    },
    "Sala 3": {
        "Fila": 8,
        "Cadeiras": 5,
        "Preco": 5.00
    },
    "Sala 4": {
        "Fila": 12,
        "Cadeiras": 3,
        "Preco": 7.25
    },
    "Sala 5": {
        "Fila": 17,
        "Cadeiras": 12,
        "Preco": 5.75
    }
}

def criar_sala(num_filas, num_cadeiras):
    sala = []
    for i in range(num_filas):
        fila =[0] * num_cadeiras
        sala.append(fila)
    return sala

def criar_centro_comercial():
    centro = {}
    for nome_sala, configuracao in salas.items():
        centro[nome_sala] = {}
        for horario in horarios:
            centro[nome_sala][horario] = criar_sala(
                configuracao["Fila"],
                configuracao["Cadeiras"]
            )
    return centro
