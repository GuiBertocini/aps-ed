# Importa bibliotecas necessárias
import time  # Para medir tempo de execução
import matplotlib.pyplot as plt  # Para gerar gráficos
import numpy as np  # Para cálculos matemáticos (ajuste polinomial)
from datetime import datetime
import random  # Para gerar datas aleatórias

# Lista de aniversários reais e datas históricas famosas
aniversarios = [
    ("Guilherme", "2005-02-13 00:00:00"),
    ("João", "2005-08-04 00:00:00"),
    ("Pablo", "2005-10-22 00:00:00"),
    ("Independência do Brasil", "1822-09-07 00:00:00"),
    ("Queda da Bastilha", "1789-07-14 00:00:00"),
    ("Descobrimento da América", "1492-10-12 00:00:00"),
    ("Primeiro homem na Lua", "1969-07-20 20:17:00"),
    ("Queda do Muro de Berlim", "1989-11-09 00:00:00"), 
    ("Criação do Google", "1998-09-04 00:00:00"),
    ("Criação do Facebook", "2004-02-04 00:00:00"),
    ("Primeiro voo dos irmãos Wright", "1903-12-17 10:35:00")
]

# Gera datas aleatórias no formato "YYYY-MM-DD HH:MM:SS"
def gerar_datas_aleatorias(qtd):
    datas = []
    for i in range(qtd):
        ano = random.randint(1500, 2025)
        mes = random.randint(1, 12)
        dia = random.randint(1, 28)  # evita erro com meses de 30/31 dias
        hora = random.randint(0, 23)
        minuto = random.randint(0, 59)
        segundo = random.randint(0, 59)
        data = f"{ano:04d}-{mes:02d}-{dia:02d} {hora:02d}:{minuto:02d}:{segundo:02d}"
        datas.append((f"Data {i+1}", data))
    return datas

# Função que compara duas datas e retorna True se a primeira for mais antiga
def comparar_datas(data1, data2):
    # As datas já virão convertidas (datetime), evitando conversões repetidas
    return data1 < data2

# ---------------------- ALGORITMOS DE ORDENAÇÃO ----------------------

# 1. Bubble Sort (O(n²))
def bubble_sort(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if not comparar_datas(lista[j][1], lista[j + 1][1]):
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista

# 2. Insertion Sort (O(n²))
def insertion_sort(lista):
    for i in range(1, len(lista)):
        chave = lista[i]
        j = i - 1
        while j >= 0 and not comparar_datas(lista[j][1], chave[1]):
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = chave
    return lista

# 3. Merge Sort (O(n log n))
def merge_sort(lista):
    if len(lista) <= 1:
        return lista
    meio = len(lista) // 2
    esquerda = merge_sort(lista[:meio])
    direita = merge_sort(lista[meio:])
    return merge(esquerda, direita)

def merge(esquerda, direita):
    resultado = []
    i = j = 0
    while i < len(esquerda) and j < len(direita):
        if comparar_datas(esquerda[i][1], direita[j][1]):
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1
    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])
    return resultado

# ---------------------- FUNÇÕES DE BENCHMARK ----------------------

# Mede o tempo médio de execução de um algoritmo
def medir_tempo_medio(algoritmo, lista, repeticoes=1):  # diminuído para acelerar o teste
    tempos = []
    for _ in range(repeticoes):
        copia = lista.copy()
        inicio = time.perf_counter()
        algoritmo(copia)
        fim = time.perf_counter()
        tempos.append(fim - inicio)
    return sum(tempos) / len(tempos)

# Aplica ajuste polinomial de grau 2 para suavizar curvas
def ajuste_polinomial(x, y):
    coef = np.polyfit(x, y, 2)
    return np.polyval(coef, x)

# Tamanhos de listas para os testes (otimizado)
tamanhos = [500, 1000, 2000, 3000]

# Cria listas de datas (reais + aleatórias)
def gerar_lista_completa(tamanho):
    base = aniversarios.copy()
    while len(base) < tamanho:
        base += gerar_datas_aleatorias(len(base))
    base = base[:tamanho]
    # Conversão antecipada (para acelerar a comparação)
    base = [(nome, datetime.strptime(data, "%Y-%m-%d %H:%M:%S")) for nome, data in base]
    return base

# Coleta tempos de execução para melhor e pior caso
def coletar_tempos(algoritmo):
    melhor = []
    pior = []
    for t in tamanhos:
        lista = gerar_lista_completa(t)
        lista_melhor = sorted(lista, key=lambda x: x[1])  # Lista ordenada
        lista_pior = sorted(lista, key=lambda x: x[1], reverse=True)  # Lista invertida
        melhor.append(medir_tempo_medio(algoritmo, lista_melhor))
        pior.append(medir_tempo_medio(algoritmo, lista_pior))
    return melhor, pior

# ---------------------- EXECUÇÃO DOS TESTES ----------------------

bubble_melhor, bubble_pior = coletar_tempos(bubble_sort)
insertion_melhor, insertion_pior = coletar_tempos(insertion_sort)
merge_melhor, merge_pior = coletar_tempos(merge_sort)

# ---------------------- GRÁFICOS ----------------------

fig, axs = plt.subplots(2, 2, figsize=(14, 10))

# Função auxiliar para adicionar anotações
def adicionar_anotacoes(ax, x, y, tamanho):
    if tamanho in [5, 10]:
        nomes = [d[0] for d in gerar_lista_completa(tamanho)]
        texto = "\n".join(sorted(set(nomes)))
        ax.annotate(texto, (x, y), textcoords="offset points", xytext=(10, 0), ha='left', fontsize=8)

# 1. Bubble Sort
axs[0, 0].semilogy(tamanhos, bubble_melhor, marker='o', label='Melhor Caso')
axs[0, 0].semilogy(tamanhos, bubble_pior, marker='s', linestyle='--', label='Pior Caso')
axs[0, 0].semilogy(tamanhos, ajuste_polinomial(tamanhos, bubble_melhor), linestyle=':', color='blue')
axs[0, 0].semilogy(tamanhos, ajuste_polinomial(tamanhos, bubble_pior), linestyle=':', color='red')
axs[0, 0].set_title('Bubble Sort (O(n²))')
axs[0, 0].set_xlabel('Quantidade de Dados')
axs[0, 0].set_ylabel('Tempo (s)')
axs[0, 0].legend()
axs[0, 0].grid(True)

# 2. Insertion Sort
axs[0, 1].semilogy(tamanhos, insertion_melhor, marker='o', label='Melhor Caso')
axs[0, 1].semilogy(tamanhos, insertion_pior, marker='s', linestyle='--', label='Pior Caso')
axs[0, 1].semilogy(tamanhos, ajuste_polinomial(tamanhos, insertion_melhor), linestyle=':', color='blue')
axs[0, 1].semilogy(tamanhos, ajuste_polinomial(tamanhos, insertion_pior), linestyle=':', color='red')
axs[0, 1].set_title('Insertion Sort (O(n²))')
axs[0, 1].set_xlabel('Quantidade de Dados')
axs[0, 1].legend()
axs[0, 1].grid(True)

# 3. Merge Sort
axs[1, 0].semilogy(tamanhos, merge_melhor, marker='o', label='Melhor Caso')
axs[1, 0].semilogy(tamanhos, merge_pior, marker='s', linestyle='--', label='Pior Caso')
axs[1, 0].semilogy(tamanhos, ajuste_polinomial(tamanhos, merge_melhor), linestyle=':', color='blue')
axs[1, 0].semilogy(tamanhos, ajuste_polinomial(tamanhos, merge_pior), linestyle=':', color='red')
axs[1, 0].set_title('Merge Sort (O(n log n))')
axs[1, 0].set_xlabel('Quantidade de Dados')
axs[1, 0].set_ylabel('Tempo (s)')
axs[1, 0].legend()
axs[1, 0].grid(True)

# 4. Comparativo entre os três (melhor caso)
axs[1, 1].semilogy(tamanhos, bubble_melhor, marker='o', label='Bubble Sort')
axs[1, 1].semilogy(tamanhos, insertion_melhor, marker='s', label='Insertion Sort')
axs[1, 1].semilogy(tamanhos, merge_melhor, marker='^', label='Merge Sort')
axs[1, 1].semilogy(tamanhos, ajuste_polinomial(tamanhos, bubble_melhor), linestyle=':', color='blue')
axs[1, 1].semilogy(tamanhos, ajuste_polinomial(tamanhos, insertion_melhor), linestyle=':', color='orange')
axs[1, 1].semilogy(tamanhos, ajuste_polinomial(tamanhos, merge_melhor), linestyle=':', color='green')
axs[1, 1].set_title('Comparativo – Melhor Caso')
axs[1, 1].set_xlabel('Quantidade de Dados')
axs[1, 1].set_ylabel('Tempo (s)')
axs[1, 1].legend()
axs[1, 1].grid(True)

# Título geral e layout
plt.suptitle('Benchmark de Algoritmos de Ordenação – Datas e Eventos', fontsize=16)
plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.show()
