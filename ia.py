import heapq
from collections import deque
import networkx as nx
import matplotlib.pyplot as plt
import random


# Representação do grafo

regioes = {
    "Base": {
        "distancias": {
            "Melgaço": {"distancia": 10, "bloqueado": False},
            "Ponte da Barca": {"distancia": 15, "bloqueado": False},
            "Braga": {"distancia": 20, "bloqueado": False}
        },
        "populacao": 0,
        "grau_afetacao": 0,
        "veiculos_acessiveis": ["camiao", "drone", "helicoptero"],
        "tempo_critico": float("inf")
    },
    
    "Melgaço": {
        "distancias": {
            "Base": {"distancia": 10, "bloqueado": False},
            "Castro Laboreiro": {"distancia": 20, "bloqueado": False},
            "Ponte da Barca": {"distancia": 25, "bloqueado": False}
        },
        "populacao": 1200,
        "grau_afetacao": 3,
        "veiculos_acessiveis": ["camiao", "drone"],
        "tempo_critico": 8  # horas
    },
    "Castro Laboreiro": {
        "distancias": {
            "Melgaço": {"distancia": 20, "bloqueado": False},
            "Arcos de Valdevez": {"distancia": 30, "bloqueado": False},
            "Soajo": {"distancia": 25, "bloqueado": False}
        },
        "populacao": 800,
        "grau_afetacao": 2,
        "veiculos_acessiveis": ["drone"],
        "tempo_critico": 10  # horas
    },
    "Arcos de Valdevez": {
        "distancias": {
            "Castro Laboreiro": {"distancia": 30, "bloqueado": False},
            "Soajo": {"distancia": 15, "bloqueado": False},
            "Ponte da Barca": {"distancia": 20, "bloqueado": False}
        },
        "populacao": 2500,
        "grau_afetacao": 4,
        "veiculos_acessiveis": ["camiao", "helicoptero"],
        "tempo_critico": 6  # horas
    },
    "Soajo": {
        "distancias": {
            "Arcos de Valdevez": {"distancia": 15, "bloqueado": False},
            "Lindoso": {"distancia": 10, "bloqueado": False},
            "Castro Laboreiro": {"distancia": 25, "bloqueado": False}
        },
        "populacao": 600,
        "grau_afetacao": 1,
        "veiculos_acessiveis": ["drone"],
        "tempo_critico": 12  # horas
    },
    "Lindoso": {
        "distancias": {
            "Soajo": {"distancia": 10, "bloqueado": False},
            "Ponte da Barca": {"distancia": 15, "bloqueado": False},
            "Campo do Gerês": {"distancia": 20, "bloqueado": False}
        },
        "populacao": 700,
        "grau_afetacao": 2,
        "veiculos_acessiveis": ["camiao", "drone"],
        "tempo_critico": 9  # horas
    },
    "Ponte da Barca": {
        "distancias": {
            "Lindoso": {"distancia": 15, "bloqueado": False},
            "Braga": {"distancia": 38, "bloqueado": False},
            "Arcos de Valdevez": {"distancia": 20, "bloqueado": False}
        },
        "populacao": 3000,
        "grau_afetacao": 5,
        "veiculos_acessiveis": ["camiao", "helicoptero"],
        "tempo_critico": 5  # horas
    },
    "Braga": {
        "distancias": {
            "Ponte da Barca": {"distancia": 38, "bloqueado": False},
            "Terras de Bouro": {"distancia": 34, "bloqueado": False},
            "Vieira do Minho": {"distancia": 35, "bloqueado": False}
        },
        "populacao": 50000,
        "grau_afetacao": 3,
        "veiculos_acessiveis": ["camiao", "helicoptero"],
        "tempo_critico": 7  # horas
    },
    "Terras de Bouro": {
        "distancias": {
            "Braga": {"distancia": 34, "bloqueado": False},
            "Campo do Gerês": {"distancia": 12, "bloqueado": False},
            "Vieira do Minho": {"distancia": 25, "bloqueado": False}
        },
        "populacao": 1500,
        "grau_afetacao": 4,
        "veiculos_acessiveis": ["camiao", "drone"],
        "tempo_critico": 6  # horas
    },
    "Campo do Gerês": {
        "distancias": {
            "Terras de Bouro": {"distancia": 12, "bloqueado": False},
            "Pitões das Júnias": {"distancia": 25, "bloqueado": False},
            "Lindoso": {"distancia": 20, "bloqueado": False}
        },
        "populacao": 500,
        "grau_afetacao": 2,
        "veiculos_acessiveis": ["drone"],
        "tempo_critico": 10  # horas
    },
    "Pitões das Júnias": {
        "distancias": {
            "Campo do Gerês": {"distancia": 25, "bloqueado": False},
            "Montalegre": {"distancia": 20, "bloqueado": False},
            "Vieira do Minho": {"distancia": 30, "bloqueado": False}
        },
        "populacao": 400,
        "grau_afetacao": 3,
        "veiculos_acessiveis": ["drone"],
        "tempo_critico": 11  # horas
    },
    "Montalegre": {
        "distancias": {
            "Pitões das Júnias": {"distancia": 20, "bloqueado": False},
            "Vieira do Minho": {"distancia": 30, "bloqueado": False},
            "Terras de Bouro": {"distancia": 35, "bloqueado": False}
        },
        "populacao": 1700,
        "grau_afetacao": 5,
        "veiculos_acessiveis": ["camiao", "helicoptero"],
        "tempo_critico": 5  # horas
    },
    "Vieira do Minho": {
        "distancias": {
            "Montalegre": {"distancia": 30, "bloqueado": False},
            "Braga": {"distancia": 35, "bloqueado": False},
            "Terras de Bouro": {"distancia": 25, "bloqueado": False}
        },
        "populacao": 5000,
        "grau_afetacao": 4,
        "veiculos_acessiveis": ["camiao", "helicoptero"],
        "tempo_critico": 6  # horas
    }
}


# Atributos dos veículos
veiculos = {
    "camiao": {
        "capacidade_carga": 1000,  # kg
        "autonomia": 200,  # km
        "velocidade": 60  # km/h
    },
    "drone": {
        "capacidade_carga": 50,  # kg
        "autonomia": 50,  # km
        "velocidade": 40  # km/h
    },
    "helicoptero": {
        "capacidade_carga": 500,  # kg
        "autonomia": 300,  # km
        "velocidade": 150  # km/h
    }
}

# Fatores de influência das condições meteorológicas
condicoes_meteorologicas = {
    "limpo": 1.0,  # Sem impacto
    "nublado": 1.1,  # Leve impacto
    "chuva": 1.3,  # Moderado
    "tempestade": 1.6,  # Significativo
    "neve": 2.0   # Grave
}

############################################
################## UTILS ###################



def desenhar_grafo(regioes):
    G = nx.Graph()

    for regiao, dados in regioes.items():
        G.add_node(regiao)
        for vizinho, info in dados["distancias"].items():
            G.add_edge(regiao, vizinho, weight=info["distancia"])

    pos = nx.spring_layout(G)  # Layout para a posição dos nós
    weights = nx.get_edge_attributes(G, 'weight').values()
    nx.draw(G, pos, with_labels=True, node_size=700, node_color='skyblue', font_size=10, font_weight='bold')
    nx.draw_networkx_edge_labels(G, pos, edge_labels={(u, v): f'{d["weight"]}' for u, v, d in G.edges(data=True)})
    plt.show()


def calcular_necessidades(regiao):
    grau_afetacao = regiao["grau_afetacao"]
    populacao = regiao["populacao"]

    # Fórmulas para calcular suprimentos com base na gravidade e população
    comida = populacao * 0.05 * grau_afetacao  # kg por pessoa ajustado pelo grau de afetação
    agua = populacao * 0.1 * grau_afetacao      # litros por pessoa ajustado pelo grau de afetação
    medicamentos = populacao * 0.01 * grau_afetacao  # doses por pessoa ajustado pelo grau de afetação

    #print(f"regiao {regiao} precisa de {comida} de comida, {agua} de agua e {medicamentos} de medicamentos")

    return {
        "comida": comida,
        "agua": agua,
        "medicamentos": medicamentos
    }
    
# Função para calcular custo considerando as condições meteorológicas
def custo_acao(regiao_atual, regiao_destino, veiculo, grafo, condicao_climatica):
    # Verificar se a estrada está bloqueada
    if grafo[regiao_atual]["distancias"][regiao_destino]["bloqueado"]:
        return float("inf")  # Custo infinito se a estrada estiver bloqueada
    # Verificar restrições com base nas condições climáticas
    
    fator_climatico = condicoes_meteorologicas.get(condicao_climatica, 1.0)
    distancia = grafo[regiao_atual]["distancias"][regiao_destino]["distancia"]
    velocidade = veiculos[veiculo]["velocidade"]
    autonomia = veiculos[veiculo]["autonomia"]

    # Verificar se o veículo tem autonomia suficiente para ir e voltar
    if distancia * 2 > autonomia:
        return float("inf")  # Veículo não tem autonomia suficiente

    tempo_viagem = distancia / velocidade * fator_climatico
    combustivel_gasto = distancia / autonomia * fator_climatico
    return (distancia + tempo_viagem + combustivel_gasto) * fator_climatico
    
    

def prioridade_regiao(regiao):
    gravidade = regiao["grau_afetacao"]
    populacao = regiao["populacao"]
    tempo_restante = regiao["tempo_critico"]
    return (gravidade * populacao) / max(tempo_restante, 1)

def atualizar_clima(condicao_climatica):
    seed = random.random()
    if seed < 0.25:
        estados = condicoes_meteorologicas.keys()
        novaCondicao = random.choice(list(estados))
        return novaCondicao
    return condicao_climatica


def atualizar_bloqueios(regioes, probabilidade_bloqueio=0.1):
    for regiao, dados in regioes.items():
        for vizinho, detalhes in dados["distancias"].items():
            if random.random() < probabilidade_bloqueio:
                detalhes["bloqueado"] = not detalhes["bloqueado"]  # Inverte o estado atual

############################################################
################## Algoritmos de procura ###################

def heuristica(no_atual, destino):
    return prioridade_regiao(regioes[no_atual])

def procura_a_estrela(grafo, origem, destino, veiculo, condicao_climatica):
    fila_prioridade = []
    heapq.heappush(fila_prioridade, (0, origem, []))
    visitados = set()
    custos = {origem: 0}

    while fila_prioridade:
        _, no_atual, caminho = heapq.heappop(fila_prioridade)

        if no_atual in visitados:
            continue

        caminho = caminho + [no_atual]
        visitados.add(no_atual)

        if no_atual == destino:
            return custos[no_atual], caminho

        for vizinho, dados in grafo[no_atual]["distancias"].items():
            if vizinho not in visitados:
                novo_custo = custos[no_atual] + custo_acao(no_atual, vizinho, veiculo, grafo, condicao_climatica)
                if vizinho not in custos or novo_custo < custos[vizinho]:
                    custos[vizinho] = novo_custo
                    prioridade = novo_custo + heuristica(vizinho, destino)
                    heapq.heappush(fila_prioridade, (prioridade, vizinho, caminho))

    return float("inf"), []  # Retorna infinito se o objetivo não for alcançável

def procura_em_profundidade(grafo, origem, destino):
    pilha = [(origem, [origem])]
    visitados = set()

    while pilha:
        no_atual, caminho = pilha.pop()

        if no_atual in visitados:
            continue

        visitados.add(no_atual)

        if no_atual == destino:
            return caminho

        for vizinho in grafo[no_atual]["distancias"]:
            if vizinho not in visitados:
                pilha.append((vizinho, caminho + [vizinho]))

    return []  # Retorna uma lista vazia se o objetivo não for alcançável

def procura_custouniforme(grafo, origem, destino, veiculo, condicao_climatica):
    fila_prioridade = []
    heapq.heappush(fila_prioridade, (0, origem, []))
    visitados = set()

    while fila_prioridade:
        custo_atual, no_atual, caminho = heapq.heappop(fila_prioridade)

        if no_atual in visitados:
            continue

        caminho = caminho + [no_atual]
        visitados.add(no_atual)

        if no_atual == destino:
            return custo_atual, caminho

        for vizinho, dados in grafo[no_atual]["distancias"].items():
            if vizinho not in visitados:
                custo_vizinho = custo_atual + custo_acao(no_atual, vizinho, veiculo, grafo, condicao_climatica)
                heapq.heappush(fila_prioridade, (custo_vizinho, vizinho, caminho))

    return float("inf"), []  # Retorna infinito se o objetivo não for alcançável

def procura_em_largura(grafo, origem, destino):
    fila = deque([(origem, [origem])])
    visitados = set()

    while fila:
        no_atual, caminho = fila.popleft()

        if no_atual in visitados:
            continue

        visitados.add(no_atual)

        if no_atual == destino:
            return caminho

        for vizinho in grafo[no_atual]["distancias"]:
            if vizinho not in visitados:
                fila.append((vizinho, caminho + [vizinho]))

    return []  # Retorna uma lista vazia se o objetivo não for alcançável




def procurar_gulosa(grafo, origem, destino, veiculo, condicao_climatica):
    fila_prioridade = []
    heapq.heappush(fila_prioridade, (0, origem, []))
    visitados = set()

    while fila_prioridade:
        _, no_atual, caminho = heapq.heappop(fila_prioridade)

        if no_atual in visitados:
            continue

        caminho = caminho + [no_atual]
        visitados.add(no_atual)

        if no_atual == destino:
            return caminho

        for vizinho, dados in grafo[no_atual]["distancias"].items():
            if vizinho not in visitados:
                prioridade = prioridade_regiao(regioes[vizinho])
                heapq.heappush(fila_prioridade, (prioridade, vizinho, caminho))

    return []  # Retorna uma lista vazia se o objetivo não for alcançável


def procura_prioritaria(grafo, origem, destino, veiculo, condicao_climatica):
    fila_prioridade = []
    heapq.heappush(fila_prioridade, (0, origem, []))
    visitados = set()

    while fila_prioridade:
        custo_atual, no_atual, caminho = heapq.heappop(fila_prioridade)

        if no_atual in visitados:
            continue

        caminho = caminho + [no_atual]
        visitados.add(no_atual)

        if no_atual == destino:
            return custo_atual, caminho

        for vizinho, dados in grafo[no_atual]["distancias"].items():
            if vizinho not in visitados:
                custo_vizinho = custo_atual + custo_acao(no_atual, vizinho, veiculo, grafo, condicao_climatica)
                prioridade = custo_vizinho + prioridade_regiao(regioes[vizinho])
                heapq.heappush(fila_prioridade, (prioridade, vizinho, caminho))

    return float("inf"), []  # Retorna infinito se o objetivo não for alcançável





def distribuir_suprimentos(base, regioes, grafo, condicao_climatica,opcao):
    necessidades = {nome: calcular_necessidades(dados) for nome, dados in regioes.items()}
    distribuicao = {nome: {"comida": 0, "agua": 0, "medicamentos": 0, "veiculo": []} for nome in regioes}

    # Ordena as regiões pela prioridade definida pela função prioridade_regiao
    regioes_ordenadas = sorted(regioes.keys(), key=lambda regiao: regioes[regiao]["grau_afetacao"], reverse=True)


    for regiao in regioes_ordenadas:
        necessidade = necessidades[regiao]
        #print(f"Necessidades da região {regiao}: Comida: {necessidade['comida']}, Água: {necessidade['agua']}, Medicamentos: {necessidade['medicamentos']} de grau {regioes[regiao]['grau_afetacao']}")
        while necessidade["comida"] > 0 or necessidade["agua"] > 0 or necessidade["medicamentos"] > 0:
            veiculo_alocado = False
            for veiculo, qtd in base["veiculos_disponiveis"].items():
                if qtd > 0:
                    
                    if opcao == 1: # Procura em largura
                        caminho = procura_em_largura(grafo, "Base", regiao)
                        if not caminho:
                            continue
                    elif opcao == 2: # A*
                        custo, caminho = procura_a_estrela(grafo, "Base", regiao, veiculo, condicao_climatica)
                        if custo == float("inf"):
                            continue
                    elif opcao == 3: # Custo uniforme
                        custo, caminho = procura_custouniforme(grafo, "Base", regiao, veiculo, condicao_climatica)
                        if custo == float("inf"):
                            continue
                    elif opcao == 4: # Procura em profundidade
                        caminho = procura_em_profundidade(grafo, "Base", regiao)
                        if not caminho:
                            continue
                    elif opcao == 5: # Procura gulosa
                        caminho = procurar_gulosa(grafo, "Base", regiao, veiculo, condicao_climatica)
                        if not caminho:
                            continue
                    
                    capacidade = veiculos[veiculo]["capacidade_carga"]
                    comida_a_enviar = min(necessidade["comida"], capacidade, base["suprimentos_disponiveis"]["comida"])
                    agua_a_enviar = min(necessidade["agua"], capacidade - comida_a_enviar, base["suprimentos_disponiveis"]["agua"])
                    medicamentos_a_enviar = min(necessidade["medicamentos"], capacidade - comida_a_enviar - agua_a_enviar, base["suprimentos_disponiveis"]["medicamentos"])

                    if comida_a_enviar > 0 or agua_a_enviar > 0 or medicamentos_a_enviar > 0:
                        distribuicao[regiao]["comida"] += comida_a_enviar
                        distribuicao[regiao]["agua"] += agua_a_enviar
                        distribuicao[regiao]["medicamentos"] += medicamentos_a_enviar
                        distribuicao[regiao]["veiculo"].append(veiculo)

                        base["veiculos_disponiveis"][veiculo] -= 1
                        base["suprimentos_disponiveis"]["comida"] -= comida_a_enviar
                        base["suprimentos_disponiveis"]["agua"] -= agua_a_enviar
                        base["suprimentos_disponiveis"]["medicamentos"] -= medicamentos_a_enviar

                        necessidade["comida"] -= comida_a_enviar
                        necessidade["agua"] -= agua_a_enviar
                        necessidade["medicamentos"] -= medicamentos_a_enviar

                        veiculo_alocado = True

                        # Abastecer as regiões intermediárias no caminho de volta
                        for ponto in reversed(caminho):
                            if ponto == "Base" or ponto == regiao:
                                continue

                            necessidade_intermediaria = necessidades[ponto]
                            comida_a_enviar = min(necessidade_intermediaria["comida"], capacidade, base["suprimentos_disponiveis"]["comida"])
                            agua_a_enviar = min(necessidade_intermediaria["agua"], capacidade - comida_a_enviar, base["suprimentos_disponiveis"]["agua"])
                            medicamentos_a_enviar = min(necessidade_intermediaria["medicamentos"], capacidade - comida_a_enviar - agua_a_enviar, base["suprimentos_disponiveis"]["medicamentos"])

                            if comida_a_enviar > 0 or agua_a_enviar > 0 or medicamentos_a_enviar > 0:
                                distribuicao[ponto]["comida"] += comida_a_enviar
                                distribuicao[ponto]["agua"] += agua_a_enviar
                                distribuicao[ponto]["medicamentos"] += medicamentos_a_enviar
                                distribuicao[ponto]["veiculo"].append(veiculo)

                                base["suprimentos_disponiveis"]["comida"] -= comida_a_enviar
                                base["suprimentos_disponiveis"]["agua"] -= agua_a_enviar
                                base["suprimentos_disponiveis"]["medicamentos"] -= medicamentos_a_enviar

                                necessidade_intermediaria["comida"] -= comida_a_enviar
                                necessidade_intermediaria["agua"] -= agua_a_enviar
                                necessidade_intermediaria["medicamentos"] -= medicamentos_a_enviar

                                capacidade -= (comida_a_enviar + agua_a_enviar + medicamentos_a_enviar)

                        break

            if not veiculo_alocado: #previne loop infinito
                break
            condicao_climatica = atualizar_clima(condicao_climatica)
            atualizar_bloqueios(grafo)

            #print(f"Condição climática atualizada para: {condicao_climatica}")
    return distribuicao

condicao_climatica = "limpo" # Condição climática inicial



while True:
    # Base de operações
    base_operacoes = {
        "veiculos_disponiveis": {
            "drone": 5,
            "camiao": 10,
            "helicoptero": 4
        },
        "suprimentos_disponiveis": {
            "comida": 100000,  # kg
            "agua": 200000,  # litros
            "medicamentos": 10000  # doses
        }
    }

    print("[1] Procura em largura")
    print("[2] Procura A*")
    print("[3] Procura custo uniforme")
    print("[4] Procura em profundidade")
    print("[5] Procura gulosa")
    print("[6] Ver grafo")
    print("[7] Sair")
    opcao = int(input("Escolha a opção: "))

    if opcao == 7:
        exit()
    elif opcao == 6:
        desenhar_grafo(regioes)
    elif opcao < 6:    
        distribuicao_final = distribuir_suprimentos(base_operacoes, regioes, regioes, condicao_climatica,opcao)
        regioesAtendidas = []
        # Imprimir distribuição final
        for regiao, suprimentos in distribuicao_final.items():
            if regiao != "Base" and suprimentos['veiculo']:
                regioesAtendidas.append(regiao)
                print(f"Região: {regiao}")
                print(f"  Veículos usado: {suprimentos['veiculo']}")
                print(f"  Comida enviada: {suprimentos['comida']} kg")
                print(f"  Água enviada: {suprimentos['agua']} litros")
                print(f"  Medicamentos enviados: {suprimentos['medicamentos']} doses")
                print("")
        
        print("")
        print(f"Regiões atendidas: {regioesAtendidas}")
        print(f"Regiões não atendidas: {[regiao for regiao in regioes if regiao not in regioesAtendidas]}")
        print(f"suprimentos restantes: Comida: {base_operacoes['suprimentos_disponiveis']['comida']} kg, Água: {base_operacoes['suprimentos_disponiveis']['agua']} litros, Medicamentos: {base_operacoes['suprimentos_disponiveis']['medicamentos']} doses")
        print(f"Veículos restantes: {base_operacoes['veiculos_disponiveis']}")
        print("")
        
        

