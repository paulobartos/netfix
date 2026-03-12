import subprocess
import sys


def test_cli_geral():
    result = subprocess.run(
        [sys.executable, "src/cli.py", "geral"], capture_output=True, text=True
    )
    assert "Topologia" in result.stdout
    assert result.returncode == 0


def test_cli_wifi():
    result = subprocess.run(
        [sys.executable, "src/cli.py", "wifi"], capture_output=True, text=True
    )
    assert "Canais" in result.stdout
    assert result.returncode == 0


def test_cli_demais():
    result = subprocess.run(
        [sys.executable, "src/cli.py", "demais"], capture_output=True, text=True
    )
    assert result.returncode == 0


def test_cli_relatorio():
    result = subprocess.run(
        [sys.executable, "src/cli.py", "relatorio"], capture_output=True, text=True
    )
    assert result.returncode == 0
