def exibir_tabuleiro(tabuleiro):
    """Exibe o tabuleiro atual no console."""
    print("\n  1   2   3")
    for i, linha in enumerate(tabuleiro):
        print(f"{i+1} {' | '.join(linha)}")
        if i < 2:
            print("  ---+---+---")
    print()


def verificar_vencedor(tabuleiro, marca):
    """Verifica se o jogador com a marca dada venceu."""
    # Verifica linhas e colunas
    for i in range(3):
        if all(tabuleiro[i][j] == marca for j in range(3)):
            return True
        if all(tabuleiro[j][i] == marca for j in range(3)):
            return True

    # Verifica diagonais
    if all(tabuleiro[i][i] == marca for i in range(3)):
        return True
    if all(tabuleiro[i][2 - i] == marca for i in range(3)):
        return True

    return False


def verificar_empate(tabuleiro):
    """Verifica se o jogo terminou em empate (tabuleiro cheio, sem vencedor)."""
    return all(tabuleiro[i][j] != " " for i in range(3) for j in range(3))


def jogada_valida(tabuleiro, linha, coluna):
    """Verifica se a posição escolhida é válida (dentro do tabuleiro e vazia)."""
    if not (0 <= linha < 3 and 0 <= coluna < 3):
        return False, "Posição fora do tabuleiro! Use valores entre 1 e 3."
    if tabuleiro[linha][coluna] != " ":
        return False, "Essa célula já está ocupada! Escolha outra."
    return True, ""


def obter_jogada(jogador, marca, tabuleiro):
    """Solicita e valida a jogada do jogador."""
    while True:
        try:
            print(f"Jogador {jogador} ({marca}), é sua vez.")
            linha = int(input("  Digite a linha   (1-3): ")) - 1
            coluna = int(input("  Digite a coluna  (1-3): ")) - 1
            valida, mensagem = jogada_valida(tabuleiro, linha, coluna)
            if valida:
                return linha, coluna
            print(f"  ⚠ {mensagem}\n")
        except ValueError:
            print("  ⚠ Entrada inválida! Digite um número inteiro.\n")


def escolher_marcas():
    """Permite que os jogadores escolham suas marcas (X ou O)."""
    print("\n╔══════════════════════════╗")
    print("║     JOGO DA VELHA 🎮     ║")
    print("╚══════════════════════════╝\n")

    while True:
        marca1 = input("Jogador 1, escolha sua marca (X ou O): ").strip().upper()
        if marca1 in ("X", "O"):
            break
        print("  ⚠ Escolha inválida! Digite X ou O.\n")

    marca2 = "O" if marca1 == "X" else "X"
    print(f"Jogador 2 ficará com a marca '{marca2}'.\n")

    return marca1, marca2


def jogar_novamente():
    """Pergunta se os jogadores desejam jogar outra partida."""
    resposta = input("\nDesejam jogar novamente? (s/n): ").strip().lower()
    return resposta == "s"


def main():
    """Loop principal do jogo."""
    while True:
        # Inicialização
        tabuleiro = [[" "] * 3 for _ in range(3)]
        marca1, marca2 = escolher_marcas()

        jogadores = [
            {"nome": "Jogador 1", "marca": marca1},
            {"nome": "Jogador 2", "marca": marca2},
        ]

        turno = 0
        print("Começando o jogo! O tabuleiro usa coordenadas linha × coluna.\n")
        exibir_tabuleiro(tabuleiro)

        # Loop de turnos
        while True:
            jogador_atual = jogadores[turno % 2]
            nome = jogador_atual["nome"]
            marca = jogador_atual["marca"]

            # Obter e aplicar jogada
            linha, coluna = obter_jogada(nome, marca, tabuleiro)
            tabuleiro[linha][coluna] = marca
            exibir_tabuleiro(tabuleiro)

            # Verificar resultado
            if verificar_vencedor(tabuleiro, marca):
                print(f"🏆 Parabéns, {nome} ({marca}) venceu a partida!")
                break

            if verificar_empate(tabuleiro):
                print("🤝 Empate! Nenhum jogador conseguiu completar uma linha.")
                break

            turno += 1

        if not jogar_novamente():
            print("\nObrigado por jogar! Até a próxima. 👋\n")
            break


if __name__ == "__main__":
    main()
