# Roblox MCP Toolkit

Três servidores independentes, somente leitura, via stdio. Python 3.10+. Não abrem arquivos binários .rbxl nem controlam Roblox Studio. Use projetos exportados para o sistema de arquivos. A análise Luau é heurística e pode gerar falsos positivos. Não envia dados pela rede por conta própria.

## Instalação

Clone o repositório, entre na pasta mcp, crie um ambiente virtual e instale requirements.txt. Configure o cliente MCP com caminhos absolutos para Python, script e projeto autorizado. Exemplo de configuração para clientes compatíveis com mcpServers:

```json
{
  "mcpServers": {
    "project-scanner": {
      "command": "/caminho/venv/bin/python",
      "args": [
        "/caminho/toolkit/mcp/project-scanner.py"
      ],
      "env": {
        "ROBLOX_PROJECT_ROOT": "/caminho/projeto"
      }
    },
    "asset-manager": {
      "command": "/caminho/venv/bin/python",
      "args": [
        "/caminho/toolkit/mcp/asset-manager.py"
      ],
      "env": {
        "ROBLOX_PROJECT_ROOT": "/caminho/projeto"
      }
    },
    "luau-analyzer": {
      "command": "/caminho/venv/bin/python",
      "args": [
        "/caminho/toolkit/mcp/luau-analyzer.py"
      ],
      "env": {
        "ROBLOX_PROJECT_ROOT": "/caminho/projeto"
      }
    }
  }
}
```

No Windows, use o executável Scripts/python.exe do ambiente virtual e caminhos Windows escapados em JSON. Reinicie o cliente. Cada servidor oferece uma ferramenta. Limites: 10 mil arquivos por varredura, 500 assets, 300 achados, scripts de até 512 KB. Não aponte para diretórios com segredos. Compatibilidade depende do cliente; ChatGPT web não executa diretamente servidores stdio locais.

## Publicação

### Roblox Project Scanner
Subcategoria: Games & Mods

Resumo: Inventário de extensões e quantidade de arquivos.

Repositório: https://github.com/lullepot2l-droid/roblox-ai-development-toolkit

Tutorial: siga a instalação acima e configure o script mcp/project-scanner.py. Solicite a ferramenta scan_project no cliente.

### Roblox Asset Manager
Subcategoria: Games & Mods

Resumo: Catálogo de assets locais com tipo e tamanho.

Repositório: https://github.com/lullepot2l-droid/roblox-ai-development-toolkit

Tutorial: siga a instalação acima e configure o script mcp/asset-manager.py. Solicite a ferramenta assets_project no cliente.

### Luau Code Analyzer
Subcategoria: Games & Mods

Resumo: Triagem heurística de scripts Luau; não substitui um parser ou linter.

Repositório: https://github.com/lullepot2l-droid/roblox-ai-development-toolkit

Tutorial: siga a instalação acima e configure o script mcp/luau-analyzer.py. Solicite a ferramenta analyze_project no cliente.

