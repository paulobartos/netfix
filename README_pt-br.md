# Diagnóstico e Otimização de Rede Local - CLI Python

> [Clique aqui para acessar a documentação em inglês](README.md)

## Objetivo
Ferramenta CLI modular para análise e recomendação de configurações de rede local, segmentando relatórios em três contextos:
- Geral (MTU, DNS, IPv6, QoS, firewall, NAT, DHCP, cabos, switches)
- Wi-Fi (canais, largura de banda, segurança, posicionamento, firmware de APs)
- Demais configurações (roteadores, segmentação, VLAN, atualização de firmware, monitoramento)

## Ambiente e Execução
Desenvolvido em máquina Windows, com Python (recomendado 3.10+) e ambiente virtual `.venv`.

### Roteiro de Execução
1. Clone o repositório:
   ```bash
   git clone <url-do-repo>
   cd netfix
   ```
2. Crie e ative o ambiente virtual:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
4. Rode os testes automatizados:
   ```bash
   pytest
   ```
   Caso encontre erro de importação, execute:
   ```bash
   set PYTHONPATH=src ; pytest
   ```
5. Execução simplificada:
   - Para rodar o diagnóstico completo (mapeamento, geral, wifi, demais, relatório):
     ```bash
     python src/cli.py
     ```
     Isso gera automaticamente `relatorio.txt` e `relatorio.html`.
   - Para abrir o relatório web após a execução:
     ```bash
     python src/cli.py --web
     ```
   - Para rodar módulos específicos:
     ```bash
     python src/cli.py geral
     python src/cli.py wifi
     python src/cli.py demais
     python src/cli.py relatorio
     ```

### Execução via release (.exe)
Quando disponível, baixe o arquivo netfix.exe na página de Releases do GitHub.
Execute no terminal ou clique duas vezes:
```bash
netfix.exe
netfix.exe --web
netfix.exe geral
netfix.exe wifi
netfix.exe demais
netfix.exe relatorio
```
A execução padrão (`netfix.exe`) realiza o diagnóstico completo e gera os relatórios local e web.

- `src/` - Código principal
- `tests/` - Testes automatizados
GPL v2. Veja o arquivo LICENSE.

## Formatação de Código
Este repositório utiliza o Black como formatador padrão.
Para formatar o código, execute:
```
black src/ tests/
```
O padrão está definido em pyproject.toml.

## Atualização
Para atualizar o projeto, repita os passos de instalação das dependências e rode os testes.
