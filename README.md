# Local Network Diagnostics & Optimization - Python CLI

> [Click here for documentation in Portuguese (pt-br)](README_pt-br.md)

## Objetivo
Ferramenta CLI modular para análise e recomendação de configurações de rede local, segmentando relatórios em três contextos:
- Geral (MTU, DNS, IPv6, QoS, firewall, NAT, DHCP, cabos, switches)
- Wi-Fi (canais, largura de banda, segurança, posicionamento, firmware de APs)
- Demais configurações (roteadores, segmentação, VLAN, atualização de firmware, monitoramento)

## Environment & Execution
Developed on Windows, using Python (recommended 3.10+) and `.venv` virtual environment.

### How to Run (Development)
1. Clone the repository:
   ```bash
   git clone <repo-url>
   cd netfix
   ```
2. Create and activate the virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run automated tests:
   ```bash
   pytest
   ```
   If you encounter import errors, run:
   ```bash
   set PYTHONPATH=src ; pytest
   ```
5. Run the CLI:
   - To run the full diagnostic flow (mapping, general, wifi, others, report):
     ```bash
     python src/cli.py
     ```
     This will generate `relatorio.txt` and `relatorio.html` automatically.
   - To open the web report after execution:
     ```bash
     python src/cli.py --web
     ```
   - To run specific modules:
     ```bash
     python src/cli.py geral
     python src/cli.py wifi
     python src/cli.py demais
     python src/cli.py relatorio
     ```

### How to Run (Release)
When available, download the latest `.exe` release from the [Releases page](https://github.com/<repo>/releases).
Just double-click or run in terminal:
```bash
netfix.exe
netfix.exe --web
netfix.exe geral
netfix.exe wifi
netfix.exe demais
netfix.exe relatorio
```
The default execution (`netfix.exe`) runs the full diagnostic and generates both local and web reports.

## Update Instructions
To update the project, repeat the dependency installation steps and run tests.

- `src/` - Main code
- `tests/` - Automated tests
GPL v2. See LICENSE file.


## Formatação de Código
Este repositório utiliza o Black como formatador padrão.
Para formatar o código, execute:
```
black src/ tests/
```
O padrão está definido em pyproject.toml.
