# Nome do Projeto

<!-- TODO: renomear o projeto (README, pyproject.toml, CHANGELOG e a pasta src/projeto) após criar o repositório a partir do template -->

> Descrição curta: o que este robô/serviço faz e para qual cliente/área.

[![CI](../../actions/workflows/ci.yml/badge.svg)](../../actions/workflows/ci.yml)

## 📌 Visão geral

- **Processo automatizado:** _descreva_
- **Tipo:** Robô RPA · Work Queue · Orquestradora · Integração _(apague o que não se aplica)_
- **Sistemas envolvidos:** _liste_
- **Agendamento / SLA:** _descreva_
- **Responsável (time):** @SicoloS-Tec/tech-leads
- **Python:** 3.13+

## 🧱 Estrutura

```
src/projeto/     código-fonte
tests/           testes (pytest)
docs/adr/        decisões de arquitetura (ADR)
docs/rfc/        propostas de mudança (RFC)
docs/DECISIONS.md mapa das decisões
CHANGELOG.md     histórico de versões
.github/         CI/CD, CODEOWNERS, Dependabot
```

## 🚀 Como executar localmente

Requisito: Python 3.13 ou superior.

```bash
python3.13 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -e ".[dev]"
cp .env.example .env               # preencha localmente; NUNCA faça commit do .env
ruff check . && ruff format --check . && mypy && bandit -r src
coverage run -m pytest && coverage report
```

## ⚙️ Configuração

| Variável | Descrição | Exemplo |
|---|---|---|
| `AMBIENTE` | `dev`, `hml` ou `prd` | `dev` |

> ⚠️ O repositório é **público**: nenhuma credencial, token ou dado de cliente pode ser versionado.

## 🔁 Fluxo de contribuição

Siga o [guia de contribuição](https://github.com/SicoloS-Tec/.github/blob/main/CONTRIBUTING.md) e a [governança](GOVERNANCE.md) da SicoloS: branches `feature/`, `fix/`, `hotfix/`, `release/`, `experiment/`, `docs/` ou `chore/`; Conventional Commits; PR com 1 aprovação; RFC antes de mudanças grandes e ADR antes de decisões de arquitetura.

## 🚢 Releases

Atualize a versão e o [CHANGELOG](CHANGELOG.md) por PR. Depois do merge, crie uma tag anotada em `main`:

```bash
git tag -a v1.0.0 -m "v1.0.0"
git push origin v1.0.0
```

O workflow de release roda os testes, constrói os artefatos, gera o SHA-256 e publica a release no GitHub (sem enviar a um índice de pacotes).

## 📄 Licença

<!-- TODO: definir licença (ou manter proprietário/todos os direitos reservados) -->
