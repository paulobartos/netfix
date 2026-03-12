def gerar_relatorio():
    print("Gerando relatório de recomendações...")
    with open("relatorio.txt", "w", encoding="utf-8") as f:
        f.write("Relatório de recomendações gerado localmente.")
    print("Relatório salvo em relatorio.txt")


def gerar_relatorio_web():
    html = """
    <html>
    <head><title>Relatório Netfix</title></head>
    <body>
    <h1>Relatório de recomendações</h1>
    <p>Relatório completo gerado pela aplicação Netfix.</p>
    </body>
    </html>
    """
    path = "relatorio.html"
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Relatório web salvo em {path}")
    return path
