"""Verifica se a máquina está pronta para o workshop de SDD com Spec Kit."""

import shutil
import sqlite3
import subprocess
import sys

FERRAMENTAS = [
    ("uv", ["uv", "--version"], True),
    ("Spec Kit (specify)", ["specify", "--help"], True),
    ("Git", ["git", "--version"], True),
    ("PHP (XAMPP)", ["php", "--version"], False),
    ("Composer", ["composer", "--version"], False),
    ("Node.js", ["node", "--version"], False),
]


def versao(cmd: list[str]) -> str | None:
    if shutil.which(cmd[0]) is None:
        return None
    try:
        saida = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=20, shell=sys.platform == "win32")
    except Exception:
        return None
    texto = (saida.stdout or saida.stderr).strip().splitlines()
    linha = texto[0][:60] if texto else ""
    # Algumas ferramentas (ex.: specify) começam com um logo em caracteres especiais
    return linha if linha and linha.isascii() else "instalado"


def versao_completa(cmd: list[str]) -> str:
    try:
        saida = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=20, shell=sys.platform == "win32")
        return saida.stdout or ""
    except Exception:
        return ""


def main() -> None:
    faltando = []
    py = sys.version_info
    ok_py = py >= (3, 11)
    print(f"{'[OK]' if ok_py else '[FALTA]':<8}Python {py.major}.{py.minor}.{py.micro} (mínimo 3.11)")
    if not ok_py:
        faltando.append("Python 3.11+")

    print(f"{'[OK]':<8}SQLite (Python): {sqlite3.sqlite_version}")

    for nome, cmd, obrigatorio in FERRAMENTAS:
        v = versao(cmd)
        if v:
            print(f"{'[OK]':<8}{nome}: {v}")
        else:
            print(f"{'[FALTA]' if obrigatorio else '[AVISO]':<8}{nome}: não encontrado")
            faltando.append(nome)

    if shutil.which("php"):
        modulos = versao_completa(["php", "-m"]).lower()
        if "pdo_sqlite" in modulos:
            print(f"{'[OK]':<8}PHP com pdo_sqlite")
        else:
            print(f"{'[AVISO]':<8}PHP sem pdo_sqlite: habilite extension=pdo_sqlite no php.ini")
            faltando.append("pdo_sqlite no PHP")

    print()
    print("Ambiente OK" if not faltando else "Instale/confira: " + ", ".join(faltando))


if __name__ == "__main__":
    main()
