#calcula a media e o desvio padrão das logs que o arquivo leitor abre, o arquivo de logs é passado como argumento na execução do script

def calcularMedia (dados):
    if not dados:
        return 0
    return sum(dados)/len(dados)

def calcularDesvioPadrao (dados, media):
    if not dados:
        return 0
    variancia = sum((x - media) ** 2 for x in dados) / len(dados)
    return variancia ** 0.5

def calcularMediaEDesvioPadrao(dados):
    media = calcularMedia(dados)
    desvio_padrao = calcularDesvioPadrao(dados, media)
    return media, desvio_padrao

def main():
    import sys
    from leitor import processarDado

    if len(sys.argv) != 2:
        print("Uso: python estatistica.py <arquivo.log>")
        sys.exit(1)

    caminho = sys.argv[1]
    dados = processarDado(caminho)
    media, desvio_padrao = calcularMediaEDesvioPadrao(dados)
    print(f"Média: {media}, Desvio Padrão: {desvio_padrao}")

if __name__ == "__main__":
    main()