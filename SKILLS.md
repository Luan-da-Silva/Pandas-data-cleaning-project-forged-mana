# SKILLS.md — Skills de Transformação

> As skills devem ser executadas **estritamente na ordem declarada**. Nenhuma skill pode ser iniciada antes de a anterior ter produzido seus artefatos de saída ou — caso uma condição de halt tenha sido atingida — antes de resolução documentada e aprovação do PM.
>
> **Modificação de qualquer arquivo em `src/` é proibida antes da conclusão do Skill 3.**
> **Modificação de qualquer arquivo em `notebooks/` é proibida em qualquer skill.**

---

## FASE 0 — Engenharia Reversa

> Pré-requisito absoluto. Nenhum código de produção é escrito, modificado ou estruturado antes da conclusão das Skills 1 e 2.

---

### Skill 1 — Engenharia reversa dos notebooks

**O que faz**: Analisa todos os notebooks Jupyter em `notebooks/`, célula por célula, e extrai de forma exaustiva todas as regras de negócio implícitas no código. Documenta entradas esperadas, transformações aplicadas, saídas produzidas, dependências de biblioteca e campos que podem conter PII conforme LGPD.

**Entrada**:
- Todos os arquivos `*.ipynb` em `notebooks/`
- Nenhum outro arquivo do repositório é lido ou modificado

**Saída**:
- `docs/business-rules.md` — catálogo de regras numeradas. Cada entrada contém: identificador (`RULE-NNN`), nome descritivo, descrição funcional, campos de entrada afetados, transformação aplicada, saída esperada, status (`verificada | ambígua | não-determinística`) e flag `contains_pii: true | false`
- Um ADR em `docs/adr/` para cada decisão de interpretação não-óbvia tomada durante a análise (ex.: comportamento ambíguo, assunção de valor default ausente no código)
- Seção "Riscos LGPD" em `docs/business-rules.md` listando todos os campos PII identificados sem tratamento explícito de mascaramento nos notebooks

**Condição de halt**:
- Uma célula de notebook não pode ser interpretada por ausência de contexto (ex.: referência a variável nunca definida no notebook, acesso a arquivo externo não disponível) → documentar a célula com `status: ambígua`, registrar em `docs/business-rules.md` e **parar**. Não inferir comportamento.
- Uma regra produz saída não-determinística (ex.: depende de timestamp, estado externo não capturado, aleatoriedade sem seed) → documentar, marcar como `status: não-determinística` e **parar**. Não assumir saída.
- Qualquer campo identificado como PII não possui tratamento explícito de mascaramento ou anonimização nos notebooks → registrar na seção "Riscos LGPD" de `docs/business-rules.md` e **parar para validação com o PM**. LGPD não admite prosseguimento sem decisão documentada.

---

### Skill 2 — Análise de impacto e mapa de riscos

**O que faz**: Com base em `docs/business-rules.md`, mapeia todos os entry points que a API deverá expor, os contratos externos de dados, as dependências de biblioteca identificadas nos notebooks, a compatibilidade de cada dependência com Python 3.9 e as áreas de risco da transformação.

**Entrada**:
- `docs/business-rules.md` (saída do Skill 1)
- `notebooks/` (somente leitura — para varredura de `import` statements)

**Saída**:
- `docs/impact-map.md` contendo:
  - Lista de entry points da API (endpoint proposto, método HTTP, payload esperado, regras de negócio associadas por `RULE-NNN`)
  - Contratos de dados por endpoint (schema de entrada e saída em notação de campos e tipos)
  - Dependências identificadas nos notebooks: nome, versão se disponível, `py39_compatible: true | false | unknown`
  - Campos PII por endpoint (input e output), classificados por categoria LGPD
  - Áreas de risco classificadas por severidade (Alta / Média / Baixa) com justificativa

**Condição de halt**:
- Uma dependência identificada nos notebooks tem `py39_compatible: false` → registrar em `docs/impact-map.md` na seção de riscos e **parar**. Não substituir dependência nem prosseguir sem autorização explícita do PM.
- Um entry point proposto não possui nenhuma regra em `docs/business-rules.md` que explique seu comportamento (comportamento completamente opaco) → **parar**. Não criar endpoints de comportamento indefinido.
- Dependência sem versão identificável em qualquer registro público (PyPI, conda) → marcar como `py39_compatible: unknown`, registrar como risco Alto e **parar**.

---

## FASE 1 — Design e TDD

---

### Skill 3 — Refatoração estrutural

**O que faz**: Cria a estrutura de diretórios e todos os artefatos obrigatórios definidos em STRUCTURE.md. Stubs com conteúdo mínimo são aceitáveis; arquivos vazios não. Ainda não há código de produção funcional — apenas a estrutura de pacotes e manifestos.

**Entrada**:
- `docs/impact-map.md` (para nomear routers, regras e variáveis de ambiente)
- `docs/business-rules.md` (para nomear classes de regras)
- STRUCTURE.md

**Saída**:
- Estrutura de diretórios exatamente conforme a árvore em STRUCTURE.md
- Todos os artefatos obrigatórios existem com conteúdo mínimo não-vazio
- `__init__.py` com `__all__` declarado em todos os pacotes
- `pyproject.toml` com `[project]`, `[project.dependencies]` (dependências do `docs/impact-map.md` com versões pinadas), configuração de `mypy`, `ruff`, `pydocstyle`
- `.env.example` com variáveis identificadas no Skill 2
- `README.md` e `CHANGELOG.md` com estrutura mínima preenchida

**Condição de halt**:
- Uma dependência listada em `docs/impact-map.md` com `py39_compatible: false` seria incluída em `pyproject.toml` → **parar**. Não incluir dependência incompatível com Python 3.9.
- Um nome de módulo proposto conflita com módulo da stdlib do Python 3.9 → **parar**, propor nome alternativo, documentar decisão em ADR antes de criar o arquivo.

---

### Skill 4 — Captura de baseline comportamental (golden dataset)

**O que faz**: Executa os notebooks originais em ambiente controlado e captura pares de input/output para cada cenário de limpeza identificado em `docs/business-rules.md`. Esses pares constituem o golden dataset — única âncora objetiva de comportamento correto na ausência de documentação e autor. Nenhum código de produção é escrito neste skill.

**Entrada**:
- `notebooks/` (somente leitura)
- `docs/business-rules.md` (lista de regras a cobrir)

**Saída**:
- `docs/golden-dataset/[scenario_name].json` — um arquivo por cenário; estrutura obrigatória:
  ```json
  {
    "rule_id": "RULE-NNN",
    "scenario": "happy_path | negative_input",
    "input": {},
    "expected_output": {},
    "notebook_source": "notebook_name.ipynb#cell_N"
  }
  ```
- `docs/baseline-test-report.md` — lista de cenários capturados, células executadas com sucesso, e casos onde a execução falhou com o erro literal

**Condição de halt**:
- Um notebook não pode ser executado até o fim sem erro → registrar o erro literal em `docs/baseline-test-report.md`, marcar todos os cenários daquele notebook como `status: não-verificável` e **parar**. Não prosseguir sem golden dataset para todos os notebooks executáveis.
- Menos de dois cenários (ao menos um happy-path e ao menos um negative-input) foram capturados para alguma regra com `status: verificada` em `docs/business-rules.md` → **parar** e documentar.
- Um cenário capturado produz saída diferente em duas execuções consecutivas com o mesmo input → marcar a regra como `status: não-determinística` em `docs/business-rules.md` e **parar**.

---

### Skill 5 — Autoria de testes (TDD — testes antes do código de produção)

**O que faz**: Escreve os testes unitários e de integração com base exclusivamente em `docs/business-rules.md` e `docs/golden-dataset/`. Nenhum código de produção funcional existe ainda em `src/` — os testes **devem falhar** ao serem executados (red phase do TDD). A falha verificada é evidência de que os testes são reais e não triviais.

**Entrada**:
- `docs/business-rules.md`
- `docs/golden-dataset/`
- `docs/impact-map.md` (estrutura de endpoints)
- Estrutura de pacotes criada no Skill 3 (apenas stubs)

**Saída**:
- `tests/unit/core/rules/test_[rule_name].py` — ao menos um happy-path e um negative-input por regra com `status: verificada`
- `tests/integration/api/test_cleaning_endpoints.py` — ao menos um teste por endpoint identificado em `docs/impact-map.md`
- `pytest tests/` executa e **falha** com `ImportError` ou `NotImplementedError` — este é o estado esperado e deve ser verificado
- `docs/baseline-test-report.md` atualizado com contagem de testes escritos, testes falhando (esperado) e cobertura de regras

**Condição de halt**:
- Um teste não pode ser escrito sem mockar toda a call stack de I/O para a lógica de negócio → **parar**. Indica violação da Rule 6 de CLAUDE.md em design; revisar o design proposto antes de continuar. Não adaptar o teste ao design ruim.
- Um endpoint de `docs/impact-map.md` não possui nenhum cenário correspondente no golden dataset → **parar**. Não escrever teste de comportamento indefinido.
- Os testes passam antes de qualquer código de produção ser escrito → **parar**. Indica que os testes não cobrem o comportamento real; revisar as asserções.
- Um arquivo de teste importa de outro arquivo de teste → **parar** e corrigir antes de avançar (viola Rule 6 de STRUCTURE.md).

---

## FASE 2 — Implementação

---

### Skill 6 — Implementação FastAPI

**O que faz**: Implementa o código de produção em `src/data_cleaning/` satisfazendo os testes escritos no Skill 5. Segue princípios SOLID: SRP (uma regra por classe), OCP (novas regras via extensão da ABC, não modificação do pipeline), DIP (endpoints dependem de abstrações via `Depends`). A implementação termina quando `pytest tests/` passa integralmente (green phase do TDD). Type hints são obrigatórios desde o primeiro commit de implementação.

**Entrada**:
- `tests/` (todos os testes do Skill 5 — governam o comportamento; não devem ser modificados para fazer testes passarem)
- `docs/business-rules.md` (referência de regras)
- `docs/impact-map.md` (referência de endpoints e schemas)

**Saída**:
- `src/data_cleaning/` completamente implementado
- `pytest tests/` executa e **passa** — 100% dos testes do Skill 5
- `mypy --strict src/` exits 0

**Condição de halt**:
- Um teste do Skill 5 não pode ser satisfeito sem alterar o comportamento esperado no golden dataset → **parar**. Não modificar testes para fazê-los passar; escalar ao PM com o teste conflitante e o comportamento observado.
- Complexidade ciclomática de qualquer função ultrapassa 20 (`radon cc -n D src/` mostra funções com CC > 20) → **parar**. Refatorar antes de continuar; não anotar função com complexidade excessiva.
- Um endpoint não pode ser implementado sem I/O direto dentro de `core/` (ex.: acesso a arquivo ou HTTP dentro de uma regra de limpeza) → **parar**. Reprojetar para desacoplar conforme Rule 6 de CLAUDE.md.
- `mypy --strict src/` reporta erro que exige mudança de comportamento (não apenas de anotação de tipo) → **parar** e escalar ao PM.

---

### Skill 7 — Hardening de código

**O que faz**: Aplica type hints completos, docstrings Google, nomes de símbolos descritivos e verifica conformidade SOLID em todo o código de produção. Garante que `mypy --strict`, `pydocstyle` e `ruff` passem sem violação. Reduz complexidade ciclomática de qualquer função acima de 10.

**Entrada**:
- `src/data_cleaning/` (código de produção do Skill 6)

**Saída**:
- Todas as funções e métodos públicos com type hints completos e docstring Google
- `mypy --strict src/` exits 0
- `pydocstyle --convention=google src/` exits 0
- `ruff check .` exits 0
- `ruff format --check .` exits 0
- `radon cc -n C src/` retorna vazio (0 funções com CC > 10)
- `pytest tests/` continua passando (100%)

**Condição de halt**:
- Uma função tem CC > 10 e não pode ser decomposta sem alterar o comportamento verificado no golden dataset → **parar** e escalar ao PM com a função e o motivo.
- `pydocstyle` não aceita a docstring de uma função pública porque a assinatura é ambígua o suficiente para não ter descrição honesta → **parar**. Renomear ou refatorar a função antes de documentá-la.

---

### Skill 8 — Passe de segurança e LGPD

**O que faz**: Valida todos os inputs externos na fronteira da API via validators Pydantic; substitui todos os padrões `except: pass` por handlers com logging e resposta tipada; implementa mascaramento de PII em todos os caminhos de log; executa `detect-secrets scan` e `pip-audit`.

**Entrada**:
- `src/data_cleaning/` (código do Skill 7)
- `docs/business-rules.md` (lista de campos PII identificados na Fase 0)
- `docs/impact-map.md` (lista de entry points a validar e campos PII por endpoint)

**Saída**:
- Todos os modelos Pydantic de entrada com validators para campos PII e inputs inválidos
- Todos os handlers de exceção com log estruturado e re-raise ou `JSONResponse` de erro tipada
- `grep -rn "except.*:\s*pass" src/` retorna vazio
- `detect-secrets scan` exits 0; `.secrets.baseline` atualizado
- `pip-audit --fail-on HIGH` exits 0
- `pip-licenses --fail-on GPL-3.0` exits 0 `[default — ajustar lista SPDX conforme licença real do projeto]`
- `docs/security-waivers.md` atualizado se qualquer CVE foi encontrado e waivered com justificativa
- `pytest tests/` continua passando (100%), incluindo os test cases de PII mascarado em log

**Condição de halt**:
- CVE de severidade **CRITICAL** encontrado pelo `pip-audit` → **parar imediatamente**. Não prosseguir até mitigação (upgrade de dependência) ou waiver documentado em `docs/security-waivers.md` com justificativa técnica e aprovação explícita do PM.
- Campo PII identificado na Fase 0 não tem mascaramento implementado em nenhum caminho de log → **parar**. LGPD não admite exceção por conveniência de implementação.
- `detect-secrets scan` reporta qualquer achado → **parar**. Investigar, remover o segredo e rotacionar a credencial antes de continuar.
- Um handler de exceção não tem chamada de log → **parar** e corrigir antes de continuar. Erro silencioso é defeito de observabilidade e de segurança simultaneamente.

---

## FASE 3 — Qualidade

---

### Skill 9 — Observabilidade

**O que faz**: Substitui toda ocorrência de `print()` em `src/` por chamadas `structlog` no nível adequado (DEBUG / INFO / WARNING / ERROR / CRITICAL). Adiciona log DEBUG na entrada e INFO/ERROR na saída de toda chamada externa. Verifica que `configure_logging()` é chamado no startup do app e que JSON renderer está configurado.

**Entrada**:
- `src/data_cleaning/` (código do Skill 8)

**Saída**:
- `grep -rn "print(" src/` retorna vazio
- Toda chamada a serviços externos envolvida em log estruturado de entrada e saída
- `logging_config.py` com `configure_logging()` implementado com JSON renderer
- `grep -n "configure_logging" src/data_cleaning/api/app.py` retorna match
- `pytest tests/` continua passando (100%)

**Condição de halt**:
- Uma chamada externa não pode ser envolvida em log sem introduzir side effects nos testes (ex.: logger acoplado ao cliente HTTP de forma não injetável) → **parar**. Reprojetar o wrapper de log como dependência injetável antes de continuar.

---

### Skill 10 — Lockdown de dependências

**O que faz**: Pina todas as versões de dependências com `==`; remove pacotes não utilizados em `pyproject.toml`; verifica compatibilidade de licenças; atualiza `.env.example` se novas variáveis de ambiente foram introduzidas nas Fases 2 ou 3.

**Entrada**:
- `pyproject.toml` (estado atual)
- `src/data_cleaning/` (para identificar imports utilizados)

**Saída**:
- `pyproject.toml` com todas as dependências com versão pinada (`==`)
- `grep -E ">=|~=|\\^" pyproject.toml` retorna vazio nas linhas de dependência de produção
- `pip-audit --fail-on HIGH` exits 0
- `pip-licenses --fail-on GPL-3.0` exits 0
- `.env.example` atualizado e completo (sem variável faltando)

**Condição de halt**:
- Uma dependência não possui release estável para Python 3.9 no PyPI e nenhuma versão pinável existe → **parar** e escalar ao PM. Não incluir dependência sem versão estável disponível.
- Licença incompatível detectada pelo `pip-licenses` → **parar**. Não substituir dependência sem autorização explícita do PM.

---

### Skill 11 — Gate de verificação *(terminal — nenhuma skill executa após falha aqui)*

**O que faz**: Executa sequencialmente todos os critérios da Barra de Qualidade de CLAUDE.md. Na primeira falha: para, emite relatório estruturado de falha, não tenta auto-corrigir e escalona ao PM. Não avança para o critério seguinte após falha.

**Entrada**:
- Repositório completo após Skills 1–10

**Saída**:
- `docs/verification-report.md` com resultado (PASS / FAIL) por critério, saída literal da ferramenta, arquivo(s) envolvido(s) e número de cobertura reportado
- Se todos os critérios passam: relatório marca a transformação como **CONCLUÍDA** com data e sumário de métricas
- Se qualquer critério falha: relatório marca a transformação como **BLOQUEADA** com critério falho, comando executado, saída literal e ação requerida do PM

**Sequência de execução**:

| # | Critério | Comando | Resultado esperado |
|---|---|---|---|
| 1 | Não-regressão comportamental | `pytest tests/ -k "golden"` | 0 falhas |
| 2 | Todos os testes passando | `pytest tests/` | 0 falhas |
| 3 | Cobertura ≥ 90% | `pytest --cov=src/data_cleaning --cov-report=term-missing --cov-fail-under=90` | exits 0 |
| 4 | Análise estática | `mypy --strict src/` | 0 erros |
| 5 | Linting | `ruff check .` | 0 violações |
| 6 | Formatação | `ruff format --check .` | 0 violações |
| 7 | Docstrings | `pydocstyle --convention=google src/` | 0 violações |
| 8 | Complexidade | `radon cc -n C src/` | saída vazia |
| 9 | Segurança CVE | `pip-audit --fail-on HIGH` | exits 0 |
| 10 | Segredos | `detect-secrets scan` | exits 0 |
| 11 | Ausência de `print()` | `grep -rn "print(" src/` | saída vazia |
| 12 | Ausência de `TODO`/`FIXME` | `grep -rn "TODO\|FIXME" src/` | saída vazia |
| 13 | PII em logs | `pytest tests/ -k "pii_log"` | 0 falhas |

**Condição de halt**:
- Qualquer critério da tabela acima retorna código de saída diferente de 0 ou saída não-vazia onde esperado vazio → **parar imediatamente após o critério falho**. Emitir `docs/verification-report.md` com: critério falho, comando executado, saída literal da ferramenta, arquivos envolvidos, e ação requerida. **Não auto-corrigir. Não avançar para o critério seguinte. Não fazer commit. Escalar ao PM.**

---

> ## Waivers documentados
>
> | Waiver | Razão |
> |---|---|
> | Framework de testes assumido como `pytest` | `[default — não declarado explicitamente no brief]` |
> | Biblioteca de logging estruturado assumida como `structlog` | `[default — não declarado explicitamente no brief; pode ser substituída por logging stdlib configurado como JSON sem alterar as regras de verificação]` |
> | Limiar de cobertura de integração unificado em 90% | `[default — limiar unificado aplicado por ausência de especificação separada no brief para cobertura unitária vs. integração]` |
> | Lista SPDX para `pip-licenses` usa `GPL-3.0` como exemplo | `[default — deve ser ajustada conforme a licença real do projeto antes da execução dos Skills 8 e 10]` |
```

---

## Contratos gerados — Sumário executivo

Três contratos foram produzidos cobrindo o escopo integral do brief. Os pontos de atenção para revisão antes de entregar ao agente:

### Decisões tomadas (rastreáveis ao brief)

| Decisão | Origem |
|---|---|
| Fase 0 obrigatória antes de qualquer modificação | Brief: "Engenharia reversa é a Fase 0 obrigatória" |
| TDD estrito — testes falham antes da implementação (red/green) | Brief: "Fase 1 — TDD: escrever os testes antes do código" |
| `notebooks/` somente leitura em todas as skills | Brief: "notebooks representam o comportamento correto e são a fonte de verdade" |
| LGPD: halt obrigatório em PII sem tratamento | Brief: "dados pessoais devem ser tratados adequadamente" |
| Golden dataset como âncora de não-regressão | Brief: ausência de testes existentes — impossível usar baseline convencional |
| Databricks sem Docker — CI.yml usa Python nativo | Brief: "Databricks (sem Docker)" |

### Defaults inventados (marcados no contrato)

- **`pytest`** como framework de testes
- **`structlog`** como biblioteca de logging estruturado
- **Limiar de 90% unificado** para cobertura unitária e de integração (o brief especifica apenas o total via SonarQube)
- **`GPL-3.0`** como exemplo na lista SPDX do `pip-licenses`

### Ações necessárias do PM antes de entregar ao agente

1. **Confirmar campos PII** após a execução do Skill 1 (halt obrigatório se PII sem tratamento)
2. **Confirmar a licença do projeto** para ajustar a lista SPDX do `pip-licenses`
3. **Definir quem aprova waivers de CVE** (o contrato exige "aprovação do PM" — confirmar quem é o PM)
4. **Confirmar se SonarQube diferencia cobertura unitária de integração** — se sim, definir thresholds separados antes do Skill 11