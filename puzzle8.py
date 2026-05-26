# Criar um código resolutivo para o problema do puzzle-8, baseado em BSF e DSF com as estruturas FIFO e LIFO
# tenho que criar os parâmetros que serão usados para as implementações de busca sem informação

# Primeira coisa é definir os parâmetros: 
# Estado Inicial: O estado inicial do tabuleiro do puzzle-8.
# Estado Objetivo: O estado final desejado do tabuleiro do puzzle-8.
# Função de Sucessores: Uma função que gera os estados sucessores a partir de um estado dado
# Limite/Fronteira: guarda nós ainda não expandidos
# Reached /Visitados: Nós que já foram visitados, para que não sejam repetidos
# Teste de objetivo: Verificar se o estado atual é o estado objetivo

import os
import time
import sys
from collections import deque

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')
# ----------------------------------------------------------- PARÂMETROS ----------------------------------------------------------------------
limpar_tela()
# REPRESENTAÇÃO DO NÓ E DO PROBLEMA ------------------------------------------------------
class Node: 
    def __init__(self, state, parent=None, action=None, depth=0):
        self.state = state
        self.parent = parent
        self.action = action
        self.depth = depth

class Problem:
    def __init__(self, initial):
        self.INITIAL = initial


# MODELAGEM DO ESTADO INICIAL --------------------------------------------------
def count_inversions(state): # Conta o número de inversões no estado para verificar se é solucionável (Problema de paridade)
    lista = [x for x in state if x != 0]
    inversoes = 0

    for i in range(len(lista)):
        for j in range(i + 1, len(lista)):
            if lista[i] > lista[j]:
                inversoes += 1

    return inversoes # Basicamente, um estado é solucionável se o número de inversões for par. 

def is_solvable(state): # Verifica se o estado é solucionável com base no número de inversões
    inversoes = count_inversions(state)
    return inversoes % 2 == 0

        
# MODELAGEM DO ESTADO OBJETIVO --------------------------------------------------        
def is_goal(state):
    return state == (1,2,3,4,5,6,7,8,0)


# MODELAGEM DA FUNÇÃO DE SUCESSORES --------------------------------------------------
def get_successors(state):
    successors = []
    pos = state.index(0)

    linha = pos // 3
    coluna = pos % 3

    movimentos = [] # ------------- CONJUNTO DE AÇÕES POSSÍVEIS PARA O VAZIO (0) SE MOVER --------------------------------------------------
    if linha > 0:
        movimentos.append(("cima", -3))
    if linha < 2:
        movimentos.append(("baixo", 3))
    if coluna > 0:
        movimentos.append(("esquerda", -1))
    if coluna < 2:
        movimentos.append(("direita", 1))

    for acao, delta in movimentos:
        novo_idx = pos + delta

        novo_estado = list(state)
        novo_estado[pos], novo_estado[novo_idx] = novo_estado[novo_idx], novo_estado[pos]

        successors.append((tuple(novo_estado), acao))

    return successors


# RECONSTRUÇÃO DO CAMINHO -------------------------------------------------------
def reconstruct_path(node):
    caminho = []

    while node.parent is not None:
        caminho.append((node.action, node.state))
        node = node.parent

    caminho.reverse()
    return caminho

# APENAS PARA EXIBIÇÃO DOS ESTADOS
def print_tabuleiro(state):

    for i in range(0, 9, 3):
        print(f"{state[i]} {state[i+1]} {state[i+2]}")


# ---------------------------------------------------------------------- FUNCAO DA BSF ------------------------------------------------------
def bfs(problem):

    node = Node(problem.INITIAL)
    if is_goal(node.state):
        return node, 0
    
    frontier = deque([node]) # FIFO
    reached = {node.state}   # visitados
    nos_expandidos = 0

    while frontier:
        current = frontier.popleft()
        nos_expandidos += 1
        
        for state, action in get_successors(current.state):
            if state not in reached:
                child = Node(state, current, action, current.depth + 1)
                if is_goal(state):
                    return child, nos_expandidos
                frontier.append(child)
                reached.add(state)
    return None, nos_expandidos


#------------------------------------------- FUNCAO DA DSF --------------------------------------------------------------------

def dfs(problem):

    node = Node(problem.INITIAL)
    if is_goal(node.state):
        return node, 0
    
    frontier = [node]     # LIFO 
    reached = {node.state} # visitados
    nos_expandidos = 0

    while frontier:
        current = frontier.pop()
        nos_expandidos += 1
        
        for state, action in get_successors(current.state):
            if state not in reached:
                child = Node(state, current, action, current.depth + 1)
                if is_goal(state):
                    return child, nos_expandidos
                frontier.append(child)
                reached.add(state)
    return None, nos_expandidos


# ----------------------------  EXECUÇÃO TERMINAL ----------------------------------------------

def main():
    # Parâmetros: algoritmo e lista de números 
    if len(sys.argv) < 11:
        print("Uso: python puzzle8.py <BFS|DFS> <n1 n2 ... n9>")
        return
    metodo = sys.argv[1].upper()
    try:
        # Lê o estado inicial dos argumentos 
        estado_inicial = tuple(map(int, sys.argv[2:]))
    except ValueError:
        print("Erro: Forneça apenas números inteiros.")
        return

    if not is_solvable(estado_inicial):
        print("Aviso: Este estado inicial não possui solução.")
    
    problem = Problem(estado_inicial)
    print(f"\nEstado Inicial:")
    print_tabuleiro(estado_inicial)
    
    start_time = time.time()
    
    if metodo == "BFS":
        resultado, expandidos = bfs(problem)
    elif metodo == "DFS":
        resultado, expandidos = dfs(problem)
    else:
        print("Erro: Escolha BFS ou DFS.")
        return
        
    end_time = time.time()

    if resultado:
        caminho = reconstruct_path(resultado)
        for i, (acao, estado) in enumerate(caminho):
            print(f"\nPasso {i+1} (Movimento: {acao}):")
            print_tabuleiro(estado)
        
        # Saída esperada 
        print("\n" + "="*30)
        print(f"ALGORITMO: {metodo}")
        print(f"Solução encontrada: Sim")
        print(f"Profundidade da solução: {resultado.depth}")
        print(f"Quantidade de nós expandidos: {expandidos}")
        print(f"Tempo de execução: {end_time - start_time:.4f}s")
        print("="*30)
    else:
        print("\nSolução não encontrada.")

if __name__ == "__main__":
    main()
