# Plugins | Hermes Agent

## Visão Geral Rápida

Hermes possui um sistema de plugins para adicionar ferramentas personalizadas, hooks e integrações sem modificar o código principal.

### Estrutura Básica

Drop a directory into `~/.hermes/plugins/` com a seguinte estrutura:

~/.hermes/plugins/my-plugin/  
 ├── plugin.yaml      # manifest  
 ├── __init__.py      # register() — conecta schemas aos handlers  
 ├── schemas.py       # tool schemas (o que o LLM vê)  
 └── tools.py         # tool handlers (o que é executado quando chamado)
```

## O que os Plugins Podem Fazer

| Capacidade | Como |
|-----------|------|
| Adicionar ferramentas | `ctx.register_tool(name=..., toolset=..., schema=..., handler=...)` |
| Adicionar hooks | `ctx.register_hook("post_tool_call", callback)` |
| Adicionar slash commands | `ctx.register_command(name, handler, description)` |
| Despachar ferramentas de comandos | `ctx.dispatch_tool(name, args)` |
| Adicionar comandos CLI | `ctx.register_cli_command(name, help, setup_fn, handler_fn)` |
| Injetar mensagens | `ctx.inject_message(content, role="user")` |
| Enviar arquivos de dados | `Path(__file__).parent / "data" / "file.yaml"` |
| Agrupar skills | `ctx.register_skill(name, path)` |
| Distribuir via pip | `[project.entry-points."hermes_agent.plugins"]` |
| Registrar plataforma gateway | `ctx.register_platform(name, label, adapter_factory, check_fn, ...)` |
| Registrar backend de geração de imagem | `ctx.register_image_gen_provider(provider)` |
| Registrar engine de compressão de contexto | `ctx.register_context_engine(engine)` |
| Registrar backend de memória | Subclass `MemoryProvider` |
| Executar chamada LLM hospedada | `ctx.llm.complete(...)` / `ctx.llm.complete_structured(...)` |
| Registrar backend de inferência (provedor LLM) | `register_provider(ProviderProfile(...))` |

## Descoberta de Plugins

| Fonte | Caminho | Caso de Uso |
|-------|---------|-----------|
| Agrupado | `<repo>/plugins/` | Enviado com Hermes |
| Usuário | `~/.hermes/plugins/` | Plugins pessoais |
| Projeto | `.hermes/plugins/` | Plugins específicos do projeto |
| pip | `hermes_agent.plugins` entry_points | Pacotes distribuídos |
| Nix | `services.hermes-agent.extraPlugins` | Instalações declarativas NixOS |

### Subcategorias de Plugins

| Subdiretório | O que contém | Sistema de Descoberta |
|-------------|-------------|----------------------|
| `plugins/` (root) | Plugins gerais — ferramentas, hooks, slash commands | `PluginManager` |
| `plugins/platforms/<name>/` | Adaptadores de canal gateway | `PluginManager` |
| `plugins/image_gen/<name>/` | Backends de geração de imagem | `PluginManager` |
| `plugins/memory/<name>/` | Provedores de memória | Loader próprio |
| `plugins/context_engine/<name>/` | Engines de compressão de contexto | Loader próprio |
| `plugins/model-providers/<name>/` | Perfis de provedor LLM | Loader próprio |

## Plugins são Opt-in

**Plugins gerais e backends instalados pelo usuário são desabilitados por padrão**. Para habilitá-los, adicione o nome do plugin a `plugins.enabled` em `~/.hermes/config.yaml`:

```yaml
plugins:  
  enabled:  
    - my-tool-plugin  
    - disk-cleanup  
  disabled:
    - noisy-plugin
```

### Três maneiras de alternar estado:

```bash
hermes plugins                     # UI interativa
hermes plugins enable <name>       # adicionar à lista de permissão
hermes plugins disable <name>      # remover da lista de permissão
```

## Tipos de Plugins

| Tipo | O que faz | Seleção | Localização |
|------|-----------|---------|------------|
| **Plugins Gerais** | Adicionar ferramentas, hooks, slash commands | Multi-select | `~/.hermes/plugins/` |
| **Memory Providers** | Substituir ou aumentar memória integrada | Single-select | `plugins/memory/` |
| **Context Engines** | Substituir o compressor de contexto integrado | Single-select | `plugins/context_engine/` |
| **Model Providers** | Declarar um backend de inferência | Multi-register | `plugins/model-providers/` |

## Interfaces Plugáveis — Guias de Autoria

| Quer adicionar… | Como | Guia |
|-----------------|------|------|
| Uma **ferramenta** que o LLM pode chamar | Python plugin — `ctx.register_tool()` | Build a Hermes Plugin · Adding Tools |
| Um **lifecycle hook** | Python plugin — `ctx.register_hook()` | Hooks reference · Build a Hermes Plugin |
| Um **slash command** | Python plugin — `ctx.register_command()` | Build a Hermes Plugin · Extending the CLI |
| Um **subcommand** | Python plugin — `ctx.register_cli_command()` | Extending the CLI |
| Uma **skill** agrupada | Python plugin — `ctx.register_skill()` | Creating Skills |
| Um **backend de inferência** | Provider plugin — `register_provider(ProviderProfile(...))` | Model Provider Plugins |
| Um **canal gateway** | Platform plugin — `ctx.register_platform()` | Adding Platform Adapters |
| Um **backend de memória** | Memory plugin — subclass `MemoryProvider` | Memory Provider Plugins |
| Uma **estratégia de compressão de contexto** | Context-engine plugin — `ctx.register_context_engine()` | Context Engine Plugins |
| Um **backend de geração de imagem** | Backend plugin — `ctx.register_image_gen_provider()` | Image Generation Provider Plugins |

## Gerenciando Plugins

```bash
hermes plugins                              # UI interativa unificada
hermes plugins list                         # tabela: habilitado / desabilitado
hermes plugins install user/repo            # instalar do Git
hermes plugins install user/repo --enable   # instalar E habilitar
hermes plugins update my-plugin             # puxar versão mais recente
hermes plugins remove my-plugin             # desinstalar
hermes plugins enable my-plugin             # adicionar à lista de permissão
hermes plugins disable my-plugin            # remover da lista de permissão
```

### UI Interativa

Executar `hermes plugins` sem argumentos abre uma tela interativa:

```
Plugins  
   ↑↓ navegar  SPACE alternar  ENTER configurar  ESC sair  
   
   General Plugins  
  → [✓] my-tool-plugin — Custom search tool  
    [ ] webhook-notifier — Event hooks  
    [ ] disk-cleanup — Auto-cleanup [bundled]  
   
   Provider Plugins  
      Memory Provider          ▸ honcho  
      Context Engine           ▸ compressor
```

## Plugins NixOS Declarativos

No NixOS, plugins podem ser instalados declarativamente via opções do módulo:

```nix
services.hermes-agent = {  
   extraPlugins = [ (pkgs.fetchFromGitHub { ... }) ];  
   extraPythonPackages = [ (pkgs.python312Packages.buildPythonPackage { ... }) ];  
   settings.plugins.enabled = [ "my-plugin" ];  
};
```

---

**Fonte:** [Hermes Agent - Plugins Documentation](https://hermes-agent.nousresearch.com/docs/user-guide/features/plugins)
