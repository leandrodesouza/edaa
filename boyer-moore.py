def gerarTabelaCaractereRuim(padrao):
    # Cria um dicionário vazio que funcionará como nossa Hash Map
    tabela = {}
    # Preenche o dicionário com a última posição de cada caractere no padrão
    for i in range(len(padrao)):
        tabela[padrao[i]] = i
    return tabela


def gerarTabelaBomSufixo(padrao):
    # Inicializa a tabela do bom sufixo com o tamanho do padrão
    m = len(padrao)
    tabelaBom = [0] * m
    sufixos = [0] * m

    # Define o último elemento do array de sufixos com o tamanho do padrão
    sufixos[m - 1] = m
    g = m - 1
    f = 0
    
    # Calcula os sufixos correspondentes de trás para frente
    for i in range(m - 2, -1, -1):
        if i > g and sufixos[i + m - 1 - f] < i - g:
            sufixos[i] = sufixos[i + m - 1 - f]
        else:
            if i < g:
                g = i
            f = i
            while g >= 0 and padrao[g] == padrao[g + m - 1 - f]:
                g -= 1
            sufixos[i] = f - g

    # Define o pulo padrão como o tamanho total do padrão 'm'
    for i in range(m):
        tabelaBom[i] = m

    # Caso 1: O sufixo coincide com um prefixo do padrão
    j = 0
    for i in range(m - 1, -1, -1):
        if sufixos[i] == i + 1:
            while j < m - 1 - i:
                if tabelaBom[j] == m:
                    tabelaBom[j] = m - 1 - i
                j += 1

    # Caso 2: O sufixo coincide com uma parte interna do padrão
    for i in range(m - 1):
        tabelaBom[m - 1 - sufixos[i]] = m - 1 - i

    return tabelaBom


def calcularPuloRuim(tabelaRuim, caractere, j):
    # Busca a última posição do caractere falho no padrão (retorna -1 se não existir)
    ultima_posicao = tabelaRuim.get(caractere, -1)
    # Retorna o deslocamento necessário, garantindo que seja pelo menos 1
    return max(1, j - ultima_posicao)


def buscarBoyerMoore(texto, padrao):
    # 1. Pré-processamento: cria as tabelas de pulos
    tabelaRuim = gerarTabelaCaractereRuim(padrao) # Gera o dicionário com as posições dos caracteres
    tabelaBom = gerarTabelaBomSufixo(padrao) # Gera a lista com as regras de bom sufixo
    
    deslocamento = 0 # Inicializa a janela de busca na posição zero do texto
    tamanhoTexto = len(texto) # Obtém a quantidade total de caracteres do texto
    tamanhoPadrao = len(padrao) # Obtém a quantidade total de caracteres do padrão
    
    # Executa o laço enquanto a janela do padrão couber dentro dos limites do texto
    while deslocamento <= (tamanhoTexto - tamanhoPadrao):
        j = tamanhoPadrao - 1 # Inicializa o ponteiro 'j' no último caractere do padrão (direita para a esquerda)
        
        # Compara da direita para a esquerda enquanto os caracteres forem idênticos
        while j >= 0 and padrao[j] == texto[deslocamento + j]:
            j = j - 1 # Recua o ponteiro para a esquerda para testar o caractere anterior
            
        # Se j ficou menor que 0, significa que todas as letras bateram!
        if j < 0:
            print("Padrão encontrado na posição: " + str(deslocamento)) # Informa o índice onde o padrão foi encontrado
            deslocamento = deslocamento + 1 # Avança uma posição para continuar buscando outras ocorrências no texto
        else:
            # Se houver erro, pega os valores de pulo das tabelas
            puloRuim = calcularPuloRuim(tabelaRuim, texto[deslocamento + j], j) # Calcula o pulo pela regra do caractere ruim
            puloBom = tabelaBom[j] # Busca na lista o pulo correspondente à falha na posição j
            
            # Usa o maior pulo disponível para saltar o maior número possível de caracteres inúteis
            deslocamento = deslocamento + max(puloRuim, puloBom)


# --- Zona de Teste ---
texto_exemplo = "ABAAABCDABC"
padrao_exemplo = "ABC"

print(f"Buscando '{padrao_exemplo}' em '{texto_exemplo}':")
buscarBoyerMoore(texto_exemplo, padrao_exemplo)
