#junta os dados que os outros scripts coletaram e marca como anomalias os dados que estão fora do desvio padrão, o arquivo de logs é passado como argumento na execução do script

def detectarAnomalias(dados, media, desvio_padrao):
    if desvio_padrao == 0:
        return []

    limite_inferior = media - desvio_padrao
    limite_superior = media + desvio_padrao

    anomalias = [dado for dado in dados if dado < limite_inferior or dado > limite_superior]
    return anomalias

def main():
    import sys
    from leitor import processarDado
    from estatistica import calcularMediaEDesvioPadrao

    if len(sys.argv) != 2:
        print("Uso: python detector.py <arquivo.log>")
        sys.exit(1)

    caminho = sys.argv[1]
    dados = processarDado(caminho)
    media, desvio_padrao = calcularMediaEDesvioPadrao(dados)
    anomalias = detectarAnomalias(dados, media, desvio_padrao)

    print(f"Anomalias detectadas: {anomalias}")

    #definir um arquivo de saída para salvar as anomalias detectadas
    with open("anomalias_detectadas.txt", "w", encoding="utf-8") as arquivo_saida:
        for anomalia in anomalias:
            arquivo_saida.write(f"{anomalia}\n")

if __name__ == "__main__":
    main()