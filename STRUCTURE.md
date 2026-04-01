# STRUCTURE.md — Estrutura do Repositório

## Árvore de diretórios

```
data-cleaning-api/
├── src/
│   └── data_cleaning/                     # pacote principal instalável
│       ├── __init__.py                    # __all__ explícito; versão do pacote
│       ├── api/                           # camada HTTP — FastAPI; sem lógica de domínio
│       │   ├── __init__.py               # __all__ = ["create_app"]
│       │   ├── app.py                    # factory create_app() — único entry point do app
│       │   ├── config.py                 # Settings via pydantic-settings BaseSettings
│       │   ├── dependencies.py           # FastAPI Depends — injeção de dependência
│       │   ├── middleware.py             # logging de requests, CORS, error handlers globais
│       │   └── routers/
│       │       ├── __init__.py           # __all__ = ["cleaning_router"]
│       │       └── cleaning.py           # endpoints de limpeza de dados
│       ├── core/                         # lógica de domínio pura — zero I/O externo
│       │   ├── __init__.py              # __all__ = ["CleaningPipeline", "CleaningRule"]
│       │   ├── rules/                    # SRP: uma regra de negócio por arquivo
│       │   │   ├── __init__.py          # __all__ = lista completa de regras concretas
│       │   │   ├── base.py              # ABC CleaningRule — interface comum obrigatória
│       │   │   └── [rule_name].py       # uma subclasse de CleaningRule por arquivo
│       │   ├── pipeline.py              # CleaningPipeline — orquestra regras sem condicional de tipo
│       │   └── exceptions.py            # exceções de domínio tipadas (CleaningError, etc.)
│       ├── models/                       # schemas Pydantic — contratos de dados da API
│       │   ├── __init__.py              # __all__ = ["CleaningRequest", "CleaningResponse"]
│       │   ├── request.py               # modelos Pydantic de entrada; validators de PII
│       │   └── response.py              # modelos Pydantic de saída
│       └── logging_config.py             # configure_logging() — structlog JSON renderer
├── tests/
│   ├── conftest.py                        # fixtures: TestClient, dados de teste, mocks globais
│   ├── unit/                              # sem I/O real; sem import de outros arquivos de tests/
│   │   ├── __init__.py
│   │   └── core/
│   │       ├── __init__.py
│   │       └── rules/
│   │           ├── __init__.py
│   │           └── test_[rule_name].py    # happy-path + negative-input por regra
│   └── integration/                       # via TestClient do FastAPI; sem I/O de rede real
│       ├── __init__.py
│       └── api/
│           ├── __init__.py
│           └── test_cleaning_endpoints.py
├── notebooks/                             # SOMENTE LEITURA — fonte de verdade histórica
│   └── [notebooks originais]              # nunca modificar; apenas consultar na Fase 0
├── docs/
│   ├── adr/                               # Architecture Decision Records
│   │   └── 001-template.md               # template: Status / Contexto / Decisão / Consequências
│   ├── impact-map.md                      # saída do Skill 2
│   ├── business-rules.md                  # catálogo de regras — saída do Skill 1
│   ├── golden-dataset/                    # pares input/output capturados dos notebooks
│   │   └── [scenario_name].json          # um arquivo por cenário de limpeza
│   ├── baseline-test-report.md            # saída do Skill 4 e Skill 5
│   ├── verification-report.md             # saída do Skill 11 (gate final)
│   └── security-waivers.md               # waivers de CVE com justificativa e aprovação PM
├── .env.example                           # todas as variáveis de ambiente documentadas
├── .secrets.baseline                      # baseline do detect-secrets (inicializado no Skill 8)
├── pyproject.toml                         # manifesto canônico: dependências, mypy, ruff, pydocstyle
├── README.md                              # propósito, pré-requisitos, setup, uso, env vars
├── CHANGELOG.md                           # seção [Unreleased] pré-populada com resumo da transformação
└── .github/
    └── workflows/
        └── ci.yml                         # lint, format, type-check, tests, security audit
```

---

## Regras

1. **`src/` layout obrigatório**: todo código de produção reside sob `src/data_cleaning/`. Nenhum módulo Python de produção na raiz do repositório. Verificado por: `find . -maxdepth 1 -name "*.py"` retorna vazio.
2. **Notebooks intocáveis**: o diretório `notebooks/` é somente leitura. O agente não deve modificar nenhum notebook em nenhuma skill. Verificado por: `git diff --name-only HEAD | grep "^notebooks/"` retorna vazio ao final de cada skill.
3. **Nenhum notebook fora de `notebooks/`**: Verificado por: `find . -name "*.ipynb" ! -path "./notebooks/*"` retorna vazio.
4. **Nenhum script solto na raiz**: scripts auxiliares residem em `scripts/` (diretório opcional, não obrigatório). Verificado por: `find . -maxdepth 1 -name "*.sh"` retorna vazio.
5. **`__init__.py` com `__all__` explícito em todos os pacotes**: nenhum pacote usa wildcard re-export. Verificado por: `grep -rn "from .* import \*" src/` retorna vazio.
6. **Testes autocontidos**: nenhum arquivo de teste importa de outro arquivo de teste. Verificado por: `grep -rn "from tests\." tests/` retorna vazio.
7. **`core/` sem dependências de `api/`**: módulos em `core/` não importam de `api/`. Verificado por: `grep -rn "from data_cleaning\.api\|import data_cleaning\.api" src/data_cleaning/core/` retorna vazio.
8. **Uma regra por arquivo em `core/rules/`**: cada arquivo em `core/rules/` (exceto `base.py` e `__init__.py`) define exatamente uma subclasse concreta de `CleaningRule`. Verificado por: revisão do agente durante o Skill 6.

---

## Artefatos obrigatórios

Estes arquivos devem existir após a transformação. Stubs com conteúdo mínimo são aceitáveis; arquivos vazios não são.

| Artefato | Conteúdo mínimo obrigatório |
|---|---|
| `README.md` | Propósito do projeto, pré-requisitos, instruções de setup, como executar a API, lista de variáveis de ambiente |
| `CHANGELOG.md` | Seção `[Unreleased]` com resumo da transformação realizada |
| `.env.example` | Todas as variáveis de ambiente com descrição em comentário e valor de exemplo seguro (sem valor real) |
| `pyproject.toml` | `[project]`, `[project.dependencies]` (versões pinadas com `==`), `[project.optional-dependencies.dev]`, configuração de `mypy`, `ruff` e `pydocstyle` |
| `.github/workflows/ci.yml` | Stages em sequência: `ruff check`, `ruff format --check`, `mypy --strict`, `pytest --cov`, `pip-audit` |
| `.secrets.baseline` | Baseline inicializado via `detect-secrets scan --baseline .secrets.baseline` |
| `docs/adr/` | Ao menos um ADR por decisão arquitetural significativa tomada durante a transformação |
| `docs/business-rules.md` | Catálogo completo de regras de negócio extraídas dos notebooks (saída do Skill 1) |
| `docs/impact-map.md` | Entry points, contratos externos, dependências e áreas de risco (saída do Skill 2) |
| `docs/golden-dataset/` | Ao menos dois cenários (happy-path + negative-input) por notebook executável |
| `docs/security-waivers.md` | Existir mesmo que vazio com seção de "Nenhum waiver ativo"; obrigatório preencher se Skill 8 encontrar CVE waivered |

---

## API pública dos pacotes

### `data_cleaning.api`
- `create_app() -> FastAPI` — factory do app; único entry point para instanciar a aplicação

### `data_cleaning.core`
- `CleaningRule` — ABC; método abstrato `apply(data: InputData) -> OutputData`
- `CleaningPipeline` — orquestrador; `__init__(rules: list[CleaningRule])`; método `run(data: InputData) -> OutputData`

### `data_cleaning.models`
- `CleaningRequest` — Pydantic model de entrada da API
- `CleaningResponse` — Pydantic model de saída da API

> **Nota**: Símbolos específicos de regras de negócio (subclasses concretas de `CleaningRule`) serão definidos durante a Fase 0. Os nomes acima são o contrato mínimo garantido independente do conteúdo dos notebooks. Cada regra concreta deve ser exportada em `data_cleaning.core.rules.__all__`.