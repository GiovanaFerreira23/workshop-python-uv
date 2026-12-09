# Workshop – SDD com GitHub Spec Kit (Fomenta Vale)

Repositório de apoio do workshop de 09/12/2026 sobre **Spec-Driven Development (SDD)** com o [GitHub Spec Kit](https://github.github.io/spec-kit/).
Aqui estão os links e o passo a passo para deixar a máquina pronta.

## Links do workshop

| O quê | Link |
|---|---|
| GitHub Spec Kit (documentação) | https://github.github.io/spec-kit/ |
| Repositório Fomenta Vale – arquivos SDD | https://github.com/FomentaVale/ArquivosSDD |
| Python 3.13.17 | https://www.python.org/downloads/release/python-31317/ |
| XAMPP | https://www.apachefriends.org/pt_br/download.html |
| Composer (PHP) | https://getcomposer.org/download/ |
| Node.js (se ainda não tiver) | https://nodejs.org/pt-br/download |

## Passo a passo

### 1. Python (versão 3.11 ou mais nova)
O Spec Kit precisa do **Python 3.11 ou superior**. A versão disponibilizada no workshop é a **3.13.17** (link na tabela).
No instalador do Windows, marque **"Add python.exe to PATH"**.

Para conferir:
```powershell
python --version
```

### 2. Instalar o uv
No PowerShell:
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```
> Depois de instalar, **feche e abra o terminal** para o comando `uv` ser reconhecido.

Para conferir:
```powershell
uv --version
```

### 3. Instalar o Spec Kit (versão mais atual: v1.4.9)
```powershell
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git@v1.4.9
```
Para conferir:
```powershell
specify --help
```

### 4. PHP, Composer e Node.js
- **XAMPP**: instala Apache, MySQL/MariaDB e PHP.
- **Composer**: gerenciador de pacotes do PHP. No instalador, aponte para o `php.exe` do XAMPP (normalmente `C:\xampp\php\php.exe`).
- **Node.js**: só se ainda não tiver na máquina.

Para conferir:
```powershell
php --version
composer --version
node --version
```

### 5. Verificar tudo de uma vez
Clone este repositório e rode o verificador:
```powershell
git clone https://github.com/GiovanaFerreira23/workshop-python-uv.git
cd workshop-python-uv
uv run main.py
```
Ele mostra o que está instalado e o que ainda falta.

## Problemas comuns
- **`uv` ou `specify` não é reconhecido**: feche e reabra o terminal. Se não resolver, confira se `%USERPROFILE%\.local\bin` está no PATH (ou rode `uv tool update-shell`).
- **Bloqueio de script no PowerShell**: o `-ExecutionPolicy ByPass` do comando de instalação já resolve só para essa execução.
- **`php` não é reconhecido**: adicione `C:\xampp\php` ao PATH do Windows.
- **Rede corporativa/proxy**: defina `HTTPS_PROXY` antes de rodar os comandos do uv.

## Comandos úteis do uv

| Ação | Comando |
|---|---|
| Listar ferramentas instaladas | `uv tool list` |
| Atualizar o Spec Kit para outra versão | `uv tool install specify-cli --force --from git+https://github.com/github/spec-kit.git@<versão>` |
| Desinstalar o Spec Kit | `uv tool uninstall specify-cli` |
| Listar versões do Python | `uv python list` |
| Atualizar o uv | `uv self update` |
