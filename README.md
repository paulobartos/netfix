# Diagnóstico e Otimização de Rede Local - CLI Python

## Objetivo
Ferramenta CLI modular para análise e recomendação de configurações de rede local, segmentando relatórios em três contextos:
- Geral (MTU, DNS, IPv6, QoS, firewall, NAT, DHCP, cabos, switches)
- Wi-Fi (canais, largura de banda, segurança, posicionamento, firmware de APs)
- Demais configurações (roteadores, segmentação, VLAN, atualização de firmware, monitoramento)

## Instalação
Clone o repositório e instale as dependências:
```bash
pip install -r requirements.txt
```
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
