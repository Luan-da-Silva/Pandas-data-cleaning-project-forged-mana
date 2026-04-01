# CLAUDE.md — Padrões do Projeto: Data Cleaning API

## Visão geral

Após a transformação, o repositório deve conter uma API FastAPI em Python 3.9 que substitui integralmente os notebooks Jupyter originais, expondo endpoints de limpeza de dados com comportamento idêntico ao observado nos notebooks — única fonte de verdade disponível na ausência de documentação e autor. O código deve ser estruturado como pacote Python instalável, com lógica de negócio desacoplada de I/O (HTTP, arquivo), testável by design via injeção de dependência e interfaces limpas. A qualidade é governada pelas seguintes sub-características ISO/IEC 25010: **manutenibilidade** (modularidade — cada regra de limpeza em componente independente; analisabilidade — logging estruturado com contexto diagnóstico suficiente; modificabilidade — OCP via ABC para adição de novas regras sem modificação das existentes; testabilidade — sem efeitos colaterais ocultos, sem estado global implícito), **confiabilidade** (tolerância a falhas — tratamento explícito e gracioso de erros em todos os endpoints; recuperabilidade — exceções tipadas com contexto), **segurança** (confidencialidade — conformidade com LGPD; integridade — validação de entradas na fronteira da API) e **portabilidade** (adaptabilidade — execução no Databricks sem Docker, Python 3.9 como teto de versão).

---

## Regras

### Estilo de código

1. Todas as funções e métodos públicos possuem type hints completos em parâmetros e valor de retorno. Verificado por: `mypy --strict src/` exits 0.
2. Todas as funções e métodos públicos possuem docstring no padrão Google. Verificado por: `pydocstyle --convention=google src/` exits 0.
3. Complexidade ciclomática ≤ 10 por função. Verificado por: `radon cc -n C src/` retorna vazio.
4. Nenhum marcador `TODO` ou `FIXME` em arquivos fora de `tests/`. Verificado por: `grep -rn "TODO\|FIXME" src/` retorna vazio.
5. Todo código formatado e lintado com `ruff`. Verificado por: `ruff check .` e `ruff format --check .` exits 0.

### Design para verificabilidade (SOLID)

6. Lógica de negócio (regras de limpeza) desacoplada de I/O (HTTP, arquivo) em todo módulo. Cada regra de limpeza implementa a ABC `CleaningRule` e recebe dados via parâmetros — sem chamadas diretas a filesystem ou HTTP internamente. Verificado por: testes unitários de todas as regras executam sem mock de FastAPI ou da camada HTTP.
7. Adição de nova regra de limpeza não modifica classes existentes (OCP). Novas regras estendem `CleaningRule` e são registradas no pipeline. Verificado por: `grep -n "if rule_type" src/data_cleaning/core/pipeline.py` retorna vazio — ausência de condicionais de despacho por tipo.
8. Nenhum estado global mutável fora de singletons explicitamente declarados (instância do app FastAPI, configuração de logging). Verificado por: `grep -rn "^[A-Z_]\+ = \[\|^[A-Z_]\+ = {" src/data_cleaning/` retorna vazio, exceto singletons documentados em ADR.
9. Injeção de dependência via `FastAPI Depends` para todos os serviços consumidos por endpoints. Verificado por: `grep -rn "Depends(" src/data_cleaning/api/routers/` cobre todos os serviços utilizados nos routers.

### Segurança e LGPD

10. Todos os inputs externos (body HTTP, query params, variáveis de ambiente) validados na fronteira da API via modelos Pydantic antes de atingir a lógica de negócio. Verificado por: cada endpoint possui ao menos um test case de input negativo (payload malformado, campo ausente, tipo inválido).
11. Campos PII identificados na Fase 0 (engenharia reversa) são mascarados ou redacted em toda saída de log. Verificado por: test case dedicado que captura log output via `caplog` do pytest e asserta ausência de padrões PII (CPF, e-mail, nome, telefone, endereço).
12. Nenhum segredo, credencial ou dado pessoal hardcoded em qualquer arquivo. Verificado por: `detect-secrets scan` exits 0.
13. Dependências auditadas para CVEs de severidade HIGH ou CRITICAL. Verificado por: `pip-audit --fail-on HIGH` exits 0.
14. Licenças de dependências compatíveis com a licença do projeto. Verificado por: `pip-licenses --fail-on GPL-3.0` exits 0. `[default — lista SPDX deve ser ajustada conforme licença real do projeto antes da execução]`
15. Handlers de exceção nunca suprimem erros silenciosamente; cada bloco `except` loga a exceção com contexto antes de re-raise ou retornar resposta de erro tipada com código HTTP apropriado. Verificado por: `grep -rn "except.*:\s*pass" src/` retorna vazio; revisão de todos os `except` em `src/` confirma presença de chamada de log.

### Observabilidade

16. Nenhuma chamada `print()` em arquivos fora de `tests/`. Verificado por: `grep -rn "print(" src/` retorna vazio.
17. Logging estruturado via `structlog` configurado com JSON renderer em produção. `configure_logging()` chamado no startup do app. `[default — não declarado explicitamente no brief; pode ser substituído por logging stdlib configurado como JSON sem alterar as regras de verificação]`. Verificado por: `grep -n "configure_logging" src/data_cleaning/api/app.py` retorna match.
18. Toda chamada externa (HTTP, DB, fila) envolvida em log DEBUG na entrada e INFO/ERROR na saída. Verificado por: revisão de todos os clientes externos em `src/` confirma presença de log entry/exit.

### Gestão de configuração

19. Todos os valores dependentes de ambiente lidos de variáveis de ambiente via `pydantic-settings BaseSettings`. Verificado por: `grep -rn "os\.environ\|os\.getenv" src/data_cleaning/` retorna vazio — toda configuração passa por `src/data_cleaning/api/config.py`.
20. `.env.example` documenta cada variável obrigatória com descrição e valor de exemplo seguro (sem valores reais).
21. Todas as dependências declaradas em `pyproject.toml` sob `[project.dependencies]` com versões pinadas (`==`). Verificado por: `grep -E ">=|~=|\\^" pyproject.toml` retorna vazio nas linhas de dependência de produção.

---

## Barra de qualidade

O agente **deve parar e reportar** se qualquer critério abaixo não for satisfeito. Auto-correção após falha no gate de verificação é proibida.

| Critério | Ferramenta | Limiar |
|---|---|---|
| Cobertura unitária | SonarQube / `pytest --cov` | ≥ 90% por módulo |
| Cobertura de integração | SonarQube / `pytest --cov` | ≥ 90% nas fronteiras de módulo `[default — limiar unificado por ausência de especificação separada no brief]` |
| Não-regressão comportamental | `pytest` (golden dataset) | 100% dos pares input/output dos notebooks reproduzidos |
| Análise estática | `mypy --strict src/` | 0 erros |
| Linting | `ruff check .` | 0 violações |
| Formatação | `ruff format --check .` | 0 violações |
| Docstrings | `pydocstyle --convention=google src/` | 0 violações |
| Complexidade | `radon cc -n C src/` | 0 funções acima do limiar |
| Segurança CVE | `pip-audit --fail-on HIGH` | 0 CVEs HIGH/CRITICAL |
| Segredos | `detect-secrets scan` | 0 findings |