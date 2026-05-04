def limpar_preco(texto):
    if not texto: return 0.0
    try:
        return float(texto.replace('€', '').replace('.', '').replace(',', '.').replace('/ noite', '').strip())
    except:
        return 0.0