# esse arquivo abre os logs, o arquivo de logs é passado como argumento na execução do script
import sys

def lerLogs(caminho):
    with open(caminho, "r", encoding="utf-8") as arquivo:
        return arquivo.readlines()

from collections import Counter

def extrairDados(logs):
    minutos = []
    for log in logs:
        partes = log.split()
        if len(partes) >= 1:
            minutos.append(partes[0][:16])
    contagem = Counter(minutos)
    return list(contagem.values())

def processarDado(caminho):
    logs = lerLogs(caminho)
    return extrairDados(logs)

def main():
    if len(sys.argv) != 2:
        print("Uso: python leitor.py <arquivo.log>")
        sys.exit(1)

    caminho = sys.argv[1]
    dados = processarDado(caminho)
    print(dados)

if __name__ == "__main__":
    main()