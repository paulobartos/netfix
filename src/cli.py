import argparse
import sys
import webbrowser
from geral import analisar_geral
from wifi import analisar_wifi
from demais import analisar_demais
from report import gerar_relatorio, gerar_relatorio_web


def mapeamento_rede():
    print("Mapeando redes do dispositivo local...")
    # Simulação: sempre existe Wi-Fi
    return {"wifi": True}


def fluxo_completo(web=False):
    redes = mapeamento_rede()
    print("\n--- Avaliação Geral ---")
    analisar_geral()
    if redes.get("wifi"):
        print("\n--- Avaliação Wi-Fi ---")
        analisar_wifi()
    print("\n--- Avaliação Demais Elementos ---")
    analisar_demais()
    print("\n--- Relatório ---")
    gerar_relatorio()
    try:
        with open("relatorio.txt", "r", encoding="utf-8") as f:
            print("\n--- Relatório CLI ---")
            print(f.read())
    except Exception as e:
        print(f"Erro ao ler relatorio.txt: {e}")
    print("\n--- Recomendações ---")
    print("Veja o relatório completo para recomendações detalhadas.")
    # Sempre gerar relatório web
    path = gerar_relatorio_web()
    print(f"Relatório web salvo em {path}")
    if web:
        print("Abrindo relatório web...")
        webbrowser.open(path)


def main():
    parser = argparse.ArgumentParser(
        description="Diagnóstico e Otimização de Rede Local"
    )
    parser.add_argument(
        "--web", action="store_true", help="Gerar e abrir relatório web"
    )
    subparsers = parser.add_subparsers(dest="comando")

    geral_parser = subparsers.add_parser("geral", help="Análise geral de rede")
    wifi_parser = subparsers.add_parser("wifi", help="Análise Wi-Fi")
    demais_parser = subparsers.add_parser("demais", help="Análise demais configurações")
    relatorio_parser = subparsers.add_parser("relatorio", help="Gerar relatório")

    args = parser.parse_args()

    if len(sys.argv) == 1:
        fluxo_completo()
    elif args.comando == "geral":
        analisar_geral()
    elif args.comando == "wifi":
        analisar_wifi()
    elif args.comando == "demais":
        analisar_demais()
    elif args.comando == "relatorio":
        gerar_relatorio()
    elif args.web:
        fluxo_completo(web=True)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
