# Workshop – Ambiente Python com uv

Repositório base do workshop (09/12/2026). Aqui está o passo a passo para preparar o ambiente Python usando o **[uv](https://docs.astral.sh/uv/)**, o gerenciador de pacotes e ambientes da Astral.

## 1. Instalar o uv

### Windows (PowerShell)
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```
> Depois de instalar, **feche e abra o terminal** para o comando `uv` ser reconhecido.

### macOS / Linux
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Conferir a instalação
```powershell
uv --version
```

## 2. Clonar o repositório
```powershell
git clone https://github.com/GiovanaFerreira23/workshop-python-uv.git
cd workshop-python-uv
```

## 3. Criar o ambiente e instalar as dependências
```powershell
uv sync
```
O uv baixa o Python certo (definido em `.python-version`), cria a pasta `.venv` e instala o que está no `pyproject.toml`.

## 4. Testar
```powershell
uv run main.py
```
Se aparecer a mensagem "Ambiente OK", está tudo pronto.

## Comandos úteis do uv

| Ação | Comando |
|---|---|
| Adicionar pacote | `uv add pandas` |
| Remover pacote | `uv remove pandas` |
| Rodar script | `uv run arquivo.py` |
| Abrir o Jupyter | `uv run --with jupyter jupyter lab` |
| Listar versões do Python | `uv python list` |
| Atualizar o uv | `uv self update` |

## Estrutura
```
workshop-python-uv/
├── main.py            # script de teste do ambiente
├── pyproject.toml     # dependências do projeto
├── .python-version    # versão do Python
├── notebooks/         # notebooks do workshop
└── dados/             # arquivos de dados (não versionados)
```

## Problemas comuns
- **`uv` não é reconhecido**: feche e reabra o terminal; se não resolver, confira se `%USERPROFILE%\.local\bin` está no PATH.
- **Bloqueio de script no PowerShell**: o parâmetro `-ExecutionPolicy ByPass` no comando de instalação já resolve isso só para essa execução.
- **Rede corporativa/proxy**: defina `HTTPS_PROXY` antes de rodar o `uv sync`.
