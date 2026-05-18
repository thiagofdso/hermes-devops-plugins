---
name: hermes-plugin-creation
description: Guia para criação de plugins do Hermes Agent, incluindo estrutura de arquivos, registro de ferramentas e skills, e padrões de implementação.
version: 1.0.0
author: Gemini CLI
license: MIT
metadata:
  hermes:
    tags: [hermes, plugins, development, tools, skills]
---

# Hermes Plugin Creation Skill

Este guia ensina como criar e estruturar um plugin para o Hermes Agent seguindo os padrões oficiais e as melhores práticas identificadas.

## Estrutura de Arquivos Recomendada

Um plugin do Hermes deve ser organizado como um diretório contendo os seguintes arquivos:

```text
my-plugin/
├── plugin.yaml          # Manifesto do plugin (metadados e requisitos)
├── __init__.py          # Ponto de entrada e registro (função register(ctx))
├── schemas.py           # Definição dos schemas das ferramentas (o que o LLM vê)
├── tools.py             # Implementação da lógica das ferramentas (o que é executado)
├── client.py            # (Opcional) Cliente para API externa ou lógica de negócio complexa
├── skills/              # (Opcional) Diretório para skills embutidas
│   └── my-skill/
│       └── SKILL.md     # Definição da skill no formato Hermes
└── data/                # (Opcional) Arquivos estáticos ou scripts auxiliares
```

## 1. Manifesto (`plugin.yaml`)

Define as propriedades básicas e as necessidades do ambiente.

```yaml
name: my-plugin
version: 1.0.0
description: Descrição clara do que o plugin faz.
provides_tools:
  - my_tool_name
requires_env:
  - name: API_KEY
    description: "Chave de API para o serviço X"
    secret: true
optional_env:
  - name: DEBUG_MODE
    default: "False"
```

## 2. Registro (`__init__.py`)

A função `register(ctx)` é chamada pelo Hermes ao carregar o plugin.

```python
import logging
from pathlib import Path
from . import schemas, tools

logger = logging.getLogger(__name__)

def register(ctx):
    # Registro de ferramentas
    ctx.register_tool(
        name="my_tool_name",
        toolset="my_toolset",
        schema=schemas.MY_TOOL_SCHEMA,
        handler=tools.my_tool_handler
    )

    # Registro automático de skills no diretório skills/
    skills_dir = Path(__file__).parent / "skills"
    if skills_dir.exists():
        for child in sorted(skills_dir.iterdir()):
            skill_md = child / "SKILL.md"
            if child.is_dir() and skill_md.exists():
                ctx.register_skill(child.name, skill_md)
```

## 3. Schemas de Ferramentas (`schemas.py`)

Define a interface que o LLM usará para chamar a ferramenta.

```python
MY_TOOL_SCHEMA = {
    "name": "my_tool_name",
    "description": "Descrição detalhada para o LLM saber QUANDO usar esta ferramenta.",
    "parameters": {
        "type": "object",
        "properties": {
            "param1": {
                "type": "string",
                "description": "Explicação do parâmetro.",
            },
        },
        "required": ["param1"],
    },
}
```

## 4. Handlers de Ferramentas (`tools.py`)

A implementação real da ferramenta.

*   **Regra de Ouro**: Sempre retorne uma string JSON.
*   **Regra de Ouro**: Nunca levante exceções não tratadas; retorne o erro em formato JSON.

```python
import json

def my_tool_handler(args: dict, **kwargs) -> str:
    param1 = args.get("param1")
    try:
        # Lógica aqui
        result = {"status": "success", "data": f"Processado {param1}"}
        return json.dumps(result)
    except Exception as e:
        return json.dumps({"error": str(e)})
```

## 5. Formato da Skill (`SKILL.md`)

Deve conter o frontmatter YAML e instruções detalhadas para o LLM.

```markdown
---
name: my-skill
description: Quando o LLM deve ativar esta skill.
version: 1.0.0
---

# Título da Skill

## Guia de Uso das Ferramentas
Instruções sobre como e quando usar cada ferramenta do plugin.

## Regras Críticas
Ex: "Sempre verifique o ID antes de deletar".
```

## Dicas e Melhores Práticas

1.  **Isolamento de API**: Use um `client.py` para isolar chamadas de rede e autenticação, facilitando testes e manutenção.
2.  **Namespace**: Use nomes de ferramentas e toolsets que evitem conflitos com outros plugins.
3.  **Logs**: Use o logger do Python para registrar informações de depuração importantes.
4.  **Data Minimization**: Retorne apenas os campos essenciais no JSON para economizar tokens na janela de contexto do LLM.
