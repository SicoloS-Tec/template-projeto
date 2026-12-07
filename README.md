# Nome do Projeto

<!-- TODO: renomear o projeto (README, pyproject.toml e a pasta src/projeto) após criar o repositório a partir do template -->

> Descrição curta: o que este robô/serviço faz e para qual cliente/área.

[![CI](../../actions/workflows/ci.yml/badge.svg)](../../actions/workflows/ci.yml)

## 📌 Visão geral

- **Processo automatizado:** _descreva_
- **Tipo:** Robô RPA · Work Queue · Orquestradora · Integração _(apague o que não se aplica)_
- **Sistemas envolvidos:** _liste_
- **Agendamento / SLA:** _descreva_
- **Responsável (time):** @SicoloS-Tec/tech-leads

## 🧱 Estrutura

```
src/projeto/     código-fonte
tests/           testes (pytest)
docs/            documentação adicional (fluxos, decisões)
.github/         CI/CD, CODEOWNERS, Dependabot
```

## 🚀 Como executar localmente

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env               # preencha localmente; NUNCA faça commit do .env
pytest
```

## ⚙️ Configuração

| Variável | Descrição | Exemplo |
|---|---|---|
| `AMBIENTE` | `dev`, `hml` ou `prd` | `dev` |

> ⚠️ O repositório é **público**: nenhuma credencial, token ou dado de cliente pode ser versionado.

## 🔁 Fluxo de contribuição

Siga o [guia de contribuição da SicoloS](https://github.com/SicoloS-Tec/.github/blob/main/CONTRIBUTING.md):
branches `feature/`, `fix/`, `hotfix/`, commits no padrão Conventional Commits e PR com 1 aprovação.

## 🚢 Releases

Crie uma tag `vX.Y.Z` na `main` (`git tag v1.0.0 && git push origin v1.0.0`) e a release é gerada automaticamente.

## 📄 Licença

<!-- TODO: definir licença (ou manter proprietário/todos os direitos reservados) -->
