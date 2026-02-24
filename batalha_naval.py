import random

# Configurações do jogo
TAMANHO = 5
NAVIOS = 3
TENTATIVAS = 10

# Cria o tabuleiro vazio
def criar_tabuleiro():
    return [["~" for _ in range(TAMANHO)] for _ in range(TAMANHO)]

# Exibe o tabuleiro
def exibir_tabuleiro(tabuleiro):
    print("\n  0 1 2 3 4")
    for i in range(TAMANHO):
        print(i, " ".join(tabuleiro[i]))

# Posiciona os navios aleatoriamente
def posicionar_navios():
    navios = []
    while len(navios) < NAVIOS:
        linha = random.randint(0, TAMANHO - 1)
        coluna = random.randint(0, TAMANHO - 1)
        if (linha, coluna) not in navios:
            navios.append((linha, coluna))
    return navios

# Função principal do jogo
def jogar():
    tabuleiro = criar_tabuleiro()
    navios = posicionar_navios()
    acertos = 0
    tentativas = TENTATIVAS

    print("=== BATALHA NAVAL ===")

    while tentativas > 0 and acertos < NAVIOS:
        exibir_tabuleiro(tabuleiro)
        print(f"\nTentativas restantes: {tentativas}")

        try:
            linha = int(input("Digite a linha (0-4): "))
            coluna = int(input("Digite a coluna (0-4): "))
        except ValueError:
            print("Digite apenas números!")
            continue

        # Verifica se está dentro do tabuleiro
        if linha < 0 or linha >= TAMANHO or coluna < 0 or coluna >= TAMANHO:
            print("Posição inválida!")
            continue

        # Verifica se já foi jogado
        if tabuleiro[linha][coluna] != "~":
            print("Você já atirou nessa posição!")
            continue

        # Verifica se acertou navio
        if (linha, coluna) in navios:
            print("💥 Você acertou um navio!")
            tabuleiro[linha][coluna] = "X"
            acertos += 1
        else:
            print("🌊 Você errou!")
            tabuleiro[linha][coluna] = "O"

        tentativas -= 1

    # Resultado final
    if acertos == NAVIOS:
        print("\n🏆 Parabéns! Você venceu!")
    else:
        print("\n💀 Fim de jogo! Você perdeu.")
        print("Os navios estavam nas posições:", navios)

# Executa o jogo
jogar()