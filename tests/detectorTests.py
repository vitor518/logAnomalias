#prova que o detector acerta ao marcar como anomalia os dados que estão fora do desvio padrão, o arquivo de logs é passado como argumento na execução do script

def test_detectarAnomalias():
    from src.detector import detectarAnomalias
    from src.estatistica import calcularMediaEDesvioPadrao

    # Dados de teste
    dados = [10, 12, 11, 13, 100]  # 100 é uma anomalia
    media, desvio_padrao = calcularMediaEDesvioPadrao(dados)

    # Detectar anomalias
    anomalias = detectarAnomalias(dados, media, desvio_padrao)

    # Verificar se a anomalia foi detectada corretamente
    assert anomalias == [100], f"Esperado [100], mas obteve {anomalias}"

    dados_sem_anomalias = [10, 12, 11, 13]
    media, desvio_padrao = calcularMediaEDesvioPadrao(dados_sem_anomalias)
    anomalias = detectarAnomalias(dados_sem_anomalias, media, desvio_padrao)
    assert anomalias == [], f"Esperado [], mas obteve {anomalias}"
    