import argparse
from geral import analisar_geral
from wifi import analisar_wifi
from demais import analisar_demais
from report import gerar_relatorio

def main():
    parser = argparse.ArgumentParser(description='Diagnóstico e Otimização de Rede Local')
    subparsers = parser.add_subparsers(dest='comando')

    geral_parser = subparsers.add_parser('geral', help='Análise geral de rede')
    wifi_parser = subparsers.add_parser('wifi', help='Análise Wi-Fi')
    demais_parser = subparsers.add_parser('demais', help='Análise demais configurações')
    relatorio_parser = subparsers.add_parser('relatorio', help='Gerar relatório')

    args = parser.parse_args()

    if args.comando == 'geral':
        analisar_geral()
    elif args.comando == 'wifi':
        analisar_wifi()
    elif args.comando == 'demais':
        analisar_demais()
    elif args.comando == 'relatorio':
        gerar_relatorio()
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
