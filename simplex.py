import numpy as np

pivot_vector = []

def matriz_de_escalonamento(matriz, pivot_linha, pivot_coluna):
    pivot = float(matriz[pivot_linha][pivot_coluna])

    for i in range(len(matriz)):
        if matriz[i][pivot_coluna] == 0: # Se o valor na mesma coluna do pivot for 0
            continue

        if i != pivot_linha: # Se não for a linha do pivô

            primeira_iteracao = pivot * matriz[i]
            segunda_iteracao = matriz[i][pivot_coluna] * matriz[pivot_linha]
            result = primeira_iteracao - segunda_iteracao

            matriz[i] = result # Atualiza a linha da matriz base
    
    return matriz, pivot

def alterar_coluna_base(matriz, indcie_nova_coluna):
    coluna_B = matriz[:, -1][:-1] # Pega a coluna B, ignorando o último valor (Z)
    nova_coluna_base = matriz[:, indcie_nova_coluna][:-1] # Pega a nova coluna base, ignorando o último valor (Z)

    if len(np.where(nova_coluna_base <= 0)) == 0:
        # se houver algumas variáveis zero ou negativas no novo vetor base
        coluna_B = np.where(nova_coluna_base <= 0, 0, coluna_B)
        nova_coluna_base = np.where(coluna_B <= 0, 1, nova_coluna_base)

        # Divide a coluna B pela nova coluna base
        divisao = coluna_B / nova_coluna_base
        lowest = max(divisao)
        lowest_index = 0
        
        for index, i in enumerate(divisao):
            if i < lowest:
                lowest = i
                lowest_index = index
        
        pivot_linha = lowest_index
        pivot_coluna = indcie_nova_coluna

        matriz, pivot = matriz_de_escalonamento(matriz, pivot_linha, pivot_coluna)
        return matriz, pivot
    
def matriz_identidade(matriz, matriz_restricao, vector_b, vector_c):
    num_restricoes = len(matriz) - 1
    identificar_matriz = np.identity(num_restricoes, dtype=float)
    matriz_normalizada_aux = []

    for i in range(num_restricoes):
        linha_normalizada = np.append(matriz_restricao[i], matriz_identidade[i])
        linha_normalizada = np.append(linha_normalizada, vector_b[i])
        matriz_normalizada_aux.append(linha_normalizada)

        # Adicionar a última linha na matriz. Linha da função objeto.
        aux_vector_zeros = np.zeros(num_restricoes)
        linha_normalizada = np.append(vector_c, aux_vector_zeros)
        matriz_normalizada_aux.append(linha_normalizada)

        final_matriz = []
        cont = 0
        aux = 0
        for i in range(len(matriz_normalizada_aux)):
            for j in range(len(matriz_normalizada_aux[0])):
                if cont == len(matriz_normalizada_aux[0]) - 1:
                    aux.append(matriz_normalizada_aux[i][j])
                    final_matriz.append(aux)
                    cont = 0
                    aux = []
                else:
                    aux.append(matriz_normalizada_aux[i][j])
                    cont += 1
        return final_matriz
    
