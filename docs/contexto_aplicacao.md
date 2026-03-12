# Aplicação CLI de Diagnóstico e Recomendação de Rede Local
## Objetivo


Analisar e recomendar configurações ideais para redes locais de alta velocidade, separando recomendações em três contextos:

- Geral (MTU, DNS, IPv6, QoS, firewall, NAT, DHCP, cabos, switches)
- MTU: Ajustar para 1500 (Ethernet padrão) ou testar valores ideais para evitar fragmentação, especialmente em conexões PPPoE.
- DNS: Usar provedores rápidos e confiáveis (Cloudflare, Google, OpenDNS); considerar redundância e segurança (DNSSEC).
- IPv6: Habilitar se disponível, priorizando compatibilidade e performance.
- QoS: Configurar para priorizar tráfego crítico (voz, vídeo, trabalho remoto).
- Firewall: Manter regras mínimas, bloquear portas não utilizadas, monitorar logs.
- NAT/DHCP: Usar DHCP para gerenciamento automático, reservar IPs para dispositivos críticos.
- Cabos/Switches: Usar cabos CAT6 ou superiores, switches gigabit, evitar conexões desnecessárias.

- Wi-Fi (canais, largura de banda, segurança, posicionamento, firmware de APs)
- Canais: Escolher canais menos congestionados (1, 6, 11 para 2.4GHz; DFS para 5GHz).
- Largura de banda: Usar 20MHz em ambientes congestionados, 40/80MHz para alta performance.
- Segurança: WPA3 (preferencial), WPA2 com senha forte, desabilitar WPS.
- Posicionamento: APs centralizados, evitar obstáculos, altura adequada.
- Firmware: Manter APs atualizados, preferir marcas com suporte contínuo.
- SSID: Nomear de forma clara, evitar divulgação excessiva.

- Demais configurações (roteadores, segmentação, VLAN, atualização de firmware, monitoramento)
- Roteadores: Firmware atualizado, recursos de segurança habilitados.
- VLAN: Segmentar redes por função (IoT, convidados, trabalho).
- Monitoramento: Usar ferramentas para análise de tráfego e detecção de anomalias.
- Backup: Configurações salvas e backup regular.
- Redundância: Considerar failover para internet e energia.

## Princípios
- Segurança, performance, usabilidade, modularidade, transparência

## Relatório
- Detalhado, orientado para ação, justificando cada recomendação e indicando onde aplicar.

## Arquitetura
- CLI modular em Python
- Relatório em markdown ou HTML
- Entrada de parâmetros para personalização

## Testes
- Automatizados (pytest)
- Manuais (cenários reais)

## Publicação
- PyPI, GitHub, documentação online (README, docs/contexto_aplicacao.md)

---

Este arquivo deve ser atualizado conforme novas práticas e requisitos surgirem, servindo como referência central para o desenvolvimento e evolução da aplicação.