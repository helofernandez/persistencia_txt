# 1.abre o arquivo
arquivo = open("jogadores.txt", "r")
linhas = arquivo.readlines()
arquivo.close()

# 2. inicializa as variaveis
maior_pontuacao = 0
melhor_jogador = ""

# 3. percorre as linhas
for linha in linhas:
    if "," not in linha:
        continue

    nome, pts = linha.strip().split(",", 1)

    if int(pts) > maior_pontuacao:
        maior_pontuacao = int(pts)
        melhor_jogador = nome.strip()

# 4. exibe o resultado
print(f"melhor jogador: {melhor_jogador} com {maior_pontuacao} pontos") 