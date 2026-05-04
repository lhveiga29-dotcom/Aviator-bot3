import statistics

historico = []

def adicionar_resultado(valor):
    historico.append(valor)

def gerar_sinal():
    if len(historico) < 20:
        return None

    ultimos = historico[-20:]

    media = statistics.mean(ultimos)
    baixos = len([x for x in ultimos if x < 1.5])

    if baixos >= 12 and media < 1.8:
        return "🟢 ENTRADA SUGERIDA"
    elif baixos >= 10:
        return "🟡 POSSÍVEL ENTRADA"
    else:
        return None