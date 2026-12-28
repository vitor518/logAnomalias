#arquivo de comando no terminal

def main():
    import sys
    from detector import detectarAnomalias
    from leitor import processarDado
    from estatistica import calcularMediaEDesvioPadrao

    if len(sys.argv) != 2:
        print("Uso: python cli.py <arquivo.log>")
        sys.exit(1)

    caminho = sys.argv[1]
    dados = processarDado(caminho)
    media, desvio_padrao = calcularMediaEDesvioPadrao(dados)
    anomalias = detectarAnomalias(dados, media, desvio_padrao)

    print(f"Anomalias detectadas: {anomalias}")

if __name__ == "__main__":
    main()